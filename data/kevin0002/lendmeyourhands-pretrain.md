# kevin0002/LendMeYourHands-pretrain

## Resumen

Lend Me Your Hands (pretrain) es un world action model (WAM) para robótica de manipulación desarrollado por Kaiwen Song y colaboradores (repositorio de usuario kevin0002). El modelo se ha preentrenado exclusivamente con 17.500 horas de vídeo egocéntrico humano, sin una sola hora de datos de robots, durante 90.000 pasos de entrenamiento. Su propósito es servir como punto de partida (inicialización) para el post-entrenamiento en tareas robóticas concretas, demostrando que el vídeo egocéntrico humano es una fuente suficiente para aprender priors de manipulación transferibles.

El modelo parte del modelo base Wan-AI/Wan2.2-TI2V-5B, un modelo generativo vídeo/texto-imagen de aproximadamente 5.000 millones de parámetros, y le añade condicionamiento de cámara mediante PRoPE junto con módulos de codificación de propiocepción y de acción-propiocepción. La relevancia actual reside en que propone una vía de escalado para la robótica basada en datos humanos masivos, evitando la necesidad de grandes volúmenes de teleoperación robótica para la fase de preentrenamiento.

La ficha se centra en el checkpoint `ego_step090000.pt`, publicado bajo licencia MIT, con un tamaño de repositorio de 12,4 GB y pipeline declarado como `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model derivado de Wan-AI/Wan2.2-TI2V-5B con condicionamiento de cámara PRoPE y encoders de propiocepción y acción-propiocepción |
| Parametros totales | No disponible de forma explícita; el modelo base Wan2.2-TI2V-5B tiene aproximadamente 5.000 millones |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`.pt`), con claves `mot`, `proprio_encoder`, `action_proprio_encoder` y `step` |

## Arquitectura y entrenamiento

El modelo se construye sobre Wan-AI/Wan2.2-TI2V-5B, un modelo de difusión/generativo de vídeo de 5B de parámetros, y lo adapta a la tarea de world action modeling: predecir la evolución visual del entorno y las acciones de manipulación a partir de observaciones egocéntricas. Sobre el backbone se incorporan tres componentes clave: condicionamiento de cámara mediante PRoPE (projective positional encoding), un `proprio_encoder` para codificar el estado propioceptivo y un `action_proprio_encoder` para codificar la acción junto con la propiocepción. El checkpoint se carga mediante `wam.training.checkpoint.load_wam_checkpoint`.

El preentrenamiento se realizó únicamente con 17.500 horas de vídeo egocéntrico humano, sin datos de robots, durante 90.000 pasos. Las anotaciones procesadas provienen de OpenAoE y Gen-HumanEgo, publicadas en el dataset `LendMeYourHands-data`. No se detalla en la información disponible el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es precisamente la hipótesis de trabajo: que el preentrenamiento exclusivo con vídeo egocéntrico humano produce una inicialización útil para el post-entrenamiento robótico, algo que el proyecto evalúa con variantes post-entrenadas en LIBERO y RoboTwin 2.0.

## Capacidades

- Modelado de mundo y acción para manipulación robótica: genera/representa la evolución del entorno y las acciones asociadas a partir de observaciones egocéntricas.
- Condicionamiento de cámara mediante PRoPE, que permite incorporar la geometría de la cámara en la predicción.
- Codificación de propiocepción y de acción-propiocepción mediante encoders dedicados.
- Punto de partida para post-entrenamiento en benchmarks robóticos (LIBERO, RoboTwin 2.0).
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; el modelo opera como world action model.

## Casos de uso

- Inicialización para post-entrenamiento en manipulación robótica: cargar `ego_step090000.pt` como checkpoint base y ajustar con datos de teleoperación o demostraciones de un robot concreto, aprovechando los priors de manipulación aprendidos de 17.500 horas de vídeo humano.
- Evaluación de transferencia egocéntrico-a-robot: reproducir el protocolo del paper post-entrenando en LIBERO o RoboTwin 2.0 para medir cuánto del rendimiento proviene del preentrenamiento humano.
- Investigación en world action models: usar el modelo como referencia para estudiar cómo el condicionamiento PRoPE y los encoders de propiocepción afectan a la predicción de acciones.
- Generación de datos sintéticos de manipulación: emplear el modelo de mundo para simular trayectorias y observaciones egocéntricas que augmenten datasets de entrenamiento robótico.
- Planificación basada en modelo: integrar el WAM en un bucle de planificación donde se evalúan acciones candidatas prediciendo su resultado visual antes de ejecutarlas en el robot.
- Benchmarking de representaciones egocéntricas: comparar representaciones aprendidas de vídeo humano frente a alternativas entrenadas con datos de robot en tareas de manipulación estandarizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2612.15069) para los resultados experimentales, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 12,4 GB y el backbone es de aproximadamente 5B de parámetros; en precisión completa (fp32) se requerirían del orden de 20 GB solo para pesos, y en fp16/bf16 alrededor de 10-12 GB, sin contar activaciones ni el coste de generación de vídeo.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del backbone, cabría esperar GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para inferencia en precisión reducida, pero el autor no lo especifica.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga mediante `wam.training.checkpoint.load_wam_checkpoint` del código del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un world action model de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es Wan-AI/Wan2.2-TI2V-5B (aproximadamente 5B parámetros, modelo generativo de vídeo), pero no se ofrecen métricas que permitan una comparativa cuantitativa con otros world action models.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LendMeYourHands-pretrain | ~5B (backbone) | no disponible | no disponible | MIT | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B | ~5B | no disponible | no disponible | no disponible | Hugging Face |
| Otros world action models | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint es únicamente de preentrenamiento: no está ajustado para ninguna tarea robótica concreta y requiere post-entrenamiento antes de su uso en producción.
- Entrenado exclusivamente con vídeo egocéntrico humano (0 horas de datos de robot), por lo que puede existir una brecha de dominio entre la morfología humana y la del robot objetivo.
- No se han publicado resultados de benchmarks en el repositorio; el rendimiento debe verificarse en el paper.
- No se especifican sesgos conocidos, limitaciones de idioma ni de contexto.
- Riesgo de alucinación visual en la generación/predicción del modelo de mundo: no cuantificado en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Wan-AI/Wan2.2-TI2V-5B, cuya licencia no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin0002/LendMeYourHands-pretrain
- Variante post-entrenada en LIBERO: https://huggingface.co/kevin0002/LendMeYourHands-libero
- Variante post-entrenada en RoboTwin 2.0: https://huggingface.co/kevin0002/LendMeYourHands-robotwin
- Dataset de anotaciones egocéntricas: https://huggingface.co/datasets/kevin0002/LendMeYourHands-data
- Paper: https://arxiv.org/abs/2612.15069
- Código: https://github.com/kevin2000A/LendMeYourHands
- Página del proyecto: https://kevin2000a.github.io/lend_me_your_hands/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
