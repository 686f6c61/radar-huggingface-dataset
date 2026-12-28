# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-011

## Resumen

Se trata de un checkpoint de investigación derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 en Hugging Face el 28 de diciembre de 2026. El identificador del repositorio (`20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-011`) y la model card indican que forma parte de una campaña experimental de ajuste con veRL (framework de aprendizaje por refuerzo) sobre un corpus o tarea de "online rubrics medicine", correspondiente al paso 11 de entrenamiento en la variante densa y la semilla 11. Es un modelo de generación de texto conversacional con 4.022.468.096 parámetros, arquitectura Qwen3 densa y licencia Apache 2.0.

El modelo resuelve un problema acotado: servir como artefacto experimental para investigar cómo afectan diez u once pasos de ajuste por refuerzo con rúbricas generadas o evaluadas en línea sobre la calidad del razonamiento médico respecto al modelo base instructivo. No hay resultados publicados que confirmen mejoras medibles, por lo que su relevancia es puramente metodológica: documenta un checkpoint intermedio reproducible del pipeline veRL aplicado a un modelo de razonamiento de 4B.

Su interés para desarrolladores e investigadores es limitado pero preciso: es un modelo pequeño (4B), de pesos abiertos y compatibles con Transformers y text-generation-inference, útil como punto de partida para reproducir experimentos de RLHF con rúbricas sobre dominios médicos o para la evaluación de métodos de verifiable-reward/shaping en modelos densos. La model card restringe explícitamente su uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (base Qwen/Qwen3-4B-Instruct-2507); sin datos detallados en la informacion disponible |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B-Instruct-2507 declara ventana larga, pero no se cita en la model card) |
| Tipos de cuantizacion | no disponible (la model card indica que la raiz contiene un modelo en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (model card: "Research use only") |
| Formato de pesos | safetensors (transformers); checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 4.022.468.096 parámetros, inicializado desde Qwen/Qwen3-4B-Instruct-2507 y ajustado mediante veRL, framework de aprendizaje por refuerzo para modelos de lenguaje habitualmente empleado con PPO/GRPO y recompensas verificables. La model card denomina la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y etiqueta el checkpoint como paso 11, lo que indica un entrenamiento por fases y un número bajo de iteraciones por semilla, probablemente un piloto metodológico más que un entrenamiento convergido.

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset de medicina, el algoritmo de RL empleado, la función de recompensa o si hubo SFT previo. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento cognitivo. La model card menciona únicamente que el checkpoint se guardó en el dispositivo local del autor, que la raíz contiene el modelo en BF16 para inferencia y que `original_checkpoint/` conserva los ficheros nativos de veRL con solo los parámetros.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, multilingüe según el modelo base Qwen3 (no confirmado para este checkpoint).
- Razonamiento y conocimiento médico orientado al dominio de las "online rubrics medicine" del experimento, sin métricas que lo acrediten.
- Heredadas del modelo base Qwen3-4B-Instruct-2507 y no verificadas tras el ajuste: soporte de tool calling y function calling, razonamiento multi-paso, generación de código.
- Modo de razonamiento con etiquetas think presumiblemente heredado de Qwen3, no documentado en la model card.
- Sin soporte documentado de visión, audio, agentes autónomos ni recuperación externa.

## Casos de uso

- Reproducción de experimentos de RL con rúbricas en dominio médico: el checkpoint conserva el estado nativo de veRL en `original_checkpoint/` y permite reanudar o inspeccionar un entrenamiento de 11 pasos sobre Qwen3-4B, algo útil para investigar la estabilidad de recompensas en pasos tempranos.
- Evaluación de calidad de rúbricas "online": sirve como línea base para medir cuánto se desvía la salida del modelo base tras pocos pasos de optimización con rúbricas, en estudios de alineación con verifiable reward.
- Fine-tuning adicional sobre tareas médicas concretas: al ser un Qwen3-4B denso con licencia Apache 2.0, puede usarse como punto de partida de un ajuste supervisado posterior en clasificación de notas clínicas, resumen de informes o preguntas de exámenes médicos.
- Destilación hacia modelos más pequeños o cuantizados: 4B parámetros en BF16 caben en GPUs de consumo, por lo que el checkpoint puede cuantizarse a 4 o 8 bits para modelos embebidos de dominio sanitario en entornos de investigación.
- Benchmark de pipelines de inferencia: el peso de 25.7 GB del repositorio (dos copias del checkpoint, una BF16 y otra en formato veRL) permite medir throughput, tiempo de carga y sobrecarga de disco de despliegues con vLLM o TGI en un modelo de 4B.
- Estudio de deriva (drift) de un modelo instructivo tras RL corto: comparar sus salidas con las de Qwen3-4B-Instruct-2507 para detectar regresiones en instrucciones generales provocadas por el ajuste de medicina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,04 GB solo para pesos (4.022.468.096 × 2 bytes), más activaciones y KV cache; en la práctica se necesitan unos 10-12 GB para secuencias moderadas y alrededor de 16-24 GB para ventanas largas.
- VRAM en cuantización de 8 bits (no publicada): aproximadamente 4,1 GB de pesos; en 4 bits, unos 2,1 GB. La model card no incluye cuantizaciones precomputadas, por lo que habría que generarlas.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB, A10G 24 GB o RTX 4090 24 GB para BF16 con ventanas largas; una RTX 3090 o 4080 de 16 GB puede ser suficiente para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 con carga cuidadosa, y con holgura en 8 bits o 4 bits en cualquier GPU con 6-8 GB.
- Opciones de despliegue: Transformers (biblioteca declarada en el Hub), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan recetas para llama.cpp, Ollama ni vLLM, aunque deberían ser viables por la arquitectura Qwen3.
- Latencia y throughput: no disponibles; el repositorio pesa 25.7 GB (dos copias del checkpoint), lo que añade tiempo de descarga relevante.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto | Rendimiento | Uso declarado |
|---|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-011 | 4.022.468.096 | Apache 2.0 (research use only en model card) | no disponible | sin benchmarks publicados | prompt generation / investigacion |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4B (modelo base) | Apache 2.0 | no disponible en la informacion | no incluido en la informacion | prompt generation |
| Qwen/Qwen3-4B (base) | aproximadamente 4B | Apache 2.0 | no disponible en la informacion | no incluido en la informacion | prompt generation |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada; la única comparación directa posible es que el checkpoint hereda arquitectura, licencia y tamaño del Qwen3-4B base, siendo la diferencia su ajuste por RL en el dominio médico y su condición experimental de paso 11.

## Limitaciones y advertencias

- Restricción de uso: la model card indica "Research use only", en tensión con la licencia Apache 2.0 del Hub; antes de uso comercial debe aclararse cuál prevalece.
- Riesgo de alucinación médica: el ajuste se hizo con rubricas de medicina sin documentar evaluación clínica; el modelo no debe emplearse en entornos reales de salud sin validación adicional.
- Entrenamiento muy corto: 11 pasos con una sola semilla (s11) sugiere resultados potencialmente inestables y sin garantía de mejora sobre Qwen3-4B-Instruct-2507; puede haber deriva en capacidades generales.
- Sesgos: el dataset médico, el procedimiento de evaluación con rúbricas online y el filtrado de datos no se documentan, por lo que no puede evaluarse el sesgo introducido.
- Idiomas no verificados: el Hub marca los idiomas como no disponibles; no hay confirmación de soporte multilingüe tras el ajuste.
- Documentación insuficiente: sin datos de contexto, cuantizaciones ni benchmark, el despliegue en producción requiere medir cada variable por cuenta propia.
- Pesos duplicados: el repositorio de 25.7 GB incluye una copia BF16 y el checkpoint original de veRL; el segundo puede ocupar aproximadamente 8 GB solo de parámetros, por lo que conviene descargar con `--include` o `snapshot_download` selectivo.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-011
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de veRL: https://github.com/volcengine/verl
- Documentación de Qwen3: https://qwen.readthedocs.io/
