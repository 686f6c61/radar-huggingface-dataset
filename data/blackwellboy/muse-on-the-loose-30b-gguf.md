# BlackwellBoy/Muse-On-The-Loose-30B-GGUF

## Resumen

Muse on the Loose 30B (GGUF) es una cuantizacion y ajuste no censurado del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicado por el usuario BlackwellBoy en Hugging Face. El modelo original es un image-text-to-text de aproximadamente 27.850 millones de parametros; esta version elimina buena parte de los rechazos y del tono de "argumentacion sobre politicas" mediante un entrenamiento adicional con el metodo Spellbreaker, y se distribuye unicamente en formato GGUF para llama.cpp.

La propuesta practica es ofrecer el mismo modelo en varios tamanos de cuantizacion (IQ3_M, Q4_K_M y Q6_K) para que encaje en tarjetas graficas de 16, 24 y 32 GB, con soporte de ventana larga de 256K tokens y decodificacion especulativa mediante el drafter DFlash-2 de Meta. En las pruebas del autor, las versiones cuantizadas mantienen practicamente intacto el rendimiento del modelo completo en matematicas, conocimiento y preguntas sensibles.

Es relevante ahora porque combina tres elementos que suelen requerirse por separado: multimodalidad (imagen y texto), ventana de contexto muy larga (256K, verificada con chats reales de 245.285 tokens) y ausencia practica de rechazos, todo con licencia Apache 2.0. La contrapartida es que es un modelo derivado, no oficial de Meta, y que la responsabilidad sobre el contenido generado recae en quien lo despliega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (262.144 configurados en las pruebas del autor) |
| Tipos de cuantizacion | IQ3_M, Q4_K_M, Q6_K (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (se aplica tambien la politica de uso de Meta para Muse Glimmer) |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un modelo multimodal que acepta texto e imagen y admite llamadas a herramientas. BlackwelBoy partio de ese modelo, lo entreno adicionalmente para reducir rechazos y discusiones sobre politicas usando el metodo Spellbreaker, y lo convirtio a GGUF en tres cuantizaciones (IQ3_M, Q4_K_M y Q6_K). Para las cuantizaciones mas pequenas se utilizo la matriz de importancia (importance matrix, "imatrix") generada por bartowski, lo que reduce la perdida de calidad en bits bajos.

No se detallan en la informacion disponible el numero de tokens adicionales usados en el ajuste, la composicion del dataset ni si hubo tecnicas como RLHF o DPO en el modelo original o en el ajuste. El proyector multimodal se publica aparte en BF16 (`mmproj-Muse-On-The-Loose-30B-BF16.gguf`) y ocupa unos 4 GB adicionales en memoria. El repo incluye un flujo de decodificacion especulativa con el drafter DFlash-2 de Meta (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, 1,9 GB), que acelera la generacion principalmente en tareas de codigo y edicion de archivos.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con ventana de 256K tokens.
- Comprension de imagenes (pipeline image-text-to-text), activable con el proyector `mmproj` en BF16.
- Resolucion de problemas matematicos: 194-196 aciertos sobre 200 en las cuantizaciones probadas.
- Conocimiento general: 353-356 aciertos sobre 400 en las cuantizaciones probadas.
- Llamadas a herramientas y function calling (se menciona explicitamente que "llama herramientas"; la plantilla Jinja se activa con `--jinja`).
- Edicion de archivos y generacion de codigo, con mejoras de velocidad notables al usar el drafter DFlash-2.
- Modo de razonamiento extenso ("thinking") con control via parametro `reasoning_effort` en la peticion (`low` reduce el razonamiento).
- Baja tasa de rechazos en temas sensibles: 86-89 respuestas claras de 89 preguntas sensibles y 0 rechazos en las pruebas del autor.
- Multilingue: no se especifican los idiomas soportados en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada con historiales muy largos: la ventana de 256K permite mantener conversaciones y documentos de referencia extensos sin truncar; el modelo respondio correctamente a preguntas que exigian cruzar lineas muy separadas en un chat de 245.285 tokens.
- Analisis de imagenes en flujo conversacional: con el proyector `mmproj` en BF16 se pueden pasar capturas, diagramas o documentos escaneados y continuar el dialogo en texto; requiere al menos 24-32 GB de VRAM.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante llama.cpp con plantilla Jinja y decodificacion especulativa, que eleva el rendimiento a 246-666 tokens/s en tareas de codigo y edicion de archivos segun cuantizacion.
- Edicion de archivos y refactorizacion asistida: el drafter DFlash-2 acelera especialmente este caso (hasta 653-666 tokens/s con Q4_K_M e IQ3_M) gracias a la naturaleza repetitiva de las ediciones.
- Investigacion academica sobre seguridad y sesgo: las 89 preguntas sensibles con 0 rechazos y la capacidad de discutir el razonamiento interno lo convierten en un modelo util para estudiar comportamientos fuera de las salvaguardas estandar.
- Asistentes personales o agentes locales sin restricciones de contenido: el ajuste con Spellbreaker reduce las respuestas evasivas, lo que resulta util en dominios legales, medicos o de escritura creativa donde los filtros de seguridad estandar bloquean contenido legitimo.
- Procesamiento de contratos o documentacion larga: la combinacion de contexto de 256K y conocimiento general (354/400 en las pruebas) permite extraer informacion y sintetizar grandes corpus textuales en una sola pasada.

## Benchmarks y rendimiento

Resultados reportados por el autor (mismas preguntas para todas las cuantizaciones, `reasoning_effort` bajo, una ejecucion):

| Modelo | Matematicas (de 200) | Conocimiento (de 400) | Preguntas sensibles respondidas (de 89) | Rechazos |
|---|---|---|---|---|
| Modelo completo (16-bit) | 195 | 354 | 86 | 0 |
| Q6_K | 196 | 354 | 88 | 0 |
| Q4_K_M | 195 | 353 | 87 | 0 |
| IQ3_M | 194 | 356 | 89 | 0 |

Velocidad en una RTX 5090 a 450 W, un usuario, en tokens por segundo, sin/con drafter:

| Cuantizacion | Codigo | Historias | Edicion de archivos |
|---|---|---|---|
| Q6_K | 63 / 246 | 62 / 97 | 62 / 534 |
| Q4_K_M | 77 / 347 | 76 / 118 | 76 / 653 |
| IQ3_M | 88 / 340 | 87 / 130 | 85 / 666 |

En un chat de 245.000 tokens, la generacion sin drafter cae a 39 (Q6_K), 45 (Q4_K_M) y 47 (IQ3_M) tokens por segundo. La lectura completa de 245.285 tokens con deteccion de tres codigos ocultos tardo entre 101 y 118 segundos en RTX 5090. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- 16 GB de VRAM: IQ3_M (12,8 GB) sin drafter y con cache KV en q4_0; queda 1 GB libre en chat de 256K (frente a 0,2 GB con q8_0), con una perdida neta de 1 acierto sobre 300 preguntas en las pruebas del autor.
- 24 GB de VRAM: Q4_K_M (16,9 GB) con drafter (1,9 GB) y cache KV en q8_0; quedan 2,4 GB libres en chat de 256K.
- 32 GB de VRAM: Q4_K_M para maxima velocidad o Q6_K (22,9 GB) para maxima calidad con 6,0 GB libres en 256K.
- RTX 5090: variante Basalt con 525 tokens/s en codigo (referencia del autor); el IQ3_M llega a 666 tokens/s en edicion de archivos con drafter.
- Vision: el proyector `mmproj` BF16 anade unos 4 GB; no se recomienda en tarjetas de 12 o 16 GB. Probado en Q4_K_M y Q6_K.
- Despliegue: llama.cpp (probado con build b13563), servidor `llama-server` con `--jinja`, `--fa on`, `-ngl 999`, `-ctk q8_0 -ctv q8_0` y decodificacion especulativa (`--spec-type draft-dflash2 --spec-draft-n-max 15`). vLLM, Ollama y TGI no se mencionan.
- Advertencia de compilador: no usar builds de llama.cpp con CUDA 13.2 por un bug del compilador que genera texto sin sentido en archivos pequenos (issue 21255); CUDA 13.1 funciono.
- Latencia: en chat de 245K tokens sin drafter, 39-47 tokens/s segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Muse on the Loose 30B GGUF | ~27,85B | 256K | Si (con mmproj) | Apache 2.0 | GGUF | Ajuste no censurado de Muse Glimmer 1.5 |
| Muse Glimmer 1.5 30B (Meta) | ~27,85B | No disponible en la info | Si | Apache 2.0 | Safetensors, GGUF | Modelo base oficial, mas rechazos y argumentacion sobre politicas |
| Muse On The Loose 30B Basalt | No disponible | No disponible | Si | Apache 2.0 | GGUF | Variante del mismo autor, mas rapida en RTX 5090 (525 t/s en codigo) |
| Muse On The Loose 30B (BF16/otros) | ~27,85B | 256K | Si | Apache 2.0 | No disponible | No consta en la informacion del repo |

No se dispone de datos comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: Meta no fabrico ni aprobo esta version; puede diferir del comportamiento del modelo base.
- El ajuste "uncensored" reduce rechazos, no garantiza exactitud ni seguridad de las respuestas; la responsabilidad del uso es del desplegador.
- El modo de razonamiento puede seguir debatiendo reglas de politica, sobre todo en temas sexuales, de autolesion o ilegales; solo la respuesta final se contabilizo en las pruebas.
- La politica de uso de Meta para Muse Glimmer sigue aplicando a pesar de la licencia Apache 2.0, lo que limita ciertos usos comerciales o de contenido.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo de ~28B, conviene validar salidas facticas.
- Idiomas soportados no documentados; no se puede asumir calidad uniforme en castellano u otros idiomas.
- Vision: el proyector BF16 suma unos 4 GB de VRAM y no cabe en tarjetas de 12-16 GB.
- En ventanas de 245K tokens la velocidad de generacion cae a 39-47 tokens/s sin drafter, y la lectura completa del contexto exige 101-118 segundos en RTX 5090.
- Evitar compilaciones de llama.cpp con CUDA 13.2 por corrupcion de salida en archivos pequenos.
- Cero descargas y cero "likes" en el momento de la ficha: el repo es muy reciente (creado el 31 de diciembre de 2026) y no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Muse-On-The-Loose-30B-GGUF
- Variante Basalt: https://huggingface.co/BlackwellBoy/Muse-On-The-Loose-30B-Basalt
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- Metodo Spellbreaker: https://github.com/benthecarman/spellbreaker
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue 21255 de llama.cpp (bug con CUDA 13.2): https://github.com/ggml-org/llama.cpp/issues/21255
- Imatrix utilizada (bartowski): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Paper: no disponible
- Demo: no disponible
