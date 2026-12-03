# flintglass/PrismParse-9B-GGUF

## Resumen

PrismParse-9B es un modelo de lenguaje y vision (VLM) especializado en el parseo de documentos, desarrollado por Flintglass Labs. Se presenta como un derivado afinado de Qwen/Qwen3.5-9B, orientado especificamente a tareas de OCR estructurado: extraccion de tablas, recibos, facturas, formulas matematicas en LaTeX y respuesta a preguntas sobre documentos (DocVQA). El repositorio descrito aqui contiene las cuantizaciones oficiales en formato GGUF junto con el proyector de vision `mmproj`, lo que permite ejecutar el modelo de forma local en `llama.cpp` u Ollama.

El modelo cuenta con 8.953.803.264 parametros totales (aproximadamente 9B) y una licencia Apache 2.0, lo que facilita su uso comercial. Su propuesta de valor es el rendimiento en tareas documentales: el autor declara un promedio de 91,16% en cinco benchmarks, con un incremento de 37,10 puntos sobre el modelo base Qwen3.5-9B. Esto lo posiciona como una alternativa especializada frente a VLMs generalistas de mayor tamano.

La relevancia actual radica en la combinacion de tamano contenido (ejecutable en 8 GB de VRAM con cuantizacion Q4_K_M), licencia permisiva y salidas estructuradas validas en JSON y HTML, lo que lo hace atractivo para pipelines de digitalizacion de documentos en produccion. La informacion disponible no detalla la longitud de contexto ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (derivado de Qwen3.5-9B, con proyector de vision `mmproj`) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de `llama-server` usa `--ctx-size 8192`) |
| Tipos de cuantizacion | Q4_K_M (5,3 GB), Q6_K (6,9 GB), Q8_0 (8,9 GB); proyector de vision `mmproj` en F16 (876 MB) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / Ollama); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que PrismParse-9B es un modelo de vision-lenguaje derivado de Qwen/Qwen3.5-9B, con un proyector de vision (`mmproj`) que se distribuye en precision F16 y es obligatorio para el procesamiento de imagenes. La etiqueta `qwen3_5` en el repositorio confirma la familia base, pero no se detalla la arquitectura interna (atencion, capas, etc.) ni si se emplearon tecnicas como decodificacion especulativa o atencion lineal.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. El autor menciona seis prompts de tarea especificos para las cinco evaluaciones, lo que sugiere un ajuste orientado a instrucciones de extraccion estructurada, pero no se aportan mas detalles sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento sobre imagenes de documentos (pipeline `image-text-to-text`).
- OCR estructurado de recibos (CORD-v2) con salida JSON valida al 100% segun el autor.
- Extraccion de datos de facturas con salida JSON valida al 100% segun el autor.
- Conversion de tablas de imagenes a HTML limpio (`<table><thead>...</thead><tbody>...</tbody></table>`), con Cell F1 y HTML 1-NED reportados.
- OCR de formulas matematicas a LaTeX.
- Respuesta a preguntas sobre documentos (DocVQA).
- Soporte multilingue (etiqueta `multilingual`), aunque el idioma principal es el ingles.
- Compatible con endpoints OpenAI (`endpoints_compatible`) a traves de `llama-server`.
- Conversacional (etiqueta `conversational`).

No se menciona soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas: el modelo convierte imagenes de facturas en JSON estructurado con validacion completa, adecuado para integrarse en sistemas de contabilidad y ERP que requieran datos parseados sin post-procesado manual.
- Procesamiento de recibos de gastos: con 89,01% en CORD-v2 y salida JSON valida, sirve para automatizar la captura de tickets en aplicaciones de gestion de gastos o reembolsos.
- Extraccion de tablas de PDFs cientificos: la conversion a HTML con 85,50% Cell F1 y 93,87% HTML 1-NED permite reconstruir tablas de articulos para bases de datos academicas o pipelines de mineria de literatura.
- OCR de formulas matematicas: con 95,76% 1-NED en LaTeX, resulta util para digitalizar apuntes, libros de texto o papers y alimentar editores LaTeX o sistemas de busqueda matematica.
- Atencion al cliente sobre documentos: la capacidad DocVQA (93,67% ANLS) permite construir asistentes que respondan preguntas sobre facturas, contratos o formularios enviados por el usuario.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (5,3 GB) permite ejecutar el modelo en equipos con 8 GB de VRAM o en Apple Silicon, lo que facilita prototipos y procesamiento de documentos sensibles sin enviar datos a la nube.
- API local compatible con OpenAI: mediante `llama-server` se puede exponer un endpoint multimodal para integrar el OCR en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan con el modelo base Qwen/Qwen3.5-9B:

| Benchmark | PrismParse-9B | Base Qwen3.5-9B | Diferencia |
|---|---|---|---|
| CORD-v2 (recibos) | 89,01% | no disponible | no disponible |
| Facturas | 91,84% | no disponible | no disponible |
| PubTabNet (Cell F1) | 85,50% | no disponible | no disponible |
| PubTabNet (HTML 1-NED) | 93,87% | no disponible | no disponible |
| LaTeX math OCR (1-NED) | 95,76% | no disponible | no disponible |
| DocVQA (ANLS) | 93,67% | no disponible | no disponible |
| Promedio 5-Bench | 91,16% | no disponible | +37,10 pts |

El autor declara que las salidas JSON son validas al 100% en recibos y facturas. No se han publicado en la informacion disponible los resultados individuales del modelo base ni de otros modelos comparables.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 5,3 GB para los pesos mas el proyector de vision (876 MB); el autor indica que funciona en 8 GB de VRAM. Q6_K necesita unos 6,9 GB y Q8_0 unos 8,9 GB, mas el `mmproj`.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter como A100 o H100.
- Consumer GPU: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M; tambien en Apple Silicon y CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-mtmd-cli`), Ollama y cualquier runtime compatible con GGUF y proyector multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| PrismParse-9B | ~9B | no disponible | Apache 2.0 | OCR documental especializado |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | VLM generalista |
| Otros VLM de ~9B | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base Qwen3.5-9B, sobre el que el autor reporta una mejora de 37,10 puntos en el promedio de cinco benchmarks. No se aportan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en documentos; su rendimiento en tareas generales de vision o conversacion puede ser inferior al de un VLM generalista.
- El idioma principal es el ingles; aunque se etiqueta como multilingue, no se detalla la cobertura ni la calidad por idioma.
- Riesgo de alucinacion en la extraccion de campos cuando la imagen es de baja calidad o el documento es atipico; las salidas JSON validas no garantizan que los valores sean correctos.
- No se documenta la longitud de contexto maxima; el ejemplo usa 8192 tokens, lo que puede limitar documentos muy extensos o multiples paginas.
- Los benchmarks son declarados por el autor y no se acompanan de resultados del modelo base ni de terceros independientes.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B si se redistribuye o modifica.
- El proyector de vision `mmproj` es obligatorio; sin el, el modelo no procesa imagenes.
- No se menciona soporte de tool calling ni de agentes, por lo que no debe asumirse para flujos automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismParse-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-9B
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
