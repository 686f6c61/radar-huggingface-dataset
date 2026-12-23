# jcmps/privileged-distillation-encoders

## Resumen

`jcmps/privileged-distillation-encoders` es un repositorio de investigación publicado por el usuario jcmps que agrupa 30 encoders entrenados en el marco de una tesis doctoral sobre destilación de conocimiento con información privilegiada (*privileged information distillation*). Todos los modelos parten de `thomas-sounack/BioClinical-ModernBERT-base`, un encoder de la familia ModernBERT especializado en texto clínico en inglés, y se han ajustado sobre el dataset `jcmps/medcasereasoning-ddx`, orientado a razonamiento diagnóstico en formato de elección múltiple.

El problema que aborda es el de la destilación cuando el profesor dispone de una señal adicional (una traza de razonamiento enmascarada) que el estudiante no verá en inferencia. El repositorio incluye profesores que leen la traza, profesores de autodestilación, profesores con trazas permutadas (control), estudiantes destilados de cada uno, un baseline entrenado solo con la respuesta y varias ablaciones de hiperparámetros (peso de imitación beta, peso de representación gamma y temperatura tau).

Su relevancia es metodológica más que de producto: no es un modelo listo para producción, sino un conjunto de checkpoints reproducibles para estudiar cómo transferir razonamiento privilegiado a un encoder clínico compacto. El repo ocupa 17,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernBERT, variante BioClinical-ModernBERT-base) |
| Parametros totales | No disponible (no se indica el tamaño exacto de los checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BioClinical-ModernBERT-base, no especificada en la información) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` por carpeta, estado de `distill.model.Ranker`) |

## Arquitectura y entrenamiento

Cada checkpoint es un encoder ModernBERT ajustado que puntúa pares (opción, caso) a partir del estado `[CLS]`. Los profesores que leen la traza reciben el caso seguido de la traza enmascarada; los profesores de autodestilación leen solo el caso; los profesores con traza permutada leen el caso junto a la traza de otro caso como control. Los estudiantes se destilan de cada profesor con los hiperparámetros tau = 2, beta = 0,5 y gamma = 7, y se publican ablaciones de beta (0, 0,25, 0,75), gamma (0, 3,5, 14, 28) y tau (1, 4). También hay profesores "alcanzables" anclados a los objetivos de autodestilación (mu = 1) y sus estudiantes correspondientes, además de un baseline `answer_only` entrenado únicamente con la respuesta.

El dataset de entrenamiento es `jcmps/medcasereasoning-ddx`, de razonamiento diagnóstico en elección múltiple. No se documentan en la información disponible el número de tokens, la composición del corpus ni si hubo etapas de RLHF o DPO (poco habituales en un encoder de clasificación). Cada carpeta incluye `config.json` con los argumentos de la ejecución, `log.jsonl` y `summary.json`, lo que facilita la reproducibilidad.

## Capacidades

- Puntuación de opciones en tareas de elección múltiple sobre casos clínicos (pipeline `multiple-choice`).
- Reranking de diagnósticos diferenciales a partir de un caso y sus opciones candidatas.
- Extracción de representaciones del estado `[CLS]` para clasificación y ranking.
- Destilación de conocimiento con información privilegiada: los checkpoints de estudiante imitan a profesores que vieron trazas de razonamiento.
- Uso como banco de experimentos: ablaciones de hiperparámetros y controles con trazas permutadas.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso autónomo: es un encoder discriminativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en destilación con información privilegiada: comparar estudiantes destilados de profesores con traza frente a profesores de autodestilación y controles permutados para medir cuánto razonamiento se transfiere realmente.
- Reranking de diagnósticos diferenciales: dado un caso clínico y una lista de diagnósticos candidatos, el encoder puntúa cada par (opción, caso) y ordena las opciones por probabilidad.
- Evaluación reproducibilidad de tesis: el repositorio incluye logs, configuraciones y resúmenes por ejecución, lo que permite replicar las curvas de la tesis con el script `evaluation.predict`.
- Estudio de ablaciones: los checkpoints con beta, gamma y tau variados permiten analizar la sensibilidad del estudiante a los pesos de imitación, representación y temperatura sin reentrenar.
- Baseline para sistemas de apoyo al diagnóstico: `answer_only` sirve como referencia mínima frente a la que medir mejoras introducidas por trazas o destilación.
- Filtrado previo en pipelines clínicos de NLP: usar el encoder como primera etapa de scoring sobre candidatos antes de un modelo generativo más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 17,9 GB, pero cada checkpoint individual es un encoder ModernBERT-base; el tamaño exacto por carpeta no está disponible en la información.
- VRAM estimada para inferencia de un único checkpoint: no disponible con precisión; por el tamaño típico de un encoder base, cabría en GPUs consumer (RTX 3060/4090) en fp16, aunque no se documenta.
- GPU recomendadas: no disponibles en la información; para evaluación por lotes sobre el dataset completo se recomienda una GPU con al menos 16 GB, sin dato oficial.
- Despliegue: el autor proporciona código propio (`diagnostic-reranking-privileged-traces`) con `python -m evaluation.predict --run runs/<name>`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jcmps/privileged-distillation-encoders` | No disponible | No disponible | Elección múltiple clínica | MIT | Hugging Face (0 descargas) |
| `thomas-sounack/BioClinical-ModernBERT-base` | No disponible en la información | No disponible | Encoder clínico base | No disponible en la información | Hugging Face |
| Baseline `answer_only` (incluido en el repo) | No disponible | No disponible | Elección múltiple clínica | MIT | Incluido en el mismo repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa.
- Solo inglés: no apto para casos clínicos en castellano u otros idiomas.
- Es un encoder discriminativo: no genera explicaciones ni texto; cualquier uso conversacional requeriría otro modelo.
- Riesgo de alucinación bajo en el sentido generativo, pero el scoring puede estar sesgado por la distribución del dataset `medcasereasoning-ddx`; no se documentan sesgos específicos.
- Licencia MIT permite uso comercial, pero el modelo base (`BioClinical-ModernBERT-base`) tiene su propia licencia no verificada en esta información; conviene comprobarla antes de uso comercial.
- Los profesores con traza permutada son controles experimentales, no modelos destinados a uso real.
- No se documentan longitudes de contexto ni requisitos de hardware; cualquier despliegue debe validarse empíricamente.
- El repositorio agrupa 30 checkpoints en 17,9 GB; descargar el repo completo es innecesario si solo se quiere un estudiante concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcmps/privileged-distillation-encoders
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base
- Dataset: https://huggingface.co/datasets/jcmps/medcasereasoning-ddx
- Código de evaluación: https://github.com/jcmps/diagnostic-reranking-privileged-traces
