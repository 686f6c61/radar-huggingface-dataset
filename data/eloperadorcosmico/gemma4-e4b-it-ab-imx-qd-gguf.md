# eloperadorcosmico/Gemma4-E4B-IT-AB-IMX-QD.gguf

## Resumen

Gemma4-E4B-IT-AB-IMX-QD es una cuantización GGUF personalizada del modelo `google/gemma-4-E4B-it`, publicada por el usuario eloperadorcosmico. Se trata de una variante "abliterated" (se han neutralizado las direcciones de rechazo mediante proyección de activaciones) y multimodal, calibrada con una matriz de importancia bilingüe (español/inglés) y empaquetada con cuantización dinámica híbrida para ejecución en GPU mediante CUDA y `llama.cpp`. El objetivo es ofrecer un modelo de razonamiento y visión que quepa en GPUs de consumo de 6-8 GB de VRAM sin degradar en exceso la fidelidad semántica.

La familia Gemma 4 E4B emplea la etiqueta "E" para indicar *Effective 4B*: aproximadamente 4.500 millones de parámetros efectivos por token, aunque el conteo bruto de tensores almacenados en el archivo GGUF ronda los 8.000 millones debido a la arquitectura *Per-Layer Embeddings* (PLE). El dato real de safetensors reporta 7.463.019.050 parámetros totales. El repositorio ocupa 5,3 GB e incluye el modelo principal (4,26 GB), el proyector visual `mmproj` (992 MB), la matriz de importancia (8,87 MB) y una plantilla de chat Jinja canónica.

Es relevante para desarrolladores que quieran desplegar un modelo multimodal instructivo con capacidades de visión y OCR en hardware modesto, con control total sobre la plantilla de chat y la reproducibilidad de la cuantización. La licencia es Apache 2.0 y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Per-Layer Embeddings (PLE); familia Gemma 4 E4B |
| Parametros totales | 7.463.019.050 (safetensors); ~4,5B efectivos por token |
| Parametros activos | no disponible (no es MoE; "E4B" indica Effective 4B) |
| Longitud de contexto | no disponible en la informacion (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | Dinamica hibrida: capas de atencion en Q8_0; capas FFN y embeddings en K-quants/Q4 guiados por imatrix |
| Idiomas soportados | Espanol e ingles (segun tags y calibracion imatrix bilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, proyector mmproj, imatrix) + plantilla Jinja |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer multimodal instructivo de la familia Gemma 4 con arquitectura *Per-Layer Embeddings* (PLE). Esta variante no ha sido reentrenada: es una cuantizacion GGUF del modelo base, por lo que conserva los pesos y el comportamiento del instructivo original. La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion y empaquetado, no en el entrenamiento.

La cuantizacion emplea una matriz de importancia (`imatrix-e4b.gguf`, 8,87 MB) calibrada de forma bilingue en espanol e ingles para proteger los pesos criticos frente a la compresion. La estrategia es hibrida y dinamica: las capas de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) se preservan en Q8_0 para evitar deriva semantica en ventanas de contexto largas, mientras que las capas feed-forward (`ffn_*`) y los embeddings se cuantizan en K-quants/Q4 guiados por imatrix para reducir el consumo de VRAM. Adicionalmente, la variante ha sido "abliterated" mediante proyeccion de activaciones para eliminar las direcciones ortogonales de rechazo excesivo, segun declara el autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso en espanol e ingles.
- Entrada multimodal de imagenes: descripcion de imagenes, lectura de documentos densos y OCR mediante el proyector `mmproj` de 992 MB.
- Seguimiento estricto de instrucciones heredado del modelo instructivo base, con plantilla Jinja canonica para formateo de turnos y roles.
- Soporte de llamada a herramientas (tool calling) a traves de la plantilla Jinja incluida, compatible con `llama.cpp` y servidores OpenAI-compatibles.
- Comportamiento "abliterated": menor tasa de rechazos ante peticiones que el modelo base podria declinar.
- Compatibilidad con kernels CUDA de `llama.cpp`, descarga total de capas a GPU (`-ngl 99`) y Flash Attention (`-fa`).
- Capacidad de ejecucion en modo texto puro o multimodal segun se cargue o no el proyector visual.

## Casos de uso

- OCR y extraccion de datos de documentos: cargando el proyector `mmproj`, el modelo puede leer facturas, formularios o capturas y transcribir su contenido, gracias a la preservacion en Q8_0 de las capas de atencion que sostienen la fidelidad en contextos largos.
- Atencion al cliente bilingue: con la plantilla Jinja canonica y contexto de 8K tokens en los ejemplos del autor, puede gestionar conversaciones multi-turno en espanol e ingles con formato de roles estricto.
- Asistente de escritorio con vision en GPU de consumo: al caber en 6-8 GB de VRAM con el proyector cargado, permite desplegar un asistente local que describe imagenes o responde sobre capturas de pantalla.
- Generacion de codigo y explicaciones tecnicas: el modelo base instructivo conserva capacidad de razonamiento y codigo; la variante mantiene las capas de atencion en alta precision para no degradar la coherencia en respuestas largas.
- Integracion en pipelines OpenAI-compatibles: la plantilla Jinja y el formato GGUF permiten servirlo con `llama.cpp` detras de una API compatible con OpenAI para tool calling en agentes automatizados.
- Analisis de imagenes tecnicas: diagramas, esquemas o fotografias de equipos pueden procesarse con el proyector visual para extraer elementos y texto, segun el ejemplo de uso del autor.
- Prototipado e investigacion de alineacion: al ser una variante abliterated, sirve para estudiar el comportamiento del modelo sin las direcciones de rechazo, util en experimentos de seguridad y evaluacion de sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el modelo, con el proyector visual cargado, cabe comodamente en GPUs de 6 a 8 GB de VRAM. El modelo principal pesa 4,26 GB y el `mmproj` 992 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona GPUs NVIDIA con CUDA y descarga total de capas (`-ngl 99`).
- GPU de consumo: si, segun el autor, en el rango de 6-8 GB de VRAM con vision activada.
- Opciones de despliegue: `llama.cpp` (CLI `llama-cli` y `llama-mtmd-cli` para multimodal), servidores OpenAI-compatibles con `--chat-template-file`, y por extension cualquier runtime que consuma GGUF (no confirmado para Ollama, vLLM o TGI en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma4-E4B-IT-AB-IMX-QD (esta ficha) | 7,46B totales / ~4,5B efectivos | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| google/gemma-4-E4B-it (base) | ~4,5B efectivos | no disponible | Si | Apache 2.0 | safetensors |
| Otras variantes abliterated de Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina las direcciones de rechazo: puede generar contenido que el modelo base declinaria, lo que exige filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de ~4,5B efectivos, especialmente en tareas de razonamiento complejo o extraccion de datos de imagenes.
- La cuantizacion Q4 en capas FFN y embeddings puede introducir perdida de precision frente a los pesos originales en safetensors, aunque las capas de atencion se preservan en Q8_0.
- El contexto maximo no se declara en la model card; los ejemplos usan 8192 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Soporte linguistico declarado limitado a espanol e ingles; el rendimiento en otros idiomas no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `google/gemma-4-E4B-it` y las obligaciones de atribucion.
- Repositorio con 0 likes y 909 descargas: no hay validacion comunitaria amplia ni benchmarks propios que respalden las afirmaciones del autor.
- El conteo de parametros mostrado por el Hub (~8B) difiere del efectivo (~4,5B); tenerlo en cuenta al planificar VRAM y throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eloperadorcosmico/Gemma4-E4B-IT-AB-IMX-QD.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la informacion disponible papers, blogs, repositorios o demos adicionales del autor.
