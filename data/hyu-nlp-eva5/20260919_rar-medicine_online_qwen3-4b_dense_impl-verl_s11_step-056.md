# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-056

## Resumen

Este repositorio contiene un checkpoint denso de tipo paso intermedio (step 56) derivado de Qwen3-4B-Instruct-2507 mediante ajuste fino con veRL (framework de reinforcement learning para LLMs). Lo publica el usuario hyu-nlp-eva5 y corresponde a la ejecución denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientada a evaluación con rúbricas en línea en el dominio de la medicina.

El modelo es un transformer autoregresivo de Qwen3 en variante densa, con 4.411.424.256 parámetros y pensado para generación de texto conversacional. El repositorio incluye un modelo en BF16 para inferencia estándar, además de un directorio `original_checkpoint/` con los ficheros de veRL (solo parámetros), lo que refleja su naturaleza de artefacto de investigación recién creado el 2026-12-28.

Su relevancia es limitada y específica: se trata de un snapshot intermedio de un experimento de alineación con rúbricas para medicina, sin benchmarks públicos ni descargas. Resulta útil para quienes replican experimentos de RL con veRL o quieren continuar el ajuste desde este punto, pero no es un modelo con garantías de calidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso (familia Qwen3), text-generation |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16); carpeta `original_checkpoint/` con ficheros de veRL |

## Arquitectura y entrenamiento

Arquitectura densa basada en Qwen3-4B-Instruct-2507 (4,41 B parámetros), con generación de texto conversacional. El ajuste se ha realizado con veRL sobre una tarea de evaluación con rúbricas en línea en el dominio de la medicina, según indica el nombre de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y el subtítulo "RaR-Medicine OnlineRubrics-Every dense checkpoint, step 56".

El repositorio se presenta como un checkpoint intermedio del paso 56 de un proceso de entrenamiento de reinforcement learning. No se ha publicado información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO adicional o innovaciones técnicas concretas. El autor indica "Research use only".

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta en dominio médico, como objetivo del ajuste con rúbricas (no verificado con benchmarks públicos).
- Soporte de etiquetas think, según la base Qwen3 (no confirmado en la model card).
- Generación de código y matemáticas, heredadas de la base (no verificadas en este checkpoint).
- Tool calling / function calling: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible; los idiomas aparecen como no disponibles.
- Modo thinking, visión o audio: no documentados para este checkpoint.

## Casos de uso

- Replicación de experimentos de RL con veRL: cargar el checkpoint y continuar el entrenamiento desde el paso 56 con la misma configuración y semilla indicadas.
- Evaluación académica de alineación con rúbricas (online rubrics) en preguntas médicas, comparando respuestas antes y después del ajuste.
- Análisis de la trayectoria de entrenamiento: usar el snapshot intermedio para estudiar la evolución de la calidad de las respuestas en función del paso.
- Generación de datos sintéticos en dominio sanitario con supervisión humana: el checkpoint puede servir como modelo base para producir borradores de respuesta que luego se filtran con rúbricas.
- Investigación sobre seguridad y sesgos en modelos médicos ajustados: al ser un checkpoint intermedio, es útil para detectar derivas antes de configurar la versión final.
- Prototipos de asistentes de pre-preguntas clínicas en entornos de laboratorio, sin exposición a usuarios reales, aprovechando la base conversacional de Qwen3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9 GB solo para pesos (4,41 B × 2 bytes), más overhead de inferencia (K-V cache y activaciones); en la práctica, 12–16 GB de VRAM son un mínimo razonable para ventanas moderadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para evaluación y entrenamiento; RTX 4090 (24 GB) suficiente para inferencia en BF16.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) en BF16; con cuantización de 8 o 4 bits cabría en GPUs de 12–16 GB, aunque el repo no ofrece versiones cuantizadas.
- Opciones de despliegue: transformers y text-generation-inference (etiquetas del Hub); también compatible con vLLM y llama.cpp/Ollama si se convierten los pesos, no documentado en el repositorio.
- Latencia y throughput: no disponibles. El tamaño del repo (26,5 GB) incluye el checkpoint original de veRL además del modelo BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-056 | 4,41 B | no disponible | Apache 2.0 | Checkpoint intermedio de RL con rúbricas médicas, research use only |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B | no disponible | Apache 2.0 | Modelo base oficial, con benchmarks publicados por el autor |
| Qwen3-4B (base) | ~4 B | no disponible | Apache 2.0 | Versión sin ajuste instructivo |
| Otros checkpoints medical/Qwen3-4B | no disponible | no disponible | variable | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 56) de un proceso de RL; su calidad puede ser inferior a la del modelo base o a la de un checkpoint final.
- Marcado explícitamente como "Research use only" por el autor, pese a la licencia Apache 2.0 del modelo base.
- Sin benchmarks ni evaluaciones independientes publicadas; no debe usarse en entornos clínicos ni con pacientes.
- Riesgo de alucinación en contenido médico, especialmente en un paso intermedio de entrenamiento con recompensas basadas en rúbricas.
- Idiomas soportados no documentados; no se garantiza un multilingüismo fiable más allá del comportamiento heredado de Qwen3.
- Longitud de contexto no especificada en este repositorio; debe consultarse la del modelo base.
- Sesgos: los sesgos de Qwen3-4B-Instruct-2507 se conservan, y el ajuste en medicina puede amplificar patrones del dataset de rúbricas.
- El repositorio ocupa 26,5 GB por incluir el checkpoint original de veRL; para inferencia basta la carpeta raíz BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-056
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- veRL (framework de RL para LLMs): https://github.com/volcengine/verl
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
