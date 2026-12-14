# Jundot/DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp es una cuantizacion de precision mixta en formato oQh del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario Jundot dentro del ecosistema oMLX. El modelo base es un transformer de mezcla de expertos (MoE) multimodal (imagen-texto) con 552B parametros en el backbone de lenguaje, 197B adicionales en tablas Engram de n-gramas y un modulo MTP (multi-token prediction) de 14B. Esta version cuantizada conserva el codificador de vision, las tablas Engram y la cabeza MTP, con un total de 763.205B pesos logicos.

La innovacion de esta ficha no esta en el modelo base sino en el esquema de cuantizacion: oQh aplica una transformada de Hadamard a los pesos de los expertos enrutados antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite dedicar el espacio ahorrado a mas bits en las tensores mas sensibles. El resultado es una divergencia KL aproximadamente un tercio menor que el formato oQe equivalente al mismo tamano de archivo en los niveles oQ2 y oQ2.5.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de gran escala en hardware Apple Silicon mediante MLX, ya que el checkpoint completo ocupa 329.474 GiB con una media efectiva de 3.708 bits por peso. Requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje) con tablas Engram y cabeza MTP |
| Parametros totales | 763.205B pesos logicos (551.566B backbone de lenguaje, 196.929B Engram, 14.225B MTP, 0.485B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 3-bit y 4-bit con escala por fila, affine 4-bit grupo 32, affine 8-bit grupo 64, MXFP4 y MXFP8 grupo 32, BF16, FP32 |
| Idiomas soportados | no disponible (la model card menciona prompts en 7 idiomas para evaluacion KL: FLORES+ y Aya) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), formato oQh |
| Bits efectivos por peso | 3.213 (backbone de lenguaje), 3.708 (checkpoint completo) |
| Tamano del repositorio | 353.770 GB / 329.474 GiB |
| Libreria | mlx |
| Version minima de runtime | oMLX 0.8.0 o superior con soporte oQh |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone de lenguaje de 551.566B parametros logicos, complementado por 196.929B en tablas Engram de n-gramas, un codificador de vision de 0.485B y una cabeza de prediccion multi-token de 14.225B. La model card describe DeepSeek-V4.1-Flash-1017 como una actualizacion menor de DeepSeek-V4.1-Flash con mejoras en razonamiento, codigo, tareas agenticas y visuales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion oQh, desarrollada por Jundot en el repositorio omlx, rota los pesos de los expertos enrutados con una transformada de Hadamard antes de cuantizarlos. Los pesos rotados necesitan menos escalas, y el espacio ahorrado se reinvierte en codigos mas anchos para las tensores mas sensibles. En concreto, frente a oQ2.5h, diez proyecciones gate y up enrutadas pasan de 2 a 3 bits y diez proyecciones down enrutadas de 3 a 4 bits, de modo que ninguna tensor enrutada queda en 2 bits. Las proyecciones de atencion y los expertos compartidos se mantienen en grupos affine de 8 bits; el embedding de tokens, la cabeza de salida, el router y la proyeccion de salida de atencion wo_a se guardan en BF16. Las tablas Engram usan grupos affine de 4 bits con tamano 32, la cabeza MTP conserva los formatos FP4 y FP8 de origen y el codificador de vision permanece en BF16.

## Capacidades

- Generacion de texto y razonamiento, con mejoras declaradas en tareas de razonamiento respecto a DeepSeek-V4.1-Flash.
- Generacion de codigo, con mejora declarada en tareas de programacion.
- Capacidades agenticas y de razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de vision integrado.
- Prediccion multi-token (MTP) para decodificacion especulativa y aceleracion de inferencia.
- Tablas Engram de n-gramas para modelado de secuencias y recuperacion de patrones.
- Capacidades multilingues: la evaluacion KL usa prompts en 7 idiomas (FLORES+ y Aya), aunque no se especifica la lista completa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento asistido en local sobre Apple Silicon: el checkpoint cuantizado permite ejecutar un MoE de 552B en hardware Apple con MLX y oMLX 0.8.0, adecuado para prototipos de analisis y sintesis de documentos largos.
- Generacion de codigo en entornos de desarrollo: el modelo base declara mejoras en tareas de codigo, por lo que puede integrarse en asistentes de programacion que corran en estaciones de trabajo con memoria unificada amplia.
- Analisis de imagenes y documentos escaneados: al ser image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos con texto, combinando vision y lenguaje en una sola pasada.
- Agentes multi-paso: las mejoras declaradas en tareas agenticas y la cabeza MTP lo hacen util para pipelines que encadenan acciones con decodificacion acelerada.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar oQh frente a oQe midiendo divergencia KL en FLORES+, Aya y codigo Python.
- Investigacion en eficiencia de inferencia: la combinacion de MoE, Engram y MTP permite estudiar el equilibrio entre precision, tamano y latencia en entornos MLX.
- Despliegue de asistentes multilingues: los prompts de evaluacion en 7 idiomas sugieren cobertura multilingue, util para prototipos de traduccion y atencion al cliente en varios idiomas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye una comparativa de divergencia KL respecto al checkpoint original (FP4 en expertos enrutados, FP8 en el resto), donde menor es mejor:

| Nivel | Tamano | FLORES+ KL, oQe -> oQh | Aya KL, oQe -> oQh | Codigo KL, oQe -> oQh |
|---|---|---|---|---|
| oQ2 | 284.0 GiB | 0.59 -> 0.40 (-32%) | 0.20 -> 0.14 (-31%) | 0.16 -> 0.11 (-32%) |
| oQ2.5 | 311.4 GiB | 0.43 -> 0.28 (-34%) | 0.14 -> 0.084 (-38%) | 0.11 -> 0.068 (-38%) |
| oQ2.7 | 322.0 GiB | 0.27 | 0.069 | no disponible |
| oQ3 | 347.3 GiB | 0.26 -> 0.23 (-9%) | 0.060 -> 0.051 (-15%) | 0.056 -> 0.047 (-16%) |

En una ejecucion posterior, oQ2.7h presenta un 6% menos de KL que oQ2.5h en FLORES+, un 17% menos en Aya y un 15% menos en codigo Python, con 10.5 GiB mas de tamano. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint completo ocupa 329.474 GiB (353.770 GB), por lo que requiere hardware con memoria unificada muy amplia; no cabe en GPUs de consumo convencionales.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato es MLX y esta pensado para Apple Silicon.
- Cabe en consumer GPU: no, dado el tamano del checkpoint (mas de 300 GiB).
- Opciones de despliegue: oMLX 0.8.0 o superior con soporte oQh; no es compatible con versiones anteriores de oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Nota: es un checkpoint legacy (oQh v1); el autor indica que se actualizara al formato oQh trellis (oQh v2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp (este) | 763.205B logicos (552B LM + 197B Engram + 14B MTP) | no disponible | oQh MLX, 3.708 bits/peso efectivos | MIT | Hugging Face, requiere oMLX 0.8.0+ |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 552B LM + 197B Engram + 14B MTP | no disponible | safetensors original (FP4/FP8) | MIT | Hugging Face |
| oQ2.5h del mismo modelo | mismo backbone | no disponible | oQh MLX, 311.4 GiB | MIT | Hugging Face |
| oQ3h del mismo modelo | mismo backbone | no disponible | oQh MLX, 347.3 GiB | MIT | Hugging Face |

No se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 3.708 bits por peso efectivos: la divergencia KL respecto al original es distinta de cero (0.27 en FLORES+, 0.069 en Aya), por lo que la calidad no es identica al checkpoint sin cuantizar.
- Checkpoint legacy oQh v1: el autor anuncia migracion al formato oQh v2 (trellis); puede quedar obsoleto.
- Requiere oMLX 0.8.0 o superior; versiones anteriores no pueden cargarlo, lo que limita la portabilidad frente a formatos MLX estandar.
- Tamano de 329.474 GiB: inviable en GPUs de consumo y en la mayoria de estaciones de trabajo; restringe su uso a equipos con memoria unificada muy grande.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- Licencia MIT segun el modelo base; conviene revisar el archivo LICENSE del repositorio para confirmar terminos de uso comercial.
- El rendimiento en tareas concretas (razonamiento, codigo, agentes) no esta respaldado por benchmarks publicados en la informacion disponible; las mejoras declaradas provienen de la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2.7h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
