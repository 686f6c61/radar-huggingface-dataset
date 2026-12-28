# eloperadorcosmico/Gemma4-E4B-IT-AB-IMX-QD.gguf

## Resumen

Gemma4-E4B-IT-AB-IMX-QD.gguf es una variante cuantizada y modificada de `google/gemma-4-E4B-it`, empaquetada por el usuario eloperadorcosmico para su ejecución local en GPU NVIDIA mediante `llama.cpp` con aceleración CUDA. El modelo base pertenece a la familia Gemma 4 en su configuración E4B, donde la «E» indica *Effective 4B* (aproximadamente 4,5 mil millones de parámetros efectivos por token), si bien el conteo bruto de tensores almacenados en el archivo GGUF es mayor debido a la arquitectura *Per-Layer Embeddings* (PLE).

La variante aplica tres transformaciones sobre el modelo original: una cuantización dinámica guiada por matriz de importancia (`imatrix`) calibrada en español e inglés, una «abliteración» que neutraliza las direcciones de rechazo mediante proyección de activaciones, y el empaquetado del proyector multimodal (`mmproj`) que habilita la entrada de imágenes y el análisis de documentos densos. El repositorio publica dos variantes de pesos (`QD` y `QE`), lo que permite ajustar el consumo de memoria entre aproximadamente 3,83 GB y 4,26 GB para el modelo principal.

Su relevancia práctica radica en que acerca un modelo multimodal con instrucciones de seguimiento estricto a equipos de consumo, reduciendo el requisito de VRAM hasta el rango de 4-8 GB según la variante elegida, con una plantilla Jinja canónica que asegura el formato correcto de turnos, roles y llamada a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con *Per-Layer Embeddings* (PLE) y proyector visual (mmproj); arquitectura exacta del base no detallada en la información disponible |
| Parametros totales | 7.463.019.050 (conteo bruto de tensores en GGUF, ~8B); ~4,5B efectivos por token |
| Parametros activos | No disponible (no se describe como MoE; el término E4B se refiere a parámetros efectivos) |
| Longitud de contexto | No disponible en la información proporcionada (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | QD: K-quants/Q4 dinámicos guiados por imatrix con atención en Q8_0; QE: cuantización extrema mixta Q2_P4/Q2_K + anclas Q4_K, atención Q8_0 |
| Idiomas soportados | Español e inglés (según etiquetas y calibración bilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` GGUF para visión y `imatrix-e4b.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un modelo instructivo multimodal de la familia Gemma 4. La nomenclatura E4B indica aproximadamente 4,5B de parámetros efectivos por token, mientras que el número de tensores almacenados es mayor (~8B) por la arquitectura *Per-Layer Embeddings* (PLE). El empaquetado incorpora un proyector visual multimodal de 992 MB (`mmproj-Gemma4-e4b-IT-AB-IMX-QD.gguf`) que traduce entradas de imagen a representaciones compatibles con el modelo de lenguaje, habilitando tareas de imagen-a-texto, lectura de documentos densos y OCR.

El proceso de cuantización utiliza una matriz de importancia (`imatrix`) calibrada en español e inglés, que se protege frente a la compresión manteniendo las capas de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`) en precisión `Q8_0` y cuantizando dinámicamente las capas *feed-forward* y los embeddings. La variante `QE` añade compresión extrema mixta con bloques FFN a 2 bits, anclas selectivas a 4 bits y destilación padre-hijo (*teacher-student distillation*) para recuperar coherencia lógica reduciendo el consumo de VRAM a 3,83 GB. Sobre el modelo base se aplica además una «abliteración» que neutraliza direcciones ortogonales de rechazo mediante proyección de activaciones. Se desconoce el número de tokens de entrenamiento, la composición del dataset y si el modelo base empleó RLHF o DPO, ya que la información disponible no lo detalla.

## Capacidades

- Generación de texto y razonamiento en modo conversacional con seguimiento estricto de instrucciones.
- Comprensión multimodal: entrada de imágenes, análisis visual, lectura de documentos densos y OCR mediante el proyector `mmproj`.
- Llamada a herramientas (tool calling) y formateo estricto de turnos y roles mediante la plantilla `template-canonico.jinja`.
- Ejecución local en GPU con kernels CUDA de `llama.cpp`: descarga total de capas (`-ngl 99`) y Flash Attention (`-fa`).
- Comportamiento bilingüe español-inglés, con calibración `imatrix` realizada sobre ambos idiomas.
- Menos rechazos en solicitudes legítimas gracias a la abliteración, conservando la capacidad de razonamiento del base según el autor.
- Compatibilidad con servidores OpenAI-compatibles mediante la plantilla Jinja incluida.

## Casos de uso

- Asistente de análisis de documentos técnicos en español: el modelo puede procesar imágenes de páginas densas o capturas de esquemas y extraer texto y estructura mediante el proyector visual, devolviendo respuestas en español gracias a la calibración bilingüe.
- OCR y extracción estructurada de tablas en facturas y albaranes: con el `mmproj` de alta precisión orientado a OCR, resulta adecuado para pipelines de digitalización en procesos administrativos con una GPU de consumo.
- Chatbot de atención al cliente multi-turno: la variante instructiva más la plantilla canónica garantizan el formato de turnos y roles, y la abliteración reduce rechazos injustificados en consultas legítimas o sensibles.
- Asistente de programación local: soporta tool calling y puede integrarse en flujos de desarrollo con `llama.cpp` o servidores OpenAI-compatibles, generando código y explicaciones en entornos sin acceso a la nube.
- Ejecución en el borde o portátiles con GPU: la variante `QE` (3,83 GB) permite desplegar un modelo multimodal en equipos con 4-6 GB de VRAM, utilizable en entornos off-line o con requisitos de privacidad.
- Automatización de agentes con múltiples pasos: la combinación de instrucciones estrictas, tool calling y contexto de trabajo de 8192 tokens en los ejemplos permite construir flujos de razonamiento encadenado con herramientas externas.
- Lectura asistida de imágenes médicas o técnicas de baja sensibilidad: el modelo puede describir elementos técnicos y transcribir texto presente en la imagen, útil en formación o triaje preliminar, no en diagnóstico clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,26 GB (variante QD) y 3,83 GB (variante QE) para los pesos; además ~992 MB para el proyector visual al usar multimodalidad.
- GPUs objetivo: NVIDIA con soporte CUDA; el autor indica rangos de 6-8 GB para `QD` y 4-6 GB para `QE`. No se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA con al menos 6-8 GB de VRAM (QD) o 4-6 GB (QE), como RTX 3060/4060 o superiores, siempre que el sistema CUDA y `llama.cpp` estén correctamente configurados.
- Opciones de despliegue: `llama.cpp` (`llama-cli` y `llama-mtmd-cli` para multimodal), servidores OpenAI-compatibles que acepten GGUF y la plantilla Jinja incluida.
- Parámetros recomendados por el autor: `-ngl 99`, `-fa`, `-c 8192` y `--chat-template-file template-canonico.jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-IT-AB-IMX-QD (este) | ~7,46B brutos / ~4,5B efectivos | No disponible | Sí (mmproj) | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it (base) | ~8B brutos / E4B efectivos | No disponible | Sí | Según el base (no disponible) | Hugging Face |
| Otros modelos comparables de 4B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite comparar cifras de rendimiento con alternativas concretas, por lo que la comparativa se limita a las características declaradas del modelo base y de esta variante.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, lo que puede reducir la protección ante solicitudes dañinas; en producción conviene añadir filtros o políticas externas.
- La cuantización `QE` a 2 bits en capas FFN puede degradar ligeramente la calidad frente a la versión QD, pese a la destilación padre-hijo; se recomienda validar en la tarea concreta.
- La calibración `imatrix` está orientada a español e inglés, por lo que el rendimiento en otros idiomas puede ser inferior.
- El número de parámetros efectivos y brutos difiere por PLE, lo que puede causar confusión al estimar VRAM con etiquetas genéricas de 4B.
- La licencia apache-2.0 se declara para esta variante, pero conviene comprobar las condiciones del modelo base original antes de uso comercial.
- El modelo es una modificación no oficial del base; el autor no garantiza paridad con la versión oficial de Google.
- El uso multimodal añade ~992 MB de VRAM, por lo que en GPUs de 4-6 GB puede no caber junto con el modelo principal.
- Riesgo de alucinación propio de modelos de 4B efectivos, especialmente en tareas de razonamiento complejo o en contextos muy densos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E4B-IT-AB-IMX-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- No se han proporcionado otros enlaces (papers, blogs, demos) en la información disponible.
