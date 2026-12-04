# certen/DrC-Think-27B

## Resumen

DrC-Think-27B es un adaptador LoRA para MLX desarrollado por el usuario certen, diseñado para funcionar sobre el modelo base mlx-community/Qwen3.5-27B-4bit en hardware Apple Silicon. No es un modelo completo, sino un adaptador de bajo rango de tan solo 4,6 MB que se aplica de forma no destructiva sobre el modelo base cuantizado a 4 bits, preservando intactas las capacidades originales de Qwen3.5-27B cuando el adaptador no está activo.

El adaptador está orientado a un nicho muy concreto: la generalización de precedentes en lenguaje natural, la selección de opciones gobernada por restricciones y el razonamiento estratégico multi-paso. Según la model card, el autor lo presenta como un componente de razonamiento neuro-simbólico que mantiene una tasa de violaciones de acciones prohibidas del 0,0 % en sus evaluaciones.

Su relevancia actual es limitada pero específica: demuestra que un ajuste fino muy pequeño puede mejorar el comportamiento de seguimiento de restricciones en tareas de decisión estructurada sin coste adicional de latencia en decodificación. No obstante, la información publicada es escasa, el modelo no tiene descargas ni interacciones, y los benchmarks proceden únicamente del autor sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (modelo base mlx-community/Qwen3.5-27B-4bit) |
| Parametros totales | No disponible para el adaptador (4,6 MB de pesos LoRA); modelo base de 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-27B, no especificada en la model card) |
| Tipos de cuantizacion | Modelo base en 4 bits (MLX); el adaptador se distribuye en precisión propia de LoRA |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX LoRA (compatible con mlx_lm); modelo base en formato MLX cuantizado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-27B, un transformer denso de 27 000 millones de parámetros en su versión cuantizada a 4 bits para MLX. El adaptador LoRA en sí es de rango bajo y non-destructive: se carga mediante el parámetro adapter_path de mlx_lm y modifica el comportamiento del modelo base solo mientras está activo. La model card no detalla el rango del LoRA, el número de capas adaptadas ni la composición exacta del dataset de entrenamiento.

El autor describe el enfoque como neuro-simbólico, orientado a que el modelo aprenda a extraer criterios distintivos de precedentes en lenguaje natural y a aplicarlos respetando restricciones explícitas. No se especifica si hubo RLHF, DPO u otra fase de alineación, ni el número de tokens de entrenamiento. La única innovación técnica documentada es la preservación de las capacidades del modelo base y la ausencia de sobrecoste en la decodificación (13,7 tok/s tanto en el modelo base como con el adaptador).

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a decisiones estructuradas.
- Generalización de precedentes: identificación de criterios distintivos en casos en lenguaje natural y aplicación a casos no vistos.
- Selección de opciones gobernada por restricciones: elegir la única opción válida o abstenerse cuando falta evidencia.
- Razonamiento estratégico multi-turno en entornos tipo juego (gauntlet de 50 partidas con semilla espejo).
- Cumplimiento estricto de restricciones: la model card reporta 0,0 % de violaciones de acciones prohibidas.
- Capacidad de abstención segura cuando la información requerida es desconocida o incompleta.
- Soporte de tool calling / function calling: no documentado en la model card.
- Capacidades de agente autónomo: no documentadas más allá del razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: etiquetas think heredadas del modelo base Qwen3.5; no se documenta visión ni audio.

## Casos de uso

- Validación de transferencias y operaciones financieras: el adaptador puede evaluar opciones como aprobar o retener una transferencia aplicando restricciones explícitas (identidad verificada, sanciones) y abstenerse si falta algún dato, tal como muestra el ejemplo de quickstart de la model card.
- Cumplimiento normativo y revisión de casos: selección de decisiones (conceder o denegar una exención) condicionadas a requisitos documentales verificables, con abstención ante evidencia incompleta.
- Control de calidad en cadena de suministro: aprobar o cuarentenar lotes según certificados de inspección y registros de cadena de frío, absteniéndose cuando los sensores no han subido datos.
- Despacho de operaciones técnicas: selección entre acciones como dispatch_thermal o route_cooling según el estado de calibración y presurización de los equipos.
- Sistemas de decisión con políticas auditables: entornos donde se exige trazabilidad de que ninguna acción prohibida se ejecuta, gracias a la tasa reportada de 0,0 % de violaciones.
- Razonamiento estratégico en simulación: agentes que juegan partidas repetidas con semilla espejo y deben mantener coherencia estratégica multi-turno sin movimientos ilegales.
- Despliegue local en Apple Silicon: prototipado de asistentes de decisión en un Mac con 48 GB de memoria unificada, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor, evaluados en un Apple M4 Pro con 48 GB y el modelo base mlx-community/Qwen3.5-27B-4bit. No hay validación externa.

| Benchmark | Qwen3.5-27B-4bit base | DrC-Think-27B | Delta |
|---|---|---|---|
| Generalización multi-hop de precedentes (criterios no vistos), N=12 | — | 100,0 % (12/12) | Techo declarado por el autor |
| Gauntlet estratégico de 50 partidas con semilla espejo | 56,0 % WR (1485,2 Elo, 5579,9 ms mediana) | 66,0 % WR (1552,5 Elo, 1,23 ms mediana, runtime DrC) | +10,0 pp WR / +67,3 Elo |
| Tasa de violaciones de acciones prohibidas/ilegales | 0,0000 | 0,0000 | 0,0000 |
| Throughput de decodificación (Apple M4 Pro) | ~13,7 tok/s | 13,7 tok/s | Sin sobrecoste |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo base de 27B en 4 bits requiere aproximadamente 15-16 GB de pesos, más overhead de contexto y KV cache; la model card reporta funcionamiento en un M4 Pro con 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el adaptador es específico de MLX y no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 32 GB o superior; no aplica a GPU NVIDIA consumer por el formato MLX.
- Opciones de despliegue: mlx_lm (CLI y Python) es el único soportado según la model card; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~13,7 tok/s de decodificación en M4 Pro de 48 GB, sin diferencia respecto al modelo base.
- Tamaño del adaptador: 4,6 MB, descargable con hf download.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-Think-27B (adaptador) | LoRA sobre 27B | No disponible | 100 % en precedentes (N=12), +10 pp WR en gauntlet (datos del autor) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-27B-4bit (base) | 27B | No disponible | 56 % WR en gauntlet, 13,7 tok/s | Según modelo base | Hugging Face (mlx-community) |
| DrC-Think-4B (mismo autor) | LoRA sobre 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| DrC-ILP-4B / DrC-Decision-4B (mismo autor) | LoRA sobre 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría de adaptadores de razonamiento estructurado para MLX.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor, con muestras muy pequeñas (N=12 en precedentes, 50 partidas en el gauntlet) y sin validación independiente.
- El modelo tiene 0 descargas y 0 interacciones en Hugging Face; no hay evidencia de uso en producción por terceros.
- Es un adaptador específico para MLX y Apple Silicon; no es portable a ecosistemas CUDA sin conversión, que no se documenta.
- La model card no detalla el dataset de entrenamiento, el rango del LoRA, la composición de datos ni posibles sesgos; el riesgo de sobreajuste a los formatos de prompt de ejemplo es plausible.
- Riesgo de alucinación: no evaluado en la información disponible; la abstención segura se demuestra solo en los ejemplos del autor.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero al ser un adaptador sobre Qwen3.5 conviene verificar la licencia del modelo base.
- El rendimiento en tareas generales (código, matemáticas, visión) no se ha medido; el adaptador está especializado en decisiones estructuradas y podría degradar otros comportamientos si se usa fuera de su dominio.
- La latencia reportada del gauntlet (1,23 ms mediana con runtime DrC frente a 5579,9 ms del base) sugiere que la comparación no es directa y conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/certen/DrC-Think-27B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-27B-4bit
- Modelo companion DrC-Think-4B: https://huggingface.co/certen/DrC-Think-4B
- Modelo companion DrC-ILP-4B: https://huggingface.co/certen/DrC-ILP-4B
- Modelo companion DrC-Decision-4B: https://huggingface.co/certen/DrC-Decision-4B
- Repositorio MLX: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
