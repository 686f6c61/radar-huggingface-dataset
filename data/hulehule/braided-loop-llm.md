# hulehule/braided-loop-llm

## Resumen

Braided-Loop LLM es un repositorio de experimentos públicos y checkpoints de un modelo de lenguaje basado en transformers con bucles (*looped transformers*) y una arquitectura propietaria denominada Group-Conjugated Twisted-Bundle Looped Transformers (`Cyclic-Kramers B_4`). Lo publica el usuario `hulehule` en Hugging Face bajo licencia Apache 2.0. El objetivo declarado del proyecto es explorar el razonamiento latente mediante la composición iterativa de punteros en tareas de recuperación multi-salto (MQAR) y evaluar la extrapolación de bucles en tiempo de inferencia.

El repositorio no contiene un modelo final listo para uso en producción, sino un conjunto de métricas de seguimiento (`runs/<run_name>/metrics.jsonl`, `summary.json`), registros de MQAR (`mqar/`) y checkpoints intermedios de dos escalas: una configuración de 125 millones de parámetros con 12 capas efectivas (2 Prelude + 1x8 Core + 2 Coda) entrenada sobre 1.500 millones de tokens de FineWeb-Edu en NVIDIA A100 40GB, y una configuración de 350 millones de parámetros con 20 capas efectivas (2 Prelude + 2x8 Core + 2 Coda) orientada a escalado y extrapolación de bucles.

Su relevancia es fundamentalmente de investigación: documenta de forma abierta comparativas entre variantes de composición de punteros (`vanilla`, `step_emb`, `adaln`, `klein_v4`, `braid_b4`, `untied`) y curvas de aprendizaje de preentrenamiento. No dispone de pipeline declarado, descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con acoplamiento de grupo (`Cyclic-Kramers B_4`); estructura Prelude + Core x8 + Coda |
| Parametros totales | 125M (Stage 1B) y 350M (Stage 2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles (*looped transformer*) en el que un bloque Core de 8 capas se ejecuta de forma iterada y se enmarca entre bloques Prelude y Coda. En la configuración de 125M se aplica 1 pasada del Core (12 capas efectivas); en la de 350M se aplican 2 pasadas (20 capas efectivas). El diseño incorpora una conjugación de grupo bajo la etiqueta `Cyclic-Kramers B_4`, y el repositorio compara variantes de composición de punteros latentes: `vanilla`, `step_emb`, `adaln`, `klein_v4`, `braid_b4` y `untied`.

El preentrenamiento se realizó sobre el conjunto `HuggingFaceFW/fineweb-edu` con 1.500 millones de tokens para la escala de 125M, en hardware NVIDIA A100 40GB. La tarea auxiliar MQAR evalúa composición de punteros latentes de 1 a 4 saltos. No se documenta en la información disponible si hubo fases de RLHF, DPO o ajuste por instrucciones, ni la composición detallada del dataset más allá del identificador de FineWeb-Edu.

## Capacidades

- Modelado de lenguaje autoregresivo en inglés (preentrenamiento base).
- Razonamiento latente mediante iteración de bloques Core (looped reasoning).
- Composición de punteros multi-salto en tareas MQAR de 1 a 4 saltos.
- Extrapolación de bucles en tiempo de inferencia (evaluada en Stage 2).
- Comparativa experimental entre variantes de composición de punteros.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en razonamiento latente: el repositorio permite reproducir las curvas de aprendizaje de las variantes `braid_b4`, `klein_v4`, `adaln`, `step_emb`, `vanilla` y `untied` para estudiar cómo la conjugación de grupo afecta a la composición de punteros.
- Estudio de extrapolación de bucles: los checkpoints de 350M con 2 pasadas del Core permiten medir el comportamiento al aumentar iteraciones en inferencia sin reentrenar.
- Benchmark de recuperación multi-salto: los registros `mqar/` sirven para evaluar modelos en tareas de composición de 1 a 4 saltos con protocolo reproducible.
- Base para ajuste fino en inglés: al ser un modelo de 125M–350M con licencia Apache 2.0, puede servir como punto de partida para tareas de clasificación o generación en inglés con recursos limitados.
- Reproducción académica de looped transformers: útil para comparar coste computacional por capa efectiva frente a transformers apilados de profundidad equivalente.
- Análisis de eficiencia de parámetros: la relación entre capas efectivas (12 y 20) y parámetros totales (125M y 350M) permite estudiar el compromiso entre profundidad iterada y capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia métricas de MQAR y curvas de FineWeb-Edu en `runs/` y `mqar/`, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 500 MB para 125M y 1,4 GB para 350M, sin contar overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 250 MB (125M) y 700 MB (350M).
- GPU recomendadas para entrenamiento: NVIDIA A100 40GB, según la model card para Stage 1B.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para inferencia en fp16; no se documentan pruebas concretas en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; los pesos son PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Braided-Loop LLM (125M/350M) | 125M / 350M | no disponible | Looped transformer con composición de punteros | Apache 2.0 | Checkpoints y métricas en HF |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder estándar | MIT | Ampliamente disponible |
| Pythia-160M | 162M | 2.048 tokens | Transformer decoder estándar | Apache 2.0 | Ampliamente disponible |
| TinyLlama-1.1B | 1.100M | 2.048 tokens | Transformer decoder con RoPE | Apache 2.0 | Ampliamente disponible |

La comparativa se limita a escala de parámetros; no hay datos de rendimiento publicados para Braided-Loop LLM que permitan contrastar calidad frente a estos modelos.

## Limitaciones y advertencias

- Es un repositorio de experimentos, no un modelo afinado para instrucciones; no se garantiza comportamiento conversacional ni seguimiento de instrucciones.
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- No hay benchmarks publicados que permitan estimar riesgo de alucinación o calidad frente a modelos estándar.
- La arquitectura propietaria (`Cyclic-Kramers B_4`) no cuenta con implementación estándar en frameworks de inferencia populares; su despliegue requeriría código específico del repositorio.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluación de calidad y de pipeline declarado desaconseja su uso en producción sin validación previa.
- Los sesgos heredados de FineWeb-Edu en inglés no están analizados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hulehule/braided-loop-llm
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
