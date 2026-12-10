# Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t2

## Resumen

longcot-qwen2.5-0.5b-lora-d1-t2 es un adaptador LoRA de investigación desarrollado por Bartu Önder sobre el modelo base Qwen2.5-0.5B-Instruct. El objetivo del trabajo es estudiar el efecto del entrenamiento con trazas de razonamiento largas (long chain-of-thought) sobre un modelo pequeño, empleando 8.000 trazas del conjunto OpenR1-Math-220k generadas por DeepSeek-R1. Se enmarca en la línea de investigación sobre destilación de capacidades de razonamiento en modelos compactos.

El resultado es deliberadamente negativo y el propio autor lo presenta como tal: el fine-tuning degrada la precisión del modelo base de forma sustancial en los tres benchmarks evaluados. En MATH-500 la exactitud cae a 11,7 %, 19,1 puntos por debajo del modelo base, y un 41,1 % de las respuestas no terminan dentro del límite de 16.384 tokens. El adaptador se publica como material de estudio del fenómeno que el autor denomina "noise floor" del razonamiento largo, no como un modelo listo para producción.

La relevancia es metodológica: documenta con precisión (preregistro, semillas, identificadores de datos y generaciones publicadas) cómo un modelo de 0,5 mil millones de parámetros no puede sostener cadenas de razonamiento de decenas de miles de tokens sin degradar su rendimiento. Es útil para investigadores que estudian escalado de contexto de razonamiento, destilación y evaluación de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); adaptador LoRA de rango 64 no cuantificado en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso longitud maxima de 16.384 y la evaluacion permitio hasta 16.384 tokens nuevos |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct en la revision `7ae557604adf67be50417f59c2c2f167def9a775`, un transformer decoder-only de 0,5 mil millones de parametros. El metodo es LoRA con rango 64 y alpha 128, tasa de aprendizaje 2e-4, 4 epocas, batch global de 8 y longitud maxima de 16.384 tokens. El entrenamiento se ejecuto en una GPU NVIDIA A40 con semilla 2 y el subconjunto de datos 1, en el commit de codigo `5a3df351c9352944885e87fe9130034b7c482b61`.

Los datos son 8.000 trazas de `open-r1/OpenR1-Math-220k` (revision `e4e141ec9dea9f8326f4d347be56105859b2bd68`), un conjunto de problemas matematicos de NuminaMath 1.5 con trazas de razonamiento generadas por DeepSeek-R1. Los identificadores exactos estan en `training_ids.csv`, con hash sha256 de la lista `ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446`. No se menciona RLHF ni DPO; el ajuste es supervisado sobre las trazas.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: preregistro publico, liberacion de las generaciones de evaluacion en `Bartu0nder/longcot-noise-floor-generations` y evaluacion con temperatura 0,6, top-p 0,95, top-k y penalizacion por repeticion desactivados (el `generation_config.json` del base fija top-k 20 y penalizacion 1,1), con hasta 16.384 tokens nuevos.

## Capacidades

- Generacion de texto y razonamiento matematico en ingles, heredadas del modelo base Qwen2.5-0.5B-Instruct.
- Produccion de cadenas de razonamiento largas (hasta 16.384 tokens nuevos en la configuracion de evaluacion), aunque con alta tasa de no finalizacion (41,1 % en MATH-500).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se ha verificado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no evaluadas; el autor advierte que el modelo no esta pensado para uso mas alla del estudio.
- Capacidades multilingues: limitadas al ingles segun la model card; el base es multilingue, pero el adaptador se entreno solo con datos en ingles.
- Modo thinking: no se documenta un modo explicito; el ajuste imita el estilo de trazas largas de DeepSeek-R1 con etiquetas think, pero no hay control de modo.
- Vision y audio: no disponibles.

## Casos de uso

- Estudio del fenomeno de degradacion por razonamiento largo: reproducir el experimento con el codigo, preregistro y datos publicados para analizar por que un modelo de 0,5B pierde 19,1 puntos en MATH-500 al entrenarse con trazas largas.
- Analisis de la tasa de no finalizacion: usar las generaciones liberadas para estudiar truncamientos y bucles en cadenas de razonamiento de hasta 16.384 tokens.
- Investigacion sobre destilacion de DeepSeek-R1: comparar la transferencia de trazas de un modelo grande a uno pequeno y medir el suelo de ruido en distintos tamanos.
- Docencia y formacion: ejemplo reproducible de diseno experimental riguroso (semillas, revisiones fijadas, intervalos de confianza) en ajuste fino con LoRA.
- Benchmarking de infraestructura de evaluacion: validar pipelines de evaluacion de matemáticas con limites de tokens largos y muestreo multiple (8 muestras por pregunta en AIME24 y AMC23, 4 en MATH-500).
- Referencia negativa en articulos: citar como evidencia de que el razonamiento largo no escala hacia abajo sin perdida de precision en modelos de 0,5B.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines reales: el autor lo declara explicitamente no apto para uso fuera del estudio.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Exactitud | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 2,2 % | -7,2 [-11,2, -3,8] puntos |
| math500 | 4 | 11,7 % | -19,1 [-21,8, -16,5] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 41,1 % de las respuestas de MATH-500 no finalizaron dentro de ese limite. Las generaciones completas estan en el dataset `Bartu0nder/longcot-noise-floor-generations`.

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 0,5B en bfloat16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade una fraccion minima. Con overhead de activaciones y cache KV para 16.384 tokens, se estiman entre 2 y 4 GB en bfloat16, y menos de 2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se hizo en una NVIDIA A40, pero la inferencia cabe en RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); llama.cpp, Ollama y vLLM requeririan fusionar el adaptador con el base y convertir a GGUF, lo que no esta documentado por el autor.
- Latencia y throughput: no disponibles. La generacion de hasta 16.384 tokens por respuesta implica latencias altas en hardware consumer, especialmente por la tasa de no finalizacion observada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-lora-d1-t2 | 0,5B + LoRA r64 | 16.384 en entrenamiento/evaluacion | 11,7 % | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 (segun el modelo base) | 30,8 % (implicito: 11,7 + 19,1) | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en la informacion | MIT | Hugging Face |
| OpenR1-Math-220k (conjunto de datos) | no aplica | no aplica | no aplica | Apache-2.0 | Hugging Face |

La comparacion con el base es la mas informativa: el adaptador pierde 19,1 puntos en MATH-500, 7,2 en AMC23 y 1,2 en AIME24. Los distill de DeepSeek-R1 de mayor tamano se citan como referencia de la linea de investigacion, pero no se dispone de sus cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion demostrada: el ajuste reduce la precision frente al modelo base en los tres benchmarks evaluados, con intervalos de confianza que excluyen cero en AMC23 y MATH-500.
- Alta tasa de no finalizacion: el 41,1 % de las respuestas de MATH-500 superan los 16.384 tokens, lo que indica bucles o cadenas excesivamente largas.
- Uso previsto restringido: el autor declara explicitamente que es un resultado de investigacion no destinado a uso mas alla de su estudio.
- Idioma: solo ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Sesgos: no documentados; al heredar el base Qwen2.5-0.5B-Instruct, arrastra los sesgos de sus datos, pero no hay analisis especifico.
- Alucinacion: riesgo alto en matematicas dado el bajo rendimiento medido; no debe usarse para calculo fiable.
- Licencia: Apache-2.0 permite uso comercial, pero las trazas de entrenamiento provienen de OpenR1-Math-220k (Apache-2.0), cuyos problemas vienen de NuminaMath 1.5 (Apache-2.0 en su card, sin licencia por fuente) y cuyas trazas genero DeepSeek-R1 (MIT). Conviene revisar la cadena de licencias antes de un uso comercial.
- Tool calling y agentes: no verificados tras el ajuste; no asumir que funcionan como en el base.
- Formato: al ser un adaptador PEFT, requiere cargar el modelo base en la revision exacta indicada; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-lora-d1-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Informe tecnico Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
