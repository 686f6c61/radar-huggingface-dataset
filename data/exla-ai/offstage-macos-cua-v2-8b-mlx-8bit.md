# exla-ai/offstage-macos-cua-v2-8b-mlx-8bit

## Resumen

Offstage macOS CUA v2 es un modelo vision-lenguaje (VLM) de 8.767 millones de parametros especializado en grounding visual y ejecucion ligera de interfaces graficas sobre macOS. Lo desarrolla exla-ai (offstage cloud) a partir de `mPLUG/GUI-Owl-1.5-8B-Instruct`, un modelo basado en la arquitectura `qwen3_vl` con la torre de vision preservada en BF16. Esta version distribuida en Hugging Face es una cuantizacion de 8 bits en formato MLX, pensada para ejecutarse en Apple Silicon de forma local.

El modelo resuelve el problema del "computer use" en macOS: dado un objetivo en lenguaje natural y una captura de pantalla, devuelve coordenadas normalizadas en espacio 0..1000 para hacer clic, escribir o ejecutar acciones de teclado. Se entrena sobre 2.382 ejemplos estrictamente sin fuga de datos, combinando un mix de grounding nativo de macOS 27, 450 aumentaciones sinteticas de recorte con zoom Retina (40%-55%) y trayectorias hibridas verificadas, fusionando 252 capas lineales LoRA en pesos standalone de 8 bits.

Su relevancia actual radica en dos factores: la licencia MIT (poco habitual en modelos de computer use) y su rendimiento en benchmarks de grounding macOS, donde iguala o supera a modelos de 27B en tareas de pantalla de alta resolucion a una fraccion del coste computacional, con un tiempo medio de inferencia de 1,1-1,4 segundos en un Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje `qwen3_vl` (hereda de GUI-Owl-1.5-8B-Instruct), torre de vision en BF16 |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); repo de 9,9 GB, pesos standalone de 9,2 GB |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo parte de `mPLUG/GUI-Owl-1.5-8B-Instruct`, un VLM construido sobre la familia `qwen3_vl` que combina un codificador visual con un decodificador de lenguaje de 8,8B parametros. En esta version, la torre de vision se mantiene en BF16 mientras el resto del modelo se cuantiza a 8 bits para MLX. El ajuste se realizo mediante LoRA sobre 252 capas lineales, que posteriormente se fusionaron en los pesos finales.

El entrenamiento usa 2.382 ejemplos estrictamente sin fuga (zero-leakage), compuestos por el mix de grounding limpio de macOS 27 (`sft_mix_v2`), 450 aumentaciones sinteticas de recorte con zoom Retina entre el 40% y el 55%, y trayectorias hibridas de macOS verificadas. El autor menciona ademas un checkpoint de etapa 2 con ORPO sobre pares negativos reducidos a 640 px que fue descartado tras la evaluacion held-out a resolucion completa, al degradar el rendimiento de 91,78% a 52% en `macOS-Ground-27` a 1280 px. Los pesos publicados son exclusivamente los de la etapa SFT verificada.

## Capacidades

- Grounding visual de controles de interfaz: devuelve coordenadas en espacio normalizado 0..1000 a partir de una captura y una descripcion en lenguaje natural.
- Ejecucion ligera de acciones GUI ("System-1"): clic izquierdo, doble clic, clic derecho, movimiento de raton, escritura de texto, pulsaciones de teclas, atajos y scroll, segun el esquema de herramientas `computer_use` de la model card.
- Razonamiento de multiples pasos en tareas de interfaz, aunque el autor lo describe como modelo de ejecucion ligera mas que como planificador.
- Soporte de tool calling / function calling mediante el esquema de herramientas XML descrito en la model card.
- Capacidad de zoom en dos pasos sobre pantallas de alta resolucion (hasta 5K) para localizar elementos pequenos.
- Capacidades multilingues limitadas al ingles.
- Integracion nativa con los sandboxes GUI de offstage cloud mediante los endpoints `/v1/sandboxes/:id/ground` y `/v1/sandboxes/:id/input`.

## Casos de uso

- Automatizacion de pruebas de interfaz en macOS: el modelo puede localizar botones y campos concretos en capturas de la app bajo prueba y generar las coordenadas para que un runner de UI ejecute el clic, reduciendo el mantenimiento de selectores fragiles.
- Agentes de escritorio para tareas administrativas: un agente puede encadenar pasos como abrir Finder, localizar un archivo y arrastrarlo a otra carpeta usando el modelo como "grounder" de cada paso, con latencias de 1,1-1,4 s por accion.
- Asistencia en simuladores iOS y apps nativas: la model card muestra el caso de clic sobre un boton "Continue" en el simulador de iOS, util para pipelines de QA que operan sobre interfaces sin API accesible.
- Rellenado de formularios y hojas de calculo: dado un objetivo como "Save button in the sheet", el modelo devuelve la coordenada del control, lo que permite a un agente escribir y guardar sin conocer el arbol de accesibilidad.
- Planificador + grounder en arquitectura de dos niveles: combinado con un modelo mayor como `qwen/qwen3.8-27b` como planificador, el modelo actua como ejecutor de bajo coste; el autor reporta 91,7% (11/12) en tareas dificiles del benchmark hibrido `Offstage macOS-Bench v2`.
- Automatizacion de flujos de desarrollo con CLI y navegador: el modelo cubre tareas en apps de desarrollo y Chrome (aunque con menor tasa de exito: 0/4 en Chrome en el benchmark standalone), util para scripts que alternan entre terminal, editor y navegador.
- Despliegue local en portatiles Apple Silicon: al ser MLX de 8 bits y 9,2 GB, permite ejecutar grounding de GUI en un Mac sin GPU dedicada ni conexion a la nube, con retencion de datos cero.

## Benchmarks y rendimiento

Resultados publicados por el autor, verificados sobre conjuntos held-out sin solapamiento, medidos en Apple M5 Max. El error L2 se mide en espacio normalizado 0..1000 (menor es mejor).

| Benchmark | offstage-macos-cua-v2 (8,8B, 9,2 GB) | offstage-macos-cua-v1 (8,8B) | GUI-Owl-1.5-8B stock | offstage-macos-ground-v2 (4,4B) | qwen3.8-27b (27,8B) | UI-Venus-2-9B |
|---|---|---|---|---|---|---|
| macOS-Ground-27 (73 controles) | 91,78% (67/73, L2 9,70, 1,39 s) | 90,41% (L2 10,26) | 89,04% (L2 22,88) | 97,26% (L2 4,45, 0,88 s) | 100,0% (L2 11,45, 2,79 s) | 100,0% (L2 11,60) |
| GUIrilla-Gold (150 apps) | 87,33% (131/150, L2 29,17, 1,39 s) | 86,00% (L2 27,6) | no disponible | 83,33% (L2 44,79) | 88,00% (L2 32,40) | no disponible |
| ScreenSpot-v2 Desktop (150 items) | 92,00% (138/150, L2 38,93, 1,12 s) | 90,00% (L2 55,5) | 82,67% (L2 84,0) | 91,33% (L2 36,96) | no disponible | 97,33% (L2 33,69) |
| ScreenSpot-Pro macOS (80 apps 5K) | 68,75% (55/80, L2 76,91, 3,96 s) | 63,75% (L2 66,2) | 63,75% (L2 80,1) | 62,50% (L2 79,38) | 70,00% (L2 63,33, 8,71 s) | 65,00% (L2 94,92) |

Ejecucion multi-paso en sandboxes reales de macOS 27:

| Benchmark | Resultado |
|---|---|
| Offstage macOS-Bench v1 (20 tareas, pure-vision standalone) | 55,0% (11/20); AppKit nativo 6/6, apps macOS 3/6, flujo de desarrollo 2/4, Chrome 0/4; latencia media ~3,1 s |
| Offstage macOS-Bench v2 (12 tareas dificiles, hibrido 27B planner + cua-v2 grounder) | 91,7% (11/12) |

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 9,2 GB en 8 bits; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para dejar margen al contexto visual y a la cache de vision.
- GPU recomendadas: Apple Silicon (el autor reporta mediciones en Apple M5 Max). El formato MLX no esta pensado para CUDA.
- Cabe en consumer hardware: si, en Macs con chip de la serie M con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-vlm>=0.8.3` mediante `python -m mlx_vlm.server`; API alojada en `https://inference.offstage.cloud/v1` (modelo `offstage/macos-cua-v2`, 0,10 $/0,30 $ por millon de tokens, Zero Data Retention); sandboxes GUI de offstage cloud con SDK `0.3.5+`.
- Advertencia de despliegue: la model card indica fijar `--max-num-seqs 1` y `--vision-cache-size 0` para evitar la corrupcion del continuous batching de `qwen3_vl` en mlx-vlm 0.8.3.
- Latencia observada: 1,12-1,39 s por tarea de grounding simple; 3,96 s en ScreenSpot-Pro macOS (5K, zoom en dos pasos); ~3,1 s de media en ejecucion multi-paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 Desktop | ScreenSpot-Pro macOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| offstage-macos-cua-v2 | 8,8B | no disponible | 92,00% | 68,75% | MIT | Hugging Face (MLX 8 bits) y API alojada |
| GUI-Owl-1.5-8B-Instruct | 8,8B | no disponible | 82,67% | 63,75% | MIT | Hugging Face |
| offstage-macos-ground-v2 | 4,4B | no disponible | 91,33% | 62,50% | MIT | Hugging Face (4,8 GB) |
| qwen3.8-27b | 27,8B | no disponible | no disponible | 70,00% | Apache 2.0 | Hugging Face |
| UI-Venus-2-9B | 9B | no disponible | 97,33% | 65,00% | sin licencia indicada (referencia no licenciada) | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta ingles; los objetivos en otros idiomas pueden degradar el grounding.
- Es un modelo de "System-1": el autor lo posiciona como ejecutor ligero, no como planificador de tareas largas; los flujos complejos requieren un modelo planificador adicional.
- Rendimiento bajo en navegador: 0/4 en tareas de Chrome en el benchmark standalone v1, lo que limita su uso en automatizacion web.
- La evaluacion es limitada (20 tareas en el benchmark standalone) y procede del propio autor, sin replicacion independiente.
- Riesgo de alucinacion de coordenadas en pantallas muy densas o con elementos superpuestos; el error L2 en ScreenSpot-Pro macOS es alto (76,91) pese a la tasa de acierto.
- El checkpoint ORPO de etapa 2 se descarto por degradacion severa al cambiar la resolucion de entrada; no se distribuye.
- La cuantizacion a 8 bits puede introducir perdida de precision frente a los pesos originales en BF16, aunque no se publican comparativas directas.
- El formato MLX limita el despliegue a Apple Silicon; no hay versiones GGUF ni CUDA publicadas en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base `mPLUG/GUI-Owl-1.5-8B-Instruct` y de los datos de entrenamiento antes de un despliegue en produccion.
- La model card advierte de un bug conocido de batching en mlx-vlm 0.8.3 que obliga a desactivar el batching continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exla-ai/offstage-macos-cua-v2-8b-mlx-8bit
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-8B-Instruct
- Plataforma offstage cloud: https://offstage.cloud
- API alojada (endpoint compatible OpenAI): https://inference.offstage.cloud/v1
- Libreria de inferencia mlx-vlm: https://github.com/Blaizzy/mlx-vlm
