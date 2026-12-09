# mradermacher/drawing-extraction-qwen3.5-2b-GGUF

## Resumen

`drawing-extraction-qwen3.5-2b-GGUF` es la version cuantizada en formato GGUF del modelo `Pawora/drawing-extraction-qwen3.5-2b`, un modelo de aproximadamente 1.942 millones de parametros (1,94 B) derivado de la familia Qwen3.5 y especializado en la extraccion de informacion a partir de dibujos tecnicos. El trabajo de cuantizacion lo firma mradermacher, un conocido autor de la comunidad que publica versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo original incorpora un LoRA ya fusionado (tag `lora-merged`) sobre una base Qwen3.5 de 2 B, lo que sugiere un ajuste fino orientado a una tarea concreta: leer planos, esquemas y diagramas tecnicos y devolver informacion estructurada. Es, por tanto, un modelo de proposito especifico (information extraction sobre documentacion tecnica) mas que un modelo de uso general.

Esta ficha describe principalmente el artefacto GGUF publicado por mradermacher, que ofrece un abanico de cuantizaciones estaticas (desde Q2_K hasta f16) y un componente multimodal (`mmproj`) que indica que el modelo base procesa imagenes ademas de texto. La licencia Apache 2.0 y el reducido tamano lo hacen atractivo para despliegues en local o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, con LoRA fusionado); multimodal segun la presencia de `mmproj` |
| Parametros totales | 1.942.653.248 (1,94 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `Pawora/drawing-extraction-qwen3.5-2b` parte de una arquitectura transformer de la familia Qwen3.5 con aproximadamente 1,94 B de parametros. Segun las etiquetas de la model card, se ha aplicado un ajuste fino mediante LoRA que posteriormente se ha fusionado en los pesos (`lora-merged`), lo que da lugar a un modelo denso de pesos completos. La presencia de ficheros `mmproj` en la version GGUF confirma que el modelo procesa entradas multimodales (imagenes de dibujos tecnicos) junto con texto, si bien la model card no detalla la naturaleza exacta del codificador visual.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla del ajuste fino supervisado implicito en el uso de LoRA. La cuantizacion publicada por mradermacher es de tipo estatico; el autor senala que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Extraccion de informacion estructurada a partir de dibujos tecnicos, planos y esquemas.
- Procesamiento multimodal de imagenes (soportado por los ficheros `mmproj`), combinando vision y texto.
- Generacion de texto conversacional (tag `conversational`).
- Comprension de documentacion tecnica en ingles.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni modo de pensamiento (thinking) en la informacion disponible.

## Casos de uso

- Digitalizacion de planos de ingenieria: el modelo recibe la imagen de un dibujo tecnico y extrae los campos relevantes (cotas, referencias, materiales), permitiendo poblar bases de datos de forma automatica.
- Gestion documental en industria: procesar lotes de esquemas y planos escaneados para generar metadatos estructurados que alimenten un sistema de gestion documental.
- Control de calidad de documentacion tecnica: verificar que los dibujos contienen la informacion requerida y detectar campos ausentes antes de su publicacion.
- Asistencia a tecnicos de mantenimiento: dado un esquema, devolver un resumen en texto de los componentes y conexiones para consulta rapida en campo.
- Extraccion para pipelines ETL: integrar el modelo en un flujo que convierta imagenes de planos en JSON consumible por otras aplicaciones, gracias a su reducido tamano y a las cuantizaciones ligeras (Q4_K_M ~1,4 GB).
- Despliegue en local o en el borde: al caber en GPUs de consumo e incluso en CPU con cuantizaciones bajas, es viable ejecutarlo en portatiles u ordenadores de oficina para tareas de extraccion sin enviar datos sensibles a la nube.
- Prototipado rapido de asistentes especializados en documentacion tecnica en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~1,1 GB; Q4_K_M ~1,4 GB; Q8_0 ~2,2 GB; f16 ~4,0 GB. Anadir el componente `mmproj` (0,5 GB en Q8_0 o 0,8 GB en f16) cuando se procesen imagenes.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoria de casos sobredimensionadas para este tamano.
- Cabe holgadamente en GPUs de consumo (GTX 1650 4 GB en adelante con cuantizaciones bajas; RTX 3060 12 GB sin problemas incluso en f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-extraction-qwen3.5-2b (este) | 1,94 B | no disponible | Extraccion de dibujos tecnicos (multimodal) | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-VL-3B | ~3 B | no disponible aqui | Vision-lenguaje general | Apache 2.0 | safetensors, GGUF comunidad |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32k (segun model card publica) | Texto general | Apache 2.0 | safetensors, GGUF |
| SmolVLM-2B | ~2 B | no disponible aqui | Vision-lenguaje ligero | Apache 2.0 | safetensors, GGUF |

La comparativa es orientativa: el modelo de esta ficha esta especializado en una tarea muy concreta (extraccion de informacion de dibujos tecnicos), por lo que en tareas generales de vision-lenguaje los modelos de proposito general probablemente rindan mejor, mientras que en su dominio especifico el ajuste fino deberia aportar ventaja. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio de dibujos tecnicos e informacion estructurada puede degradarse notablemente respecto a modelos de uso general.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay garantia de buen comportamiento en castellano.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos, cotas o referencias que no aparecen en el dibujo; conviene validar las extracciones en produccion.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen3.5, puede heredar sesgos del corpus de entrenamiento original.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de planos de gran resolucion o conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `Pawora/drawing-extraction-qwen3.5-2b` y de Qwen3.5 por si anaden restricciones adicionales.
- Cuantizaciones estaticas: el autor indica que no hay versiones ponderadas/imatrix; las cuantizaciones muy bajas (Q2_K, Q3_K_S) pueden degradar la calidad de extraccion.
- Fecha de publicacion futura (2026-12-09) en los metadatos: verificar la vigencia y el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/drawing-extraction-qwen3.5-2b-GGUF
- Modelo base: https://huggingface.co/Pawora/drawing-extraction-qwen3.5-2b
- Pagina de descargas del autor: https://hf.tst.eu/model#drawing-extraction-qwen3.5-2b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
