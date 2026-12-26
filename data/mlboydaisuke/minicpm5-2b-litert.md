# mlboydaisuke/MiniCPM5-2B-LiteRT

## Resumen

MiniCPM5-2B-LiteRT es la conversion del modelo MiniCPM5-2B de OpenBMB al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo, realizada por el usuario mlboydaisuke. El modelo base es un transformer denso de 2.5 mil millones de parametros con arquitectura de razonamiento hibrido, 42 capas, 2048 de dimension oculta, GQA 16:2, embeddings sin atar de 130k vocabulario y 131k tokens de contexto nativo, publicado en septiembre de 2026.

El problema que resuelve es el despliegue de un modelo de razonamiento de tamano medio en moviles, portatiles y dispositivos con recursos limitados mediante el runtime LiteRT-LM de Google, sin necesidad de infraestructura de servidor. Se ofrecen dos recetas de cuantizacion: int4 (1.55 GB), optimizada para GPU de movil, Mac e iPhone, y int8 (2.60 GB), adecuada para CPU de escritorio y Android.

Su relevancia radica en que combina un interruptor `enable_thinking` en la plantilla de chat, un canal `thought` declarado y soporte de llamadas a herramientas en el runtime, todo ello con pesos verificados byte a byte tras los reempaquetados de septiembre y octubre de 2026. Las pruebas publicadas muestran 8/8 en una verificacion de cordura y hasta un 91 % en GSM8K con int8 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con razonamiento hibrido (modo directo o con etiquetas think), 42 capas, hidden 2048, GQA 16:2, embeddings sin atar de 130k |
| Parametros totales | 2.5B (dato de la model card; el repo ocupa 12.5 GB en total) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131k tokens nativos |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con embedding int8; int8 dinamico en lineales y embedding con activaciones fp32 declaradas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`): `MiniCPM5-2B_int4.litertlm` (1.55 GB) y `MiniCPM5-2B_int8.litertlm` (2.60 GB) |

## Arquitectura y entrenamiento

El paquete es una conversion de `openbmb/MiniCPM5-2B`, un modelo denso de 2.5B parametros con 42 capas, dimension oculta 2048, atencion con GQA 16:2 y una matriz de embeddings sin atar de 130k entradas. La peculiaridad es su razonamiento hibrido: un mismo checkpoint responde directamente o desarrolla el problema dentro de etiquetas think antes de contestar, controlado por el interruptor `enable_thinking` de la plantilla de chat. Los archivos LiteRT incluyen la plantilla `chat_template.jinja` original sin cambios, un canal `thought` declarado y el interruptor accesible desde el runtime.

No se dispone de detalles sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a LiteRT-LM no modifica pesos, tokenizador ni grafo, segun el autor: los reempaquetados del 21 de septiembre y del 13 de octubre de 2026 solo cambiaron la plantilla y los metadatos. La version int4 aplica cuantizacion blockwise-32 con OCTAV sobre las capas lineales y mantiene el embedding en int8; la int8 usa cuantizacion dinamica sobre lineales y embedding con activaciones fp32 declaradas. Se requiere litert-lm 0.18.0 o superior debido a que la plantilla lee las partes de contenido y el paso de `tools` fallaba en versiones anteriores.

## Capacidades

- Generacion de texto con modo de razonamiento hibrido: respuesta directa o cadena de razonamiento previa en el canal `thought` con etiquetas think, activable mediante `enable_thinking`.
- Razonamiento aritmetico y de sentido comun validado con una prueba de cordura de 8 preguntas y con GSM8K.
- Llamadas a herramientas (`tools`) con analisis de la llamada en litert-lm 0.18.0, una vez aplicado el reempaquetado del 13 de octubre de 2026.
- Conversaciones multi-turno: el autor menciona pruebas de tres turnos con introduccion de nombre y ciudad, pregunta aritmetica y recuperacion de contexto.
- Inferencia on-device en GPU y CPU mediante LiteRT-LM, con delegacion OpenCL completa en Android (1873/1873 nodos) y soporte de Metal e inicializacion en iPhone 17 Pro.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente en movil Android con Snapdragon: el archivo int4 se ejecuta en GPU con delegacion OpenCL completa en prefill y decode, lo que permite un asistente local sin conexion con respuestas directas o con razonamiento corto.
- Aplicacion de iPhone o Mac con GPU Metal: el int4 se inicializa en 5.7 s en GPU y 2.2 s en CPU en un iPhone 17 Pro, adecuado para apps de productividad que necesitan respuestas rapidas sin servidor.
- Razonamiento matematico en escritorio o Android: el archivo int8 alcanza 91 % en GSM8K en CPU, practicamente identico al modelo bf16 (92 %), y cierra sus cadenas de razonamiento en 9 de 10 preguntas con uns presupuesto de 3584 tokens.
- Generacion de codigo y llamadas a herramientas: el reempaquetado habilita pasar `tools` al runtime, por lo que el modelo puede usarse en asistentes que invoquen funciones locales del dispositivo.
- Chat multi-turno con memoria de contexto: los 131k tokens de contexto nativo permiten mantener conversaciones largas o procesar documentos extensos en un dispositivo local.
- Pipelines de razonamiento hibrido con control de coste: el interruptor `enable_thinking` permite decidir por peticion si se activa el modo de razonamiento o se responde directamente, util para equilibrar latencia y precision.
- Prototipado y evaluacion local sin infraestructura: el formato LiteRT-LM permite probar el modelo en portatiles y dispositivos de borde sin dependencias de GPU de centro de datos.

## Benchmarks y rendimiento

Verificacion de cordura (8 preguntas) y GSM8K (primeras 100 preguntas del test, decodificacion voraz, 0-shot con cadena de pensamiento y razonamiento desactivado, maximo 2048 tokens nuevos):

| Configuracion | Verificacion 8 preguntas | GSM8K |
|---|---|---|
| bf16 PyTorch (MPS), plantilla original | 8/8 (6/8 con razonamiento forzado a desactivado) | 92 % |
| int8, CPU | 8/8 | 91 % |
| int4, CPU | 8/8 | 86 % |
| int4, GPU (Metal) | 8/8 | 87 % |

Prueba de modo de razonamiento (10 preguntas GSM8K, razonamiento activado, presupuesto de 3584 tokens):

| Configuracion | Cadenas cerradas | Longitud mediana de cadena |
|---|---|---|
| bf16 | 9/10 | ~3.000 caracteres |
| int8, CPU | 9/10 | ~3.200 caracteres |
| int4, CPU | 0/10 | ~13.700 caracteres (agota presupuesto) |
| int4, GPU Metal (activaciones fp16 por defecto) | 10/10 | ~8.000 caracteres |

Otras mediciones publicadas: en iPhone 17 Pro, int4 obtiene 7/8 en GPU Metal (inicializacion 5.7 s) y 7/8 en CPU (inicializacion 2.2 s), con el fallo en la pregunta de rima del prompt compuesto, el mismo comportamiento que el modelo bf16 sin razonamiento. En Galaxy S26 (Snapdragon SM8850, Adreno) ambos archivos generan correctamente en GPU y CPU.

## Requisitos de hardware

- VRAM/RAM de inferencia: archivo int4 de 1.55 GB y archivo int8 de 2.60 GB; el autor senala que la seccion principal de pesos del int8 ocupa 2.33 GB.
- gpu recomendadas: GPU Metal de Apple (M4 Max probado), Adreno (Snapdragon SM8850 probado) y GPU de iPhone 17 Pro con Metal. No hay recomendaciones publicadas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo y movil: si; el int4 esta pensado para GPU de Mac, movil y CPU de iPhone, y el int8 para CPU de escritorio y Android.
- Restriccion relevante: el int8 supera el limite de mmap de seccion unica de apps iOS con titulos por defecto, por lo que es para escritorio o Android.
- Opciones de despliegue: runtime LiteRT-LM (version 0.18.0 o superior), con backend CPU (XNNPACK/delegacion), GPU Metal y GPU OpenCL; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado datos de throughput; si se conocen tiempos de inicializacion en iPhone 17 Pro (GPU Metal 5.7 s, CPU 2.2 s). El autor indica que el int4 es el archivo con decodificacion GPU mas rapida en todas las plataformas medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| MiniCPM5-2B-LiteRT (int4) | 2.5B | 131k | LiteRT-LM, 1.55 GB | Apache 2.0 | Disponible |
| MiniCPM5-2B-LiteRT (int8) | 2.5B | 131k | LiteRT-LM, 2.60 GB | Apache 2.0 | Disponible |
| openbmb/MiniCPM5-2B (bf16) | 2.5B | 131k | PyTorch safetensors | No indicada en esta ficha | Modelo base |
| Alternativas de 2-3B on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada, mas alla del propio modelo base bf16. La comparativa relevante es la degradacion por cuantizacion: int8 mantiene un 91 % en GSM8K frente al 92 % del bf16, mientras que int4 baja al 86 % y pierde el cierre de cadenas de razonamiento en CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no se aportan evaluaciones especificas de tasa de alucinacion; al ser un modelo de 2.5B, produce errores plausibles en tareas fuera de su conocimiento.
- Cuantizacion int4: pierde unos cinco puntos en GSM8K y, en modo de razonamiento activado con presupuesto de 3584 tokens, no cierra ninguna cadena en CPU (0/10); la respuesta suele estar dentro del texto de pensamiento pero no se emite. El cierre 10/10 observado en GPU Metal se atribuye a redondeo fp16, no a una propiedad fiable.
- Modo sin razonamiento: el bf16 obtiene 6/8 en la comprobacion de cordura con el razonamiento forzado a desactivado, lo que debe tenerse en cuenta al interpretar resultados sin cadena de pensamiento.
- Dependencia de version: se exige litert-lm 0.18.0 o superior; en 0.17.x el turno del usuario se renderizaba vacio y las versiones previas al reempaquetado fallaban al pasar `tools`.
- Compatibilidad de plataforma: el archivo int8 no cabe en apps iOS con titulos por defecto por el limite de mmap de seccion unica (2.33 GB de pesos).
- Licencia: Apache 2.0 permite uso comercial atribuyendo al proyecto original y al autor de la conversion; consultar los avisos legales de MiniCPM5-2B y de LiteRT-LM.
- Idioma: los idiomas soportados no estan documentados, por lo que no se puede garantizar calidad en castellano sin evaluacion propia.
- Entrenamiento y datos: no se publican detalles del dataset, tokens de entrenamiento ni tecnicas de alineacion del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT
- Archivo int4 (1.55 GB): https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT/blob/main/MiniCPM5-2B_int4.litertlm
- Archivo int8 (2.60 GB): https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT/blob/main/MiniCPM5-2B_int8.litertlm
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Runtime LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/litert-lm
