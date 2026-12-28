# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-028

## Resumen

Checkpoint denso de Qwen3-4B-Instruct-2507 afinado por el usuario hyu-nlp-eva5 mediante el framework veRL, dentro del experimento "phase1-online-rubrics-medicine-full-dense-20260919-seed11". Se trata de la iteración 28 (step 28) de un proceso de ajuste con recompensas basadas en rúbricas online sobre datos del dominio médico. El modelo resultante conserva la arquitectura y el tamaño del base: un transformer denso de 4.022.468.096 parámetros en precisión BF16, con licencia Apache 2.0.

La relevancia de este checkpoint es limitada: se publica como material de investigación intermedio de un pipeline de RL (veRL) y no como un modelo listo para producción. No dispone de model card descriptiva más allá de la identificación del run, no declara idiomas soportados y no aporta métricas de evaluación. No obstante, al derivar de Qwen3-4B-Instruct-2507 hereda las capacidades del modelo base (generación de texto conversacional, contexto largo y soporte de razonamiento en etiquetas think), lo que lo hace útil para reproducir el experimento o como punto de partida para ajustes posteriores.

El repositorio contiene un modelo en BF16 para inferencia en la raíz y una carpeta `original_checkpoint/` con los archivos nativos de veRL (solo parámetros). El tamaño del repo (25,7 GB) refleja la duplicación de pesos entre ambos formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (heredada del base Qwen3-4B-Instruct-2507: 262.144 tokens segun la documentacion publica de Qwen, no confirmada aqui) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se declaran versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el Hub no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz, BF16) + checkpoint veRL original en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4,02B parámetros. No se introduce ninguna modificación arquitectónica: el ajuste se realiza sobre los pesos del base mediante veRL (Volcano Engine Reinforcement Learning), un framework de RL para LLMs.

El nombre del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) indica un entrenamiento de fase 1 con recompensas basadas en rúbricas online ("online rubrics") sobre un conjunto de datos de dominio médico, con semilla 11 y checkpoint denso completo (no LoRA). El checkpoint corresponde al step 28. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases posteriores de SFT, DPO o RLHF adicionales más allá de este pipeline. Tampoco se documenta ninguna innovación técnica propia del autor.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe (capacidad heredada de Qwen3, aunque no declarada oficialmente en esta ficha).
- Razonamiento multi-paso con etiquetas think, características de la familia Qwen3.
- Generación de código, matemáticas y resolución de problemas (capacidades del base Instruct-2507).
- Soporte de tool calling / function calling (heredado de Qwen3-Instruct-2507).
- Modo agente y razonamiento encadenado multi-turno.
- Especialización parcial en dominio médico por el ajuste con rúbricas médicas, aunque sin evaluación publicada que lo cuantifique.

## Casos de uso

- Investigación en RL con rúbricas: el checkpoint sirve para reproducir o continuar el experimento veRL del autor, comparando el step 28 con pasos anteriores o posteriores.
- Evaluación de ajuste por dominio médico: permite medir el efecto del ajuste con rúbricas frente al Qwen3-4B-Instruct-2507 original en tareas clínicas simuladas.
- Generación de respuestas médicas asistidas (no diagnóstico): puede usarse en entornos de investigación para estudiar la calidad de respuestas en consultas médicas de baja criticidad.
- Base para fine-tuning continuado: al ser un modelo denso de 4B en BF16 y licencia Apache 2.0, puede servir como punto de partida para SFT adicional en dominios sanitarios.
- Integración en pipelines experimentales con Hugging Face TGI o transformers: el tag `endpoints_compatible` sugiere compatibilidad con inferencia estándar de transformers.
- Benchmarking de pipelines de RL: útil como caso de estudio para comparar recompensas basadas en rúbricas frente a recompensas clásicas en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8-9 GB solo de pesos, más memoria para la caché KV (dependiente de la longitud de contexto). En cuantización 4-bit (si se genera externamente) bajaría a unos 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM para BF16 con contexto moderado (RTX 3090, RTX 4090, A10, L4). Para contexto muy largo, A100 40/80 GB o H100.
- Cabe en GPU de consumidor: sí, en RTX 3090/4090 (24 GB) con BF16 y contexto moderado; en GPUs de 8-12 GB solo mediante cuantización externa.
- Opciones de despliegue: transformers (nativo), Hugging Face TGI, vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama si se genera un GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-028 | 4,02B | No disponible en la ficha (base: 262.144) | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint de investigacion veRL, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | ~4,0B | 262.144 tokens (segun docs publicas de Qwen) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base; cuenta con evaluaciones publicadas por el autor |
| Qwen/Qwen3-8B-Instruct-2507 | ~8,2B | 262.144 tokens (segun docs publicas) | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño y capacidad |
| Llama 3.1 8B Instruct | 8,03B | 128.000 tokens | Llama 3.1 Community License | Hugging Face | Licencia con restricciones comerciales |

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor indica "research use only"; no está validado para uso clínico ni producción.
- Ámbito médico: al estar ajustado con rúbricas médicas, puede generar contenido que parezca clínicamente fiable sin haber sido validado por profesionales sanitarios.
- Riesgo de alucinación: sin benchmarks ni evaluaciones, se desconoce el grado de degradación o mejora respecto al base.
- Licencia: Apache 2.0 permite uso comercial, pero el checkpoint no incluye garantías ni evaluación de seguridad.
- Idiomas: no declarados; puede tener un rendimiento desigual fuera del inglés y del chino.
- Contexto: no se confirma en la ficha la ventana efectiva tras el ajuste; conviene verificar el `config.json` antes de asumir 262.144 tokens.
- Repositorio pesado: 25,7 GB por la duplicación de pesos, lo que dificulta su descarga y almacenamiento.
- Sin métricas ni model card detallada: la evaluación del checkpoint debe hacerse empíricamente antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-028
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: https://github.com/volcengine/verl
