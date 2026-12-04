# lambda-humanoid/lambda0-humano-checkpoints

## Resumen

λ₀ HUMANO Checkpoints es una colección de puntos de control (checkpoints) de robótica para el benchmark HUMANO, desarrollada por el usuario lambda-humanoid y publicada bajo licencia Apache 2.0. Se trata del modelo λ₀ de 2B parámetros, inicializado desde el checkpoint de mid-training [`lambda0-midtrain-100k`](https://huggingface.co/lambda-humanoid/lambda0-midtrain-100k) y ajustado de forma independiente para cada suite del benchmark mediante aprendizaje por imitación (velocity prediction) sobre demostraciones in-distribution.

El modelo resuelve el problema de la loco-manipulación en robótica humanoide: dado un estado propioceptivo de 46 dimensiones y una instrucción, genera una acción de 78 dimensiones bajo el contrato `robot_sonic_dex3`. Es relevante ahora porque el benchmark HUMANO agrupa tareas de manipulación y locomoción con distintos niveles de dificultad, y esta colección ofrece checkpoints autocontenidos listos para inferencia por suite, lo que facilita la evaluación reproducible de políticas robóticas.

Cada subdirectorio de suite incluye pesos en safetensors, configuración, tokenizador, plantilla de chat y un bundle de datos con estadísticas de normalización calculadas estrictamente sobre el split de entrenamiento de esa suite. El repositorio ocupa 14,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de política robótica λ₀, 2B parámetros, predicción de velocidad) |
| Parametros totales | 2B (según nomenclatura λ₀ (2B)) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible; la model card describe el modelo como λ₀ de 2B parámetros y especifica que los checkpoints se inicializan desde el checkpoint de mid-training de etapa II `lambda0-midtrain-100k` y se ajustan de forma independiente por suite con 20.000 pasos de optimización, batch global de 512 y predicción de velocidad. El contrato de entrada/salida es `robot_sonic_dex3`: 46 dimensiones de estado propioceptivo y 78 dimensiones de acción, con `id=5`.

El ajuste se realiza sobre demostraciones in-distribution de cada suite. El bundle de datos incluye estadísticas de normalización `q01/q99` calculadas estrictamente sobre el split de entrenamiento de la suite correspondiente, con protección de escala (`scale=1.0`) en las dimensiones constantes del pulgar 64 y 71. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de acciones de loco-manipulación para robots humanoides bajo el contrato `robot_sonic_dex3` (46D estado / 78D acción).
- Políticas ajustadas por suite del benchmark HUMANO: Basic, Advanced y Movement disponibles; Object, Goal, Condition, Spatial y Long en progreso o en cola.
- Inferencia autocontenida: cada subdirectorio incluye pesos, configuración, tokenizador, plantilla de chat y estadísticas de normalización.
- Normalización por suite con cuantiles `q01/q99` calculados sobre el split de entrenamiento.
- Soporte de instrucciones mediante plantilla de chat (`chat_template.jinja`).
- Tool calling: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluación reproducible en el benchmark HUMANO: cargar el checkpoint de la suite `basic/` y ejecutar la política sobre las demostraciones de evaluación para obtener métricas comparables entre métodos.
- Investigación en loco-manipulación humanoide: usar los checkpoints por suite para estudiar cómo el ajuste in-distribution afecta al rendimiento en tareas de locomoción frente a manipulación.
- Desarrollo de pipelines de robótica con contrato estandarizado: integrar el modelo en un bucle de control que consuma el estado propioceptivo de 46D y emita acciones de 78D bajo `robot_sonic_dex3`.
- Fine-tuning sobre datos propios: partir del checkpoint de mid-training `lambda0-midtrain-100k` o de los checkpoints por suite y ajustar con nuevas demostraciones manteniendo el contrato de estado/acción.
- Reproducción de experimentos: descargar únicamente la suite necesaria con `hf download ... --include "basic/*"` para reducir el consumo de disco frente a los 14,4 GB del repositorio completo.
- Análisis de normalización: reutilizar el `data_bundle/stats/*.json` de cada suite para auditar la distribución de estados y acciones y detectar dimensiones constantes (pulgar 64 y 71) con protección de escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (14,4 GB) incluye varios checkpoints de 2B parámetros en safetensors; en precisión de 16 bits un checkpoint de 2B ocupa aproximadamente 4 GB, pero no se confirma el formato de precisión.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline declarado es `robotics`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de loco-manipulación humanoide ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Cobertura incompleta del benchmark: solo las suites Basic, Advanced y Movement están entrenadas con 20.000 pasos; Object está en progreso y Goal, Condition, Spatial y Long están en cola.
- Cada checkpoint está ajustado de forma independiente sobre su suite; no se garantiza generalización cruzada entre suites.
- Las estadísticas de normalización están calculadas estrictamente sobre el split de entrenamiento de cada suite, por lo que su uso fuera de esa distribución puede degradar el rendimiento.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales ni condiciones de atribución específicas más allá de las de la licencia.
- El repositorio no registra descargas ni likes, y los checkpoints se publicaron en diciembre de 2026; no hay evidencia de validación externa.
- No se especifican requisitos de seguridad física para el despliegue en robots reales; el uso en hardware físico requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/lambda-humanoid/lambda0-humano-checkpoints
- Checkpoint de mid-training: https://huggingface.co/lambda-humanoid/lambda0-midtrain-100k
- Benchmark HUMANO: https://github.com/Symbiosis-Robotics/HUMANO
