# caentzminger/LFM3-1.7B-pi-GGUF

## Resumen

LFM3-1.7B-pi-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo LFM3-1.7B-pi, una variante de LiquidAI/LFM3-1.7B a la que se ha fusionado el adaptador LoRA harness-hub/LFM3-1.7B-pi. La ficha corresponde al repositorio publicado por el usuario caentzminger en Hugging Face, convertido a partir de la fusion en FP32 con llama.cpp build `b13709`, con el objetivo de ejecutar el modelo en llama.cpp y llama-server sin necesidad de fusionar el adaptador manualmente.

El modelo parte de la familia LFM3 de LiquidAI, con 1.728.801.600 parametros, y hereda del adaptador la orientacion a trazas y uso como agente ("pi"). Se publica en varias precisiones, desde BF16 (3,47 GB) hasta Q4_0 (1,05 GB), con metricas de divergencia KL frente a FP32 medidas sobre 48.000 tokens de trazas pi retenidas fuera de la calibracion. El repositorio ocupa 10,2 GB en total.

Su relevancia para desarrolladores es practica: permite desplegar en local un modelo conversacional de ~1,7B con ventana de 32.768 tokens en hardware de consumo, usando una cuantizacion Q8_0 de 1,85 GB como opcion recomendada por el autor para uso como agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de LiquidAI; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 (GGUF; Q6_K y superiores con matriz de importancia) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0, licencia "other") |
| Formato de pesos | GGUF (safetensors en el modelo base no disponible en esta ficha) |

Tamanos de fichero y divergencia KL publicados por el autor:

| Fichero | Tamano | KL media vs F32 |
|---|---|---|
| BF16 | 3,47 GB | 0,0003 |
| Q8_0 | 1,85 GB | 0,0038 |
| Q6_K | 1,43 GB | 0,0148 |
| Q5_K_M | 1,26 GB | 0,0343 |
| Q4_K_M | 1,10 GB | 0,0973 |
| Q4_0 | 1,05 GB | 0,1520 |

## Arquitectura y entrenamiento

La informacion disponible indica que estos ficheros derivan de caentzminger/LFM3-1.7B-pi, a su vez construido a partir de LiquidAI/LFM3-1.7B con el adaptador LoRA harness-hub/LFM3-1.7B-pi fusionado. No se detallan en la model card el tipo de capa, la composicion del dataset de entrenamiento ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden al modelo base y al adaptador, no a esta conversion.

El detalle tecnico relevante de este repositorio esta en la cuantizacion y en la decodificacion especulativa. Las cuantizaciones Q6_K y por debajo emplean una matriz de importancia calibrada con trazas publicas de pi (TeichAI/DeepSeek-v4-Pro-Agent) y algo de WikiText; los marcadores de chat se puntuaron como texto plano en la evaluacion KL. El autor advierte que Q4_0 es una cuantizacion simple, no la variante con cuantizacion consciente del modelo (QAD) de Liquid. Sobre decodificacion especulativa, los drafters experimentales DSpark y DFlash2 de Liquid cargan con estos ficheros, pero en pruebas sobre CUDA alteraron las salidas greedy, incluso con margenes amplios y tambien con el GGUF base de Liquid; la causa es desconocida y el autor recomienda ejecutar sin drafter si se necesita reproducibilidad.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`).
- Uso orientado a agentes y trazas de multiples pasos, por el adaptador de harness-hub orientado a "pi".
- Ventana de contexto de 32.768 tokens, adecuada para conversaciones y trazas largas.
- Ejecucion local mediante llama.cpp y llama-server, con endpoints compatibles (etiqueta endpoints_compatible).
- No se documentan en la informacion disponible capacidades de vision, audio, razonamiento explicito con etiquetas think, tool calling detallado ni lista de idiomas.

## Casos de uso

- Asistente conversacional local: desplegar el modelo con llama-server en Q8_0 y exponer un endpoint compatible con OpenAI para atender peticiones en 32.768 tokens de contexto y en un entorno sin salida a la nube.
- Automatizacion de agentes ligeros en escritorio: integrar el modelo como cerebro de un harness de agente que ejecuta tareas de varios pasos, aprovechando la fusion del adaptador pi y la plantilla Jinja.
- Prototipado de pipelines de trazas: usar el modelo para reproducir y depurar trazas de agente en un entorno controlado, dado que el autor calibro las cuantizaciones con trazas comparables.
- Inferencia en CPU o GPU de gama baja: ejecutar la variante Q4_K_M (1,10 GB) o Q5_K_M (1,26 GB) en portatiles o mini-PC para aplicaciones de texto y chat sin acelerador dedicado.
- Evaluacion de cuantizaciones: comparar el efecto de la precision (BF16 frente a Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q4_0) mediante las metricas KL publicadas y reproducir el analisis en pruebas propias.
- Base para ajuste de proyectos: servir como punto de partida para experimentar con el modelo base y el adaptador pi en tareas especificas, aunque el autor no ha reevaluado el rendimiento tras la fusion ni la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se incluyen las metricas de divergencia KL frente a FP32 recogidas en la tabla de especificaciones, medias sobre 48.000 tokens de trazas pi retenidas fuera de calibracion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,6-4 GB en BF16 (fichero de 3,47 GB), ~2 GB en Q8_0 (1,85 GB), ~1,5 GB en Q6_K (1,43 GB) y ~1,1-1,3 GB en Q4_K_M/Q4_0, anadiendo la memoria del contexto KV para 32.768 tokens segun la configuracion de llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como RTX 3050/3060 de 8 GB, RTX 4060 o superiores; no se informa de resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en todas las cuantizaciones indicadas; incluso la BF16 cabe en tarjetas de 8 GB junto con contexto moderado.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado con `-hf caentzminger/LFM3-1.7B-pi-GGUF:Q8_0 --jinja -c 32768 --temp 0.1 --top-k 50 --repeat-penalty 1.1`); no se documentan vLLM, TGI u Ollama.
- Decodificacion especulativa con DSpark o DFlash2 disponible de forma experimental, aunque el autor advierte cambios en las salidas greedy en CUDA.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-pi-GGUF (este) | 1.728.801.600 | 32.768 tokens | LFM Open License v1.0 | GGUF en HF, ejecutable en llama.cpp | Fusion del adaptador pi; cuantizaciones con KL publicado |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | LFM Open License v1.0 (modelo base) | HF | Modelo base sin adaptador ni cuantizacion GGUF |
| caentzminger/LFM3-1.7B-pi | 1.728.801.600 (metadatos del base registrados) | no disponible | lfm1.0 | HF | Version de referencia en FP32 de la que derivan los GGUF |
| harness-hub/LFM3-1.7B-pi | no disponible | no disponible | no disponible | HF | Adaptador LoRA fusionado en esta serie |

## Limitaciones y advertencias

- El rendimiento de la tarea no se ha reevaluado despues de fusionar el adaptador ni tras cuantizar; las cifras de calidad del adaptador corresponden a su propia model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado para este modelo; aplican las precauciones habituales de un modelo de 1,7B en texto generativo.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del ingles u otros idiomas sin evaluacion.
- Licencia LFM Open License v1.0: el repositorio indica que los ficheros son modificados respecto al modelo base; deben revisarse las condiciones del texto completo de la licencia antes de uso comercial.
- La decodificacion especulativa con DSpark y DFlash2 altera las salidas greedy en CUDA segun las pruebas del autor; no debe usarse en produccion si se requiere comportamiento reproducible.
- Q4_0 no es la variante QAD de Liquid, por lo que su calidad puede ser inferior a la esperada para su tamano.
- Las metricas KL publicadas solo son comparables dentro de este modelo y no frente a otras variantes del harness.

## Enlaces

- Repositorio GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-pi-GGUF
- Repositorio de referencia FP32: https://huggingface.co/caentzminger/LFM3-1.7B-pi
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Drafter DSpark: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Drafter DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Dataset de calibracion: https://huggingface.co/datasets/TeichAI/DeepSeek-v4-Pro-Agent
