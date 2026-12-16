# EnderXie2024/Tutor-Velm

## Resumen

Tutor-Velm es un conjunto de adaptadores LoRA y trayectorias de evaluación publicados por el usuario EnderXie2024 en Hugging Face, fruto de experimentos de GRPO (Group Relative Policy Optimization) para entrenar a un tutor basado en Qwen/Qwen3.5-9B frente a estudiantes simulados. Forma parte del piloto "teachlab RQ3", cuyo objetivo es medir si la puntuación de recompensa y la puntuación de un "gold learner" evolucionan de forma correlacionada durante el entrenamiento.

El repositorio no contiene un modelo completo, sino múltiples ejecuciones (runs) con adaptadores LoRA de rango 32 (aproximadamente 223 MB cada uno) guardados en puntos de control cada 10 pasos, junto con ficheros JSONL de trayectorias de entrenamiento y evaluación. El modelo base es Qwen3.5-9B con modo thinking activado y un límite de respuesta de 12.000 tokens.

Su relevancia es metodológica más que de producto: sirve como material reproducible para investigar el alineamiento de tutores mediante RL, comparar distintos tipos de estudiante de recompensa (notas reales, diálogo simulado, student-sim, roleplay) y analizar la brecha entre recompensa y rendimiento real del aprendiz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B) con adaptadores LoRA de rango 32 |
| Parametros totales | No disponible (modelo base de 9B; adaptadores LoRA de ~223 MB cada uno) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (limite de respuesta configurado en 12.000 tokens) |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros, y se adapta mediante LoRA de rango 32 con una tasa de aprendizaje de 3e-5 y semilla 0. El entrenamiento utiliza GRPO con modo thinking activado y un tope de 12.000 tokens por respuesta. En cada paso se procesan 8 casos con 8 sesiones muestreadas por caso (grupo de 8), con 100 pasos planificados por ejecución.

Cada ejecución entrena al tutor contra un "reward student" distinto y evalúa contra un "gold learner" en sesiones reservadas. Las variantes documentadas incluyen `notes_real` (recompensa y gold coinciden en `learner-notes`), `notes_dialogue`, `notes_studentsim`, `notes_roleplay`, `notes_nomisc` y `table_nomisc`, además de las variantes `-table`. La evaluación se realiza cada 10 pasos sobre 60 sesiones reservadas, con un error estándar de ruido aproximado de 0,035. Los puntos de control se etiquetan como `s<k>`, donde `s0` corresponde al modelo base sin adaptador.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) con respuestas de hasta 12.000 tokens.
- Tutoría conversacional multi-turno orientada a sesiones de aprendizaje simuladas.
- Capacidad de adaptación mediante LoRA a distintos perfiles de estudiante (notas, diálogo, student-sim, roleplay).
- Evaluación reproducible mediante trayectorias registradas en ficheros JSONL comprimidos.
- Soporte de entrenamiento con GRPO y seguimiento de métricas de recompensa, KL, sesiones fallidas y tiempos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, visión, audio y otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en RL para tutoría: el repositorio permite reproducir experimentos de GRPO comparando distintos estudiantes de recompensa y analizar la correlación entre recompensa y rendimiento del gold learner.
- Análisis de alineamiento de recompensas: los ficheros `evals.jsonl` y `steps.jsonl` permiten estudiar la deriva entre la métrica optimizada y la métrica objetivo a lo largo de 100 pasos.
- Estudio de la brecha sim-to-real en educación: las variantes `notes_real` frente a `notes_dialogue`, `notes_studentsim` y `notes_roleplay` sirven para medir cuánto se degrada el rendimiento al sustituir estudiantes reales por simulados.
- Evaluación de adaptadores LoRA en producción educativa: los adaptadores de ~223 MB pueden cargarse sobre Qwen3.5-9B para desplegar un tutor especializado sin reentrenar el modelo base.
- Comparación de configuraciones de evaluación: los puntos de control `s10`, `s20`, etc. permiten trazar curvas de aprendizaje y decidir en qué paso conviene detener el entrenamiento.
- Reproducibilidad de experimentos: los ficheros `args.json` documentan los hiperparámetros exactos de cada ejecución, lo que facilita la réplica por terceros.
- Análisis de fallos y truncamientos: los campos `failed` y `truncated` en `steps.jsonl` permiten diagnosticar problemas de estabilidad durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; para un modelo base de 9B en precisión completa se requiere aproximadamente 18-20 GB, y en cuantización de 8 bits alrededor de 10 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, cabría esperar GPU de 24 GB o superiores (RTX 4090, A100, H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; los adaptadores LoRA (~223 MB) son ligeros, pero el modelo base de 9B condiciona el requisito.
- Opciones de despliegue: no disponibles en la información proporcionada; al tratarse de adaptadores PEFT, sería compatible con frameworks que soporten LoRA sobre Qwen3.5-9B (vLLM, TGI, transformers con PEFT), aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tutor-Velm (EnderXie2024) | Base 9B + LoRA rango 32 | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No disponible | Hugging Face |
| Otros tutores LoRA sobre Qwen | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene adaptadores LoRA y trayectorias de evaluación, no un modelo listo para producción; requiere cargar el modelo base Qwen/Qwen3.5-9B por separado.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados; el comportamiento multilingüe depende del modelo base.
- Los resultados son de un piloto de investigación (teachlab RQ3) con 0 descargas y 0 likes; no hay validación externa publicada.
- El ruido de evaluación es de aproximadamente 0,035 de error estándar, lo que limita la precisión de las comparaciones entre ejecuciones.
- Los ficheros `evals.jsonl`, `steps.jsonl` y `args.json` pueden estar adelantados respecto a la carpeta `s<k>` más reciente, según advierte la propia model card.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- El límite de 12.000 tokens por respuesta puede truncar sesiones de tutoría largas.

## Enlaces

- Hugging Face: https://huggingface.co/EnderXie2024/Tutor-Velm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
