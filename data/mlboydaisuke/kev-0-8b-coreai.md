# mlboydaisuke/Kev-0.8B-CoreAI

## Resumen

Kev-0.8B-CoreAI es una conversión a Apple Core AI (`.aimodel`) del modelo `jaredpalmer/kev-0.8b`, un "decision model" construido sobre Qwen3.5-0.8B-Base y publicado por el usuario mlboydaisuke. A diferencia de un modelo generativo, Kev no produce texto: recibe un estado (texto libre o un objeto/array JSON) y un conjunto de preguntas tipadas (`noul` sí/no, `choice` con opciones nombradas, `score` con niveles ordenados) y devuelve, en un único forward pass, una distribución de probabilidad calibrada sobre las opciones de cada pregunta.

El port está pensado para ejecución on-device en Apple Silicon (macOS 27 / iOS 27), con un grafo Core AI que expone el backbone de texto en fp16 (1,51 GB) y una cabeza de pointer ejecutada por el host en Swift. El autor reporta 29,9 ms por decisión de 94 tokens en un M4 Max y 37,8 ms en un iPhone 18 Pro. Es relevante porque muestra una ruta práctica para llevar modelos de decisión estructurada a dispositivos Apple sin generación de texto, con contrato de lectura y paridad de probabilidades verificada frente al código fp32 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo Qwen3.5: 24 capas (18 Gated DeltaNet + 6 full attention), hidden size 1.024; exportada como grafo Core AI |
| Parametros totales | ~0,8B (modelo base Qwen3.5-0.8B-Base; no se detalla el recuento exacto tras el merge) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el grafo acepta 128 token ids por llamada; el límite de fila queda truncado en la model card) |
| Tipos de cuantizacion | fp16 (1.520 MB en el grafo); cabeza pointer en fp32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI); pesos del backbone en fp16, cabeza en `head.pt` (fp32) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B-Base, un transformer híbrido de 24 capas con 18 capas Gated DeltaNet (recurrencia lineal) y 6 capas de atención completa, con dimensión oculta de 1.024. Sobre ese backbone, Jared Palmer entrenó un adaptador LoRA de rango 16 y una pointer head que puntúa el token de cierre de cada opción contra el último token de la pregunta. El port fusiona el adaptador con el script del autor y exporta el backbone como un único grafo Core AI que devuelve el hidden state tras la final-norm en cada posición, sin cabeza de vocabulario.

Cada capa Gated DeltaNet ejecuta su recurrencia en un kernel Metal fp32, con un dispatch de GPU por capa y por llamada. La cabeza pointer se ejecuta en el host a partir de los pesos del autor: `z_k = ((W_k h_opt_k + b_k) · (W_q h_decide + b_q)) / 16`, con `W_q` y `W_k` de dimensión `[256, 1024]` y softmax con temperatura T = 2,3510958125672174 (calibración almacenada en `head.pt`). La paridad de probabilidades se validó frente al código fp32 del autor sobre un fixture de 434 preguntas y un conjunto held-out de 130. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto estructurada: devuelve una probabilidad por opción para preguntas `noul`, `choice` y `score`.
- Decisiones tipadas en un único forward pass, sin generación de texto ni decodificación autoregresiva.
- Acepta estado en texto libre o como objeto/array JSON, renderizado a líneas `key: value`.
- Contrato de lectura determinista con delimitadores del tokenizer base (`<|fim_prefix|>`, `<|fim_middle|>`, `<|box_start|>`, `<|box_end|>`, `<|fim_suffix|>`).
- Salida con confianza calibrada: `p(true)` para `noul`, argmax y confianza normalizada para `choice`, esperanza y confianza para `score`.
- Soporte de múltiples preguntas por petición, cada una como fila independiente con estados a cero.
- Ejecución on-device en GPU de Apple Silicon (Mac y iPhone 18 Pro) mediante Core AI.
- No soporta tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Enrutado de decisiones en apps iOS: clasificar el estado de una conversación o formulario en opciones predefinidas con probabilidades calibradas, ejecutando el modelo localmente en el iPhone sin red.
- Moderación y filtrado en el dispositivo: usar preguntas `noul` para decidir si un texto cumple una política, con `p(true)` como umbral configurable y latencia de decenas de milisegundos.
- Extracción de campos estructurados: plantear preguntas `choice` sobre un JSON de estado para mapear valores a categorías conocidas, aprovechando el renderizado `key: value` del contrato de lectura.
- Puntuación de calidad o riesgo: preguntas `score` con niveles ordenados para asignar una nota esperada y una confianza a documentos o respuestas.
- Automatización de flujos en macOS: integrar el paquete Swift `Kev` en apps de escritorio para decidir ramas de un pipeline a partir de un estado JSON, con 29,9 ms por decisión en M4 Max.
- Evaluación de políticas y criterios: comparar la distribución de probabilidad del modelo frente a etiquetas humanas en conjuntos de validación, usando la confianza normalizada como señal de abstención.
- Clasificación por lotes offline: procesar fixtures de cientos de preguntas con el grafo Core AI y la cabeza pointer para generar etiquetas y probabilidades reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el autor reporta resultados de benchmarks en su propia card, pero no se re-miden en este port. Los únicos datos de rendimiento son de latencia: 29,9 ms por decisión de 94 tokens en M4 Max (macOS 27.0, 26A428) y 37,8 ms en iPhone 18 Pro (iOS 27.0, 24A437), medidos en Swift el 2026-10-04.

## Requisitos de hardware

- VRAM/memoria: el grafo fp16 ocupa 1.520 MB; el repositorio completo pesa 3,0 GB.
- GPU recomendadas: Apple Silicon con soporte de Core AI (macOS 27 / iOS 27). Probado en M4 Max e iPhone 18 Pro.
- Cabe en GPU de consumo: sí, en Apple Silicon; no hay soporte documentado para GPU NVIDIA ni AMD.
- Opciones de despliegue: Core AI (`.aimodel`) con el paquete Swift `Kev` del coreai-model-zoo; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 29,9 ms por decisión de 94 tokens en M4 Max y 37,8 ms en iPhone 18 Pro; throughput no disponible.
- El `.aimodel` se especializa en el dispositivo donde se ejecuta (GPU, reshapes frecuentes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-0.8B-CoreAI | ~0,8B | no disponible (128 token ids por llamada) | Decisiones tipadas con probabilidades | apache-2.0 | Hugging Face (Core AI) |
| jaredpalmer/kev-0.8b | ~0,8B | no disponible | Decisiones tipadas con probabilidades | apache-2.0 | Hugging Face (formato original) |
| Qwen3.5-0.8B-Base | ~0,8B | no disponible | Generación de texto | no disponible en la información | Hugging Face |

La comparativa se limita al modelo original y a su base, ya que no se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`.
- No genera texto: cualquier caso de uso que requiera respuestas libres queda fuera del alcance del modelo.
- Contexto limitado: el grafo acepta 128 token ids por llamada y la model card trunca la descripción del límite de fila; documentos largos pueden requerir troceado.
- Dependencia de plataforma: requiere macOS 27 / iOS 27 y Core AI; no hay rutas de despliegue documentadas para Linux o Windows.
- El port no re-mide los benchmarks del autor; la paridad verificada es de probabilidades frente al código fp32, no de calidad predictiva.
- Riesgo de alucinación no aplicable en el sentido generativo, pero las probabilidades calibradas pueden estar mal calibradas fuera de la distribución de entrenamiento.
- La cabeza pointer y la temperatura de calibración son específicas del modelo; modificarlas invalida la calibración.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B-Base, no detalladas aquí.
- El repositorio es de reciente creación y con pocas descargas (41) y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Kev-0.8B-CoreAI
- Modelo base original: https://huggingface.co/jaredpalmer/kev-0.8b/tree/bf75a6a8848ea6960ff2ed108d9ed44c2941174f
- Base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/tree/dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68
- Core AI model zoo: https://github.com/john-rocky/coreai-model-zoo
- Paquete Swift Kev: https://github.com/john-rocky/coreai-model-zoo/tree/main/apps/Kev
- Card del zoo: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/kev-0.8b/README.md
