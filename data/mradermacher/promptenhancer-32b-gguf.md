# mradermacher/PromptEnhancer-32B-GGUF

## Resumen

PromptEnhancer-32B es un modelo de lenguaje especializado en la mejora y reescritura de prompts para sistemas de generación de imágenes (text-to-image). Desarrollado originalmente por el equipo PromptEnhancer y cuantizado a formato GGUF por mradermacher, el modelo parte de una base de 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) y está diseñado para transformar instrucciones breves o ambiguas en descripciones detalladas y ricas en matices que aprovechen mejor las capacidades de modelos como Stable Diffusion, Flux o similares.

La propuesta central del modelo es aplicar razonamiento en cadena (chain-of-thought) para descomponer la intención del usuario y reconstruirla como un prompt enriquecido, incorporando detalles de composición, iluminación, estilo y otros atributos visuales. El modelo declara soporte para chino e inglés, lo que lo hace útil en flujos de trabajo bilingües, y se distribuye bajo licencia Apache 2.0 según los metadatos del repositorio, aunque la model card original enlaza a un archivo de licencia adicional que conviene revisar.

Esta versión GGUF, publicada por mradermacher en septiembre de 2025, facilita la ejecución local del modelo mediante llama.cpp y herramientas compatibles, con un abanico de cuantizaciones que van desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), además de archivos mmproj para funcionalidad multimodal. Su relevancia actual radica en la popularización de pipelines de generación de imágenes donde la calidad del prompt condiciona directamente el resultado final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base PromptEnhancer-32B; detalles específicos no disponibles) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; quants con imatrix en repositorio separado |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 (según metadatos); la model card enlaza a License.txt adicional del modelo base |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización estática del checkpoint PromptEnhancer/PromptEnhancer-32B, generada con la versión 2 del pipeline de cuantización de mradermacher y con cuantización de tensores de salida activada. La arquitectura subyacente corresponde a un transformer de aproximadamente 32,8 mil millones de parámetros, aunque la información proporcionada no detalla la configuración exacta de capas, cabezas de atención ni la ventana de contexto nativa.

El entrenamiento se orienta específicamente a la tarea de mejora de prompts, incorporando razonamiento en cadena (chain-of-thought) como mecanismo para descomponer la instrucción del usuario y generar una descripción visual enriquecida. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La presencia de archivos mmproj sugiere capacidades multimodales en el modelo base, probablemente para aceptar imágenes de referencia junto al prompt de texto.

## Capacidades

- Generación de texto orientada a la reescritura y expansión de prompts para modelos text-to-image.
- Razonamiento en cadena (chain-of-thought) para descomponer la intención del usuario antes de generar el prompt final.
- Mejora de prompts en chino e inglés, con posible mezcla de idiomas en la entrada.
- Soporte multimodal a través de los archivos mmproj (Q8_0 y f16), que permiten incorporar imágenes de referencia en el pipeline.
- Capacidad conversacional (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints (endpoints_compatible), lo que facilita su integración en servicios HTTP.
- No se documentan en la información disponible capacidades específicas de tool calling, function calling ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Mejora automática de prompts en estudios de diseño: integrado como paso previo a un pipeline de Stable Diffusion o Flux, el modelo transforma una idea breve ("un gato en una ventana") en un prompt detallado con iluminación, composición y estilo, elevando la calidad del resultado sin intervención manual.
- Generación de imágenes asistida para marketing: equipos de contenido pueden escribir descripciones mínimas y dejar que el modelo las expanda con atributos visuales coherentes con la marca, reduciendo el tiempo de iteración sobre prompts.
- Herramientas de creación para usuarios no técnicos: una interfaz que acepte lenguaje natural coloquial y lo convierta en prompts técnicamente ricos, aprovechando el razonamiento en cadena para mantener la intención original.
- Localización bilingüe de prompts: dado su soporte de chino e inglés, permite a equipos internacionales escribir en un idioma y obtener prompts optimizados en otro, facilitando la colaboración entre mercados.
- Investigación en ingeniería de prompts: el modelo sirve como banco de pruebas para estudiar cómo el razonamiento en cadena afecta a la calidad de los prompts generados y, en última instancia, a las imágenes producidas.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF (desde 12,4 GB en Q2_K), puede ejecutarse en equipos con GPU de consumo o incluso en CPU, integrándose en flujos offline donde no se desea enviar prompts a servicios en la nube.
- Preprocesado en lote para datasets de imágenes: generar variaciones enriquecidas de prompts para aumentar la diversidad de un dataset sintético de entrenamiento o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q2_K ~12,4 GB; Q3_K_S ~14,5 GB; Q3_K_M ~16,0 GB; Q3_K_L ~17,3 GB; IQ4_XS ~18,0 GB; Q4_K_S ~18,9 GB; Q4_K_M ~20,0 GB; Q5_K_S ~22,7 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB.
- Los archivos mmproj añaden 0,8 GB (Q8_0) o 1,5 GB (f16) si se usa la funcionalidad multimodal.
- GPU recomendadas: para Q4_K_M en adelante se recomienda una GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L4 con margen limitado); para Q6_K y Q8_0 conviene una A100 40 GB, H100 o similar.
- En GPU de consumo: cabe en RTX 3090/4090 con cuantizaciones Q3 a Q5; en GPUs de 16 GB (RTX 4060 Ti, RTX 4070 Ti Super) solo entran Q2_K o Q3_K_S con contexto reducido; en GPUs de 12 GB no es viable en su totalidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; los quants con imatrix están en el repositorio mradermacher/PromptEnhancer-32B-i1-GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| PromptEnhancer-32B (este, GGUF) | 32,8 B | no disponible | zh, en | Apache 2.0 | GGUF | Especializado en mejora de prompts text-to-image |
| PromptEnhancer-32B (base) | 32,8 B | no disponible | zh, en | Apache 2.0 (con License.txt adicional) | safetensors | Checkpoint original sin cuantizar |
| Alternativas de mejora de prompts | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en mejora de prompts; su uso como modelo de propósito general puede dar resultados inferiores a modelos conversacionales generalistas del mismo tamaño.
- Solo se declaran idiomas chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: al expandir prompts, el modelo puede introducir detalles no solicitados por el usuario, alterando la intención original.
- La licencia presenta ambigüedad: los metadatos indican Apache 2.0, pero la model card del modelo base enlaza a un archivo License.txt adicional que debe revisarse antes de uso comercial.
- No se documentan la longitud de contexto ni el comportamiento en conversaciones largas, lo que dificulta planificar su uso en pipelines con historial extenso.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad del prompt generado; se recomienda Q4_K_M o superior para producción.
- El tamaño del repositorio (226,1 GB) implica descargas pesadas si se quieren todas las variantes; conviene descargar solo el quant necesario.
- No hay información publicada sobre sesgos, evaluación de seguridad ni robustez frente a prompts adversarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PromptEnhancer-32B-GGUF
- Modelo base: https://huggingface.co/PromptEnhancer/PromptEnhancer-32B
- Licencia del modelo base: https://huggingface.co/PromptEnhancer/PromptEnhancer-32B/blob/main/License.txt
- Quants con imatrix: https://huggingface.co/mradermacher/PromptEnhancer-32B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#PromptEnhancer-32B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de quant (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
