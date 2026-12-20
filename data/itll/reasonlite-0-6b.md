# ITLL/ReasonLite-0.6B

## Resumen

ReasonLite-0.6B es un modelo de razonamiento matematico ultraligero desarrollado por AMD-AGI (la division de inteligencia artificial de AMD) a partir de Qwen3-0.6B. Con apenas 751 millones de parametros totales, el modelo se ha destilado en dos fases progresivas usando 6,1 millones de muestras de alta calidad generadas con GPT-OSS como profesor, logrando un rendimiento en tareas de matematicas competitivas que iguala o supera a modelos mas de diez veces mayores, como Qwen3-8B.

El modelo es relevante porque demuestra que la destilacion de cadenas de razonamiento (CoT) de alta calidad puede extender la ley de escalado de modelos pequenos: alcanza 75,2 en AIME24 y 62,9 en AIME25, frente a los 11,0 y 16,0 respectivamente del Qwen3-0.6B base. Se publica de forma completamente abierta, incluyendo pesos, scripts, dataset y pipeline de sintesis, bajo licencia openrail.

La ficha corresponde al repositorio `ITLL/ReasonLite-0.6B`, una publicacion derivada del proyecto original `amd/ReasonLite-0.6B`, con 751.632.384 parametros en pesos safetensors y un tamano de repositorio de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3 (no se detalla configuracion interna) |
| Parametros totales | 751.632.384 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | openrail |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y se somete a un proceso de destilacion progresiva en dos etapas. En la primera etapa se utiliza un dataset de cadenas de razonamiento cortas (short-CoT) de 4,3 millones de muestras para producir ReasonLite-0.6B-Turbo, que eleva la precision en AIME24 de 11,0 a 57,1. En la segunda etapa se emplea un dataset de cadenas de razonamiento largas (long-CoT) de 1,8 millones de muestras para obtener ReasonLite-0.6B, que alcanza 75,2 en AIME24.

El dataset de entrenamiento se construyo a partir de 343.000 problemas matematicos extraidos de Polaris y OpenMathReasoning. Con GPT-OSS como profesor se generaron 9,1 millones de respuestas en modos de razonamiento medio y alto, y tras aplicar votacion por mayoria para obtener pseudo-etiquetas se retuvieron 6,1 millones de muestras finales. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Razonamiento matematico avanzado con cadenas de pensamiento largas, orientado a problemas de competicion (AIME, AMC).
- Generacion de texto general heredada del modelo base Qwen3-0.6B.
- Razonamiento multi-paso mediante cadenas de pensamiento (etiquetas think, segun la model card original).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de vision o audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos de competicion en entornos educativos: el modelo puede resolver problemas de tipo AIME o AMC con un 75,2 y un 95,2 de precision respectivamente (avg@16), lo que lo hace adecuado para tutoria matematica automatizada donde se requiere razonamiento paso a paso.
- Generacion de soluciones razonadas en pipelines de evaluacion: por su bajo coste computacional (0,6B parametros) puede desplegarse en gran numero de instancias para generar y verificar soluciones matematicas en lotes.
- Prototipado rapido de asistentes de razonamiento en entornos con recursos limitados: cabe en GPUs de consumo y permite experimentar con tecnicas de razonamiento CoT sin infraestructura de datacenter.
- Destilacion de datos sinteticos: el modelo puede usarse para generar cadenas de razonamiento de referencia en procesos de destilacion de modelos mayores o para ampliar datasets matematicos.
- Investigacion sobre leyes de escalado en modelos pequenos: el proyecto publica scripts, dataset y pipeline de sintesis, lo que permite reproducir y extender los experimentos de destilacion progresiva.
- Evaluacion comparativa de tecnicas de post-entrenamiento: al estar disponible en dos variantes (Turbo con short-CoT y la version completa con long-CoT), sirve como banco de pruebas para medir el impacto de la longitud de la cadena de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card original (metricas avg@16 y pass@8):

| Modelo | Parametros | AMC23 avg@16 | AMC23 pass@8 | AIME25 avg@16 | AIME25 pass@8 | AIME24 avg@16 | AIME24 pass@8 |
|---|---|---|---|---|---|---|---|
| Qwen2.5-14B | 14B | 58,3 | 82,3 | 12,3 | 32,3 | 12,7 | 32,4 |
| Deepseek-qwen-14B | 14B | 93,9 | 98,7 | 50,2 | 71,0 | 65,0 | 83,0 |
| Qwen3-0.6B | 0,6B | 52,7 | 85,0 | 16,0 | 33,0 | 11,0 | 31,5 |
| Qwen3-1.7B | 1,7B | 83,4 | 96,3 | 36,0 | 55,1 | 47,3 | 73,9 |
| Qwen3-4B | 4B | 96,1 | 100 | 63,5 | 85,4 | 72,7 | 85,1 |
| Qwen3-8B | 8B | 94,8 | 100 | 68,3 | 84,2 | 74,6 | 85,0 |
| Qwen3-14B | 14B | 98,6 | 98,7 | 71,5 | 84,1 | 78,3 | 88,4 |
| DeepscaleR-1.5B | 1,5B | 83,8 | 95,0 | 29,0 | 48,9 | 40,4 | 69,0 |
| POLARIS-1.7B-Preview | 1,7B | 92,2 | 97,4 | 52,3 | 80,2 | 65,0 | 76,7 |
| OpenMath-Nemotron-1.5B | 1,5B | 88,8 | 96,7 | 39,8 | 65,8 | 61,5 | 81,3 |
| ReasonLite-0.6B-Turbo | 0,6B | 81,6 | 99,3 | 42,7 | 69,2 | 57,1 | 79,6 |
| ReasonLite-0.6B | 0,6B | 95,2 | 100 | 62,9 | 84,1 | 75,2 | 90,2 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,5 GB para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- En cuantizacion de 8 bits: aproximadamente 0,8-1 GB de VRAM; en 4 bits: alrededor de 0,5 GB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo basado en Qwen3 con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | AIME24 avg@16 | AIME25 avg@16 | AMC23 avg@16 | Licencia |
|---|---|---|---|---|---|
| ReasonLite-0.6B | 0,6B | 75,2 | 62,9 | 95,2 | openrail |
| Qwen3-0.6B | 0,6B | 11,0 | 16,0 | 52,7 | no disponible en la informacion |
| Qwen3-1.7B | 1,7B | 47,3 | 36,0 | 83,4 | no disponible en la informacion |
| Qwen3-8B | 8B | 74,6 | 68,3 | 94,8 | no disponible en la informacion |
| DeepscaleR-1.5B | 1,5B | 40,4 | 29,0 | 83,8 | no disponible en la informacion |
| POLARIS-1.7B-Preview | 1,7B | 65,0 | 52,3 | 92,2 | no disponible en la informacion |
| OpenMath-Nemotron-1.5B | 1,5B | 61,5 | 39,8 | 88,8 | no disponible en la informacion |

ReasonLite-0.6B supera a todos los modelos de su rango de tamano en AIME24 y AIME25, y empata o supera a Qwen3-8B en AIME24 (75,2 frente a 74,6) con menos de una decima parte de los parametros.

## Limitaciones y advertencias

- El modelo esta especializado en razonamiento matematico; su rendimiento en tareas generales de lenguaje, codigo o dialogo no se documenta y probablemente sea inferior al de modelos generalistas del mismo tamano.
- El uso de cadenas de razonamiento largas (long-CoT) incrementa el numero de tokens generados por respuesta, lo que aumenta la latencia y el coste en produccion frente a la variante Turbo.
- Riesgo de alucinacion en problemas fuera del dominio matematico o en contextos que requieran conocimiento factual actualizado.
- La licencia openrail impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en productos; no se detallan en la informacion disponible las condiciones exactas.
- Los datos de benchmarks proceden de la model card del proyecto original (amd/ReasonLite-0.6B); no se han verificado de forma independiente para el repositorio ITLL/ReasonLite-0.6B.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion proporcionada.
- La longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para tareas con ventanas largas.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/ITLL/ReasonLite-0.6B
- Repositorio Hugging Face original: https://huggingface.co/amd/ReasonLite-0.6B
- Variante Turbo: https://huggingface.co/amd/ReasonLite-0.6B-Turbo
- Dataset: https://huggingface.co/datasets/amd/ReasonLite-Dataset
- GitHub del proyecto: https://github.com/AMD-AGI/ReasonLite
- Blog tecnico de AMD: https://www.amd.com/en/developer/resources/technical-articles/2026/introducing-reasonlite-0-6b.html
