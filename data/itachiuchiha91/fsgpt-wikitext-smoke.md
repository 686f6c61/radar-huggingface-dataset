# ItachiUchiha91/fsgpt-wikitext-smoke

## Resumen

`fsgpt-wikitext-smoke` es un modelo de lenguaje tipo GPT decoder-only entrenado desde cero por el usuario ItachiUchiha91 (repositorio asociado: `BasheerAhmedshk/stunning-fiesta`). Se trata de un experimento de escala muy reducida pensado como modelo didáctico: dos capas, dimensión de 64 y cuatro cabezas de atención, con RoPE, SwiGLU y embeddings GPT-2 atados (*tied*), entrenado sobre 10.240 objetivos extraídos de `Salesforce/wikitext` (variante `wikitext-103-raw-v1`) durante 40 actualizaciones con AdamW y un pico de learning rate de 0,003.

El modelo resuelve un problema puramente formativo: servir de base reproducible para ablaciones arquitectónicas (posiciones aprendidas frente a RoPE, GELU frente a SwiGLU, RMSNorm frente a LayerNorm, embeddings atados frente a no atados) con un coste de cómputo trivial. Su relevancia actual es metodológica, no de capacidad: la propia model card advierte explícitamente de que produce texto incoherente y su mejor perplejidad de validación es 3702,96 sobre 512 objetivos.

No debe confundirse con un modelo utilizable en producción: con ~3,3 millones de parámetros y una perplejidad de tres cifras altas, su único uso razonable es la docencia, la verificación de implementaciones de transformers y la comparación controlada de variantes arquitectónicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 2 capas, 4 cabezas, dimensión 64, RoPE, SwiGLU, embeddings GPT-2 atados |
| Parámetros totales | 3.324.992 (configuración «local»); 3.320.640 en la variante «hf»; hasta 6.541.440 en la variante «untied» |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos PyTorch; cuantizaciones GGUF/EXL2 no publicadas) |
| Idiomas soportados | No disponibles (entrenado con WikiText-103 en inglés; sin evaluación multilingüe) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de PyTorch (`checkpoint/`, cargable con `fsgpt.eval`); tamaño del repositorio 0,0 GB en la ficha de Hugging Face |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de dos bloques con anchura 64 y cuatro cabezas de atención. Integra codificación posicional rotatoria (RoPE), capa feed-forward con activación SwiGLU y embeddings de entrada y salida atados, una configuración inspirada en GPT-2 pero con las modificaciones modernas habituales. La model card documenta un conjunto de ablaciones de un solo factor respecto a la configuración «local»: posiciones aprendidas, GELU, RMSNorm, embeddings no atados y una variante combinada («closest», posiciones aprendidas + GELU).

El entrenamiento usa 10.240 objetivos procedentes de `Salesforce/wikitext` (wikitext-103-raw-v1), semilla 42, optimizador AdamW y un pico de learning rate de 0,003 durante 40 actualizaciones. La mejor perplejidad de validación (3702,96) se midió sobre 512 objetivos. No se documenta uso de RLHF, DPO ni ajuste por instrucciones, ni tampoco detalles de tokenizador, longitudes de secuencia ni datos de hardware de entrenamiento. La reproducibilidad se delega a un script en un repositorio externo de GitHub.

## Capacidades

- Generación de texto a nivel de lenguaje, pero incoherente según la propia model card; sirve para demostrar el flujo completo de entrenamiento e inferencia, no para generar contenido útil.
- Razonamiento, matemáticas y generación de código: no se han documentado capacidades en estas áreas y el tamaño y la perplejidad reportada hacen inviable cualquier uso factual.
- Tool calling / function calling: no soportado (no hay chat template ni entrenamiento en formato instruct).
- Agentes y razonamiento multi-paso: no soportados.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento (WikiText-103) es en inglés.
- Capacidades especiales: ninguna; se han publicado gráficas de validación y entrenamiento (`ablations.png`) y una tabla de comparaciones emparejadas entre variantes.

## Casos de uso

- Docencia de transformers desde cero: el modelo permite mostrar en una sola sesión de entrenamiento (40 actualizaciones sobre 10.240 objetivos) el ciclo completo de tokenización, forward, backward, validación y cálculo de perplejidad, con coste de cómputo despreciable.
- Verificación de implementaciones de RoPE y SwiGLU: la tabla de comparaciones emparejadas permite comprobar si una implementación propia reproduce los valores de pérdida publicados (p. ej., 8,2169 de pérdida frente a 8,2077 en la variante «closest»).
- Ablaciones arquitectónicas reproducibles: la model card documenta el efecto de cambiar posiciones, activación, normalización y atado de embeddings manteniendo fijos datos, semilla y número de pasos, un protocolo útil para asignaturas e investigación inicial.
- Test de integración de pipelines de evaluación: al cargarse con `fsgpt.eval` y entrenarse con `python -m fsgpt.train --config configs/smoke.yaml`, sirve como «smoke test» rápido de scripts de entrenamiento y evaluación antes de lanzar experimentos a mayor escala.
- Benchmark de infraestructura de despliegue: es lo bastante pequeño para probar servidores de inferencia (scripts propios, ONNX, exportaciones) sin consumir GPUs, validando formatos y rutas de carga.
- Reproducción científica y auditoría de código: el repositorio público en GitHub permite auditar el pipeline y estudiar la divergencia entre las variantes «local» y «hf», útil para depurar discrepancias de implementación.
- Ejercicios de interpretabilidad: con dos capas y dimensión 64, el análisis de patrones de atención y embeddings es asequible en CPU, lo que lo hace adecuado para prácticas de visualización de cabezas.

## Benchmarks y rendimiento

La model card publica pérdida de validación y perplejidad (en vez de benchmarks estándar) para siete variantes con el mismo número de tokens de entrenamiento (10.240):

| Variante | Parámetros | Tokens | Pérdida final de validación | Perplejidad |
|---|---:|---:|---:|---:|
| local (base) | 3.324.992 | 10.240 | 8,2169 | 3702,96 |
| hf | 3.320.640 | 10.240 | 8,2053 | 3660,48 |
| closest (posiciones aprendidas + GELU) | 3.320.640 | 10.240 | 8,2077 | 3669,17 |
| learned (posiciones aprendidas) | 3.329.088 | 10.240 | 8,2169 | 3703,11 |
| gelu | 3.316.544 | 10.240 | 8,3377 | 4178,65 |
| rmsnorm | 3.324.672 | 10.240 | 8,2287 | 3747,13 |
| untied (embeddings no atados) | 6.541.440 | 10.240 | 8,1994 | 3638,85 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB en FP32 (3.324.992 parámetros implican ~13 MB de pesos); menos de 5 MB en BF16. El cuello de botella no es la memoria del modelo sino el búfer de activaciones y la longitud de secuencia, no documentada.
- GPU recomendadas: cualquiera; no requiere GPU dedicada. Es apto para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) y también en Apple Silicon y en Raspberry Pi en CPU.
- Opciones de despliegue: el checkpoint se carga con el módulo `fsgpt.eval` del repositorio `BasheerAhmedshk/stunning-fiesta`; no hay publicación de pesos en formatos GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Con este tamaño, en CPU la generación sería del orden de milisegundos por token si existiera una implementación optimizada, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| fsgpt-wikitext-smoke | ~3,3 M | no disponible | Perplejidad de validación 3702,96; texto incoherente | no disponible | Hugging Face (0 descargas) |
| GPT-2 (124 M) | 124 M | 1.024 tokens | Perplejidad muy inferior en WikiText-103 (según la literatura de GPT-2) | Licencia MIT (según OpenAI) | Hugging Face, ampliamente integrado |
| DistilGPT-2 (82 M) | 82 M | 1.024 tokens | Competitivo con GPT-2 en varias métricas | Apache-2.0 (según la ficha original) | Hugging Face, GGUF, Ollama |
| TinyStories (1–33 M) | ~1-33 M | 512-1024 tokens | Perplejidad baja en el dominio sintético TinyStories | Investigación, según publicación | Hugging Face |

La comparativa muestra que `fsgpt-wikitext-smoke` es tres órdenes de magnitud menor que GPT-2 y que su perplejidad solo es interpretable dentro de su propia configuración de evaluaciones emparejadas, no frente a modelos estándar. No se dispone de comparaciones oficiales publicadas con los modelos listados.

## Limitaciones y advertencias

- El propio autor indica que el modelo produce texto incoherente; no es apto para generación, resumen, diálogo ni ninguna aplicación donde se espere salida plausible.
- Perplejidad de validación de 3702,96 sobre 512 objetivos: cualquier afirmación factual del modelo debe considerarse alucinación.
- Sesgos: hereda los sesgos de WikiText-103 (Wikipedia en inglés), pero con este nivel de entrenamiento ni siquiera pueden medirse de forma fiable.
- Idiomas: el corpus de entrenamiento es en inglés; no hay evaluación ni tokenizador documentados para otros idiomas.
- Contexto: no se especifica la longitud de contexto nativa ni la ventana usada en entrenamiento, por lo que no se garantiza coherencia más allá de secuencias muy cortas.
- Licencia no disponible en la ficha: sin licencia explícita no se puede asumir permiso para uso comercial. Conviene consultar el repositorio GitHub antes de reutilizar el código o los pesos.
- Tamaño del repositorio reportado como 0,0 GB: los pesos pueden no estar efectivamente alojados en Hugging Face; la reproducción se documenta únicamente mediante el script de entrenamiento en GitHub.
- Riesgo de interpretar los números de perplejidad como rendimiento comparativo: las perplejidades de la tabla se calculan sobre 512 objetivos y solo son comparables entre las variantes de la misma tabla.
- Caveat de producción: es un «smoke test» de entrenamiento, no un modelo producto; no debe desplegarse en ningún servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItachiUchiha91/fsgpt-wikitext-smoke
- Repositorio de código: https://github.com/BasheerAhmedshk/stunning-fiesta
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext (variante `wikitext-103-raw-v1`)
- Gráficas de entrenamiento y validación (`ablations.png`): referenciadas en la model card del modelo en Hugging Face
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
