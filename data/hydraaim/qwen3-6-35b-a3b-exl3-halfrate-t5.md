# HydraAiM/Qwen3.6-35B-A3B-EXL3-HalfRate-T5

## Resumen

Qwen3.6-35B-A3B-EXL3-HalfRate-T5 es una cuantizacion EXL3 del modelo Qwen/Qwen3.6-35B-A3B, desarrollada por HydraAiM y publicada en Hugging Face. Su objetivo es conservar el comportamiento del modelo original en BF16 con la maxima fidelidad posible dentro de las limitaciones de VRAM de dos GPU de consumo, manteniendo intactos la torre de vision y la cabeza MTP (multi-token prediction) para que la decodificacion especulativa funcione sin configuracion adicional.

El modelo base es un transformer MoE (mixture of experts) multimodal de Qwen, con atencion y mezcladores Gated DeltaNet, disenado para tareas de texto, codigo, razonamiento y vision. Esta version cuantizada emplea un esquema de bits por tensor (de 4,5 a 8 bits segun la parte de la red) que promedia 5,24 bits por peso y ocupa 24,5 GB en disco, lo que permite ejecutarlo con todos los expertos en GPU en una configuracion de 12 GB + 16 GB.

La relevancia de esta ficha radica en que demuestra una cuantizacion de calidad casi indistinguible del BF16 (KLD medio de 0,0156 frente al original) manteniendo capacidades de agente, tool calling y contexto largo, algo poco habitual en modelos MoE multimodales de este tamano. Requiere un fork especifico de exllamav3 para cargar los tensores de 4,5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y Gated DeltaNet, torre de vision y cabeza MTP |
| Parametros totales | 12.208.232.448 (según safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre del base indica ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 96k tokens probados en la model card; el instalador usa 32k por defecto y permite hasta 98.304 |
| Tipos de cuantizacion | EXL3 con tasas por tensor: 4,5, 5, 6 y 8 bits; media de 5,24 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, requiere exllamav3 con fork half-rate) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas de atencion y mezcladores Gated DeltaNet, una torre de vision para entrada image-text-to-text y una cabeza MTP para prediccion multi-token. Esta cuantizacion EXL3 asigna una tasa de bits distinta a cada tensor: 8 bits para atencion, mezcladores Gated DeltaNet, experto compartido y cabeza MTP; 6 bits para la cabeza de salida y la torre de vision; y entre 4,5 y 6 bits para los expertos enrutados, con 4,5 bits (half rate) en 144 de los 256 expertos de las capas 8-29 y 5 bits en los 112 menos utilizados.

La justificacion tecnica del reparto es que aproximadamente el 87% de la divergencia KL en texto dificil proviene de que los tokens se enrutan a expertos distintos de los que elegiria el modelo en precision completa, y esos cambios de ruteo se originan sobre todo en las capas 0-19. Por eso los mezcladores reciben 8 bits, para mantener las entradas de los routers mas cerca del original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (presupuesto maximo de 81.920 tokens segun la model card).
- Razonamiento matematico y resolucion de problemas (AIME, GSM8K).
- Generacion y comprension de codigo (HumanEval, LiveCodeBench).
- Vision: pipeline image-text-to-text, con torre de vision conservada a 6 bits.
- Tool calling y function calling (200/200 en el conjunto propio de la model card).
- Tareas de agente y razonamiento multi-paso (40/40 en el conjunto propio).
- Contexto largo (14/14 en el conjunto propio, con 96k tokens probados).
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo en produccion: el modelo soporta tool calling y decodificacion especulativa via MTP, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE con latencia reducida gracias a los 177 tok/s medidos en la configuracion de referencia.
- Atencion al cliente con contexto largo: sus 96k tokens de ventana permiten gestionar conversaciones multi-turno con historiales extensos o documentos adjuntos sin truncar.
- Analisis de documentos con imagenes: la torre de vision conservada permite procesar capturas, formularios o diagramas junto con texto en un mismo flujo image-text-to-text.
- Razonamiento matematico y cientifico asistido: los resultados en AIME (93,3%) y GSM8K (95,5%) lo hacen adecuado para tutoria o verificacion de calculos en entornos educativos o de investigacion.
- Automatizacion de tareas multi-paso: con 40/40 en tareas de agente, puede orquestar flujos que requieran planificacion, llamadas a herramientas y verificacion de resultados.
- Despliegue en estaciones de trabajo con dos GPU de consumo: al caber en 12 GB + 16 GB con todos los expertos en GPU, es viable para prototipado y desarrollo local sin depender de infraestructura en la nube.
- Evaluacion de instruction following: con 92% en IFEval estricto, sirve para generar respuestas que respeten formatos y restricciones estrictas en pipelines de datos sinteticos.

## Benchmarks y rendimiento

Resultados publicados en la model card, ejecutados con thinking activado, muestreo de produccion, presupuesto maximo de 81.920 tokens y una sola semilla. Las cifras de la tarjeta de Qwen se ofrecen solo como referencia y no son directamente comparables.

| Suite | T5 (esta version) | Tarjeta Qwen (BF16) |
|---|---|---|
| MMLU-Pro (subconjunto de 154) | 132/154 (85,7%) | 85,2 |
| AIME (60 problemas) | 56/60 (93,3%) | 92,7 |
| GPQA Diamond | 162/198 (81,8%) | 86,0 |
| HLE (opcion multiple, 150) | 29/150 (19,3%) | 21,4 |
| LiveCodeBench hard (80) | 45/80 (56,3%) | no disponible |
| IFBench (300) | 180/300 (60,0%) | no disponible |
| IFEval (150, estricto) | 138/150 (92,0%) | no disponible |
| HumanEval | 163/164 (99,4%) | no disponible |
| GSM8K (200) | 191/200 (95,5%) | no disponible |
| Instruction following (200, propio) | 196/200 | no disponible |
| Tool calls (200, propio) | 200/200 | no disponible |
| Tareas de agente (40, propio) | 40/40 | no disponible |
| Contexto largo (14, propio) | 14/14 | no disponible |
| Total | 1.546/1.910 | no disponible |

Ademas, la model card reporta una KLD media frente a BF16 de 0,0156 en texto retenido, y una velocidad de decodificacion de 177 tok/s en una RTX 3060 + RTX 5060 Ti con contexto de 96k y cache KV de 8 bits.

## Requisitos de hardware

- VRAM estimada: el modelo completo no cabe en una sola tarjeta de 24 GB; con todos los expertos en GPU requiere aproximadamente 12 GB + 16 GB (28 GB combinados) para contexto de 96k con cache de 8 bits.
- GPU recomendadas: RTX 3060 12 GB + RTX 5060 Ti 16 GB (configuracion probada); con menos VRAM el fork permite mantener algunos expertos en CPU a menor velocidad.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de gama media; no en una unica GPU de consumo.
- Opciones de despliegue: exllamav3 con el fork hunterxma/exllamav3-half-bit (commit 615291f), que genera un script de chat y un servidor compatible con OpenAI en el puerto 8000.
- Requisitos de sistema: Linux, GPU NVIDIA con compute 7.5 o superior, driver para CUDA 12.6 o superior (12.8+ para RTX 50), git, compilador C++ y unos 12 GB de disco; no requiere CUDA toolkit.
- Latencia y throughput: 177 tok/s de decodificacion en la configuracion de referencia; una instalacion limpia sirvio la variante FV a 173-184 tok/s de extremo a extremo con respuestas de 768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-EXL3-HalfRate-T5 | 12.208.232.448 (repo cuantizado) | 96k probados | EXL3 5,24 bits medios | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B-EXL3-HalfRate-T5-FV | 12.208.232.448 (repo cuantizado) | 96k probados | EXL3 5,09 bits medios | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B-A3B (segun nombre) | no disponible | BF16 | Apache-2.0 | Hugging Face |

La variante FV es 0,6 GB mas pequena y aproximadamente un 15% mas rapida (213 tok/s frente a 177 tok/s), pero T5 se mantiene mas cerca del BF16 token a token; en las 13 suites de benchmark ambas quedan dentro del ruido de una sola semilla (1.546 frente a 1.557 sobre 1.910).

## Limitaciones y advertencias

- Requiere un fork no oficial de exllamav3 (hunterxma/exllamav3-half-bit); el exllamav3 estandar no puede cargar los tensores de 4,5 bits.
- Cada puntuacion de benchmark proviene de una sola semilla y los kernels MoE no son deterministas a nivel de bit, por lo que ejecuciones repetidas varian en algunas preguntas.
- La KLD se midio sobre texto retenido propio frente al modelo BF16, no sobre un conjunto publico estandar.
- La comparacion con las cifras de la tarjeta de Qwen no es directa: las suites son subconjuntos propios.
- El modelo completo no cabe en una sola GPU de 24 GB; con menos VRAM hay que aceptar expertos en CPU y menor velocidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos en la informacion proporcionada.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y del fork de kernels.
- Despliegue limitado a Linux con GPU NVIDIA; no hay soporte documentado para otros backends como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HydraAiM/Qwen3.6-35B-A3B-EXL3-HalfRate-T5
- Variante FV: https://huggingface.co/HydraAiM/Qwen3.6-35B-A3B-EXL3-HalfRate-T5-FV
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Fork de exllamav3 con kernels half-rate: https://github.com/hunterxma/exllamav3-half-bit
- Commit probado del fork: https://github.com/hunterxma/exllamav3-half-bit/commit/615291fbdbddfa3b055ded1b791ee995c26ddf3c
