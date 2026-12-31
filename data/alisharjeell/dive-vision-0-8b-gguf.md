# alisharjeell/dive-vision-0.8b-gguf

## Resumen

Dive-Vision-0.8B v2.5 es un modelo de visión-lenguaje (VLM) de 0,75 mil millones de parámetros orientado a «computer use» y grounding de interfaces gráficas (GUI grounding), publicado por el usuario AliSharjeell. Deriva de una cadena de modelos base que incluye Qwen/Qwen3.5-0.8B, OmniJev/OneJev-0.8B y AliSharjeell/Dive-Vision-0.8B, y está pensado para el agente de escritorio offline BUA Dive, donde actúa como motor de reflexión visual y de control de ratón y teclado.

El repositorio distribuye exclusivamente pesos cuantizados en formato GGUF mediante `llama-imatrix` (Q4_K_M y Q5_K_M), junto con un proyector multimodal (`mmproj`) Q8_0 afinado y una gramática GBNF que fuerza la sintaxis de comandos RIL. El paquete por defecto ocupa unos 620 MiB (Q4_K_M + mmproj Q8_0 + GBNF), lo que permite ejecutarlo en CPU, en iGPU Vulkan o en GPUs de consumo con un `llama.cpp` que soporte `qwen3_5` y multimodal (`mtmd`).

Su relevancia actual radica en que demuestra que un modelo sub-1B puede alcanzar un 90,67 % zero-shot en ScreenSpot (escritorio y web) con el ViT descongelado y 768 tokens de visión, cubriendo además modos de observación continua de pantalla (`LIVE EYES`) y flujo de vídeo de dos fotogramas, todo con licencia Apache 2.0 y ejecución local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basado en Qwen3.5 (base Qwen/Qwen3.5-0.8B) con codificador ViT descongelado y merger multimodal; cuantizado a GGUF para `llama.cpp` |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `--ctx-size 6144` |
| Tipos de cuantizacion | Q4_K_M (imatrix, 509,9 MiB), Q5_K_M (imatrix, 553,9 MiB); proyector multimodal mmproj en Q8_0 (110,6 MiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`dive-vision-0.8b-Q4_K_M.gguf`, `dive-vision-0.8b-Q5_K_M.gguf`, `dive-vision-0.8b.mmproj-Q8_0.gguf`) y gramatica GBNF (`dive_vision_ril.gbnf`) |

## Arquitectura y entrenamiento

El modelo es un VLM construido sobre la familia Qwen3.5-0.8B al que se ha añadido un codificador visual ViT y un módulo merger que proyecta los tokens de imagen al espacio del modelo de lenguaje. La version v2.5 es un reentrenamiento completo en BF16 sobre A100 con el ViT descongelado, lo que supone una mejora de 25,6 puntos porcentuales en grounding de fotograma completo y reduce el error L2 a casi la mitad (0,2757 a 0,1439). El rango de tokens de visión es configurable entre 64 y 768 (`--image-min-tokens 64`, `--image-max-tokens 768`), con parches temporales nativos (`temporal_patch_size=2`) para el modo de flujo de vídeo de dos fotogramas.

La cuantizacion se realizo con `llama-imatrix` usando 64 fragmentos de calibracion de dominio que cubren prompts DOM RIL, OneJev y Live Eyes, con el objetivo de proteger los delimitadores de sintaxis RIL (`!`, `»`) y los tokens de coordenadas. El modelo se presenta como un sistema unificado de cinco modos: grounding visual, Live Eyes, reflexion RIL sin imagen, flujo temporal y zoom con recorte. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y grounding visual de interfaz en coordenadas normalizadas 0..1000 (`click`, `dbl`, `rclick`, `annotate`, `type`, `key`, `scroll`, `open`, `app`, `switch`, `confirm`, `wait_speech`, `noop`, `stop`, `escalate`, `done`).
- Grounding de interfaz gráfica (GUI grounding) zero-shot en escritorio y web, con 90,67 % en ScreenSpot y 84,00 % en metrica estricta de bounding box.
- Modo `onejev`: juicio de bloqueos visuales y apartes de voz, con 100,00 % de acierto reportado.
- Modo `dom_ril`: reflexion mediante arbol de accesibilidad (UIA/AT-SPI) sin imagen, con 96,25 %.
- Modo `live_eyes`: observacion continua de escena en una linea `VIEW | VISIBLE | STATE` de hasta 35 palabras, con 92,50 %.
- Flujo de movimiento en vivo con dos fotogramas (`stream_ril`), con 85,62 % y 100 % de sintaxis valida usando la gramatica GBNF.
- Precision foveada en segunda etapa mediante recorte 1:1 nativo a 448×448 (`vision_ril_crop`), con 75,62 %.
- Modo sin razonamiento (peticiones zero-think con etiquetas think vacias) para latencia minima.
- Control de agentes de escritorio de varios pasos mediante comandos RIL acotados por gramatica.

## Casos de uso

- Automatizacion de escritorio local: un agente envia capturas de pantalla al modelo y recibe comandos `click!x,y` o `type!` para operar aplicaciones sin conexion, con 620 MiB de peso total.
- Atencion de accesibilidad mediante arbol de accesibilidad: el modo `dom_ril` permite actuar sobre UIA/AT-SPI sin coste de procesamiento de imagen, util en equipos sin GPU.
- Agentes GUIs en produccion con validacion de salida: la gramatica `dive_vision_ril.gbnf` garantiza el 100 % de sintaxis RIL valida, lo que simplifica el parseo en pipelines de automatizacion.
- Monitorizacion continua de pantalla: el modo `LIVE EYES` genera una descripcion estructurada por fotograma para detectar modelos, popups o estados de carga en tareas de QA visual.
- Automatizacion de pruebas end-to-end: el flujo de dos fotogramas (`stream_ril`) permite validar animaciones o transiciones junto a la accion posterior.
- Asistencia en tiempo real por voz y pantalla: el modo `onejev` filtra bloqueos visuales en interacciones con voz combinando evidencia visual y transcrita.
- Edicion asistida por regiones: el recorte 1:1 a 448×448 (`vision_ril_crop`) se usaría para localizar elementos pequeños en paneles densos en una segunda pasada.
- Prototipado de agentes offline en portatiles: la ejecucion con `-ngl 0` en CPU permite desplegar el modelo en equipos sin GPU dentro de aplicaciones de escritorio.

## Benchmarks y rendimiento

Datos publicados en `vision_metrics.json` del repositorio (comparativa v1 frente a v2.5):

| Benchmark / Modo | n | v1 (0356c51e) | v2.5 (08b515f8) | Observaciones |
|---|---:|---:|---:|---|
| Zero-shot ScreenSpot (escritorio + web) | 150 | — | 90,67 % (84,00 % estricto, L2 0,0654) | ViT descongelado, 768 tokens de vision |
| OneJev (juez de bloqueo visual + aparte de voz) | 160 | 99,38 % | 100,00 % | Calibrado con `n_probs` de un token |
| DOM RIL (reflexion UIA/AT-SPI sin imagen) | 160 | 99,38 % | 96,25 % | 100 % sintaxis con `dive_vision_ril.gbnf` |
| Live Eyes (observador continuo de escena) | 160 | — | 92,50 % (93,13 % de esquema) | Modo nuevo `VIEW \| VISIBLE \| STATE` |
| Stream RIL (flujo de movimiento de 2 fotogramas) | 160 | 92,50 % | 85,62 % (100 % sintaxis) | `temporal_patch_size=2` nativo |
| Vision RIL Crop (zoom 1:1 a 448×448) | 160 | — | 75,62 % (74,38 % estricto, L2 0,0902) | Precision foveada en etapa 2 |
| Vision RIL (fotograma completo 896 px multidata) | 160 | 38,12 % (L2 0,2757) | 63,75 % (58,13 % estricto, L2 0,1439) | +25,63 pp y L2 1,9× menor |

No se han publicado en la informacion disponible resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) ni comparaciones frente a modelos de terceros.

## Requisitos de hardware

- VRAM estimada: el paquete Q4_K_M (509,9 MiB) mas el mmproj Q8_0 (110,6 MiB) ocupan unos 620 MiB en disco; con KV cache y pesos cargados en memoria, la inferencia completa cabe en GPUs con menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, Vulkan o Apple Metal permite offload completo (`-ngl 99`); la model card menciona iGPU Vulkan, Apple Metal y CUDA, ademas de ejecucion en CPU con `-ngl 0`.
- Cabe en GPU de consumo: si, incluidas GTX 16xx/RTX 20xx y superiores, iGPU con Vulkan y Apple silicon; tambien es viable en CPU.
- Opciones de despliegue: `llama-server` y `llama.cpp` con soporte `qwen3_5` + multimodal `mtmd`; no se documenta soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Configuracion recomendada de ejemplo: `--image-min-tokens 64 --image-max-tokens 768 --ctx-size 6144 --parallel 1 -fa on`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que el modo es «ultra-fast» con 24 tokens generados por peticion en el ejemplo RIL.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. A modo orientativo, se listan alternativas de tamano y proposito cercanos, con los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Relacion con Dive-Vision |
|---|---|---:|---|---|---|
| Dive-Vision-0.8B v2.5 (este) | 0,752 B | No disponible (ejemplo a 6144) | Apache 2.0 | GGUF + mmproj | — |
| Qwen/Qwen3.5-0.8B (base) | No disponible | No disponible | No disponible en la info | No disponible | Modelo base del que deriva |
| OmniJev/OneJev-0.8B (base) | No disponible | No disponible | No disponible en la info | No disponible | Modelo base usado en el calibrado |
| AliSharjeell/Dive-Vision-0.8B (v1/v2.5 BF16) | 0,752 B | No disponible | No disponible en la info | Safetensors (BF16) | Version no cuantizada del mismo modelo, con benchmark v1 inferior |

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Contexto: no se publica la longitud de contexto del modelo; el ejemplo de servidor usa 6144 tokens, por lo que ventanas mayores no estan garantizadas.
- Especializacion estrecha: es un modelo de grounding y comandos RIL, no un asistente general; no se tiene evidencia de razonamiento libre, matematicas o codigo.
- Riesgo de alucinacion en coordenadas: el grounding devuelve coordenadas enteras 0..1000, que pueden ser erroneas en interfaces fuera de dominio; conviene validar las acciones antes de ejecutarlas.
- Sintaxis: aunque la gramatica GBNF fuerza el 100 % de sintaxis valida, la semantica del comando puede ser incorrecta y no queda garantizada.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y los modelos intermedios pueden tener condiciones adicionales no reflejadas en esta ficha; conviene verificarlas en los repositorios originales.
- Requisito de build especifico: se necesita un `llama.cpp` con soporte `qwen3_5` + `mtmd`; versiones sin esa combinacion no cargaran el modelo o el proyector.
- Cadena de modelos base: la trazabilidad pasa por tres repositorios (Qwen/Qwen3.5-0.8B, OmniJev/OneJev-0.8B y AliSharjeell/Dive-Vision-0.8B), lo que añade incertidumbre sobre datos de entrenamiento y dataset.
- Advertencia de actualizacion: la model card recomienda comprobar el SHA-256 (v2.5 = `08b515f82767d32fde8d02672fb1822b109b6902`) porque existen paquetes v1 de tamano identico y rendimiento inferior.
- Imagen: los ejemplos requieren codificar la captura en Base64 (JPEG o PNG), lo que puede añadir latencia y consumo de memoria en capturas grandes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alisharjeell/dive-vision-0.8b-gguf
- Modelo base BF16 y detalles tecnicos: https://huggingface.co/AliSharjeell/Dive-Vision-0.8B
- Aplicacion de escritorio BUA Dive: https://github.com/AliSharjeell/BUADive
- Metricas v2.5: https://huggingface.co/alisharjeell/dive-vision-0.8b-gguf/blob/main/vision_metrics.json
- Modelo base OmniJev/OneJev-0.8B: https://huggingface.co/OmniJev/OneJev-0.8B
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
