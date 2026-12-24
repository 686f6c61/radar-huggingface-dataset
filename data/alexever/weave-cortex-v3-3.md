# alexever/Weave-Cortex-v3.3

## Resumen

Weave Cortex v3.3 es una familia de modelos de lenguaje recurrentes de investigación desarrollada por PulseWeave Lab (autor de Hugging Face: alexever). A diferencia de los transformers convencionales, la arquitectura no utiliza cabeza de proyección de salida `[d_model, V]` ni caché KV creciente: emplea una memoria matricial DeltaProduct de tamaño fijo actualizada en cuatro ticks, y las puntuaciones de vocabulario emergen de grupos localizados de unidades corticales. El repositorio publica tres checkpoints preentrenados: 83M, 103M-B16 y 351M, con pesos en SafeTensors y un motor de inferencia en PyTorch con kernels Triton.

La relevancia del modelo es fundamentalmente académica: explora si las arquitecturas recurrentes sin atención pueden competir en modelado de lenguaje y razonamiento a pequeña escala. El modelo es bilingüe (chino e inglés), está pensado para estudio de arquitectura, ablaciones mecanicistas e inferencia incremental local, y no para producción. El repo ocupa 2,4 GB y tiene 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente no transformer (DeltaProduct matrix memory, 4 ticks, sin proyeccion de salida `[d_model, V]` ni KV cache) |
| Parametros totales | 83M / 103M (B16) / 351M (tres checkpoints) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32; sin cuantizaciones publicadas) |
| Idiomas soportados | zh, en |
| Licencia | no disponible (el autor no especifica licencia de reutilizacion) |
| Formato de pesos | SafeTensors (PyTorch) |

Datos adicionales por variante:

| Variante | Cabezas de memoria | Estado de decodificacion (FP32) | Tokens de entrenamiento | Media normalizada six-task |
|---|---:|---:|---:|---:|
| Cortex v3.3 83M | 8 | 266,5 KB | 2B | 43,83% |
| Cortex v3.3 103M-B16 | 16 | 460,5 KB | 2B | 45,41% |
| Cortex v3.3 351M | 8 | 290,5 KB | 7B | 46,43% |

## Arquitectura y entrenamiento

La arquitectura es recurrente y no transformer. En la configuración de cuatro ticks, el tick 1 actualiza una memoria matricial DeltaProduct de tamaño fijo; los ticks 2 a 4 consultan ese estado con estados corticales locales cambiantes. Las puntuaciones de vocabulario emergen de grupos localizados de unidades corticales (64-slot Hub en el modelo B16 con edge-router). El preentrenamiento optimiza entropía cruzada pura de siguiente token sin pérdidas auxiliares. El estado de decodificación en FP32 es de 266,5 KB (83M), 460,5 KB (103M-B16) y 290,5 KB (351M), lo que evita el crecimiento de caché KV.

Los volúmenes de entrenamiento son 2B tokens (83M y 103M-B16) y 7B tokens (351M). Los corpus de entrenamiento no se distribuyen. No hay información sobre composición del dataset ni sobre RLHF o DPO. El modelo usa un tokenizador bilingüe compartido y, en los experimentos emparejados con puntuaciones por tarea, un vocabulario de 288 símbolos. La inferencia se apoya en un runtime PyTorch propio y kernels Triton para GPU. La actualización del 24 de diciembre de 2026 añadió escalado opcional del bus de control `d_ctrl`, consultas por cabeza con norma unitaria y un mecanismo de parada (halting) de 33 parámetros con marginalización exacta verificada como retrocompatible (`strict=True`) con los tres checkpoints en CUDA.

## Capacidades

- Generación de texto autoregresiva con next-token cross-entropy pura.
- Modelado de lenguaje bilingüe chino-inglés con tokenizador compartido.
- Razonamiento y código evaluados en tareas zero-shot de validación (el informe cita descenso de CE en validación de razonamiento y código de 2,4421 a 2,3733 en B16).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y reasoning multi-paso: no disponible.
- Capacidad multimodal: la etiqueta `multimodal` figura en el repo, pero no se detallan modalidades ni entradas soportadas en la información disponible.
- Inferencia incremental con estado de decodificación de tamaño fijo (sin KV cache creciente).
- Mecanismo de parada (halting) configurable (`R222`, 33 parámetros).

## Casos de uso

- Investigación de arquitecturas recurrentes: reproducing y extensión de las ablaciones mecanicistas publicadas en el paper, usando los generadores de tareas sintéticas y los resultados en `results/`.
- Estudio del efecto de las cabezas de memoria: comparación controlada entre 83M (8 cabezas) y 103M-B16 (16 cabezas) con el mismo presupuesto de 2B tokens para medir el efecto de duplicar cabezas en las seis tareas zero-shot (+1,58 pp).
- Inferencia incremental en entornos con memoria limitada: el estado de decodificación sub-kilobyte permite desplegar decodificación secuencial sin gestión de caché KV, útil en prototipos de investigación sobre dispositivos con poca VRAM.
- Entrenamiento de modelos de investigación desde cero: el repositorio incluye runtime y guía de fuente (`SOURCE.md`) para reproducir el pipeline con kernels Triton en GPU.
- Evaluación de halting basado en entropía cruzada: el mecanismo `R222` permite experimentar con parada temprana pura CE y comparar marginalización exacta frente a aproximaciones.
- Experimentos de tokenización de vocabulario reducido: los resultados emparejados con vocabulario de 288 símbolos sirven para estudiar el impacto del tamaño de vocabulario en tareas controladas.
- Benchmarking de eficiencia: medir throughput y CE frente a ModernGPT en configuraciones emparejadas (~39M / 400M tokens) como caso de referencia negativa.

## Benchmarks y rendimiento

| Modelo | Parametros | Cabezas de memoria | Tokens de entrenamiento | Media normalizada six-task |
|---|---:|---:|---:|---:|
| Cortex v3.3 | 39,3M | 4 | 0,4B | 40,29% |
| Cortex v3.3 | 83,3M | 8 | 2B | 43,83% |
| Cortex v3.3 B16 | 103,4M | 16 | 2B | 45,41% |
| Cortex v3.3 | 351,1M | 8 | 7B | 46,43% |

Resultados adicionales reportados:

- LAMBADA en 103M-B16: 22,10% (frente a 20,38% en 83M), con PPL de 107,37 frente a 122,51.
- CE de validación en razonamiento/código: 2,3733 en B16 frente a 2,4421 en 83M.
- En modelado de lenguaje emparejado (~39M / 400M tokens), Cortex v3.3 queda por detrás de ModernGPT en CE de validación (3,4198 frente a 3,1416) y en throughput de entrenamiento (~1/4×).
- El run de 1,084B mencionado en el paper utilizó Cortex v2, no v3.3.

Las puntuaciones describen ejecuciones de entrenamiento distintas; los registros observados están en `results/c33_scaling/summary.json` y `results/weave_80m_embryo_dec21/eval_80m_embryo_dec21_2b_lm_harness_full.json`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 83M–351M de parámetros en FP32, el peso bruto ronda 0,33 GB (83M), 0,41 GB (103M) y 1,4 GB (351M), a lo que se suma el estado de decodificación (266,5–460,5 KB) y activaciones del runtime.
- GPU recomendadas: no disponible; la información solo menciona kernels Triton y verificación en CUDA.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con ~2 GB o más de VRAM para el checkpoint de 351M en FP32, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: motor de inferencia PyTorch propio del repositorio (`inference.py`, `weave/`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible como cifra absoluta; se reporta un throughput de entrenamiento de ~1/4× respecto a ModernGPT en configuración emparejada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Weave Cortex v3.3 | 83M / 103M / 351M | no disponible | Six-task zero-shot 43,83%–46,43% | no disponible | SafeTensors en HF, 0 descargas |
| ModernGPT (referencia del paper) | ~39M (configuracion emparejada) | no disponible | CE de validacion 3,1416 vs 3,4198 y throughput ~4x en Cortex v3.3 | no disponible | citado en el paper |
| Cortex v2 | 1,084B (run del paper) | no disponible | no comparable directamente con v3.3 | no disponible | citado en el paper |

No se dispone de comparativas con modelos recurrentes o SSM de terceros en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: el autor declara que el lanzamiento no fija licencia de reutilización y remite a PulseWeave Lab (ac@fabtek.cn); el uso comercial queda sin autorización explícita.
- Rendimiento por debajo de baselines transformer del mismo tamaño en CE de validación y en throughput de entrenamiento.
- Resultados en tareas controladas con vocabulario de 288 símbolos, no representativos de modelado de lenguaje general.
- El rendimiento varía con la inicialización y la distribución de entrada; pasos recurrentes adicionales en inferencia pueden reducir la precisión.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de longitud de contexto soportada.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; los resultados no establecen fiabilidad para sistemas desplegados.
- Solo zh y en; no hay soporte documentado de otros idiomas.
- Los corpus de entrenamiento no se distribuyen, lo que impide auditar la composición de los datos.
- El checkpoint de 39M con 400M tokens no está publicado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado más allá de las actualizaciones recientes del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alexever/Weave-Cortex-v3.3
- GitHub: https://github.com/ac1982/weave
- Paper (PDF): `paper/paper.pdf` (actualizado el 24 de diciembre de 2026)
- Texto completo: `paper/paper.md`
- Paper en chino (PDF): `paper/paper_zh.pdf`
- Guía de fuente: `SOURCE.md`
- Experimentos sintéticos: `EXPERIMENTS.md`
- Inferencia local: `INFERENCE.md`
- Pesos y configuración: `models/83M/`, `models/103M-B16/`, `models/351M/`
- Resumen de scaling: `results/c33_scaling/summary.json`
- Evaluación B16 (21 de diciembre de 2026): `results/weave_80m_embryo_dec21/eval_80m_embryo_dec21_2b_lm_harness_full.json`
- Puntuaciones emparejadas: `results/R197/scores.csv`
- Contacto: ac@fabtek.cn
