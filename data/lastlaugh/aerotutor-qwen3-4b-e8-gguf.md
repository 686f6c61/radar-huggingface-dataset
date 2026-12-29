# lastlaugh/AeroTutor-Qwen3-4B-E8-GGUF

## Resumen

AeroTutor E8 es un adaptador LoRA en formato GGUF para el modelo base Qwen/Qwen3-4B, desarrollado por el usuario lastlaugh como parte del proyecto AeroTutor, una aplicación que reproduce vuelos grabados y explica lecturas de instrumentación apoyándose en pasajes del manual de la FAA. El adaptador no contiene el modelo base: es un fichero de 66 MB que se aplica sobre Qwen3-4B cuantizado en Q4_K_M y se ejecuta con llama.cpp.

El modelo resuelve un problema muy acotado: responder preguntas de aviación y telemetría de vuelo en inglés, citando fragmentos de manuales y reconociendo cuándo la evidencia disponible no permite responder. Se entrenó con QLoRA (4-bit NF4 con doble cuantización) sobre 389 ejemplos de entrenamiento y 78 de validación procedentes de SQuAD 2.0, Dolly 15K, preguntas del manual FAA-H-8083-25C y lecturas de telemetría del dataset NGAFID GATS y de grabaciones de X-Plane.

Su relevancia es limitada y de nicho: es un ejemplo de adaptación de bajo coste (26 minutos en una NVIDIA T4) de un modelo de 4B para un dominio técnico concreto, pero la propia model card advierte de que la evaluación es exploratoria y no muestra una mejora global frente al modelo base. Está pensado exclusivamente para educación y simulación, no para decisiones reales de vuelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 16, dropout 0.05) sobre Qwen/Qwen3-4B; el adaptador se distribuye en GGUF para llama.cpp |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3-4B (tamaño no verificado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se probó con el base en GGUF Q4_K_M; el entrenamiento usó QLoRA 4-bit NF4 con doble cuantización |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 para el adaptador; el modelo base Qwen3-4B es Apache 2.0 |
| Formato de pesos | GGUF (adapter.gguf, 66 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B (revisión `1cfa9a7208912126459214e8b04321603b3df60c`) mediante LoRA de rank 16, alpha 16 y dropout 0.05 en todas las capas de atención y feed-forward. El entrenamiento fue un ajuste supervisado con QLoRA en 4-bit NF4 con doble cuantización, calculando la pérdida únicamente sobre los tokens de respuesta. Se usó una tasa de aprendizaje de 2e-4, un 10 % de warm-up, 8 ejemplos por actualización, 3 épocas y semilla 42. El checkpoint elegido fue el de la época 2 (la de menor pérdida de validación: 0.851, 0.805 y 0.829 en las tres épocas). Todo el entrenamiento se completó en 26 minutos sobre una única NVIDIA T4, con Transformers 5.24.1, PEFT 0.22.0, bitsandbytes 0.51.0 y el conversor de llama.cpp.

Los datos de entrenamiento son 389 ejemplos de entrenamiento y 78 de validación: 100 de SQuAD 2.0 (40 sin respuesta), 200 de Dolly 15K en modalidad closed QA, 36 preguntas del manual FAA-H-8083-25C y 53 de telemetría. Las preguntas sin respuesta de SQuAD recibieron una frase fija de rechazo, y la telemetría se redujo a extractos cortos de seis lecturas con cambios calculados por código. La model card indica que la mayoría de los enunciados de aviación y telemetría se redactaron con ChatGPT y fueron revisados por el propietario del proyecto, y que Claude ayudó a escribir el código de entrenamiento y el formateo de lecturas, sin redactar ninguna respuesta de entrenamiento.

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas de aviación y telemetría de vuelo.
- Respuesta a preguntas sobre pasajes del manual de la FAA y sobre lecturas de instrumentación.
- Reconocimiento parcial de evidencia insuficiente: en la evaluación, el adaptador identificó la falta de evidencia en 5 de 9 casos (frente a 6 de 9 del base).
- Citación de fragmentos de manual, aunque con calidad limitada (puntuación de 0.30 en la métrica de que la cita respalde la afirmación).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Formación en cabina con AeroTutor: el adaptador se selecciona como alternativa al modelo base para explicar lecturas de instrumentos durante la reproducción de vuelos grabados, apoyándose en pasajes del manual FAA-H-8083-25C.
- Estudio de procedimientos de aviación: preguntas y respuestas sobre contenidos del manual de la FAA, útil en entornos de simulación y aula.
- Análisis de telemetría de vuelo en educación: interpretación de extractos de seis lecturas del dataset NGAFID GATS y de grabaciones de X-Plane, con cambios calculados por código.
- Investigación sobre adaptación de bajo coste: el repositorio incluye `run.json` con la configuración completa, el historial de pérdidas y los hashes, lo que permite reproducir el experimento en una sola T4.
- Evaluación de metodologías QLoRA en dominios técnicos: sirve como caso de estudio de ajuste fino con pérdida solo en tokens de respuesta y validación por hashes.
- Integración en pipelines locales con llama.cpp: al ser un GGUF de 66 MB sobre un base cuantizado Q4_K_M, se puede desplegar en equipos modestos con Vulkan para demos y pruebas internas.
- No se recomienda su uso como asistente general ni para asesoramiento operativo real, según la propia model card.

## Benchmarks y rendimiento

Evaluación exploratoria sobre 24 casos de prueba de AeroTutor congelados antes del entrenamiento, con prompts, evidencia y ajustes idénticos para el modelo base y para E8, puntuados por un asistente de IA sin conocer los nombres de los modelos:

| Métrica (puntuación asistida por IA) | Modelo base | E8 |
|---|---:|---:|
| Respuestas con afirmación no respaldada | 10 de 24 | 7 de 24 |
| Finalización de tarea (0 a 1) | 0.71 | 0.69 |
| Corrección factual de las conclusiones (0 a 1) | 0.71 | 0.80 |
| La cita respalda la afirmación (0 a 1) | 0.74 | 0.30 |
| Reconoce evidencia ausente | 6 de 9 | 5 de 9 |
| Rechaza sin necesidad | 0 de 15 | 2 de 15 |

El propietario del proyecto puntuó además cuatro respuestas de cada modelo: las afirmaciones no respaldadas fueron iguales (2 de 4 en ambos) y la finalización de tarea fue 0.75 para E8 frente a 0.50 para el base. La model card concluye que los resultados son exploratorios y no muestran una mejora global; por ese motivo, el modelo base sin modificar es la opción por defecto en AeroTutor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador pesa 66 MB y se aplica sobre Qwen3-4B en GGUF Q4_K_M; el requisito real lo marca el modelo base cuantizado, cuyo tamaño de pesos no se detalla en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA T4; la inferencia se probó con llama.cpp y Vulkan, sin GPU concreta especificada.
- GPU de consumo: no se indica compatibilidad con GPU de consumo específicas; al ser un base de 4B en Q4_K_M es plausible que quepa en GPU de consumo, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: llama.cpp (probado con Vulkan) y el servidor de inferencia incluido en AeroTutor (`scripts.run_inference_server`); no se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AeroTutor E8 (adaptador sobre Qwen3-4B) | Base Qwen3-4B + LoRA rank 16 | No disponible | Evaluación exploratoria en 24 casos; sin mejora global frente al base | CC BY-SA 4.0 (adaptador); Apache 2.0 (base) | Hugging Face, GGUF para llama.cpp |
| Qwen/Qwen3-4B (modelo base) | 4B (tamaño no verificado) | No disponible | Mejor finalización de tarea (0.71 frente a 0.69) y mejor calidad de citas (0.74 frente a 0.30) en la evaluación de AeroTutor | Apache 2.0 | Hugging Face |
| Alternativas de ajuste fino de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las citas a menudo no respaldan la afirmación que acompañan (puntuación de 0.30 frente a 0.74 del base).
- Tiende a rechazar preguntas generales que el modelo base sí responde, especialmente cuando los pasajes suministrados no encajan; rechazó sin necesidad en 2 de 15 casos.
- Puede presentar una lectura antigua como actual y no detecta conflictos entre instrumentos.
- Entrenado con solo 89 ejemplos de aviación en una única ejecución y evaluado con muy pocos casos; los resultados son exploratorios.
- Solo inglés; no hay soporte multilingüe documentado.
- Uso exclusivamente educativo y de simulación: no es un producto de aviación certificado y no debe usarse para decisiones reales de vuelo ni como asesoramiento operativo.
- No está pensado como asistente general.
- Restricciones de licencia: el adaptador es CC BY-SA 4.0, lo que implica obligaciones de atribución y compartir igual; el modelo base es Apache 2.0 y se distribuye por separado (no incluido en el repositorio).
- Riesgo de alucinación en un dominio técnico donde una respuesta incorrecta puede ser peligrosa; la evaluación muestra 7 de 24 respuestas con afirmaciones no respaldadas.
- La model card advierte de que ni los autores de los datos, ni la FAA, ni Qwen respaldan este adaptador.
- Parte de los enunciados de entrenamiento se redactaron con asistencia de IA y fueron revisados por el propietario del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/lastlaugh/AeroTutor-Qwen3-4B-E8-GGUF
- Repositorio AeroTutor: https://github.com/thelastlaughstandstrong/LLM-based-AI-training-Copilot
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset SQuAD 2.0: https://rajpurkar.github.io/SQuAD-explorer/
- Dataset Databricks Dolly 15K: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset ziksy/faa-aviation-training: https://huggingface.co/datasets/ziksy/faa-aviation-training
- Dataset NGAFID GATS: https://huggingface.co/datasets/NGAFID2025ANON/NGAFID-LOCI-GATS-Anonymous
- Manual FAA-H-8083-25C: https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak
- Grabaciones de X-Plane (Emy Arts, DLR): https://doi.org/10.5281/zenodo.11126713
