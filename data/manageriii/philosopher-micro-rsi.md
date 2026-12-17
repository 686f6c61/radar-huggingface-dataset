# Manageriii/philosopher-micro-rsi

## Resumen

Philosopher es un prototipo de investigación de código abierto publicado por el autor independiente Manageriii en Hugging Face, orientado a explorar el razonamiento, la mejora recursiva y la evolución de arquitectura en modelos compactos entrenados desde cero en PyTorch. No es un LLM de propósito general entrenado sobre billones de tokens web: la model card lo declara explícitamente como un codebase de investigación con modelos que van desde 1,52 M hasta un flagship de 950,60 M de parámetros, con checkpoints publicados de 501,67 M (v4.0) y anteriores (v3.0, v3.5).

La propuesta técnica combina atención lineal tipo Wreath DeltaNet, mezcla de expertos (MoE) con 16 expertos top-2, evolución de arquitectura sin choque mediante Net2Net, programación en espacio de pesos con un hiperred AlphaEdit en FP32, entrenamiento continuo con test-time training, predicción multi-token, razonamiento neuro-simbólico y RLVR con herramientas en sandbox y Rust. El objetivo declarado es medir hasta dónde puede llegar un modelo de razonamiento compacto en un portátil Apple Silicon de 24 GB y en una GPU H100 de Colab.

Su relevancia actual es metodológica más que de producto: publica tests automatizados (292/292), resultados multi-semilla (exp0–exp17), figuras verificadas y guías de estudio, lo que lo convierte en un recurso útil para investigadores que quieran reproducir técnicas de atención lineal, MoE y mejora recursiva a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Wreath DeltaNet, MoE (16 expertos, top-2) en la variante `v3_500m_moe_wreath`, y evolución Net2Net desde semillas densas |
| Parametros totales | 950,60 M (flagship v5.0); 503,18 M (dense v3.0); 500,80 M (MoE v3.0); 501,67 M (v4.0); rango completo 0,5 M–950,60 M |
| Parametros activos | 82,42 M en `v3_500m_moe_wreath` (500,80 M totales, 16 expertos top-2) |
| Longitud de contexto | No disponible como valor numérico; la model card menciona `attn_window = None` (causal completo) y una configuración previa con `attn_window = 24` |
| Tipos de cuantizacion | FP8 E4M3 verificado con 0,00 pp de degradación (n = 60); BF16 para entrenamiento; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | Inglés y Rust (según la descripción del pipeline de pretraining); no se detalla cobertura multilingüe |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`weights_only=True`), repositorio de 7,2 GB con 63 archivos |

## Arquitectura y entrenamiento

La arquitectura combina varios componentes poco habituales en modelos de este tamaño. El núcleo de atención es Wreath DeltaNet, una variante de atención lineal con seguimiento de estado algebraico; la model card reporta un 100 % de bloqueo de "gears" (`swap_neg = 0.0`, `crt_valley = 0.02019`) y remite a un repositorio compañero (`Manageriii/wreath-deltanet`) con pruebas algebraicas y una suite de extrapolación de seguimiento de estado de 682×. Sobre esa base se añade una capa MoE con 16 expertos y enrutamiento top-2, sin expertos muertos (0/256, `min_load = 0.02908`, entropía normalizada 0,9918).

El entrenamiento se realiza desde cero en PyTorch con BF16 y un optimizador propio `BF16MuonAdamW` con redondeo estocástico IEEE-754, checkpointing de gradientes por bloque y RoPE causal completo. La variante densa de 503,18 M se obtuvo por Net2Net desde una semilla de 65,32 M. La model card menciona además programación en espacio de pesos con hiperred AlphaEdit en FP32, test-time training, predicción multi-token, componentes neuro-simbólicos, RLVR con herramientas en sandbox y Rust, y un mecanismo de memoria denominado "engram". No se especifica el número exacto de tokens de entrenamiento del flagship: se indica que el pretraining completo de 2 B–32,4 B tokens en inglés, Rust y razonamiento está pensado para ejecutarse en una H100 de 80 GB vía Colab, y que `exp17` valida el modelo de 950,60 M en MPS de un M4 Pro y el pipeline completo sobre un proxy local de 15,82 M.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento mediante etiquetas think (la model card reporta una mejora de -75,00 pp en causalidad de esas etiquetas en la variante densa).
- Razonamiento procedural y extrapolación de horizonte largo: la variante densa reporta 55,0 % en `py_16op`, 53,0 % en `story_16op`, 12,0 % en `py_32op`, 16,0 % en `story_32op`, 3,0 % en `py_64op` y 2,0 % en `story_64op`.
- Generación de código en Python y Rust, con RLVR sobre entornos con herramientas en sandbox.
- Uso de herramientas (tool use) y function calling, según las etiquetas del repositorio.
- Razonamiento neuro-simbólico y componentes de memoria continua ("engram") con test-time training.
- Mejora recursiva y evolución de arquitectura sin choque (Net2Net), más edición de conocimiento en espacio de pesos (AlphaEdit).
- Abstención calibrada ante contradicciones: la model card reporta 20,0 % de abstención nativa en `induce:` con el flagship de 503,18 M y 1,67 % de alucinación de contradicción con el overlay O3.
- Salida estructurada: 90,83 % de validez JSON y 35,00 % de coincidencia de esquema en la variante MoE.
- Capacidades multilingües: no documentadas más allá del inglés y Rust.

## Casos de uso

- Investigación reproducible en atención lineal: el código y los tests permiten reproducir Wreath DeltaNet y comparar su extrapolación de estado frente a atención estándar en entornos de laboratorio con presupuesto reducido.
- Estudio de MoE a pequeña escala: la variante de 500,80 M con 16 expertos top-2 y 82,42 M activos sirve para analizar equilibrio de carga, expertos muertos y coste de VRAM en un portátil de 24 GB.
- Experimentos de evolución de arquitectura: Net2Net permite partir de semillas de 65,32 M y crecer a 503,18 M sin reiniciar el entrenamiento, útil para estudiar curricula de escalado.
- Evaluación de abstención y calibración: el checkpoint flagship de 503,18 M con overlay O3 es un banco de pruebas para medir alucinación de contradicciones y falsas abstenciones en tareas de especificación.
- Edición de conocimiento en espacio de pesos: AlphaEdit en FP32 permite experimentar con actualizaciones de hechos sin reentrenar, relevante para investigación en continual learning.
- Benchmarking de razonamiento procedural: las tareas `py_16op`/`story_16op` y sus variantes de 32 y 64 operaciones sirven para medir extrapolación de horizonte en modelos compactos.
- Docencia y formación en PyTorch: las 15 guías de estudio con 39 fragmentos verificados en CPU y el notebook de Colab con 14 espejos de streaming permiten usar el proyecto como material didáctico.
- Prototipado de agentes con herramientas: el soporte de tool use y RLVR en sandbox permite probar pipelines de agente multi-paso en un entorno controlado, aunque no en producción.

## Benchmarks y rendimiento

| Modelo | Metrica | Resultado |
|---|---|---|
| `v3_500m_dense` (503,18 M) | Media L1–L3 | 72,22 % (78,89 / 74,44 / 63,33 %, n = 1) |
| `v3_500m_dense` | `py_16op` / `story_16op` | 55,0 % / 53,0 % |
| `v3_500m_dense` | `py_32op` / `story_32op` | 12,0 % / 16,0 % |
| `v3_500m_dense` | `py_64op` / `story_64op` | 3,0 % / 2,0 % |
| `v3_500m_dense` | Caída por cuantización FP8 E4M3 | 0,00 pp (n = 60) |
| `v3_500m_moe_wreath` (500,80 M / 82,42 M activos) | Media L1–L3 (bs = 32) | 50,74 % (66,67 / 46,67 / 38,89 %) |
| `v3_500m_moe_wreath` | `unseen_fillers` | 58,33 % |
| `v3_500m_moe_wreath` | Validez JSON / coincidencia de esquema | 90,83 % / 35,00 % |
| `v3_500m_moe_wreath` | L1 con decodificación cacheada sin drop a bs ≤ 8 | 73,33 % (+6,66 pp sobre bs = 32) |
| `philosopher_v3_500m_flagship` (503,18 M) | Abstención nativa en `induce:` | 20,0 % (frente a 9,0 % en 12 M con `attn_window = 24`) |
| `philosopher_v3_500m_flagship` | Alucinación de contradicción con overlay O3 | 1,67 % |
| `philosopher_v3_500m_flagship` | Falsa abstención en `TrueAssertSpec` | 33,33 % → 33,33 % (0,00 pp) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas internas del proyecto y, en el caso de la variante densa, con n = 1.

## Requisitos de hardware

- VRAM en MPS de Apple Silicon: 7,14 GB de driver para `v3_500m_dense` (2,96 GB activos, 1,63 GB RSS) y 5,24 GB para `v3_500m_moe_wreath` (2,92 GB activos, 1,87 GB RSS), ambos en un portátil de 24 GB.
- El flagship de 950,60 M se ejecuta en MPS de un M4 Pro según `exp17`; el pipeline completo de 5 etapas se validó sobre un proxy local de 15,82 M.
- GPU recomendada para pretraining completo: Google Colab H100 de 80 GB, con un notebook específico para el flagship de 950,60 M y 2 B–32,4 B tokens.
- No se documenta soporte para GGUF, llama.cpp, Ollama, vLLM ni TGI; el despliegue previsto es PyTorch con checkpoints `weights_only=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Philosopher v3.0 (dense) | 503,18 M | `attn_window = None` | 72,22 % media L1–L3 (n = 1); 55,0 % `py_16op` | MIT | Hugging Face, 63 archivos |
| Philosopher v3.0 (MoE) | 500,80 M totales / 82,42 M activos | `attn_window = None` | 50,74 % media L1–L3; 90,83 % JSON válido | MIT | Hugging Face |
| Philosopher v4.0 | 501,67 M | No disponible | No disponible | MIT | Hugging Face |
| Philosopher v5.0 | 950,60 M | No disponible | Validado en MPS; pretraining completo pendiente en H100 | MIT | Notebook de Colab y código en GitHub |

No se dispone de datos comparativos frente a modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un LLM de propósito general: la propia model card aclara que no está entrenado sobre billones de tokens web y que el flagship de 950,60 M aún requiere ejecutar el pretraining completo en H100.
- Los resultados de la variante densa de 503,18 M son con n = 1, por lo que no tienen significación estadística; el proyecto publica tests multi-semilla para otras configuraciones, pero no para esas cifras concretas.
- La model card reporta un olvido procedural de -17,77 pp tras el post-entrenamiento con overlay O3, un caveat relevante para uso continuado.
- El rendimiento en la variante MoE depende del tamaño de lote: a bs ≤ 8 la decodificación cacheada sin drop sube L1 a 73,33 %, frente a 50,74 % a bs = 32, lo que indica congestión de enrutamiento en lotes grandes.
- Cobertura lingüística limitada a inglés y Rust; no hay datos de multilingüismo.
- Riesgo de alucinación en contradicciones: 1,67 % con overlay O3, pero 20,0 % de abstención nativa implica que la mayoría de contradicciones no se detectan sin el overlay.
- Licencia MIT permite uso comercial, pero el modelo es un prototipo de investigación sin garantías de robustez ni de calidad de producción.
- No hay soporte documentado de cuantizaciones GGUF ni de servidores de inferencia estándar, lo que dificulta el despliegue fuera de PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manageriii/philosopher-micro-rsi
- Repositorio GitHub: https://github.com/Manageriii/philosopher-micro-rsi
- Repositorio compañero Wreath DeltaNet: https://github.com/Manageriii/wreath-deltanet
- Notebook Colab H100: https://colab.research.google.com/github/Manageriii/philosopher-micro-rsi/blob/main/notebooks/Philosopher_v5_950M_Colab_H100.ipynb
- Script de evaluación de benchmarks: https://github.com/Manageriii/philosopher-micro-rsi/blob/main/scripts/v5_benchmark_eval.py
- Resumen de verificación: https://github.com/Manageriii/philosopher-micro-rsi/blob/main/results/verification_summary.json
- Cuaderno de laboratorio: https://github.com/Manageriii/philosopher-micro-rsi/blob/main/LAB_NOTEBOOK.md
