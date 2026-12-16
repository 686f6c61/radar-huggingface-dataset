# DeepValueAI/med-world-1.8b-lora

## Resumen

med-world-1.8b-lora es un adaptador LoRA experimental de tipo PEFT publicado por DeepValueAI sobre el modelo base Skywork/Matrix-Game-2.0, un world model generativo de tipo image-to-video condicionado por acciones (teclas WASD y movimiento de ratón). El adaptador no es un modelo de lenguaje: es un ajuste fino de bajo rango de 30 MB (15,48 M de parámetros entrenables, el 0,95 % del backbone) que reorienta el prior visual del modelo base desde entornos de videojuego hacia pasillos hospitalarios luminosos y de iluminación neutra.

El problema que aborda es concreto: cuando Matrix-Game-2.0 se inicializa con un primer fotograma fotorrealista de un pasillo de hospital y se recorre con controles WASD y ratón, los fotogramas tardíos tienden a derivar hacia salas oscuras de alto contraste con estética de videojuego. El LoRA corrige esa deriva de apariencia manteniendo la velocidad de inferencia del checkpoint destilado (aproximadamente 4,2 FPS en una L4 y 12 FPS en una A100, sin `torch.compile`).

Su relevancia es limitada y de carácter investigador: se trata de un checkpoint temprano, entrenado con solo 12 clips sintéticos, publicado para reproducibilidad y como referencia de investigación. La ficha se redacta con los datos disponibles en la model card y el repositorio de Hugging Face; muchos parámetros propios de un modelo de lenguaje (contexto, cuantización, benchmarks) no son aplicables o no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el backbone CausalWanModel de Skywork/Matrix-Game-2.0 (world model generativo image-to-video condicionado por acciones) |
| Parametros totales | 15,48 M entrenables en el adaptador (0,95 % del backbone); el tamaño del backbone base no está disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; ventana de generación de 45 fotogramas (12 fotogramas latentes) a resolución 640x352 |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en BF16 |
| Idiomas soportados | No aplica (modelo de generación de vídeo, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 30 MB), librería PEFT |
| Modelo base | Skywork/Matrix-Game-2.0 (`base_distilled_model/base_distill.safetensors`, MIT) |
| Tipo de adaptador | LoRA con `r=16`, `lora_alpha=16`, `lora_dropout=0.05` |
| Módulos objetivo | `q`, `k`, `v`, `o`, `proj_mouse`, `proj_keyboard`, `t_qkv`, `mouse_attn_q`, `keyboard_attn_kv` |
| Pipeline | image-to-video |
| Tamaño del repositorio | 0,0 GB (repo de 30 MB efectivos) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Skywork/Matrix-Game-2.0, un world model causal destilado en 3 pasos que genera vídeo condicionado por acciones a partir de un primer fotograma. La arquitectura subyacente es el CausalWanModel del pipeline oficial SkyworkAI/Matrix-Game (Matrix-Game-2), con módulos específicos de atención para ratón y teclado (`mouse_attn_q`, `keyboard_attn_kv`, `proj_mouse`, `proj_keyboard`). El LoRA se fusiona directamente sobre el modelo mediante `merge_and_unload()`, por lo que no añade sobrecoste en tiempo de ejecución.

El entrenamiento del adaptador se realizó sobre 12 clips sintéticos de recorridos por interiores de hospital, emparejados con trayectorias de acción a nivel de fotograma (`keyboard_wsad` y `mouse_d_pitch_yaw`) generadas a partir de planos arquitectónicos anonimizados. No se incluyen planos CAD en bruto, datos reales de pacientes, nombres de hospitales ni metraje clínico real. La configuración de entrenamiento fue de 120 pasos, `lr=5e-5` con decaimiento coseno, `grad_accum=2`, con el 80 % de los timesteps de bloque alineados a `[1000, 666, 333]`, alcanzando un pico de 6,06 GB de VRAM en una única NVIDIA L4 con `torch.compile(flex_attention)`. No se reporta uso de RLHF ni DPO; el ajuste se hizo con objetivos de flow-matching MSE, lo que según el propio autor provoca un suavizado de contraste en los fotogramas tardíos.

## Capacidades

- Generación de vídeo condicionada por acciones (image-to-video): a partir de un primer fotograma y una secuencia de controles WASD y ratón, genera 45 fotogramas (12 latentes) a 640x352.
- Control interactivo de cámara y movimiento mediante entradas de teclado (`keyboard_wsad`) y ratón (`mouse_d_pitch_yaw`).
- Adaptación de dominio visual: desplaza el prior de apariencia del modelo base hacia pasillos hospitalarios luminosos, paredes neutras y barandillas.
- Fusión sin sobrecoste: el adaptador se integra con `merge_and_unload()` en el pipeline oficial, manteniendo el rendimiento del checkpoint destilado en 3 pasos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión por comprensión ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en world models: el adaptador sirve como referencia reproducible para estudiar cómo un LoRA de bajo rango modifica el prior visual de un modelo generativo condicionado por acciones sin alterar su velocidad de inferencia.
- Simulación de recorridos por interiores hospitalarios: se puede inicializar el modelo con un primer fotograma fotorrealista de un pasillo y generar trayectorias de cámara controladas por WASD y ratón para prototipar visualizaciones de navegación.
- Prototipado de entornos sintéticos para robótica o planificación: los clips generados pueden usarse como datos sintéticos de navegación en interiores, siempre que no se requiera precisión geométrica.
- Evaluación de técnicas de ajuste fino (LoRA sobre checkpoints destilados en 3 pasos): permite comparar objetivos de flow-matching MSE frente a enfoques de distribution-matching o Self-Forcing, tal y como sugiere el propio autor.
- Generación de material visual de baja fidelidad para previsualización arquitectónica: útil para explorar composiciones de pasillos y barandillas antes de producir renders de mayor calidad.
- Estudio de deriva de apariencia en modelos generativos de vídeo: el caso de uso documentado (corregir la deriva hacia salas oscuras de estética de videojuego) sirve como banco de pruebas para medir estabilidad temporal en fotogramas tardíos (F33–F44).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento reportados son de inferencia: aproximadamente 4,2 FPS en una única NVIDIA L4 sin `torch.compile` y aproximadamente 12 FPS en una A100, con un pico de 6,06 GB de VRAM durante el entrenamiento en L4 con `torch.compile(flex_attention)`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento del adaptador alcanzó un pico de 6,06 GB en una NVIDIA L4 con `torch.compile(flex_attention)`. La inferencia con el modelo base fusionado requiere cargar el checkpoint destilado completo, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: NVIDIA L4 (referencia de entrenamiento e inferencia, ~4,2 FPS) y NVIDIA A100 (~12 FPS). No se reportan datos para H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se especifica si el modelo base fusionado cabe en GPUs de consumo como la RTX 4090.
- Opciones de despliegue: pipeline oficial SkyworkAI/Matrix-Game (Matrix-Game-2) con `WanDiffusionWrapper`, `CausalInferencePipeline` y PEFT (`PeftModel.from_pretrained` + `merge_and_unload()`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: ~4,2 FPS en L4 sin `torch.compile`; ~12 FPS en A100.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world models condicionados por acciones con adaptadores LoRA de dominio hospitalario) ni datos de rendimiento que permitan una comparación cuantitativa. El único punto de referencia explícito es el modelo base Skywork/Matrix-Game-2.0, sobre el que este adaptador se aplica y cuyo comportamiento de deriva visual corrige.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo describe como un checkpoint temprano, publicado para reproducibilidad y referencia de investigación, no para uso en producción.
- Suavizado de contraste: el ajuste con flow-matching MSE sobre un checkpoint destilado en 3 pasos suaviza los bordes de marcos de puerta y aumenta el brillo en los fotogramas tardíos (F33–F44). El autor recomienda objetivos de distribution-matching o Self-Forcing en futuras iteraciones.
- Sin bloqueo geométrico explícito: el adaptador solo condiciona sobre el primer fotograma y las acciones WASD/ratón; no ingiere profundidad por fotograma ni paredes de plano, por lo que los giros largos acaban desviándose de las dimensiones arquitectónicas reales.
- Conjunto de entrenamiento muy reducido: 12 trayectorias sintéticas; los giros cerrados y los tipos de sala no vistos pueden producir sobreexposición o artefactos menores en los bordes.
- Dependencia del primer fotograma: se recomienda alimentar una imagen fotorrealista limpia de pasillo hospitalario como primer fotograma (no un plano 2D ni un modelo blanco sin texturas) para obtener la mejor estabilidad de trayectoria.
- Licencia MIT: permite uso comercial, pero el modelo base y el adaptador se distribuyen sin garantías y con el aviso de estado experimental.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como asistente conversacional, generador de código o sistema de razonamiento; carece de contexto de texto, cuantización documentada y benchmarks estándar.
- Sesgos conocidos: no se reportan sesgos específicos en la información disponible, más allá de la limitación de dominio (solo pasillos hospitalarios sintéticos).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DeepValueAI/med-world-1.8b-lora
- Modelo base en Hugging Face: https://huggingface.co/Skywork/Matrix-Game-2.0
- Repositorio oficial del pipeline: https://github.com/SkyworkAI/Matrix-Game
- Imagen comparativa de recorrido por pasillo (referenciada en la model card): `assets/wasd_corridor_comparison.png` dentro del repositorio del adaptador
- Wikipedia (resultado de búsqueda web sin relación con el modelo): https://www.wikipedia.org/
