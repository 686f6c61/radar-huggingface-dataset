# balllvin/TTTS-1.0

## Resumen

TTTS-1.0 (Text to Text Speech) es un adaptador LoRA de rango 8 desarrollado por el usuario independiente balllvin, diseñado para transformar datos estructurados (tablas Markdown, objetos JSON de gráficos, métricas y diagramas) en guiones hablados inteligibles para personas con discapacidad visual. El adaptador se monta sobre el modelo base balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, una variante del LFM3 de Liquid AI de 1.700 millones de parámetros, y trabaja en tándem con el motor de síntesis de voz Kokoro para producir audio.

El problema que aborda es concreto: los lectores de pantalla tradicionales leen las tablas fila a fila, lo que resulta incomprensible cuando hay decenas de valores. TTTS-1.0 recibe los números subyacentes a una visualización y genera una narración que compara extremos, cuenta valores positivos y negativos, expande abreviaturas y resume tendencias en lenguaje natural. Es, por tanto, una herramienta de accesibilidad, no un modelo conversacional general.

La relevancia actual del proyecto reside en su enfoque de eficiencia extrema: el adaptador entrena solo 946.176 parámetros y el archivo GGUF resultante pesa 1,9 MB, lo que permite ejecutarlo en hardware muy modesto (el autor documenta pruebas en una Radeon RX 580 con Vulkan). La licencia del modelo base es lfm1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer LFM3; adaptador PEFT |
| Parametros totales | 946.176 (adaptador); modelo base de 1.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuracion de llama-server documentada) |
| Tipos de cuantizacion | GGUF Q4_0, NVFP4 (capas feed-forward), F16 para conversion |
| Idiomas soportados | ingles |
| Licencia | lfm1.0 (Liquid AI) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (adaptador de 1,9 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 que modifica las proyecciones query, value y output del transformer base LFM3-1.7B. El entrenamiento se realizo en una GPU Colab L4 y consto de cuatro fases: una primera pasada con 709 ejemplos, una revision de 196 guiones por parte de BS-D 1.0 Flash antes de una iteracion de 434 filas, una tercera fase de 4.714 ejemplos centrada en comparaciones, tendencias y resumenes hablados, y una pasada final de 2.497 ejemplos para recuperar el manejo de mensajes ordinarios. El autor selecciono la cuarta pasada por su mejor rendimiento general, a costa de una comprobacion de escucha.

La innovacion tecnica principal no esta en la arquitectura sino en el pipeline: el adaptador se combina con el motor Kokoro (kokoro-onnx 0.6.1) para la sintesis de voz, y el kit incluye scripts (`listen.py`, `style.py`, `speech.py`) que gestionan la conversion de Markdown y JSON a guiones y audio. Se ofrecen dos perfiles empaquetados: Compact, que reutiliza los tensores NVFP4 empaquetados y cuantiza la atencion a Q4_0, y Fast, que recuantiza todo a Q4_0. Ambos incorporan las actualizaciones de atencion entrenadas. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre el dataset TTTS-Bench.

## Capacidades

- Generacion de guiones hablados a partir de tablas Markdown, con comparacion de extremos y conteo de valores positivos y negativos.
- Interpretacion de objetos JSON de graficos, metricas y diagramas para producir narraciones de tendencias.
- Expansion de abreviaturas y normalizacion de cifras para su lectura en voz alta.
- Resumen de series de tres puntos y tablas largas (con opcion `--all-rows` para leer cada fila).
- Manejo de mensajes ordinarios y conversacion basica, recuperado en la cuarta fase de entrenamiento.
- Integracion con sintesis de voz Kokoro para generar audio MP3.
- Soporte de multiples voces (el autor documenta seis voces en las demostraciones).
- Capacidad de ejecucion en hardware de gama baja mediante llama.cpp con Vulkan.

## Casos de uso

- Accesibilidad web para personas ciegas: el modelo transforma las tablas de datos de un panel financiero o dashboard en una narracion comparativa ("Lime subio un 7 por ciento, mientras que Pearl cayo un 4 por ciento"), que Kokoro lee en voz alta. Es adecuado porque sustituye la lectura fila a fila por una sintesis con sentido.
- Lectura de informes de analitica: dado un JSON de metricas, el modelo genera un resumen hablado de tendencias y extremos, util para revisar KPIs sin pantalla.
- Conversion de documentacion tecnica con tablas a audio: pipelines de accesibilidad que procesan Markdown y producen versiones en audio de manuales y guias.
- Asistentes de voz para entornos con poca visibilidad: integracion en aplicaciones de movilidad o industria donde el operario no puede mirar una pantalla pero necesita consultar datos tabulados.
- Generacion de guiones para podcasts o boletines de datos: el modelo redacta el texto que luego se sintetiza, reduciendo el trabajo manual de convertir cifras en prosa.
- Pruebas de accesibilidad automatizadas: el adaptador puede usarse para generar descripciones alternativas de visualizaciones en procesos de QA de sitios web.
- Despliegue en hardware embebido o de bajo coste: con 1,9 MB de adaptador y ~1.000 MiB en disco por perfil, cabe en dispositivos con GPU integrada o tarjetas antiguas, lo que facilita su uso en kioscos o terminales de accesibilidad.

## Benchmarks y rendimiento

| Sistema | Comprobaciones generales | Relaciones de escucha |
|---|---:|---:|
| Arete base, Q4_K_M | 13/32 | 7/24 |
| BS 0.5 Tiny | 12/32 | — |
| Qwen4 35B | 25/32 | — |
| Muse Ember 1.1 | 27/32 | — |
| TTTS-1.0 adapter | 23/32 | 22/24 |
| TTTS-1.0 compact | 24/32 | 22/24 |
| TTTS-1.0 fast | 25/32 | 21/24 |
| Compact con el lector | 30/32 | — |
| Mismo lector con el modelo apagado | 30/32 | — |

En la evaluacion de entrega, BS-D puntuo 3,41 sobre 4 para el adaptador y 3,29 para el base; el lector solo obtuvo 3,35 y el lector con el modelo 3,36. El autor advierte que son estimaciones de un juez de texto que tambien informo el entrenamiento y que no hubo panel humano de escucha.

Rendimiento en Radeon RX 580 (Vulkan, cuatro hilos de host, flash attention, todas las capas descargadas):

| Perfil | Pesos almacenados | Tokens/s de prompt | Tokens/s generados |
|---|---|---:|---:|
| Compact | Capas feed-forward NVFP4, atencion Q4_0 | 1.032 | 93,4 ± 0,7 |
| Fast | Conversion Q4_0 | 1.099 | 121,4 ± 1,4 |

Cada archivo ocupa aproximadamente 1.001 MiB en disco. Las medias cubren cinco ejecuciones de 256 tokens de prompt o 96 tokens generados. Estas cifras miden solo generacion de texto; Kokoro se ejecuta por separado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los perfiles empaquetados ocupan ~1.001 MiB en disco y el modelo base es de 1,7B, por lo que la inferencia cabe en GPUs con 2-4 GB de VRAM segun cuantizacion.
- GPU recomendadas: el autor valida Radeon RX 580 con Vulkan; por tamano, cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RX 6600) deberia ser suficiente. GPUs de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: si, incluida hardware antiguo con soporte Vulkan.
- Opciones de despliegue: llama.cpp con `llama-server` (documentado), conversion mediante `convert_hf_to_gguf.py`, y PEFT para el adaptador en formato safetensors. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: 93,4 tokens/s (Compact) y 121,4 tokens/s (Fast) en RX 580; 1.032-1.099 tokens/s de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (general) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTTS-1.0 | 946.176 (adaptador) | 4.096 | 23-25/32 | lfm1.0 | Hugging Face |
| Arete base Q4_K_M | 1,7B | no disponible | 13/32 | lfm1.0 | Hugging Face |
| Qwen4 35B | 35B | no disponible | 25/32 | no disponible | no disponible |
| Muse Ember 1.1 | no disponible | no disponible | 27/32 | no disponible | no disponible |

La comparativa es limitada porque los benchmarks son propios del autor y especificos de la tarea de narracion de datos. No se dispone de datos publicos de modelos comparables en esta tarea concreta de accesibilidad.

## Limitaciones y advertencias

- Solo procesa texto en ingles y valores estructurados; para una captura de pantalla hay que aportar los datos subyacentes o una descripcion.
- El lector entiende tablas Markdown y JSON de graficos, metricas y diagramas delimitados; otros formatos no estan soportados.
- Riesgo de alucinacion en la interpretacion de cifras: un lector literal puede acertar en comprobaciones de coincidencia exacta mientras una parafrasis util falla, y viceversa.
- Los benchmarks proceden de un juez de texto que tambien informo el entrenamiento, sin panel humano de escucha; deben tomarse como orientativos.
- Los tests usan ejemplos sinteticos y el conjunto de escucha reutiliza formatos de tarea familiares con valores y nombres distintos, lo que puede inflar los resultados.
- La licencia lfm1.0 de Liquid AI impone restricciones al uso comercial; es necesario revisar los terminos en el enlace oficial antes de desplegar en produccion.
- El modelo base requiere aceptar sus terminos y autenticarse en el Hub para la descarga.
- El rendimiento medido corresponde a una RX 580 con Vulkan; no se documentan cifras en otras plataformas.
- La sintesis de voz Kokoro se ejecuta por separado y requiere instalar `kokoro-onnx==0.6.1` y FFmpeg, ademas de descargar los pesos de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/TTTS-1.0
- Modelo base: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/TTTS-Bench
- Guiones de demostracion: https://huggingface.co/datasets/balllvin/TTTS-Bench/viewer/demos/test
- Notas de entrenamiento: https://huggingface.co/balllvin/TTTS-1.0/blob/main/REPRODUCE.md
- Modelo de revision BS-D 1.0 Flash: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Licencia LFM: https://www.liquid.ai/lfm-license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pesos de Kokoro ONNX: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
