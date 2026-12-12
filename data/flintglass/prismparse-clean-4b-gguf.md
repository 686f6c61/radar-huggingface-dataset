# flintglass/PrismParse-Clean-4B-GGUF

## Resumen

PrismParse-Clean-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal PrismParse-Clean-4B, desarrollado por Flintglass Labs. Se trata de un modelo de vision-lenguaje especializado en OCR y parseo de documentos: convierte imagenes de documentos (tablas financieras, facturas, graficos, formulas LaTeX y documentos estructurados) en texto y estructuras legibles por maquina. La version GGUF esta pensada para su ejecucion con llama.cpp, incluyendo el proyector de vision (mmproj) necesario para el procesamiento de imagenes.

El modelo parte de una base Qwen3.5-4B (4.841.450.496 parametros segun los pesos en safetensors) y ha sido afinado sobre el corpus propietario PrismParse-Clean-Corpus, del que el autor declara explicitamente que esta libre de CROHME, DocVQA y CORD. Se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia radica en el salto de rendimiento reportado frente a su base sin afinar en tareas de parseo documental: mejoras de hasta +36,5 puntos en similitud de caracteres en la categoria de conversion de graficos a tablas. Al ofrecer cuantizaciones Q4_K_M, Q5_K_M y Q8_0 junto al proyector de vision, permite desplegar un modelo OCR-VLM de 4B en hardware de consumo, un nicho habitualmente dominado por modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en Qwen3.5-4B; transformer con proyector de vision (mmproj) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); pesos originales en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado) + mmproj F16; BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre Qwen3.5-4B, al que se anade un proyector de vision que se distribuye como fichero mmproj independiente en formato F16. El checkpoint publicado corresponde a la epoca 2 del entrenamiento, seleccionada estrictamente sobre el conjunto de validacion (n = 750, con una perdida de validacion de 0,01). El ajuste se realizo sobre el corpus PrismParse-Clean-Corpus, que el autor describe como libre de los conjuntos CROHME, DocVQA y CORD, presumiblemente para evitar contaminacion con benchmarks publicos de OCR y parseo documental.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion reportada se realizo sobre el checkpoint BF16 fusionado antes de la cuantizacion, con decodificacion greedy identica (temperatura 0,0, modo thinking desactivado y el mismo prompt de sistema de OCR) para el modelo base y el afinado, lo que permite una comparacion controlada.

## Capacidades

- Conversion de imagenes de documentos a texto y estructuras (OCR de documentos completos).
- Parseo de tablas financieras a formato estructurado.
- Extraccion de datos de facturas y recibos.
- Conversion de graficos a tablas.
- Reconocimiento de formulas matematicas y salida en LaTeX.
- Procesamiento de documentos estructurados genericos.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp.
- Conversacional (tag conversational).
- Capacidad de modo thinking desactivable (el autor lo menciona como enable_thinking en la evaluacion).
- No se documentan capacidades de tool calling, agentes o audio en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo extrae los campos estructurados de imagenes de facturas con una similitud de caracteres del 99,98% en el conjunto de prueba, lo que permite automatizar la entrada de datos contables sin intervencion manual.
- Conversion de tablas financieras a CSV o JSON: con un 99,99% de similitud en la categoria financial_table, es adecuado para pipelines que ingestan estados financieros escaneados y los transforman en datos tabulares.
- Extraccion de datos de graficos en informes: la conversion de chart_to_table alcanza un 99,64% de similitud, lo que permite recuperar series de datos a partir de graficos de barras o lineas en documentos PDF renderizados como imagen.
- Procesamiento de formulas matematicas: con un 97,78% de similitud en el conjunto latex_math, sirve para convertir ecuaciones manuscritas o impresas en LaTeX editable, util en entornos academicos y de publicacion cientifica.
- Digitalizacion masiva de archivos: al ejecutarse con llama.cpp y cuantizaciones Q4_K_M, puede desplegarse en servidores modestos o incluso en estaciones de trabajo con GPU de consumo para procesar lotes de documentos escaneados.
- Integracion en pipelines de gestion documental: el modelo puede actuar como etapa de parseo dentro de un flujo mayor, convirtiendo documentos heterogeneos en Markdown o JSON que alimente un sistema de busqueda o una base de datos.
- OCR de documentos estructurados (formularios, contratos): con un 99,99% de similitud en structured_doc, es apto para extraer contenido de documentos con maquetacion fija.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint BF16 fusionado, con decodificacion greedy identica. Conjunto test_multi (n = 500) y latex_math/test (n = 250).

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 | Math CharSim (n=250) | Math TokF1 (n=250) |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 82,38% | 91,23% | 74,51% | 63,03% |
| PrismParse-Clean-4B | 99,85% | 99,64% | 97,78% | 94,17% |
| Delta vs base | +17,47 pts | +8,41 pts | +23,27 pts | +31,14 pts |

Desglose por categoria en test_multi (n = 500):

| Categoria | n | Base CharSim / TokF1 | PrismParse CharSim / TokF1 | Delta |
|---|---:|---:|---:|---:|
| chart_to_table | 123 | 63,13% / 75,97% | 99,64% / 99,39% | +36,51 / +23,42 pts |
| financial_table | 123 | 92,73% / 100,00% | 99,99% / 99,94% | +7,26 / -0,06 pts |
| invoice_receipt | 122 | 77,47% / 94,58% | 99,98% / 99,85% | +22,51 / +5,27 pts |
| latex_math | 9 | 70,69% / 53,77% | 97,17% / 91,78% | +26,48 / +38,01 pts |
| structured_doc | 123 | 97,00% / 97,13% | 99,99% / 99,94% | +2,99 / +2,81 pts |

Referencias de VLMs sin ajuste sobre test_multi (n = 500):

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 |
|---|---:|---:|
| Gemma-4-31B-IT (Gen) | 88,26% | 95,50% |
| Qwen3.8-27B | 87,30% | 95,46% |
| Gemma-4-26B-A4B-IT | 83,21% | 92,99% |
| Qwen3-VL-8B-Instruct | 81,76% | 91,83% |

Nota: los resultados se midieron sobre el checkpoint BF16 antes de la cuantizacion; el autor no reporta metricas especificas de las versiones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como orientacion, un modelo de 4B en Q4_K_M ocupa aproximadamente 2,5-3 GB de pesos, mas el proyector de vision F16 (varios cientos de MB) y el contexto.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M o Q5_K_M; Q8_0 requiere algo mas de margen.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y por extension servidores compatibles con GGUF como Ollama o llama-cpp-python. El tag endpoints_compatible sugiere compatibilidad con endpoints estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismParse-Clean-4B | 4,84B | no disponible | OCR/parseo documental especializado | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3-VL-8B-Instruct | 8B (aprox.) | no disponible | VLM generalista | no disponible | Referencia en OpenRouter |
| Gemma-4-26B-A4B-IT | 26B (MoE, 4B activos) | no disponible | VLM generalista | no disponible | Referencia en OpenRouter |
| Gemma-4-31B-IT | 31B | no disponible | VLM generalista | no disponible | Referencia en OpenRouter |

En las metricas de parseo documental reportadas por el autor, PrismParse-Clean-4B supera a estos modelos generalistas de mayor tamano (99,85% frente a 88,26% del mejor de ellos en CharSim), aunque la comparacion procede de una unica fuente y con prompts no necesariamente optimizados para cada modelo.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en otros idiomas no esta documentado y podria degradarse.
- Es un modelo especializado en OCR y parseo documental; su rendimiento en tareas generales de razonamiento, codigo o conversacion no esta evaluado y probablemente sea inferior al de su base sin restricciones.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; conviene tratarlos con cautela.
- El conjunto latex_math de test tiene solo 9 ejemplos en la categoria latex_math dentro de test_multi, lo que limita la significacion estadistica de esa cifra.
- Riesgo de alucinacion en documentos con baja calidad de imagen, manuscritos o maquetaciones atipicas no representadas en el corpus de entrenamiento.
- La cuantizacion GGUF puede introducir perdida de precision respecto al BF16; el autor no reporta metricas de las versiones cuantizadas.
- No se documentan sesgos especificos, pero al derivar de Qwen3.5-4B puede heredar sesgos de los datos de preentrenamiento de la base.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, aunque se recomienda conservar los avisos de atribucion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismParse-Clean-4B-GGUF
- Modelo base BF16: https://huggingface.co/flintglass/PrismParse-Clean-4B
- Dataset: flintglass/PrismParse-Clean-Corpus (referenciado en la model card)
- Modelo base de origen: Qwen/Qwen3.5-4B (referenciado en la model card)
