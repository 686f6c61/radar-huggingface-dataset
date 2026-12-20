# ITLL/LoopedLM-P2-huginn-m-learned-entropy0p01

## Resumen

LoopedLM-P2-huginn-m-learned-entropy0p01 es un checkpoint de investigación de un transformer "looped" (con bloques recurrentes aplicados varias veces) publicado por ITLL/IFM como parte del artículo *Towards Looped Models Done Right. Part II: Rethinking at Fixed Points* (arXiv:2610.06833). El modelo tiene 819.495.936 parámetros, con una arquitectura de 1 bloque de preludio, 2 bloques recurrentes y 1 bloque de coda, anchura 3.072, 48 cabezas de atención (12 KV) y FFN SwiGLU de 8.704.

La variante `m-learned-entropy0p01` corresponde a la fila M de la Tabla 2 del paper, con un coeficiente de entropía λ_H = 0,01 para la distribución aprendida de la profundidad recurrente en entrenamiento. Se entrenó con 20.480 actualizaciones de 512 × 8.192 tokens (85,90B tokens) usando AdamW y un schedule warmup-stable-decay, y se evalúa con R = 5 iteraciones recurrentes con KV terminal.

Su relevancia es metodológica: explora cómo entrenar modelos recurrentes en profundidad (looped) de forma estable y cómo evaluarlos en puntos fijos. No es un modelo listo para producción: requiere el código xLLM para cargarse y no es compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped: 1 bloque prelude, 2 bloques recurrentes, 1 bloque coda; anchura 3.072; 48 cabezas (12 KV); SwiGLU FFN 8.704 |
| Parametros totales | 819.495.936 (incluyendo embeddings y capa de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 Safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BF16 Safetensors en formato nativo xLLM (`config.json` + `artifact_manifest.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer looped: un bloque de preludio procesa la entrada, dos bloques recurrentes se aplican iterativamente (R = 5 en evaluación, con KV terminal) y un bloque de coda produce la salida. La inyección de entrada es diagonal. La profundidad recurrente durante el entrenamiento se muestrea de una distribución previa aprendida inicializada en PLN-5, con coeficiente de entropía λ_H = 0,01, lo que constituye la innovación principal de esta variante: aprender la distribución de profundidad en lugar de fijarla.

El entrenamiento consistió en 20.480 actualizaciones de lotes de 512 secuencias × 8.192 tokens, totalizando 85,90B tokens, con optimizador AdamW y schedule warmup-stable-decay. Los pesos publicados son el checkpoint de entrenamiento en FP32 redondeado a BF16. El tokenizador es el Jais64k usado en entrenamiento. No se mencionan RLHF, DPO ni datos de composición del dataset en la información disponible.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento iterativo mediante profundidad recurrente variable (R configurable en evaluación).
- Capacidad de operar en modo "punto fijo": el estado recurrente converge a través de iteraciones, lo que permite evaluar el modelo con distinto número de pasos.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (el tokenizador Jais64k sugiere cobertura multilingüe, pero no se documenta).

## Casos de uso

- Investigación sobre modelos recurrentes en profundidad: reproducir los experimentos de la Tabla 2 y Tabla 4 del paper para estudiar el efecto del coeficiente de entropía λ_H en la distribución de profundidad aprendida.
- Evaluación de puntos fijos: usar el checkpoint con `eval_paper_part2.py` para medir perplejidad en distintos valores de R y analizar la convergencia del estado recurrente.
- Destilación de estudiantes de prefill: el checkpoint sirve como profesor para los modelos destilados publicados (`distilled-m-random-init`, `distilled-m-teacher-init`), permitiendo comparar inicializaciones.
- Análisis de eficiencia computacional: comparar el coste de inferencia con R = 5 frente a un transformer de profundidad fija equivalente en parámetros.
- Estudio de la inicialización PLN-5: evaluar cómo la prior de profundidad aprendida afecta a la estabilidad del entrenamiento recurrente.
- Benchmarking académico de arquitecturas looped: usar el modelo como línea base en comparativas de arquitecturas recurrentes frente a transformers estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las Tablas 2 y 4 del paper (arXiv:2610.06833) para los resultados experimentales, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,6-2 GB para los pesos (819M parámetros × 2 bytes), más overhead de activaciones y KV cache; el tamaño del repo es de 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en BF16; no se especifican requisitos oficiales.
- Cabe en GPU de consumo (por ejemplo, RTX 3060, RTX 4070, RTX 4090) siempre que se disponga de suficiente VRAM para el contexto elegido.
- Opciones de despliegue: exclusivamente el código xLLM (`xllm.paper_part2.artifacts.load_artifact`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato publicado.
- Latencia y throughput: no disponibles. La evaluación oficial usa `ENABLE_FLASH_ATTENTION_3=true` con `eval_paper_part2.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LoopedLM-P2-huginn-m-learned-entropy0p01 | 819M | no disponible | Apache 2.0 | xLLM nativo, requiere código externo |
| LoopedLM-P2-distilled-m-random-init | no disponible | no disponible | no disponible | xLLM nativo |
| LoopedLM-P2-distilled-m-teacher-init | no disponible | no disponible | no disponible | xLLM nativo |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos destilados para una comparativa cuantitativa. Como alternativas de la misma categoría (transformers de ~800M parámetros) podrían considerarse modelos como Qwen2.5-0.5B o Llama-3.2-1B, pero no se han proporcionado datos comparativos en la información disponible.

## Limitaciones y advertencias

- No es un checkpoint de `transformers`: `AutoModel.from_pretrained` no puede cargarlo; requiere el código xLLM y el cargador `load_artifact`.
- El cargador xLLM rechaza enlaces simbólicos y archivos no listados en `artifact_manifest.json`; debe descargarse con `hf download --local-dir` a un directorio propio, no a la caché del Hub.
- Modelo de investigación sin resultados de benchmarks publicados en la model card; no se recomienda su uso en producción sin evaluación previa.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma; al ser un checkpoint académico, no ha pasado filtros de seguridad de producción.
- Longitud de contexto no documentada; el entrenamiento usó secuencias de 8.192 tokens, pero la ventana efectiva de inferencia no se especifica.
- Licencia Apache 2.0 para los pesos; el código xLLM tiene su propia licencia, que debe revisarse por separado.
- Sin datos de cuantización publicados; el uso en GPU de consumo requiere conversión manual si se desea menor precisión.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/LoopedLM-P2-huginn-m-learned-entropy0p01
- Paper: https://arxiv.org/abs/2610.06833
- Código xLLM: https://github.com/ifm-ai/xllm-loop
- Modelo destilado (random init): https://huggingface.co/IFM/LoopedLM-P2-distilled-m-random-init
- Modelo destilado (teacher init): https://huggingface.co/IFM/LoopedLM-P2-distilled-m-teacher-init
