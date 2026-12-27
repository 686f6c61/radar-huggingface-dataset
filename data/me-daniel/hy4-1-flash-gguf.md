# Me-Daniel/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash-GGUF es la distribucion cuantizada en formato GGUF del modelo Tencent Hy4.1-flash, un modelo multimodal de arquitectura Mixture of Experts (MoE) con 218.938.353.741 parametros totales, de los cuales se activan aproximadamente 12.000 millones por token. Lo publica el usuario Me-Daniel en Hugging Face el 24 de diciembre de 2026 y esta optimizado para ejecutarse en equipos con 64 GB de memoria o mas mediante llama.cpp. El modelo base entiende texto e imagenes, razona antes de responder (con opcion de desactivar el razonamiento para respuestas rapidas) y esta orientado a tareas cotidianas de documento, hoja de calculo, codigo y uso de herramientas como agente.

El repositorio ofrece cinco variantes de cuantizacion (49G, 51G, 64.5G, 72G y 86G), de modo que la misma familia de modelos puede desplegarse en un Mac de 64 GB, un DGX Spark, o un PC con GPU de 16 a 24 GB de VRAM y 48 a 64 GB de RAM. La variante 49G, de unos 87 GB de descarga, alcanza puntuaciones de pruebas similares a la version de 8 bits (166 GB) segun el autor. Cada archivo incluye, ademas, una tabla de consulta (denominada Engram en la model card) de 36 GB que reside en el SSD y que llama.cpp lee de forma automatica.

Su relevancia actual radica en que demuestra que un modelo MoE de mas de 200.000 millones de parametros puede ejecutarse en hardware de consumo gracias a la activacion dispersa de expertos, el respaldo parcial en RAM del sistema y tecnicas de cuantizacion con imatrix. El autor reporta un rendimiento de 12 a 17 tokens por segundo en generacion sobre una RTX 3090 de 24 GB con el resto del modelo en RAM del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (texto e imagen); el autor denomina Engram a la tabla de conocimiento del modelo |
| Parametros totales | 218.938.353.741 (~220B) |
| Parametros activos | ~12B por token (indicado en la model card) |
| Longitud de contexto | 64K recomendado; el autor probo hasta 128K con la variante 49G (55.1 GB en tarjeta NVIDIA) |
| Tipos de cuantizacion | GGUF en cinco variantes: 49G, 51G, 64.5G, 72G y 86G; cuantizacion calculada con imatrix; KV cache en q8_0 (`-ctk q8_0 -ctv q8_0`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | tencent-hy-license (licencia propia de Tencent, etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (compatible con llama.cpp, version b13681 o superior y apps derivadas como LM Studio) |

Otros datos del repositorio: tamano total de 362.2 GB, 13.284 descargas, 1 like, pipeline image-text-to-text, compatible con endpoints, region US.

## Arquitectura y entrenamiento

Hy4.1-flash es un transformer con arquitectura Mixture of Experts de 220.000 millones de parametros totales, de los cuales solo unos 12.000 millones se activan por token. Esta dispersion es la que permite ejecutar el modelo parcialmente en RAM del sistema cuando la VRAM es insuficiente, repartiendo capas entre GPU y memoria de host. La model card menciona una "tabla de conocimiento" del modelo, llamada Engram, que ocupa 36 GB en SSD y que llama.cpp consulta automaticamente durante la inferencia; no se detalla en la informacion disponible si se trata de un modulo de memoria externa o de una tabla de embeddings dispersos.

El modelo es multimodal de entrada (texto e imagen) y admite modo de razonamiento ("thinking"), activable o desactivable mediante la opcion `reasoning_effort: "no_think"` del chat template, aplicable a traves de `--chat-template-kwargs`. Tambien da soporte a tool calling, segun las etiquetas del repositorio. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion.

La cuantizacion emplea imatrix (importance matrix de llama.cpp) para calcular los niveles de cuantizacion, y permite ademas almacenar la cache KV en 8 bits (`-ctk q8_0 -ctv q8_0`), lo que segun el autor ahorra unos 0.65 GB con contexto de 64K sin perdidas medibles en sus pruebas (misma puntuacion de matematicas, 58 de 60, y misma velocidad en tarjeta NVIDIA). La opcion `--no-mmproj` desactiva el encoder de imagenes para reducir memoria (1,4 GB menos en pruebas con NVIDIA), y `--no-mmproj-offload` mantiene el lector de imagenes fuera de la memoria de la GPU.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de conversaciones multi-turno.
- Comprension de imagenes (pipeline image-text-to-text); el proyector multimodal se puede descargar o desactivar segun recursos.
- Modo de razonamiento explicito ("thinking") que el modelo ejecuta antes de responder, desactivable para respuestas rapidas.
- Soporte de tool calling / llamada a funciones, segun etiquetas del repositorio; el autor solo ha probado llamadas individuales, no cadenas largas de agente.
- Tareas de documentos, presentaciones y hojas de calculo, paginas web y codigo, segun la descripcion del modelo base.
- Capacidades de matematicas y resolucion de instrucciones medidas en las pruebas del autor (ver seccion de benchmarks).
- Contexto largo de hasta 64K tokens recomendados (128K probado en la variante 49G con tarjeta NVIDIA).

## Casos de uso

- Procesamiento de documentos y hojas de calculo: el modelo base esta disenado para trabajar con documentos, presentaciones y hojas de calculo; con 64K de contexto puede analizar informes extensos y extraer datos estructurados en local sin enviar informacion a la nube.
- Agente con herramientas en local: las etiquetas y la model card confirman soporte de tool calling; en un entorno llama.cpp con `--jinja` se puede conectar a APIs locales para automatizar consultas o ediciones, aunque el autor advierte de que solo se probaron llamadas individuales.
- Asistente multimodal sobre imagenes: el pipeline image-text-to-text permite describir capturas, diagramas o documentacion escaneada usando `llama-server`; con `--no-mmproj` puede prescindirse de imagenes para ahorrar memoria.
- Generacion y revision de codigo con contexto largo: 64K tokens permiten cargar varios archivos o un repositorio pequeno en un solo prompt; la cuantizacion 51G rinde 12-17 tokens/s de generacion en una RTX 3090, suficiente para asistencia interactiva.
- Razonamiento matematico controlado: el modo thinking obtiene segun el autor 96.5% en tareas de matematicas resueltas sobre 200 pruebas con la variante 49G; desactivable con `reasoning_effort: "no_think"` cuando se prioriza latencia.
- Despliegue en Mac de 64-128 GB o DGX Spark: el autor proporciona una tabla de ajuste de memoria por maquina (49G en Mac 64 GB necesita 53.2 GB de memoria con 64K de contexto e imagenes), lo que hace viable la inferencia local de un MoE de 220B sin servidor dedicado.
- Servidor de chat local: `llama-server -hf Me-Daniel/Hy4.1-flash-GGUF:49G` expone una interfaz web en el puerto 9931 y un endpoint compatible con la API de OpenAI, integrable en pipelines internos.

## Benchmarks y rendimiento

Segun las pruebas del autor en la model card (tareas resueltas sobre 200), comparando el archivo de 49 GB con la version de 8 bits de 166 GB:

| Prueba | 49G | 8-bit (166 GB) |
|---|---|---|
| Matematicas con razonamiento | 96.5% | 97.0% |
| Llamadas a herramientas con razonamiento | 82.0% | 85.0% |
| Instrucciones sin razonamiento | 82.0% | 83.5% |

El autor advierte de que diferencias de hasta unos 5 puntos puede atribuirse al azar. En la prueba corta con KV cache q8_0 en una tarjeta NVIDIA, la puntuacion de matematicas fue la misma (58 de 60).

Rendimiento del archivo 51G en una RTX 3090 con 62 GB de RAM del sistema:

| Configuracion | Lectura (tokens/s) | Lectura con `-b 2048 -ub 2048` | Generacion (tokens/s) |
|---|---|---|---|
| 16 hilos, 62 GB RAM | 193 | 383 | 16-17 |
| 16 hilos, ~48 GB RAM disponibles | 166 | no disponible | 16.5 |
| 8 nucleos, ~48 GB RAM disponibles | 164 | 367 | 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: repositorio completo de 362.2 GB, con archivos individuales de descarga de 87 GB (49G), 88 GB (51G), 102 GB (64.5G), 109 GB (72G) y 124 GB (86G).
- Tabla Engram: 36 GB en SSD, leida automaticamente por llama.cpp; cada archivo incluye esa porcion de 36 GB.
- Memoria estimada con 64K de contexto e imagenes (tarjeta y RAM sumadas): 53.2 GB para 49G, 55 GB para 51G, 68 GB para 64.5G, 75.5 GB para 72G y 90.1 GB para 86G, segun mediciones del autor en NVIDIA con Linux.
- Mac de 64 GB: 49G encaja con 53.2 GB necesarios frente a 55.7 GB disponibles en macOS 26; en versiones anteriores de macOS hay que ejecutar `sudo sysctl iogpu.wired_limit_mb=54272` tras cada reinicio.
- DGX Spark de 64 GB: 49G es ajustado (51 a 58 GB utilizables segun el autor); como alternativa, `-c 32768 --no-mmproj` reduce a unos 51 GB.
- PC con GPU: 24 GB de VRAM y 48 GB de RAM para 51G; 16 GB de VRAM y 64 GB de RAM para 64.5G (ajustado); 24 GB de VRAM y 64 GB de RAM para 72G; una tarjeta de 48 GB con 32 GB de RAM tambien ejecuta 51G segun los calculos del autor.
- GPU de consumo: si cabe en RTX 3090 de 24 GB combinada con RAM del sistema; no hay datos para GPUs de menor VRAM en la informacion disponible.
- Despliegue: llama.cpp version b13681 o superior y aplicaciones derivadas como LM Studio; el comando de referencia es `llama-server -hf Me-Daniel/Hy4.1-flash-GGUF:49G -c 65536 -ctk q8_0 -ctv q8_0 --jinja --temp 0.9 --top-p 1.0`.
- Latencia y throughput conocidos: 12 a 17 tokens/s de generacion y 164 a 193 tokens/s de lectura (383 tokens/s con `-b 2048 -ub 2048`) en RTX 3090 con el resto del modelo en RAM del servidor; en un PC domestico con RAM mas lenta el autor espera menos rendimiento.
- No hay pruebas de velocidad en Metal (Mac) ni en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Multimodal | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|---|
| Hy4.1-flash-GGUF (49G-86G) | ~220B | ~12B | 64K (128K probado) | Si (texto e imagen) | tencent-hy-license | 96.5% matematicas, 82.0% tool calls, 82.0% instrucciones (49G, pruebas del autor) |
| Hy4.1-flash 8-bit (referencia del autor) | ~220B | ~12B | 64K | Si | tencent-hy-license | 97.0% matematicas, 85.0% tool calls, 83.5% instrucciones |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada mas alla de la propia version de 8 bits del modelo base.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Pruebas de herramienta limitadas: el autor probo llamadas individuales, no ejecuciones largas de agente; no conviene asumir fiabilidad en cadenas multi-paso extensas.
- Sin pruebas de velocidad en Metal (Mac) ni DGX Spark; los numeros de memoria provienen de tarjetas NVIDIA y pueden variar en otros sistemas.
- Ajuste de memoria muy estrecho en varios escenarios: 51G en Mac de 64 GB deja solo ~1 GB libre; 49G con 128K de contexto (55.1 GB) no se recomienda en Mac de 64 GB; en DGX Spark de 64 GB hay que reducir contexto o desactivar el proyector multimodal.
- La tabla Engram exige 36 GB en SSD; sin ese espacio o con almacenamiento lento el modelo no funcionara correctamente.
- Licencia tencent-hy-license: es una licencia propia etiquetada como "other"; hay que revisar sus terminos antes de uso comercial o redistribucion, especialmente los derivados del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es de tipo conversacional con modo de razonamiento, por lo que conviene validar salidas en tareas criticas.
- Las pruebas del autor se basan en 200 tareas y diferencias de hasta ~5 puntos pueden deberse al azar; no hay resultados en benchmarks estandar publicos.
- El razonamiento activado aumenta la latencia y el consumo de tokens; debe desactivarse explicitamente (`reasoning_effort: "no_think"`) si se busca respuesta rapida.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Hy4.1-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- llama.cpp (requerido, version b13681 o superior): https://github.com/ggml-org/llama.cpp/releases
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/Me-Daniel/Hy4.1-flash-GGUF/blob/main/LICENSE
