# kevin0002/LendMeYourHands-pretrain

## Resumen

LendMeYourHands-pretrain es un world-action model (WAM) desarrollado por el usuario kevin0002, orientado a robótica de manipulación y entrenado exclusivamente con vídeo egocéntrico humano: 17.500 horas de grabaciones en primera persona y cero horas de datos de robot. El modelo parte de Wan-AI/Wan2.2-TI2V-5B, un modelo generativo de vídeo de 5.000 millones de parámetros, y se presenta como checkpoint de inicialización para posterior entrenamiento (post-training) sobre datos de robot.

El interés técnico reside en su planteamiento de transferencia: aprender la dinámica de la manipulación a partir de manos humanas y reutilizar ese conocimiento como punto de partida para políticas robóticas. El entrenamiento se realizó durante 90.000 pasos con condicionamiento de cámara PRoPE (projective positional encoding), una técnica que incorpora la geometría de la cámara en la atención para mejorar la coherencia espacial en vídeo generado.

El repositorio ocupa 12,4 GB y contiene los pesos en formato PyTorch (`.pt`), no en safetensors ni GGUF. Se distribuye bajo licencia MIT y no está pensado para inferencia directa de usuario final, sino como base para investigación en modelos de mundo aplicados a robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model derivado de Wan2.2-TI2V-5B (transformer de difusión para vídeo) |
| Parametros totales | 5B (heredados del modelo base Wan2.2-TI2V-5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, archivo `ego_step090000.pt`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Wan2.2-TI2V-5B, un transformer de difusión texto-imagen-a-vídeo de 5.000 millones de parámetros. Sobre esa base, el autor añade módulos específicos para el WAM: `mot` (modelo de movimiento o tokens de acción), `proprio_encoder` (codificador de propiocepción), `action_proprio_encoder` (codificador conjunto de acción y propiocepción) y un contador de `step`. La carga de pesos se realiza mediante `wam.training.checkpoint.load_wam_checkpoint`, lo que confirma que el artefacto es un checkpoint de entrenamiento y no un modelo listo para `transformers`.

El entrenamiento consistió en 90.000 pasos sobre 17.500 horas de vídeo egocéntrico humano, sin ningún dato de robot. La innovación destacada es el condicionamiento de cámara mediante PRoPE (projective positional encoding), que inyecta la matriz de proyección de la cámara en el mecanismo de atención para que el modelo respete la geometría 3D de la escena. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Modelado de dinámica de manipulación a partir de vídeo egocéntrico humano.
- Codificación de propiocepción y acciones mediante módulos dedicados (`proprio_encoder`, `action_proprio_encoder`).
- Condicionamiento de cámara con PRoPE para coherencia geométrica en la generación de vídeo.
- Punto de partida (inicialización) para post-entrenamiento en robots manipuladores.
- Generación de vídeo condicionada a texto e imagen, heredada del modelo base Wan2.2-TI2V-5B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible como capacidades de usuario final.

## Casos de uso

- Inicialización de políticas robóticas: el checkpoint sirve como punto de partida antes de hacer fine-tuning sobre datos de robot (por ejemplo, los repositorios LIBERO o RoboTwin 2.0 del mismo autor), reduciendo la cantidad de datos de robot necesarios.
- Investigación en modelos de mundo: permite estudiar cómo se aprende la dinámica física de la manipulación a partir de vídeo humano y cómo se transfiere a un agente.
- Pre-entrenamiento con datos egocéntricos a escala: el pipeline de 17.500 horas y los datos procesados publicados (OpenAoE y Gen-HumanEgo) sirven de referencia para replicar entrenamientos con vídeo en primera persona.
- Generación de vídeo condicionado para simulación: al heredar Wan2.2-TI2V-5B, puede generar secuencias de vídeo que alimenten entornos simulados de manipulación.
- Estudio de condicionamiento geométrico: PRoPE permite investigar cómo la codificación de cámara afecta a la coherencia espacial en tareas de manipulación.
- Base para benchmarks de manipulación: combinado con las variantes LIBERO y RoboTwin, permite comparar el efecto del post-entrenamiento sobre un mismo preentrenamiento egocéntrico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5B parámetros en precisión completa (fp32) se requieren aproximadamente 20 GB solo para pesos, y en bf16 unos 10 GB, más memoria para activaciones y vídeo.
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar A100, H100 o RTX 4090 para bf16, pero no está confirmado por el autor.
- Cabe en GPU de consumo: no confirmado; probablemente en RTX 4090 (24 GB) en bf16, pero sin validación publicada.
- Opciones de despliegue: carga mediante el código del repositorio `wam.training.checkpoint.load_wam_checkpoint`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LendMeYourHands-pretrain | 5B | no disponible | MIT | Hugging Face (repo 12,4 GB) | WAM egocéntrico, checkpoint de entrenamiento |
| Wan-AI/Wan2.2-TI2V-5B | 5B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base generativo de vídeo |
| Alternativas de world-action models | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo listo para inferencia de usuario final: es un checkpoint de entrenamiento que requiere el código `wam` y carga mediante funciones específicas.
- Entrenado exclusivamente con vídeo humano egocéntrico; no ha visto datos de robot, por lo que su rendimiento directo en manipulación robótica no está validado sin post-entrenamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas; al ser un modelo de vídeo/robótica, el concepto de alucinación se traduce en generación de dinámicas físicamente inconsistentes, no evaluadas en la información disponible.
- Sin datos de benchmarks ni de latencia/throughput, no es posible estimar su calidad relativa frente a alternativas.
- La licencia MIT permite uso comercial, pero el modelo base Wan2.2-TI2V-5B puede tener condiciones propias que conviene verificar antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación comunitaria.
- No se especifican requisitos de hardware ni formatos de cuantización, lo que dificulta el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin0002/LendMeYourHands-pretrain
- Variante post-entrenada en LIBERO: https://huggingface.co/kevin0002/LendMeYourHands-libero
- Variante post-entrenada en RoboTwin 2.0: https://huggingface.co/kevin0002/LendMeYourHands-robotwin
- Dataset de anotaciones egocéntricas: https://huggingface.co/datasets/kevin0002/LendMeYourHands-data
- Código: https://github.com/kevin2000A/LendMeYourHands
- Página del proyecto: https://kevin2000a.github.io/lend_me_your_hands/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
