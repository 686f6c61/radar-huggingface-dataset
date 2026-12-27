# Kuantum-ai1/TinyModelMake-90M-v1

## Resumen

TinyModelMake-90M-v1 es un autoencoder de espacio de pesos de 90,5 millones de parametros desarrollado por Kuantum-ai1, inspirado en Theta (weightspacelabs/theta-200M). Codifica los pesos de un modelo de lenguaje en un espacio latente y los decodifica de vuelta, de modo que en lugar de optimizar directamente los pesos del LLM se puede optimizar su representacion latente a traves de un decodificador congelado.

La propuesta relevante es de investigacion: pretende acelerar el preentrenamiento y el ajuste fino de LLMs reduciendo el coste por paso de optimizacion. El propio autor lo describe como un experimento temprano: en una unica prueba de preentrenamiento obtuvo una mejora de 1,46x en numero de pasos pero solo de 1,06x en tiempo real, y el ajuste fino no se ha probado.

No es un modelo de generacion de texto, sino un componente auxiliar de una arquitectura de entrenamiento (encoder de 6 capas, decoder de 12 capas, anchura 640, 10 cabezas, ventana de 512 tokens, 128 dimensiones latentes por token) que trabaja sobre bloques de 256 pesos por token y requiere un tratamiento especifico del pipeline de optimizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder (6 capas encoder, 12 capas decoder) |
| Parametros totales | 90,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 durante el entrenamiento; `model.pt` con `weights_only`) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo no procesa texto, opera sobre pesos |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch state_dict), 9,3 GB de repositorio |

## Arquitectura y entrenamiento

TinyModelMake-90M-v1 es un autoencoder de espacio de pesos con 90,5 M de parametros: encoder de 6 capas Transformer y decoder de 12 capas, anchura de 640 y 10 cabezas de atencion. Trabaja con bloques de 256 pesos por token y genera representaciones latentes de 128 dimensiones por token, con una ventana de 512 tokens. La actualizacion de pesos se formula como `w = w0 + dec(z) - dec(z0)`, de forma que el metodo de optimizacion en latente y AdamW parten de la misma inicializacion.

El entrenamiento uso aproximadamente 3.240 millones de tokens de pesos (sin padding), obtenidos en streaming de checkpoints de Hugging Face. En una etapa previa se empleo una lista de hasta 5.000 LLMs; en la etapa final, hasta 2.000 LLMs distintos de entre 10M y 400M de parametros. Optimizador AdamW, precision FP16 y 2x NVIDIA T4. No se menciona RLHF, DPO ni datos de texto natural: los datos de entrenamiento son los propios pesos de modelos publicados.

## Capacidades

- Codificacion de pesos de LLM en representaciones latentes y reconstruccion mediante decodificacion.
- Optimizacion indirecta de un LLM: se calculan gradientes latentes a partir de los gradientes de pesos y se aplican los deltas decodificados al modelo.
- Compatibilidad con modelos de arquitectura transformers arbitraria mediante mapeo de parametros con `meta_of(n, i)` y `Transformers` de Hugging Face.
- Operacion con decodificador congelado en `eval()` y sin gradientes en el propio autoencoder (`requires_grad_(False)`), mientras los gradientes fluyen hacia el latente.
- Procesamiento por lotes con autocast FP16 y troceado en el eje de secuencia.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es un componente de entrenamiento, no un modelo conversacional.

## Casos de uso

- Investigacion sobre optimizacion en espacio de pesos: punto de partida para reproducir o extender el metodo de optimizacion en latente frente a AdamW en modelos pequenos (10M-400M).
- Preentrenamiento experimental de modelos pequenos: los pasos de optimizacion son mas baratos en numero de iteraciones, siempre que se usen pasos muy grandes (la prueba uso 524.288 tokens por paso con acumulacion de gradientes).
- Ajuste fino indirecto: el codigo de ejemplo incluye la ruta de carga con `AutoModelForCausalLM.from_pretrained`, aunque el autor senala que el ajuste fino no ha sido probado.
- Estudio de transferencia entre arquitecturas: el autoencoder se entreno con miles de LLMs de distintos tamanos, por lo que permite evaluar cuanto generaliza a arquitecturas no vistas en entrenamiento (las usadas en la prueba si estaban en el conjunto).
- Benchmarks de metodos de optimizacion: sirve como referencia reproducible para medir pasos hasta una loss objetivo en un modelo Spark1-27M.
- Trabajo de memoria de optimizacion: en lugar de actualizar todos los pesos del LLM, solo se mantiene estado del optimizador sobre los latentes, lo que puede interesar en entornos con memoria limitada.
- Evaluacion de tecnicas afines (Muon, Shampoo, optimizacion de segundo orden o de bajo rango): comparativa directa bajo el mismo esquema `w0 + delta`.

## Benchmarks y rendimiento

Datos disponibles en la model card (unica ejecucion, una sola semilla):

| Metodo | Pasos | Tiempo en 2x T4 |
|---|---|---|
| AdamW | 150 | 1027 s |
| Latente | 103 | 964 s |
| Aceleracion | 1,46x (pasos) | 1,06x (tiempo real) |

Detalles: preentrenamiento de un modelo aleatorio con arquitectura Spark1-27M, 524.288 tokens de texto por paso de optimizador, objetivo de alcanzar la loss que AdamW consigue en 150 pasos. Learning rates sin ajustar (AdamW 1e-3 en pesos, Adam 1e-2 en latentes). No se incluye el coste de entrenar el autoencoder.

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- Autoencoder de 90,5 M de parametros: en FP16 ocupa aproximadamente 0,2 GB de pesos; en FP32, unos 0,36 GB. El repositorio ocupa 9,3 GB, pero ese tamano no corresponde al autoencoder solo.
- Los experimentos se ejecutaron en 2x NVIDIA T4. No se han publicado requisitos ni latencias para GPU de clase A100, H100 o RTX 4090.
- Cabe con holgura en cualquier GPU consumer, incluso integrales modernas, siempre que se disponga de memoria suficiente para el LLM objeto de optimizacion, que domina el consumo.
- El cuello real es el modelo LLM entrenado (10M-400M) y la acumulacion de gradientes: en la prueba se procesaban 524.288 tokens por paso, lo que exige disponer de datos y memoria para ese regimen.
- Despliegue: el uso previsto es PyTorch con `Transformers`; no hay soporte publicado en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- No se conocen throughput ni latencia estimados en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Estado |
|---|---|---|---|---|---|
| TinyModelMake-90M-v1 | 90,5 M | 512 tokens | Autoencoder de pesos para optimizacion en latente | Apache 2.0 | Publicado; research temprano |
| Theta (weightspacelabs/theta-200M) | ~200 M | No disponible | Autoencoder de espacio de pesos del que este modelo se inspira | No disponible | Referencia citada por el autor |
| Spark1-27M (Kuantum-ai1) | ~27 M | No disponible | LM pequeno usado como caso de prueba | No disponible | Usado en la evaluacion |

No hay modelos comparables adicionales documentados en la informacion disponible.

## Limitaciones y advertencias

- Resultado experimental: unica ejecucion, una sola semilla; la ganancia real por reloj es de 1,06x, marginal.
- Los learning rates no se ajustaron (AdamW 1e-3 en pesos, Adam 1e-2 en latentes), por lo que la comparativa puede no ser justa.
- La arquitectura usada en la prueba (Spark1) estaba incluida en los datos de entrenamiento del autoencoder, asi que no constituye una prueba de generalizacion a arquitecturas nuevas.
- El coste de entrenar el autoencoder no se contabiliza en la aceleracion reportada.
- Solo compensa con pasos de optimizacion muy grandes (524.288 tokens por paso); con pasos pequenos el sobrecoste de codificar/decodificar domina.
- El ajuste fino no se ha probado; el propio autor lo advierte en el README.
- El modelo opera sobre pesos normalizados por parametro (media y desviacion tipica, con `clamp_min(0.02)`), por lo que los cambios en pesos dependen de esa normalizacion; no reproduce pesos originales sin aplicar el escalado correspondiente.
- No es un modelo de lenguaje: no tiene capacidades linguisticas ni de razonamiento, y las metricas de idioma (ingles) son heredadas de los datos, no implican uso conversacional.
- Licencia Apache 2.0 sin restricciones comerciales explicitas, pero al ser una prueba de investigacion no debe usarse como componente critico de produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Kuantum-ai1/TinyModelMake-90M-v1
- Referencia inspiradora, Theta: https://huggingface.co/weightspacelabs/theta-200M
- Modelo de prueba Spark1-27M: https://huggingface.co/Kuantum-ai1/Spark1-27M (citado en el codigo de ejemplo)
- Archivo auxiliar `common.py`: disponible en el repositorio de Hugging Face del modelo
- Repositorio de pesos: https://huggingface.co/Kuantum-ai1/TinyModelMake-90M-v1/resolve/main/model.pt
