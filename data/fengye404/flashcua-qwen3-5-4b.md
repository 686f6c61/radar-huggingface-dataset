# fengye404/FlashCUA-Qwen3.5-4B

## Resumen

FlashCUA-Qwen3.5-4B es un modelo de vision-lenguaje de 4B de parametros, ajustado por fengye404 a partir de Qwen/Qwen3.5-4B para actuar como operador de interfaces graficas (GUI agent) mediante vision pura. Su funcion es observar una captura de pantalla y emitir una unica instruccion de accion en el lenguaje reducido propietario FlashCUA RIL, con coordenadas normalizadas en el rango 0..999, sin cadena de razonamiento intermedia.

El modelo se ha post-entrenado sobre el dataset FlashCUA-GUI-RIL-Dataset, con 16.879 transiciones SFT auditadas visualmente a 1280x736 y 8.706 prompts de RL online verificable, cubriendo macOS, Windows, Linux e interfaces web en 29.417 capturas. Es relevante porque demuestra que un modelo de 4B puede ejecutar acciones de raton y teclado de forma local y determinista, con latencias del orden de 300 ms por paso en hardware Apple Silicon.

La distribucion oficial es formato universal BF16 en safetensors, con variantes adicionales en MLX 4-bit para Apple Silicon y GGUF (Q4_K_M, Q5_K_M, Q8_0, F16 con mmproj) para despliegue multiplataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language de Qwen3.5 (transformers, `Qwen3_5ForConditionalGeneration`), con pesos `mtp.*` preservados |
| Parametros totales | 4.659.865.088 (~4,66B segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), MLX 4-bit, GGUF Q4_K_M, Q5_K_M, Q8_0 y F16 |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), MLX y GGUF con mmproj |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5 en su variante de 4B, cargada mediante la clase `Qwen3_5ForConditionalGeneration` de Transformers, y procesa imagen y texto de forma conjunta (pipeline `image-text-to-text`). El checkpoint en BF16 conserva los pesos nativos `mtp.*`. No se detallan en la informacion disponible la composicion exacta del encoder de vision ni el numero de tokens de preentrenamiento.

El post-entrenamiento consta de dos fases: una etapa de SFT sobre 16.879 transiciones auditadas visualmente a 1280x736 y una etapa de RL online denominada DR-GRPO sobre 8.706 prompts verificables. Toda la senal de entrenamiento unifica el 100% de las coordenadas al rango normalizado 0..999, sin solapamiento con conjuntos de evaluacion. La innovacion principal es el formato RIL sin cadena de razonamiento: el modelo emite una sola instruccion (`click!`, `double!`, `right!`, `move!`, `drag!`, `scroll!`, `type!`, `key!`, `noop!`, `done!`, `fail!`, asi como instrucciones compuestas), y en inferencia la generacion se fuerza con prefijo "etiquetas think" vacias y termina al emitir el delimitador de cierre, lo que minimiza tokens generados y latencia.

## Capacidades

- Grounding visual de elementos de interfaz en coordenadas normalizadas 0..999 sobre capturas de pantalla de 1280x736.
- Emision de acciones concretas de escritorio: clic, doble clic, clic derecho, movimiento, arrastre, desplazamiento, tecleo y pulsaciones de tecla, incluidas secuencias compuestas como escribir texto y pulsar retorno.
- Ejecucion de flujos multi-paso en bucle cerrado con autocorreccion visual (formularios, flujos de varias pantallas).
- Operacion transversal en macOS, Windows, Linux e interfaces web.
- Respuesta en formato estricto RIL sin razonamiento intermedio, disenado para ejecucion local con latencia baja.
- Capacidad multimodal de vision pura (la accion se deriva de la imagen, no de arboles de accesibilidad o DOM).
- Soporte bilingue zh y en en instrucciones y mensajes.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: el modelo recibe una captura y emite la accion en formato RIL, que un ejecutor local traduce a eventos de raton y teclado; sus 322 ms por paso en Apple Silicon permiten bucles interactivos sin llamadas externas.
- Rellenado de formularios multi-pantalla: los flujos cerrados de 8 episodios en la evaluacion del autor alcanzan 8/8 de progreso, por lo que encaja en procesos administrativos con validacion visual por paso.
- Agentes de navegacion web por vision: al operar sobre capturas de 1280x736 sin necesitar DOM, sirve para portales con interfaz cambiante o poco accesibles, como el escenario live 12306.cn donde logra 5/7 hitos en zero-shot.
- QA de interfaces y pruebas de regresion visuales: dado un objetivo en lenguaje natural ("pulsa el boton de exportar"), el modelo localiza el control con 24/24 y 3,1 px de error mediano, util para generar pruebas end-to-end sobre builds.
- Operacion en equipos personales con GPU de consumo o Apple Silicon: la variante MLX 4-bit ocupa unos 3,0 GB de memoria activa y la GGUF Q4_K_M permite despliegue en Windows, Linux o macOS sin nube.
- Automatizacion RPA local con privacidad: todo el ciclo imagen-accion ocurre en el dispositivo, evitando enviar capturas de pantalla con datos sensibles a APIs externas.
- Control de escritorios remotos o entornos virtuales: la salida compuesta (escribir texto y pulsar tecla) reduce el numero de pasos en tareas de autenticacion o busqueda.

## Benchmarks y rendimiento

Resultados reportados por el autor (vision pura 1280x736, cuantizacion 4-bit sobre Apple M5 Max):

| Modelo | Memoria activa | Paso mediano | UI grounding (24) | Flujos de formulario (8) | Accion completa escritorio (24) | Aim 10 objetivos | Live 12306.cn (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 |
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | no disponible | no disponible | no disponible | 5,43 s (10/10) | 7/7 (13,0 s) |

Otras metricas declaradas: error mediano de 3,1 px en grounding de botones (24 objetivos) y 3,49 s para 10 clics continuos en la prueba de Aim. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: BF16 con 4,66B parametros exige del orden de 9,3 GB solo de pesos, mas activaciones de vision; la variante MLX 4-bit declara 3,03 GB de memoria activa.
- GPU recomendadas: en la documentacion se mide sobre Apple M5 Max; para BF16 en GPU discreta hace falta un minimo de ~12-16 GB (RTX 4080/4090, L4, A10G), mientras que las cuantizaciones 4-bit caben en GPU de consumo de 8 GB (RTX 3060 Ti/4060) con margen ajustado.
- Cabe en consumer GPU: si, en RTX de 8-16 GB con GGUF Q4_K_M/Q5_K_M o MLX 4-bit, y en Mac Apple Silicon con MLX.
- Opciones de despliegue: Transformers (BF16 safetensors), GGUF con llama.cpp y Ollama, MLX en Apple Silicon; la model card no menciona vLLM ni TGI.
- Latencia y throughput: 322 ms por paso mediano con 4-bit en Apple M5 Max; el modelo 0.8B de la misma familia baja a 111 ms, dato util como cota inferior de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria activa (4-bit) | Grounding UI (24) | Escritorio completo (24) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| FlashCUA-Qwen3.5-4B | ~4,66B | 3,03 GB | 24/24 | 21/24 | Apache-2.0 | HF safetensors, MLX, GGUF |
| Qwen3.5-4B (base sin post-entrenar) | ~4B | 3,03 GB | 14/24 | 9/24 | Apache-2.0 (segun tag del repo) | HF |
| FlashCUA-Qwen3.5-2B | ~2B | 2,45 GB | 24/24 | 20/24 | Apache-2.0 | HF safetensors, MLX, GGUF |
| Qwen4-35B-A3B (sin post-entrenar) | 35B totales (A3B) | 34,71 GB | no disponible | no disponible | no disponible | no disponible |

La comparativa muestra que el post-entrenamiento con el dataset FlashCUA mejora el grounding sobre el base Qwen3.5-4B (de 58,3% a 100%) y multiplica el exito en tareas completas de escritorio (de 9/24 a 21/24), acercandose a un modelo mucho mayor sin post-entrenar a una fraccion de la memoria activa.

## Limitaciones y advertencias

- El formato de salida es estricto: el prompt debe pedir una unica instruccion RIL y desactivar el modo razonamiento; fuera de ese contrato el modelo puede degradar.
- Resolucion de referencia fija de 1280x736; no se documenta el comportamiento con otras relaciones de aspecto o resoluciones.
- Solo chino e ingles declarados como idiomas; el uso con otros idiomas de interfaz no esta evaluado.
- Riesgo de alucinacion de coordenadas ante interfaces fuera de distribucion o elementos visualmente ambiguos; no hubo validacion externa (0 descargas y 0 likes en el momento de la consulta), por lo que los benchmarks son autoinformados.
- El entrenamiento se centra en escritorios y web de macOS, Windows, Linux; entornos moviles o interfaces 3D no estan cubiertos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B conviene verificar sus propios terminos antes de produccion.
- El dataset y las evaluaciones son del mismo autor; el solapamiento se declara nulo, pero no existe replicacion independiente.
- La inferencia requiere forzar el prefijo de "etiquetas think" vacia y truncar en el delimitador de cierre; integrarlo mal en el pipeline de generacion puede anadir tokens y latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 2B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Variante MLX 4-bit del 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante GGUF del 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
