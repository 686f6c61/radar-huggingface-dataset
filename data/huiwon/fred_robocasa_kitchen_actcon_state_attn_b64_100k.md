# huiwon/fred_robocasa_kitchen_actcon_state_attn_b64_100k

## Resumen

FRED (siglas de la arquitectura descrita en la model card) es un modelo de tipo world-action model orientado a robótica, desarrollado por el usuario huiwon. Combina un video diffusion transformer (DiT) basado en Wan2.2-TI2V-5B con un action DiT, y ha sido entrenado sobre el entorno RoboCasa kitchen (variante `robocasa_mg_gr00t_300`) para predecir acciones de robot y estados futuros a partir de observaciones visuales y del estado del robot.

El checkpoint publicado corresponde a un entrenamiento de 100 000 pasos con batch global 64 sobre 4 GPU H200 (16 clips por rank, sin acumulación de gradientes). La variante `actcon_state_attn` incorpora un término contrastivo de distancia de acción (`action-distance contrastive term`) con attention pooling, donde la distancia se calcula sobre los estados futuros medidos del robot en lugar de sobre las acciones comandadas integradas (`action_contrast_source=state`): pose EEF relativa al paso actual y apertura de dedos en los instantes de frame futuros.

Es relevante porque ejemplifica el patrón actual de world-action models para manipulación robótica: un backbone de difusión de vídeo de gran escala reutilizado como modelo de mundo, acoplado a un cabezal de acciones, con entrenamiento a escala de cientos de miles de pasos en hardware de数据中心 (4x H200). El repositorio pesa 32,8 GB y se distribuye en formato safetensors con licencia `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video diffusion transformer (DiT) basado en Wan2.2-TI2V-5B + action DiT (world-action model) |
| Parametros totales | no disponible (el backbone de vídeo es de ~5B según la nomenclatura Wan2.2-TI2V-5B; el total exacto no se indica) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas declaradas) |
| Licencia | other |
| Formato de pesos | safetensors (checkpoint-100000/ tal como lo escribió el trainer, sin optimizer.pt) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de world-action model: un backbone de difusión de vídeo (Wan2.2-TI2V-5B, un DiT de 5B parámetros para texto-imagen-a-vídeo) que actúa como modelo de mundo, combinado con un action DiT que genera las acciones del robot. La variante `actcon_state_attn` añade un término contrastivo de distancia de acción con attention pooling; la distancia se toma sobre los estados futuros medidos del robot (pose EEF relativa al paso actual y apertura de dedos en los instantes de frame futuros) en lugar de sobre las acciones comandadas integradas, lo que según la model card corresponde a `action_contrast_source=state`.

El entrenamiento se realizó con batch global 64 sobre 4 GPU H200 (16 clips por rank, sin acumulación de gradientes) durante 100 000 pasos, sobre el dataset RoboCasa kitchen en la variante `robocasa_mg_gr00t_300`. El repositorio incluye `checkpoint-100000/` (sin `optimizer.pt`), `experiment_cfg/` con la configuración resuelta, estadísticas del dataset y configuración del modelo, y `processor/`. El código del proyecto es privado (`huiwon-jang/FRED`, basado en `suhyeok-jang/FRED`, rama `huiwon/robodojo` en el commit `59140d6`). No se detallan en la información disponible el número de tokens de vídeo, la composición exacta del dataset ni si hubo RLHF/DPO.

## Capacidades

- Predicción de acciones robóticas y estados futuros en entornos de manipulación de cocina (RoboCasa kitchen).
- Modelado de mundo mediante difusión de vídeo: generación de frames futuros condicionada por observaciones y acciones.
- Condicionamiento en estado del robot (pose EEF, apertura de dedos) además de la observación visual.
- Término contrastivo de distancia de acción sobre estados medidos, orientado a mejorar la discriminación entre trayectorias.
- No se declaran capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Evaluación de políticas de manipulación en RoboCasa kitchen: el modelo puede utilizarse como política o como modelo de mundo para simular rollouts en tareas de cocina, aprovechando el entrenamiento específico sobre `robocasa_mg_gr00t_300`.
- Modelado de mundo para planificación: al predecir frames futuros y estados del robot (pose EEF, apertura de dedos), permite evaluar trayectorias candidatas antes de ejecutarlas en el robot real.
- Aprendizaje por imitación con datos de demostración: el checkpoint de 100K pasos sirve como inicialización para fine-tuning en tareas de manipulación con datos propios.
- Investigación en representaciones contrastivas para robótica: la variante `actcon_state_attn` permite comparar el efecto de calcular la distancia contrastiva sobre estados medidos frente a acciones integradas.
- Generación de datos sintéticos de vídeo robótico: el backbone de difusión de vídeo puede emplearse para aumentar datasets de manipulación con clips plausibles condicionados por acciones.
- Reproducción de experimentos a escala: el repositorio incluye la configuración resuelta (`experiment_cfg/`) y el processor, lo que facilita reproducir el pipeline de entrenamiento e inferencia en clústeres con H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 32,8 GB en safetensors; como referencia, un backbone de difusión de vídeo de ~5B parámetros en precisión completa ronda decenas de GB, pero no se confirma la precisión de los pesos publicados.
- GPU recomendadas: el entrenamiento se realizó en 4x NVIDIA H200; para inferencia se espera hardware de clase数据中心 (H100/H200/A100) aunque no se especifica.
- Cabe en GPU consumer: no disponible; no se indica que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni frameworks específicos de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia contextual, el backbone declarado es Wan2.2-TI2V-5B, pero no se aportan métricas ni comparativas con otras world-action models.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fred_robocasa_kitchen_actcon_state_attn_b64_100k | no disponible (~5B backbone) | no disponible | no disponible | other | Hugging Face (huiwon) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos concretos; es necesario revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Modelo especializado en un único entorno (RoboCasa kitchen, variante `robocasa_mg_gr00t_300`); no se declara generalización a otras tareas o dominios.
- No se declaran capacidades lingüísticas ni multilingües; no es adecuado para tareas de texto.
- El código del proyecto es privado (`huiwon-jang/FRED`), lo que limita la reproducibilidad completa del pipeline de entrenamiento e inferencia.
- El checkpoint se publica sin `optimizer.pt`, por lo que no permite reanudar el entrenamiento tal cual.
- No hay benchmarks ni métricas publicadas que permitan evaluar el rendimiento real del modelo.
- Riesgo de alucinación en el sentido de predicciones de vídeo/estado no fieles a la dinámica real: no se aportan medidas de error de predicción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/fred_robocasa_kitchen_actcon_state_attn_b64_100k
- Código base (privado, referenciado en la model card): huiwon-jang/FRED, rama `huiwon/robodojo`, commit `59140d6`
- Repositorio base referenciado: suhyeok-jang/FRED
- Documentación referenciada en la model card: `docs/action_contrast.md` (claves `ac_*`)
