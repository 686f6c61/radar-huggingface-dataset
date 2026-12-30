# ggufvault/Infinity-Parser3-Preview-i1-GGUF

## Resumen

Infinity-Parser3-Preview-i1-GGUF es una cuantizacion GGUF del modelo multimodal Infinity-Parser3-Preview, un modelo de vision-lenguaje (VLM) de 2,21 mil millones de parametros disenado para el parseo de documentos, OCR y generacion de Markdown estructurado a partir de imagenes. Lo publica el usuario ggufvault, que cuantiza el modelo base infly/Infinity-Parser3-Preview (linaje Qwen/Qwen3.5-2B) mediante llama.cpp con la libreria iMatrix y el proyector multimodal (mmproj) protegido con la receta vlm_mmproj_sota.

El modelo resuelve el problema de convertir documentos reales (facturas, tablas, graficos, capturas de interfaz) en texto estructurado y en Markdown utilizable por pipelines de automatizacion, sin necesidad de infraestructura GPU de datacenter. La cuantizacion IQ4_NL e IQ4_XS reduce el repositorio a 2,7 GB y permite ejecutarlo en portatiles, ordenadores de consumo y contenedores CPU mediante Ollama, llama.cpp, LM Studio o Jan.

Es relevante ahora por la combinacion de tres factores: licencia Apache-2.0 sin restricciones comerciales, soporte real de chat multimodal con plantilla ChatML compatible con el modo thinking de Qwen y capacidad de aplicarse sobre documentos en produccion sin depender de APIs cerradas de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de vision; clase Qwen3_5ForConditionalGeneration, linaje Qwen/Qwen3.5-2B |
| Parametros totales | 2.210 millones (2,21 B); metadatos del Hub para el modelo base: 1.881.825.088 |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (edicion i1-GGUF con iMatrix); la variante estandar K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M se publica en ggufvault/Infinity-Parser3-Preview-GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp, con fichero mmproj separado para la torre de vision |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 adaptado a generacion condicionada por imagen (pipeline image-text-to-text). El backbone textual procede de Qwen3.5-2B y se le anade un codificador de vision que transforma las imagenes en tokens visuales delimitados por etiquetas especiales de vision start, image pad y vision end. La plantilla jinja2 incrustada maneja el conteo de imagenes y videos y admite entrada de tipo array con elementos de texto, imagen y video; los mensajes de sistema no admiten imagenes ni videos.

El modelo base fue afinado para tareas de document AI: extraccion de estructura de documentos, OCR con maquetacion, analisis de graficos y grounding por coordenadas. La cuantizacion i1-GGUF de ggufvault emplea iMatrix con un corpus de calibracion multimodal denominado vlm_multimodal, compuesto por sondas VLM de OCR, GUI y graficos, el cocktail de calibracion Bartowski v5 y teknium/OpenHermes-2.5. El perfil de cuantizacion protege tensores del proyector multimodal (vlm_mmproj_sota) frente a la degradacion habitual del cuantizado agresivo en capas de vision, de modo que se preserva la calidad de lectura de documentos.

La plantilla de chat es ChatML de Qwen con soporte de thinking y de llamadas a herramientas con bloques tool_call y JSON de argumentos. Los tokens de parada son im_end e im_start. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: el modelo acepta texto e imagenes y produce respuestas conversacionales.
- Parseo de documentos a Markdown: transcripcion de estructura, tablas y encabezados formateados.
- OCR con maquetacion: lectura de texto en documentos escaneados, formularios y capturas de terminal.
- Analisis de graficos y diagramas: interpretacion de ejes, series y valores etiquetados.
- Grounding por coordenadas: localizacion de elementos mediante prompts de posicion, calibrado sobre sondas de OCR y GUI.
- Soporte de tool calling y function calling con el formato Qwen de bloques tool_call y JSON de argumentos, documentado en la plantilla.
- Modo thinking (razonamiento previo) heredado del linaje Qwen3.5, mediante etiquetas think en la plantilla.
- Conversacion multi-turno con plantilla ChatML y tokens de parada especificos.
- Capacidad de contar y referenciar imagenes y videos con identificadores Picture y Video cuando la plantilla lo activa.
- Multilenguaje limitado a ingles y chino.
- Sin soporte documentado de audio.

## Casos de uso

- Automatizacion de extraccion de facturas y albaranes: envio de la imagen a un pipeline con llama.cpp u Ollama y peticion de salida en Markdown o JSON con campos (fecha, base, IVA, total). La ventana de contexto debe validarse en produccion; los documentos de una pagina encajan sobradamente en un modelo de 2,21 B con salida estructurada y cuantizacion de 4 bits.
- Digitalizacion de tablas financieras e informes PDF convertidos a imagen: el modelo reconstruye cuadros en Markdown que luego se parsean con pandas o Excel. Adecuado por su calibracion especifica en OCR de tablas y graficos.
- Agentes de automatizacion GUI: grounding de botones y campos por coordenadas a partir de capturas de interfaz, integrado con un framework de automatizacion que ejecute clics sobre las posiciones devueltas.
- Enrutado y clasificacion de documentos: combinacion de lectura rapida de metadatos visibles (logotipos, encabezados, sellos) y salida de etiquetas para dirigir cada documento a un flujo posterior.
- Asistente de lectura accesible en local: despliegue en portatil con LM Studio u Ollama para transcribir apuntes, capturas o libros escaneados sin enviar contenido sensible a la nube.
- Generacion de codigo reproducible a partir de capturas de trazas y errores: OCR de fragmentos de codigo y conversion a bloques Markdown con resaltado, integrable en foros o sistemas de tickets.
- Pruebas de regresion de calidad documental: comparacion de salidas Markdown frente a un golden set al actualizar cuantizaciones IQ4_NL frente a IQ4_XS.
- Chatbot de soporte con imagenes: atencion en ingles o chino para incidencias con captura de pantalla adjunta, con function calling para consultar sistemas internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion solo documenta el corpus de calibracion (vlm_multimodal con sondas de OCR, GUI y graficos) y la receta de proteccion de tensores, pero no aporta valores de MMLU, HumanEval, GSM8K, DocVQA, ChartQA ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada con cuantizacion IQ4_XS o IQ4_NL: aproximadamente 1,3 a 1,6 GB para los pesos textuales, mas el proyector multimodal (mmproj) y la cache KV, lo que situa el uso total practico en torno a 2 a 4 GB segun longitud de contexto y resolucion de imagen.
- Cabe en GPU de consumo: encaja en NVIDIA RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB y superiores; el repo completo de 2,7 GB no deberia exigir mas de 4 GB de memoria dedicada en configuraciones tipicas.
- Tambien ejecutable en CPU y Apple Silicon (M1/M2/M3) con llama.cpp en modo metal, aunque la torre de vision encarece la primera pasada.
- GPU de datacenter (A100, H100) innecesaria: el modelo esta pensado para despliegue local; en esas GPUs se puede servir con alto throughput por batching.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI; la ficha indica endpoints_compatible y runtime documentado en llama.cpp, Ollama y LM Studio.
- Throughput y latencia: no disponibles en la informacion proporcionada; en CPU la codificacion de imagenes es el cuello de botella, y en RTX 4060 clasica se puede esperar una decodificacion de decenas de tokens por segundo con 4 bits segun cuantizacion y contexto.
- Necesita cargar el fichero mmproj de la torre de vision junto con el GGUF de lenguaje para tareas multimodales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento documental |
|---|---|---|---|---|---|
| ggufvault/Infinity-Parser3-Preview-i1-GGUF | 2,21 B | No disponible | Apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | No disponible |
| ggufvault/Infinity-Parser3-Preview-GGUF | 2,21 B | No disponible | Apache-2.0 | GGUF K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | No disponible |
| infly/Infinity-Parser3-Preview (base) | 2,21 B | No disponible | Apache-2.0 | pesos originales de transformers | No disponible |
| Qwen/Qwen3.5-2B | 2,0 B (el soporte VLM depende de la variante) | No disponible | Apache-2.0 | safetensors y GGUF comunitarios | No disponible |

La diferencia principal entre las variantes es el formato y el metodo de cuantizacion: la edicion i1-GGUF aqui presentada usa iMatrix y receta de proteccion del proyector multimodal, mientras que la edicion estandar K-Quants emplea cuantizaciones clasicas. Frente al modelo base de infly, la version GGUF gana en portabilidad y reduce de varios gigabytes a 2,7 GB el conjunto, a cambio de perdida de precision en pesos. Frente a Qwen3.5-2B, Infinity-Parser3-Preview se especializa en parsing de documentos y OCR, por lo que es mejor opcion para tareas documentales y peor para conversacion general no documental.

## Limitaciones y advertencias

- Apache-2.0 permite uso comercial sin royalties; conservar los avisos de licencia y el fichero LICENSE del repositorio en redistribuciones y productos derivados.
- Solo se documentan ingles y chino; el rendimiento con espanol, frances o aleman puede ser deficiente y no hay datos que lo respalden.
- No se informa de la longitud de contexto maxima; el modelo base de Qwen3.5-2B puede variar segun configuracion, por lo que conviene verificar empiricamente antes de procesar documentos largos o multiples paginas.
- La cuantizacion a 4 bits (IQ4_NL, IQ4_XS) puede degradar la lectura de fuentes pequenas, numeros en tablas densas y trazos finos; la receta mmproj protege la vision, pero la cuantizacion del lenguaje sigue introduciendo error.
- Riesgo de alucinacion: los VLM pueden inventar texto, filas de tabla o cifras en documentos borrosos o con caracteres manoescritos; en entornos financieros es obligatorio validar los campos extraidos con reglas de coherencia.
- El parseo a Markdown puede reconstruir tablas que no existen o perder filas por salto de pagina; necesita un validador estructural posterior.
- Grounding por coordenadas es aproximado; para automatizacion GUI se recomienda tolerancia de hit y verificacion de estado tras cada accion.
- Al ser un modelo de 2,21 B, el razonamiento complejo multi-salto queda por debajo de modelos de 7 B o superiores de la misma familia; usar thinking no elimina este limite.
- Convertir PDF a imagen antes de pasar al modelo es un paso previo imprescindible; el modelo no consume PDF directamente.
- El repositorio no incluye metricas de benchmarks reproducibles; cualquier decision de produccion deberia basarse en evaluacion propia con un gold set del dominio.
- El modelo base es de tipo preview: puede recibir actualizaciones que cambien la salida esperada; fijar versiones (revisiones) en produccion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ggufvault/Infinity-Parser3-Preview-i1-GGUF
- Modelo base: https://huggingface.co/infly/Infinity-Parser3-Preview
- Edicion K-Quants: https://huggingface.co/ggufvault/Infinity-Parser3-Preview-GGUF
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
