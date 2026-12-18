# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-b-s2

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-eng-b-s2` es un modelo de lenguaje de 125 millones de parametros basado en la arquitectura H-Net, desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. El modelo se entrena con un objetivo de paridad y una tokenizacion dinamica a nivel de byte (dynamic chunking), lo que lo hace especialmente interesante para investigacion sobre esquemas de tokenizacion adaptativa frente a los tokenizadores BPE estaticos habituales.

El entrenamiento se realizo sobre un subconjunto de FineWeb de 2000 millones de bytes (2B), con 17.566 pasos de 32 secuencias de 2048 bytes cada uno, y con un conjunto multilingue que abarca 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), aunque la variante concreta esta etiquetada como monolingue en ingles. El repositorio publica multiples checkpoints en ramas `step-N` con una programacion logaritmica por fases, junto con el estado completo del entrenador para permitir reanudar el entrenamiento.

Su relevancia actual es metodologica: sirve como referencia reproducible para evaluar si los esquemas de chunking dinamico a nivel de byte mejoran la eficiencia de representacion frente a tokenizadores fijos, y ofrece checkpoints intermedios para estudios de dinamica de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet) con tokenizacion dinamica a nivel de byte (dynamic chunking) |
| Parametros totales | 124.979.328 (aproximadamente 125M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2048 bytes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | Ingles (variante monolingue); el conjunto de entrenamiento base cubre 12 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), checkpoint.pt para el estado del entrenador |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net del proyecto beetle-hnet, con `architecture=hnet` y `objective=parity`. La caracteristica diferencial es el uso de chunking dinamico a nivel de byte: en lugar de un tokenizador BPE fijo, el modelo agrupa bytes en chunks de forma adaptativa, con un mecanismo de dechunking basado en media movil exponencial (`dechunk=ema`). El entrenamiento sigue la programacion `schedule=B`, con semilla 2, y se ejecuto durante 17.566 pasos con lotes de 32 secuencias de 2048 bytes, sobre un total de 2B bytes de FineWeb.

El repositorio organiza los checkpoints en ramas `step-N` siguiendo una programacion logaritmica por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase del objetivo, mas el paso final). Cada rama incluye `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo del entrenador (`training_state/checkpoint.pt`). La rama `main` contiene los pesos y la configuracion del ultimo paso, ademas de `log.jsonl`, `final.json` y las sondas de frontera FLORES+ en `probe/`. Los pesos atados se almacenan una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados. No se dispone de informacion sobre RLHF, DPO ni datos de composicion detallada del dataset mas alla de FineWeb.

## Capacidades

- Modelado de lenguaje a nivel de byte con tokenizacion dinamica (chunking adaptativo).
- Generacion de texto en ingles (variante monolingue etiquetada).
- Capacidad multilingue potencial derivada del conjunto de entrenamiento base (12 idiomas), aunque la variante concreta es monolingue en ingles.
- Checkpoints intermedios para analisis de dinamica de entrenamiento y evaluacion de esquemas de tokenizacion.
- Reanudacion completa del entrenamiento gracias al estado del entrenador incluido.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre tokenizacion dinamica: el modelo permite comparar directamente el rendimiento de un esquema de chunking adaptativo a nivel de byte frente a tokenizadores BPE estaticos de tamano similar, usando los checkpoints intermedios para trazar curvas de aprendizaje.
- Experimentos de reanudacion y reproducibilidad: al incluir `training_state/checkpoint.pt` en cada rama `step-N`, se puede reanudar el entrenamiento desde cualquier checkpoint y verificar la reproducibilidad de la programacion logaritmica por fases.
- Estudio de dinamica de entrenamiento: los checkpoints en pasos 0, 1, 2, 4, 6, 8, 16, ..., 2^k permiten analizar la evolucion de representaciones y perdida a lo largo del entrenamiento con resolucion logaritmica.
- Evaluacion de fronteras multilingues: las sondas FLORES+ en `probe/` permiten medir el comportamiento del modelo en fronteras entre idiomas, util para estudiar como el chunking dinamico segmenta texto multilingue.
- Prototipado de modelos pequenos en ingles: con 125M parametros y licencia Apache 2.0, es adecuado para experimentos academicos de bajo coste en generacion de texto en ingles.
- Base para fine-tuning academico: el tamano reducido y la licencia permisiva facilitan su uso como punto de partida en investigacion sobre arquitecturas H-Net y tokenizacion byte-level.
- Analisis de eficiencia de representacion: comparar el numero de chunks generados por byte frente a tokens BPE en corpus de control para medir la compresion efectiva del esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (125M parametros x 4 bytes), alrededor de 0,25 GB en FP16/BF16. El estado del entrenador completo en `training_state/checkpoint.pt` requiere mas memoria si se carga para reanudar.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM para inferencia en FP16.
- Opciones de despliegue: al estar en formato safetensors con libreria PyTorch, la carga directa con `transformers` o PyTorch es la via natural; no se documenta soporte para llama.cpp, Ollama, vLLM ni TGI, y al usar chunking dinamico a nivel de byte es probable que requiera codigo especifico del proyecto beetle-hnet.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de tokenizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m (este modelo) | 125M | no disponible (entrenado a 2048 bytes) | Chunking dinamico byte-level (H-Net) | Apache 2.0 | Hugging Face, checkpoints por paso |
| GPT-2 small | 124M | 1024 tokens | BPE estatico | MIT | Hugging Face |
| Pythia-160M | 160M | 2048 tokens | BPE estatico | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens | BPE estatico | Apache 2.0 | Hugging Face |

La comparativa se centra en el tamano y la licencia, ya que no hay datos de benchmarks publicados para este modelo. Frente a GPT-2 small, Pythia-160M y SmolLM-135M, la diferencia principal es el esquema de tokenizacion dinamica a nivel de byte, que elimina la dependencia de un vocabulario BPE fijo y permite estudiar la segmentacion adaptativa. El contexto de entrenamiento (2048 bytes) es comparable al de Pythia-160M y SmolLM-135M en tokens.

## Limitaciones y advertencias

- Modelo de investigacion: no se han publicado benchmarks, por lo que su calidad real en tareas downstream es desconocida.
- Variante monolingue en ingles: aunque el conjunto base cubre 12 idiomas, esta variante concreta esta etiquetada como monolingue en ingles, por lo que el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un modelo pequeno (125M) entrenado sobre 2B bytes, la coherencia factual y la fidelidad en generacion larga son limitadas.
- Tokenizacion no estandar: el chunking dinamico a nivel de byte requiere codigo especifico del proyecto beetle-hnet; no es compatible directamente con pipelines estandar de `transformers` sin adaptacion.
- Contexto limitado: el entrenamiento se realizo con secuencias de 2048 bytes, lo que restringe la ventana efectiva; no se documenta extension de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentacion de sesgos hace recomendable no usarlo en produccion sin evaluacion previa.
- Repositorio de 23 GB: incluye multiples checkpoints y estados del entrenador, lo que implica un coste de almacenamiento considerable si se descarga completo.
- Sin soporte documentado de cuantizacion ni de formatos GGUF, lo que limita su despliegue en entornos de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-b-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb (dataset de entrenamiento): no disponible en la informacion proporcionada
- Paper de H-Net: no disponible en la informacion proporcionada
- Sondas FLORES+: no disponible enlace directo en la informacion proporcionada
