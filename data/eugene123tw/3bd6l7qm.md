# eugene123tw/3bd6l7qm

## Resumen

3bd6l7qm es una política de Visión-Lenguaje-Acción (VLA) obtenida mediante ajuste fino de `RLWRLD/RLDX-1.1-PT`, desarrollada por el usuario eugene123tw con Physical AI Studio. Controla un brazo robótico reBot B601-RS de 7 grados de libertad en una tarea concreta de pick-and-place de dos bloques, usando dos cámaras RGB, el estado articular y una instrucción en lenguaje natural.

El modelo emplea la arquitectura RLDX-1: un backbone Qwen3-VL-8B junto con una cabeza de acción de flow matching denominada Multi-Stream Action Transformer (MSAT). Genera chunks de 16 pasos de acción en 4 pasos de denoising, en precisión bf16, y se distribuye como checkpoint de Lightning de aproximadamente 13,2 GB.

Su relevancia es acotada: es un ejemplo reproducible de ajuste fino de un VLA sobre un robot concreto con 100 episodios teleoperados, útil para quienes investigan manipulación robótica y quieren evaluar el pipeline de Physical AI Studio, pero no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1: backbone Qwen3-VL-8B + Multi-Stream Action Transformer (MSAT) con flow matching |
| Parametros totales | no disponible (checkpoint de ~13,2 GB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado e inferido en bf16) |
| Idiomas soportados | no disponible (instrucciones en inglés en la tarea de ejemplo) |
| Licencia | rlwrld-model-license-v1.0 (license: other) |
| Formato de pesos | checkpoint Lightning weights-only (`rldx1.1-019.ckpt`); exportación a torch, onnx y openvino |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de visión-lenguaje Qwen3-VL-8B con una cabeza de acción MSAT basada en flow matching. La variante ajustada es la variante `video` del modelo base: el módulo de movimiento está activado (inicializado desde cero, no presente en el checkpoint preentrenado) y la entrada VTC es de 4 fotogramas. En inferencia se generan chunks de 16 pasos de acción con 4 pasos de denoising, y el modelo rellena internamente estado y acción hasta 64 dimensiones, recortando los valores normalizados al intervalo [-1, 1].

El ajuste fino se realizó sobre el dataset `eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2` (LeRobot v3.0), con el robot `ReBot_B601_RS_Follower`: 100 episodios teleoperados, 92.626 fotogramas a 30 fps, con un split 90/10 de entrenamiento y validación. Se congeló la torre de visión, se entrenaron solo las 4 capas superiores del backbone LLM, los proyectores, la layer norm de salida del VLM (VLLN), la cabeza MSAT completa (sin LoRA) y el módulo de movimiento. Hiperparámetros destacados: 20 épocas (26.120 pasos de optimizador), batch efectivo de 64 (8 × 8 de acumulación), AdamW en bf16 con suma de Kahan, learning rate de 3e-5 con warmup del 5 % y decaimiento coseno hasta 3e-6, weight decay de 1e-5, clipping de gradiente de 1.0, gradient checkpointing activado, atención SDPA, state dropout de 0.3 y color jitter (brillo 0.3, contraste 0.4, saturación 0.5, tono 0.08). El entrenamiento consumió aproximadamente 117 horas en una NVIDIA A100-PCIE-40GB.

## Capacidades

- Control robótico de manipulación: genera posiciones objetivo para las 7 articulaciones (`shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_yaw`, `wrist_roll`, `gripper`) a partir de observaciones multimodales.
- Entrada multimodal: dos cámaras RGB (vista general y vista de muñeca, 3 × 480 × 640 a 30 fps), estado articular de 7 dimensiones e instrucción en lenguaje natural.
- Condicionamiento por lenguaje: interpreta instrucciones textuales para seleccionar la tarea; la instrucción de ejemplo describe el orden de recogida de dos bloques.
- Generación de acciones por chunks: 16 pasos de acción por llamada de inferencia con 4 pasos de denoising (flow matching).
- Exportación para despliegue: soporta backends torch, onnx y openvino, cargables con Physical AI Runtime.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso genérico ni otras modalidades (audio, vídeo más allá de la entrada VTC de 4 fotogramas).

## Casos de uso

- Pick-and-place de dos bloques en laboratorio: el modelo ejecuta la tarea descrita en la instrucción (recoger ambos bloques de las ranuras exteriores, empezando por el izquierdo, y colocarlos en la ranura central) sobre un reBot B601-RS con las dos cámaras configuradas como en el dataset.
- Banco de pruebas de pipelines VLA: sirve para validar el flujo completo de Physical AI Studio (entrenamiento con `physicalai fit`, exportación a ONNX/OpenVINO y carga con Physical AI Runtime) antes de escalar a tareas propias.
- Evaluación de flow matching en robótica: permite estudiar el comportamiento de la cabeza MSAT con 4 pasos de denoising y chunks de 16 acciones en un caso controlado y reproducible.
- Despliegue en edge con OpenVINO: la exportación a OpenVINO facilita probar la inferencia en hardware Intel para evaluar latencia y viabilidad en entornos de borde.
- Referencia para ajuste fino con pocos datos: con 100 episodios y ~117 horas en una A100 de 40 GB, sirve como plantilla de coste y configuración para proyectos de imitación con datasets pequeños.
- Investigación en generalización de políticas: al estar entrenado en un único robot, escena y tarea, es útil como línea base para medir la degradación al cambiar cámaras, iluminación, objetos o instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas offline de validación tras la época 19:

| Metrica | Valor |
|---|---|
| Validation loss (flow matching) | 0.00351 |
| Training loss (última época) | 0.00506 |
| Error medio de acción en validación | 1.238 |

Error de acción por articulación en validación (unidades nativas del dataset):

| Articulacion | Error |
|---|---|
| `shoulder_pan` | 0.772 |
| `shoulder_lift` | 1.063 |
| `elbow_flex` | 1.084 |
| `wrist_flex` | 1.057 |
| `wrist_yaw` | 0.702 |
| `wrist_roll` | 0.642 |
| `gripper` | 3.346 |

Estas cifras son métricas en lazo abierto y no miden el éxito de la tarea; la tasa de éxito en robot en lazo cerrado no se ha publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa ~13,2 GB en bf16, por lo que se necesita al menos esa cantidad más el overhead de activaciones y del procesador de visión.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100-PCIE-40GB; para inferencia se espera que una GPU con 24 GB o más (por ejemplo RTX 4090 o A100) sea suficiente, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: probablemente en tarjetas de 24 GB en bf16, sin datos confirmados; no hay cifras para cuantizaciones de 8 o 4 bits.
- Opciones de despliegue: `physicalai-train` / Physical AI Runtime con backends torch, onnx y openvino; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eugene123tw/3bd6l7qm | no disponible (~13,2 GB en bf16) | no disponible | error medio de acción 1.238 en validación (lazo abierto) | rlwrld-model-license-v1.0 | Hugging Face, 0 descargas, 0 likes |
| RLWRLD/RLDX-1.1-PT | no disponible | no disponible | no disponible | rlwrld-model-license-v1.0 | Hugging Face (modelo base preentrenado) |
| Otros VLA (OpenVLA, π0, etc.) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con su modelo base `RLWRLD/RLDX-1.1-PT`, del que hereda arquitectura y licencia; el ajuste fino añade el módulo de movimiento y la especialización en la tarea de dos bloques. No se dispone de datos para comparar con otras familias VLA.

## Limitaciones y advertencias

- Entrenado con un único robot, una única escena y una única tarea a partir de 100 demostraciones; se espera una generalización pobre a otros robots, colocaciones de cámara, iluminación, objetos o instrucciones.
- La torre de visión está congelada; la robustez visual depende de las características preentrenadas y del color jitter aplicado en entrenamiento.
- Requiere ambas vistas de cámara a 640 × 480 y 30 fps, con el mismo orden de articulaciones y unidades que el dataset de entrenamiento.
- No ha sido validado para seguridad; no debe usarse en entornos físicos sin salvaguardas adicionales.
- Las métricas publicadas son en lazo abierto y no equivalen a tasa de éxito real en el robot.
- Riesgo de alucinación en la interpretación de instrucciones fuera de distribución; el condicionamiento por lenguaje solo se ha entrenado con la tarea descrita.
- Restricciones de licencia: rlwrld-model-license-v1.0 (license: other); deben revisarse los términos en el enlace de licencia antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eugene123tw/3bd6l7qm
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Licencia: https://huggingface.co/RLWRLD/RLDX-1.1-PT
- Dataset de entrenamiento: https://huggingface.co/datasets/eugene123tw/rebot-b601rs-honeycomb-two-blocks-v2
- Physical AI Studio: https://github.com/open-edge-platform/physical-ai-studio
- Librería physicalai-train: https://github.com/open-edge-platform/physical-ai-studio/tree/main/library
- Commit de entrenamiento: https://github.com/open-edge-platform/physical-ai-studio/commit/b59c53c51430da2fd51ab2f6474d90e4497b0dfa
