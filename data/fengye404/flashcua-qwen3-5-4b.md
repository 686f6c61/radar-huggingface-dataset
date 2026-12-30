# fengye404/FlashCUA-Qwen3.5-4B

## Resumen

FlashCUA-Qwen3.5-4B es un modelo de vision-lenguaje especializado en computer use y operacion de interfaces graficas, desarrollado por el usuario fengye404 y obtenido mediante post-entrenamiento de Qwen/Qwen3.5-4B (un VLM de ~4.660 millones de parametros) sobre el dataset FlashCUA-GUI-RIL-Dataset. Su objetivo es actuar como operador local de GUI: dada una captura de pantalla, emite un unico comando de accion en un lenguaje reducido propio llamado RIL (click!, type!, key!, drag!, scroll!, etc.) con coordenadas normalizadas de 0 a 999, sin cadena de razonamiento intermedia, para ejecutar acciones a nivel de milisegundos.

El post-entrenamiento combina SFT con 16.879 transiciones visualmente auditadas (1280x736) y una fase de RL en linea con 8.706 prompts verificables, cubriendo macOS, Windows, Linux y interfaces web. El resultado es una mejora muy marcada frente al modelo base sin post-entrenar: 24/24 en grounding de botones frente a 14/24, 21/24 en el benchmark de escritorio de accion completa frente a 9/24 y 8/8 en flujos de formulario frente a 6/8.

Su relevancia actual reside en que demuestra que un modelo de 4B, ejecutable localmente con cuantizacion de ~3 GB de memoria activa, puede ser competitivo en automatizacion de escritorio sin depender de APIs en la nube ni de modelos mucho mayores de 30B+, manteniendo licencia Apache 2.0 y formatos multiplataforma (BF16 en safetensors, MLX 4-bit y GGUF con mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (clase Qwen3.5, `Qwen3_5ForConditionalGeneration`) con pesos `mtp.*` nativos preservados |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (nativo), MLX 4-bit, GGUF Q4_K_M / Q5_K_M / Q8_0 / F16 con mmproj |
| Idiomas soportados | Chino (zh) e ingles (en); prompts de ejemplo en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes MLX y GGUF en repos derivados |

Otros datos del repositorio: tamano del repo 18,7 GB, libreria transformers, pipeline `image-text-to-text`, 77 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de vision-lenguaje. El post-entrenamiento se organiza en dos etapas explicitamente documentadas: Stage 1 SFT sobre 16.879 transiciones visualmente auditadas de resolucion 1280x736 extraidas de 29.417 capturas que cubren macOS, Windows, Linux y UIs web; y Stage 2 Online DR-GRPO con 8.706 prompts de RL verificables en linea. Todo el corpus usa coordenadas unificadas 0..999 (X de izquierda a derecha, Y de arriba abajo) y no hay solapamiento con el conjunto de evaluacion.

La innovacion principal es el uso de un lenguaje reducido de instrucciones, FlashCUA RIL, con comandos como `click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, compuestos como `type!"...">key!return`, y terminadores `noop!`, `done!` y `fail!`. Se trata de un esquema "zero-CoT": el asistente se pre-rellena con etiquetas think vacias y un delimitador de apertura, y la generacion se detiene al emitir el delimitador de cierre, de modo que el modelo produce una unica accion y no gasta tokens en razonamiento explicito. Esto reduce la latencia por paso a cientos de milisegundos. El entrenamiento conserva los pesos `mtp.*` originales del modelo base.

## Capacidades

- Generacion de acciones GUI a partir de una unica captura de pantalla, en coordenadas normalizadas 0..999 y con salida en formato RIL de un solo comando.
- Grounding visual preciso de elementos de interfaz: botones, campos de formulario, controles de ventana y elementos web.
- Operacion en multiples sistemas operativos: macOS, Windows, Linux e interfaces web.
- Acciones de raton y teclado compuestas: clic doble, clic derecho, arrastre (drag), desplazamiento (scroll), escritura de texto y combinaciones de texto mas tecla.
- Terminadores de control de flujo (`done!`, `fail!`, `noop!`) que permiten cerrar episodios de agente de forma autonoma.
- Modo de vision pura: no requiere arbol de accesibilidad DOM ni metadatos de la aplicacion, solo la imagen renderizada.
- Autocorreccion visual en entornos en linea, observada en la tarea zero-shot sobre kyfw.12306.cn (5/7 hitos).
- Asistente conversacional multimodal (`conversational`, `image-text-to-text`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades generativas generales de texto, codigo o matematicas: no documentadas para este fine-tune; el objetivo del post-entrenamiento es la operacion de GUI.

## Casos de uso

- Automatizacion de escritorio local: un agente ejecuta hoy el modelo en la maquina del usuario y traduce cada pantalla en un comando RIL que un runner interpreta para inyectar eventos X11/Quartz/Win32, lo que permite tareas repetitivas de escritorio sin enviar capturas a la nube.
- Test E2E de aplicaciones de escritorio: sustituir scripts fragiles basados en selectores por un agente visual que opera la aplicacion real, usando los terminos `done!` y `fail!` como aserciones de fin de flujo; el modelo logra 8/8 en flujos de formulario cerrados.
- Rellenado de formularios multiplataforma: los comandos compuestos (`type!"...">key!return`) y las coordenadas normalizadas permiten rellenar formularios independientemente de la resolucion, ya que el modelo trabaja sobre 0..999 y no en pixeles absolutos.
- Automatizacion de web legacy o sin API: UIs como kyfw.12306.cn, donde el modelo realizo una consulta de 12 pasos zero-shot con 5/7 hitos y autocorreccion visual, son candidatas ideales al no disponer de endpoints programaticos.
- Bots de calidad visual para RPA empresarial: con 3,03 GB de memoria activa en 4-bit y 322 ms por paso, se puede desplegar una flota de agentes en equipos modestos y orquestar cargas de automatizacion concurrentes en local.
- Gestion de ventanas y lanzadores de escritorio: usando las acciones `move!` y `drag!` junto con `scroll!`, el modelo puede reorganizar ventanas, arrastrar archivos entre aplicaciones y desplazarse en paneles largos como paso previo en pipelines de captura de documentos.
- Evaluacion como referencia de investigacion: el benchmark FlashCUA (grounding de 24 objetivos, 24 tareas de escritorio de accion completa) sirve como linea base reproducible para medir otros GUI agents en 1280x736.

## Benchmarks y rendimiento

Resultados publicados por el autor (1280x736, vision pura, 4-bit, Apple M5 Max):

| Modelo | Memoria activa | Mediana por paso | Grounding UI (24) | Formularios (8) | Escritorio accion completa (24) | Aim 10 objetivos | 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenamiento) | 34,71 GB | 690 ms | - | - | - | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenamiento) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B (este modelo) | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 |

Metricas adicionales del autor: error mediano de localizacion de 3,1 px en el grounding de 24 objetivos, y 3,49 s para 10 clics continuos en la prueba Aim. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 (safetensors): el peso completo ocupa ~9,3 GB, por lo que requiere aproximadamente 10-12 GB de VRAM si se ejecuta en GPU; en Apple Silicon puede residir en memoria unificada (M5 Max fue el hardware de referencia del autor).
- Cuantizacion 4-bit (MLX): memoria activa medida de 3,03 GB, con una mediana de 322 ms por paso en el M5 Max. El 0.8B y el 2B del mismo proyecto usan 0,99 GB y 2,45 GB respectivamente.
- Encaje en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas de 4-6 GB usando la variante GGUF Q4_K_M o MLX 4-bit; en el caso del autor el modelo cabe en memoria unificada de un Apple M-series.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration` y `AutoProcessor` (codigo de ejemplo publicado); MLX 4-bit para Apple Silicon; llama.cpp/Ollama mediante la variante GGUF con mmproj; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: mediana de 322 ms por paso en 4-bit sobre M5 Max con memoria activa de 3,03 GB; un bucle de 10 clics continuos se resuelve en 3,49 s. No hay datos de throughput en GPU CUDA independientes.
- Nota de inferencia: el autor pre-rellena las etiquetas think vacias y detiene la generacion en el delimitador de cierre, lo que acota la salida a una sola accion y limita el coste por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria activa 4-bit | Grounding UI | Escritorio accion completa | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| FlashCUA-Qwen3.5-4B | 4,66 B | 3,03 GB | 24/24 | 21/24 | Apache 2.0 | HF (BF16, MLX, GGUF) |
| FlashCUA-Qwen3.5-2B | 2 B (aprox.) | 2,45 GB | 24/24 | 20/24 | Apache 2.0 | HF (BF16, MLX, GGUF) |
| FlashCUA-Qwen3.5-0.8B | 0,8 B (aprox.) | 0,99 GB | 24/24 | 14/24 | Apache 2.0 | HF (BF16, MLX, GGUF) |
| Qwen3.5-4B (base, sin post-entrenar) | 4,66 B | 3,03 GB | 14/24 | 9/24 | Apache 2.0 | HF |
| Qwen4-35B-A3B (sin post-entrenar) | 35 B / A3B | 34,71 GB | no disponible | no disponible | no disponible en la informacion | HF |

La variante de 4B es la unica que alcanza el 100% en flujos de formulario y es la mejor en grounding y tareas de escritorio; la 0.8B es mas rapida (111 ms) pero pierde en flujos multi-paso. El 4B iguala al modelo MoE de 35B en memoria 11 veces menor, aunque este ultimo logra mejor resultado en la tarea zero-shot de 12306.cn sin post-entrenar.

## Limitaciones y advertencias

- Alcance estrictamente GUI: el fine-tune esta optimizado para emitir comandos RIL; no se documenta su rendimiento en generacion de texto general, codigo o matematicas, y puede degradarlos respecto al Qwen3.5-4B original.
- Resolucion de entrenamiento fija: los datos son 1280x736; no se indica tolerancia a otras resoluciones o relaciones de aspecto distintas, solo la normalizacion 0..999 de coordenadas.
- Idioma: solo chino e ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de accion erronea: el modelo emite acciones de raton y teclado reales; en produccion debe ejecutarse con un runner con limites de seguridad y confirmacion para acciones destructivas, asi como con `fail!` como via de escape.
- Sesgos de UI: el dataset cubre macOS, Windows, Linux y web, pero no se documenta cobertura de dispositivos moviles, terminales o aplicaciones de nicho; el rendimiento en dominios fuera de distribucion puede caer.
- Sin informacion de longitud de contexto: no disponible, lo que impide garantizar el uso con historiales visuales largos.
- Sobreajuste al formato RIL: el prompt debe seguir la plantilla documentada; fuera de ella, la salida puede no ser parseable por el runner.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero debe conservarse el cumplimiento de los terminos de la licencia del modelo base Qwen3.5-4B.
- Madurez: repo con 77 descargas y 0 likes, actualizado por ultima vez el 28 de diciembre de 2026; los benchmarks provienen unicamente del autor y no hay evaluacion independiente.

## Enlaces

- Modelo principal: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Variante 2B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 0.8B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 0.8B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 2B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
