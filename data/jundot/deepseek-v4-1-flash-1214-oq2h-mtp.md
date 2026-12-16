# Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2h-mtp es un checkpoint cuantizado en formato MLX del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Jundot. El modelo original es un modelo de lenguaje y vision (image-text-to-text) de arquitectura mixture-of-experts (MoE) que integra 552B parámetros en el modelo de lenguaje, 197B en tablas n-gram Engram y un modulo MTP (multi-token prediction) de 14B, ademas de un codificador de vision. La version cuantizada emplea la tecnica oQh (trellis) con precision mixta, alcanzando un promedio efectivo de 2,686 bits/peso sin las tablas Engram y 3,282 bits/peso sobre el checkpoint completo.

La relevancia de esta ficha radica en que se trata de una cuantizacion agresiva de un modelo de gran escala (763.205B parametros logicos en total) pensada para ejecutarse en Apple Silicon mediante oMLX, con soporte para descargar las tablas Engram a SSD y reducir la huella en memoria a 190,2 GB (177,2 GiB). El modelo base incorpora mejoras en tareas de agentes de codigo, razonamiento de largo horizonte, matematicas de investigacion y llamadas a herramientas en paralelo, segun la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) vision-language con modulo MTP y tablas Engram n-gram |
| Parametros totales | 763.205B logicos (551.881B LM + 196.614B Engram + 14.225B MTP + 0.485B vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2-bit, 2.5-bit, 3-bit y 6-bit (row scale); MXFP4 (grupo 32); MXFP8 (grupo 32); affine 8-bit (grupo 64); affine 4-bit (grupo 32) para Engram; BF16 y FP32 para capas residuales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (formato oQh trellis v2) |
| Bits por peso efectivos | 2,686 (sin Engram) / 3,282 (checkpoint completo) |
| Tamano del repositorio | 313,1 GB (291,623 GiB) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura mixture-of-experts con un modelo de lenguaje de 552B parametros logicos, complementado por 197B de tablas Engram n-gram (que actuan como memoria de n-gramas consultable por token) y un cabezal MTP de 14B para decodificacion especulativa o prediccion multi-token. Incluye tambien un codificador de vision de 0,485B parametros, lo que habilita la entrada de imagenes junto con texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta publicacion no esta en el entrenamiento del modelo base, sino en la cuantizacion oQh trellis: en lugar de niveles uniformemente espaciados, la mayoria de los pesos se almacenan como codigos trellis, lo que mejora la calidad por bit frente a la cuantizacion oQe estandar de MLX. Un planificador oQ elige los bits por tensor, manteniendo un tamano de archivo comparable al de oQe al mismo nivel. Segun los datos del autor, la divergencia KL respecto a la referencia oQ4e-ngram-mtp se reduce de 0,169 a 0,0872 (-49%) en Aya (304 documentos en 7 idiomas) y de 0,0128 a 0,00443 (-65%) en codigo (64 documentos Python), con el modo de razonamiento desactivado. El coste es una decodificacion unos pocos por ciento mas lenta que oQe.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto conversacional.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision.
- Razonamiento de largo horizonte y tareas de investigacion matematica, segun la model card del modelo base.
- Agentes de codigo con soporte para llamadas a herramientas en paralelo, lo que reduce el tiempo total de tareas.
- Decodificacion especulativa mediante el cabezal MTP (multi-token prediction).
- Memoria n-grama Engram consultable por token, con opcion de mantener las tablas en SSD.
- Capacidades multilingues: la evaluacion de calidad usa 304 documentos en 7 idiomas, pero no se detalla la lista de idiomas soportados.
- Modo de razonamiento ("thinking") configurable (activado o desactivado), segun la evaluacion de KL.

## Casos de uso

- Agentes de codigo en produccion: el modelo base esta optimizado para tareas de agente de codigo y llamadas a herramientas en paralelo, por lo que puede integrarse en pipelines de CI/CD o asistentes de programacion que ejecutan varias acciones simultaneas.
- Razonamiento matematico de investigacion: el modelo base reporta mejoras en research-math, lo que lo hace adecuado para asistencia en demostraciones, derivaciones y problemas de nivel avanzado.
- Analisis de imagenes con contexto textual: al ser image-text-to-text, puede emplearse en tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados y capturas.
- Asistencia conversacional de largo horizonte: la combinacion de contexto largo (no cuantificado en la ficha) y memoria Engram permite mantener conversaciones extensas con recuperacion de n-gramas relevantes.
- Investigacion y experimentacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion trellis oQh frente a oQe en modelos MoE de gran escala.
- Despliegue local en Apple Silicon: con oMLX 0.8.6rc2 o superior y la opcion SSD N-gram Offload, puede ejecutarse en equipos con memoria unificada alta (alrededor de 190 GB en memoria, mas KV cache y buffers).
- Evaluacion comparativa de calidad por bit: util para equipos que necesitan medir la degradacion de modelos cuantizados a 2-3 bits con conjuntos de validacion propios (Aya, codigo Python).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica cuantitativa proporcionada es la divergencia KL frente a la referencia oQ4e-ngram-mtp:

| Nivel | Tamano oQe / oQh | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|
| oQ2 | 313,3 GB / 313,1 GB | 0,169 -> 0,0872 (-49%) | 0,0128 -> 0,00443 (-65%) |

## Requisitos de hardware

- VRAM/memoria en inferencia: 190,2 GB (177,2 GiB) de pesos en memoria con SSD N-gram Offload activado; las tablas Engram (122,9 GB) pueden permanecer en SSD. Sin la opcion de offload, la huella completa ronda los 291,6 GiB de almacenamiento. El KV cache y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: no disponible. El checkpoint esta en formato MLX, orientado a Apple Silicon con memoria unificada; no se especifican modelos de GPU NVIDIA.
- Cabe en consumer GPU: no disponible. Por el volumen de memoria (177,2 GiB minimos con offload), no cabe en GPUs de consumo habituales (RTX 4090, etc.).
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requisito obligatorio para el formato oQh trellis v2). Versiones anteriores de oMLX no pueden cargarlo. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card solo indica que la decodificacion es "unos pocos por ciento mas lenta" que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2h-mtp (este) | 763,205B logicos (551,881B LM) | no disponible | MIT | MLX oQh trellis | Cuantizacion 2,686-3,282 bits/peso, requiere oMLX >= 0.8.6rc2 |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp | mismo modelo base | no disponible | MIT | MLX oQe | Mismo tamano (313,3 GB), calidad KL peor que oQh |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | mismo modelo base | no disponible | MIT | safetensors (original) | Referencia sin cuantizar; no se detalla tamano en la informacion |

## Limitaciones y advertencias

- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no cargan el formato oQh trellis v2.
- La huella en memoria es muy elevada (177,2 GiB con offload de Engram), lo que restringe el despliegue a equipos Apple Silicon con memoria unificada alta.
- La cuantizacion a 2-3 bits introduce degradacion medible: la KL frente a la referencia oQ4e es de 0,0872 en Aya y 0,00443 en codigo, aunque inferior a la de oQe.
- La decodificacion es unos pocos por ciento mas lenta que oQe.
- No se dispone de datos sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia MIT se hereda del modelo base; no se especifican restricciones adicionales para uso comercial.
- El modelo base no detalla el dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de riesgos en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia oQe: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
