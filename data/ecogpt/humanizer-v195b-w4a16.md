# ecogpt/humanizer-v195b-W4A16

## Resumen

EcoGPT Humanizer v195b W4A16 es una cuantizacion GPTQ de precision mixta (W4A16 INT4 con kernel Marlin, formato `compressed-tensors`, con `lm_head` en BF16) del modelo denso de 122.600 millones de parametros `ecogpt/humanizer-v195b`, un fine-tuning de un solo paso (*one-shot*) de `mistralai/Mistral-Large-Instruct-2411` orientado a reescribir texto para que suene a escritura humana. Lo desarrolla Karsten Palmer (@karsten-ml) para la plataforma EcoGPT, un asistente conversacional que ejecuta modelos abiertos en GPUs propias.

El modelo resuelve un problema muy concreto: reescribir borradores manteniendo hechos, cifras, nombres propios, citas, URLs, encabezados y estructura de parrafos, pero eliminando las marcas estilisticas tipicas de texto generado por IA. Su relevancia practica esta en que el checkpoint W4A16 ocupa aproximadamente 65 GiB, lo que permite servirlo con el kernel Marlin de vLLM en una unica A100/H100 de 80 GB o repartido en 4 GPUs de 24 GB, frente a los 228,4 GiB del maestro en BF16.

La cuantizacion no es gratuita en calidad: la model card reporta cifras de deteccion cercanas al maestro (89/112 en Live GPTZero 5.0b para el maestro BF16 frente a resultados de la familia NVFP4 de 90/112), pero el checkpoint W4A16 no aparece en la tabla de referencia certificada de la model card, por lo que sus numeros exactos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Large Instruct 2411) |
| Parametros totales | 122,6 B (dato declarado en la model card; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | W4A16 INT4 con kernel Marlin (GPTQ / `compressed-tensors`), `lm_head` en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / MRL (Mistral AI Research License, MRL-0.1), uso no comercial o de investigacion |
| Formato de pesos | safetensors (formato GPTQ / compressed-tensors) |
| Tamano del repositorio | 64,4 GB |
| Modelo base | `mistralai/Mistral-Large-Instruct-2411` |
| Pipeline | text-generation |
| Autor | ecogpt (Karsten Palmer, @karsten-ml) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 122,6 B de parametros heredado de Mistral Large Instruct 2411, sobre el que se ha aplicado un fine-tuning de un solo paso (*one-shot*) especializado en reescritura con voz humana. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; toda esa informacion figura como no disponible.

La innovacion tecnica del checkpoint es la cuantizacion: GPTQ W4A16 INT4 con kernel Marlin implementado mediante `compressed-tensors`, dejando la cabeza de salida (`lm_head`) en BF16 para preservar la fidelidad de la distribucion de tokens. El autor publica una familia completa de cuantizaciones del mismo maestro (BF16, FP8, INT8, NVFP4 hibrido y puro, W4A16, AWQ, GGUF y MLX en 8, 6, 4 y 3 bits) y modelos destilados "Mini" de 27B, 14B y 9B para hardware de consumo.

## Capacidades

- Generacion de texto y reescritura estilistica: transforma un borrador en texto con voz humana manteniendo la misma lengua, registro y punto de vista.
- Preservacion de estructura: conserva la estructura de parrafos y los elementos numerados o con vinetas.
- Fidelidad factual: la instruccion certificada exige mantener literalmente hechos, nombres propios, cifras, fechas, citas directas, URLs, marcadores de posicion, encabezados de seccion o memo, salvaguardas y verbos matizadores.
- Control de longitud: la model card reporta una mediana de ratio de longitud de 1,199x y una retencion de numeros de 0,938 en su puerta de humo interna.
- Instrucciones en formato Mistral `[INST] ... [/INST]` con parametros de muestreo certificados.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles o no documentadas para este fine-tuning.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; la instruccion menciona "same language" pero no hay evaluacion multilingue publicada.

## Casos de uso

- Reescritura de articulos y notas de prensa: el modelo recibe un borrador en formato `[INST]` y devuelve una version con voz humana conservando citas, cifras y encabezados, lo que reduce el trabajo editorial manual en redacciones.
- Humanizacion de contenido academico o divulgativo: util para pasar textos tecnicos por un filtro estilistico que mantiene la precision terminologica y los datos numericos (retencion de numeros de 0,938 segun la model card).
- Normalizacion de voz de marca en documentacion: se puede fijar un registro y un punto de vista en el prompt para que toda la documentacion generada por otros sistemas pase por una capa de reescritura coherente.
- Preprocesado en pipelines de publicacion: integrado via API de vLLM con `--enable-prefix-caching`, permite reescribir lotes de borradores antes de pasar por revision humana.
- Investigacion sobre deteccion de texto generado: el modelo y sus variantes cuantizadas sirven como generador de referencia para evaluar detectores (la model card reporta metricas frente a GPTZero 5.0b y DualDet-v3).
- Generacion de variantes de un mismo texto: con los parametros de muestreo certificados (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`) se pueden producir varias reescrituras de un borrador para seleccion editorial.
- Educacion y tutoria de escritura: el modelo puede mostrar como reformular un parrafo sin alterar su contenido factual, aunque su licencia restringe el uso a investigacion.

## Benchmarks y rendimiento

La model card incluye una tabla de referencia certificada para el maestro BF16 y las cuantizaciones FP8 y NVFP4, pero no para el checkpoint W4A16. Se reproduce a continuacion la informacion disponible:

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5 %) | 91 / 104 / 91 | 92,9 % |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5 %) | 88 / 105 / 88 | 93,8 % |
| `ecogpt/humanizer-v195b-nvfp4` (hibrido NVFP4+FP8) | 79,64 GiB | 90/112 (80,4 %) | 93 / 104 / 92 | 91,1 % |

En `student_docs_30`, el maestro BF16 se certifica con 93,3 % en Live GZ5, 90,0 % en Live PG41, 86,7 % en Live Joint y 100 % en Mech.

Puerta de humo interna de 16 documentos (`DualDet-v3-9B`, `K=1`): DualDet GZ5 6/16 (37,5 %), PG41 12/16 (75,0 %), Joint 6/16 (37,5 %), fidelidad mecanica 62,5 %, ratio de longitud mediano 1,199x, retencion de numeros 0,938, bucles o salidas defectuosas 0.

No se han publicado resultados de benchmarks del checkpoint W4A16 en la informacion disponible. Tampoco hay datos de MMLU, HumanEval o GSM8K, que no son el objetivo de este fine-tuning.

## Requisitos de hardware

- VRAM estimada: aproximadamente 65 GiB para los pesos en W4A16 INT4, segun la model card; el repositorio ocupa 64,4 GB.
- GPU recomendadas: 1 GPU A100 o H100 de 80 GB, o 4 GPUs de 24 GB con tensor parallelism.
- GPU de consumo: no cabe en una unica GPU de consumo de 24 GB; el autor ofrece variantes GGUF y modelos Mini destilados (27B, 14B, 9B) para ese escenario.
- Despliegue: vLLM con kernel Marlin (`vllm serve ecogpt/humanizer-v195b-W4A16 --tensor-parallel-size 1 --max-model-len 4096 --enable-prefix-caching --generation-config vllm`). No se documentan instrucciones para llama.cpp, Ollama o TGI en este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ecogpt/humanizer-v195b-W4A16` | 122,6 B (dense, W4A16) | No disponible | MRL (no comercial) | Hugging Face |
| `ecogpt/humanizer-v195b` (BF16) | 122,6 B (dense, BF16) | No disponible | MRL (no comercial) | Hugging Face |
| `ecogpt/humanizer-v195b-FP8` | 122,6 B (dense, FP8) | No disponible | MRL (no comercial) | Hugging Face |
| `ecogpt/humanizer-mini-27b` / `-14b` / `-9b` | 27B / 14B / 9B (destilados) | No disponible | No disponible | Hugging Face |

La comparativa natural es con las otras cuantizaciones de la misma familia: el W4A16 reduce el peso a ~65 GiB frente a 228,4 GiB del BF16 y 115,0 GiB del FP8, a costa de una perdida de calidad no cuantificada en la model card. No se dispone de datos de modelos de terceros equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: el modelo esta gobernado por la Mistral AI Research License (MRL-0.1), que restringe el uso a investigacion y uso no comercial. Cualquier uso comercial requiere una licencia separada de Mistral AI.
- Atribucion obligatoria: la seccion 2.3 de la MRL exige acreditar a EcoGPT con enlaces a ecogpt.com y al identificador `ecogpt/humanizer-v195b-W4A16` en cualquier uso, derivado, benchmark o publicacion permitidos.
- Idiomas: solo ingles etiquetado; no hay evaluacion multilingue publicada, por lo que el comportamiento en castellano no esta verificado.
- Contexto: no se documenta la longitud de contexto soportada; el ejemplo de despliegue limita a 4096 tokens, muy por debajo del contexto nativo de Mistral Large Instruct.
- Alucinacion: la instruccion certificada prohibe inventar detalles o conocimiento externo, pero no hay evaluacion publicada de tasa de alucinacion; la retencion de numeros de 0,938 en la puerta de humo indica que se pierden o alteran cifras en un porcentaje no despreciable de casos.
- Calidad tras cuantizacion: el checkpoint W4A16 no figura en la tabla de benchmarks certificados de la model card, por lo que su degradacion respecto al maestro BF16 se desconoce.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad del fine-tuning.
- Uso responsable: la finalidad del modelo es evadir detectores de texto generado por IA; su uso en contextos academicos, periodisticos o legales puede incumplir politicas de terceros y normativas de transparencia.
- Modelo de nicho: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Cuantizacion FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Cuantizacion NVFP4 hibrida: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Version GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
