# Bhoidy/ony-v1-base

## Resumen

ony-v1-base es un modelo de generación de texto de 84,17 millones de parámetros desarrollado por Bhoidy (CoderBhoid) y publicado en Hugging Face bajo licencia MIT. Se trata de un entrenamiento desde cero (from-scratch) que el propio autor etiqueta explícitamente como "failed-experiment" y "postmortem": no es un modelo destinado a producción, sino la publicación abierta de pesos, benchmarks y código fuente de una ejecución real de entrenamiento a pequeña escala, con el objetivo de que otros aprendan de los errores cometidos.

La relevancia del modelo es, por tanto, documental y educativa. Su arquitectura es poco habitual: un transformer "hourglass" con capas de entrada, tronco con bucles y capas de salida (HGTransformer), atención GQA 8/4, RoPE, SwiGLU, RMSNorm y embeddings no atados de 24.576 tokens. Emplea un motor de inferencia propio escrito en Rust (ony-edge) y un formato de pesos propietario (`.ony`), lo que lo hace incompatible con el ecosistema estándar (llama.cpp, Ollama, vLLM, transformers).

El modelo solo soporta inglés, tiene una longitud de contexto de 2.048 tokens (1.024 durante el entrenamiento) y se distribuye en cuantizaciones Q4_0 y mixta Q8_0/Q4_0, además de los pesos BF16 en safetensors. Sus resultados en benchmarks son bajos (32,8 % en ARC-Easy y 31,2 % en HellaSwag), apenas por encima del azar en tareas de elección múltiple de cuatro opciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGTransformer (hourglass): 4 capas de entrada / 12 de tronco con bucle / 4 de salida (20 capas), GQA 8/4, RoPE, SwiGLU, RMSNorm |
| Parametros totales | 84.173.824 (84,17 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (1.024 durante el entrenamiento) |
| Tipos de cuantizacion | Q4_0 puro y mixta Q8_0/Q4_0 (formato propietario `.ony`); pesos BF16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), `.ony` (ONY1, Q4_0 y Q8_0/Q4_0), tokenizer.json (BPE de 24.576 tokens) |
| Tamano de hidden (d_model) | 512 |
| Tamano de FFN (d_ff) | 1.408 |
| Vocabulario | 24.576 (tok_emb y lm_head no atados) |
| Precision de entrenamiento | BF16 en una unica NVIDIA A10G (23 GB) |

## Arquitectura y entrenamiento

El modelo emplea una variante de transformer denominada HGTransformer con disposición "hourglass": 4 capas de entrada, 12 capas de tronco con un embedding de bucle (`loop_emb`) y una compuerta `tanh(loop_gate)`, y 4 capas de salida, sumando 20 capas. Usa atención con cabeceras agrupadas (8 cabeceras de consulta, 4 de clave-valor), codificación posicional rotatoria (RoPE), activación SwiGLU, normalización RMSNorm con epsilon 1e-5 y embeddings de entrada y salida no compartidos con un vocabulario de 24.576 tokens. La innovación destacable es precisamente el esquema de bucles en el tronco, que permite reutilizar capas en inferencia.

El entrenamiento se realizó desde cero en una sola GPU A10G en BF16, con una fase de preentrenamiento de 402.000 pasos (1.678 millones de tokens, unas 84 horas) sobre un corpus compuesto por fineweb-edu-dedup, cosmopedia-v2, Wikipedia en inglés y los datasets smollm-corpus, smoltalk, ultrachat_200k, SlimOrca y OpenOrca. La fase de preentrenamiento se ejecutó con `--loops 1`, de modo que las filas 1 a 3 de `loop_emb` quedaron sin gradiente; los intentos posteriores de adaptación a 4 y 2 bucles no superaron la pérdida de validación de la configuración de un solo bucle (3,5092). Hubo además una fase intermedia (458,81 millones de tokens), SFT (43.458 + 4.230 filas) y DPO (1.680 pares). El autor documenta explícitamente cuatro lecciones: atar los embeddings a escalas pequeñas, no alimentar enciclopedias en bruto con pocos tokens, entrenar con bucles desde el paso cero y reiniciar antes que hacer postentrenamiento sobre una base débil.

## Capacidades

- Generación de texto en inglés a nivel de modelo pequeño subentrenado; el autor advierte que alucina entidades y números.
- Razonamiento básico y respuesta a preguntas de elección múltiple, con rendimiento ligeramente por encima del azar.
- Formato de chat y etiquetas de herramienta (tool tags) aprendidos en SFT y DPO, aunque sin garantías de fiabilidad.
- Soporte de tool calling únicamente a nivel de formato aprendido; no hay evidencia de uso fiable en producción.
- Capacidades multilingües inexistentes: solo inglés.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Inferencia en CPU y Android mediante el motor ony-edge (Rust), con pesos cuantizados Q4_0 y Q8_0/Q4_0.

## Casos de uso

- Estudio de arquitecturas hourglass con bucles: el código y los pesos permiten reproducir y analizar el esquema HGTransformer con `loop_emb` y `tanh(loop_gate)` en un modelo de 84 M de parámetros.
- Referencia para entrenamientos from-scratch a pequeña escala: sirve como caso documentado de qué evitar (embeddings no atados, datos en bruto, bucles mal inicializados) en ejecuciones de menos de 100 M de parámetros.
- Pruebas de motores de inferencia alternativos: ony-edge permite validar pipelines de cuantización Q4_0 y Q8_0/Q4_0 en Rust sobre CPU y Android.
- Docencia y divulgación: los benchmarks publicados (32,8 % en ARC-Easy, 31,2 % en HellaSwag) ilustran de forma concreta el efecto del subentrenamiento frente a modelos como Pythia-70M o SmolLM2-135M.
- Experimentos de postentrenamiento controlado: la base permite probar SFT y DPO sobre un modelo débil y medir cuánto puede recuperarse con datos de calidad.
- Prototipado educativo de despliegue en dispositivos de borde: el tamaño de 46 MB en Q4_0 y 58 MB en híbrido lo hace viable en hardware muy limitado para demostraciones de inferencia local.
- No es adecuado para atención al cliente, generación de código en producción ni tareas que requieran precisión factual.

## Benchmarks y rendimiento

| Modelo | Parametros | Tokens de entrenamiento | ARC-Easy | HellaSwag | Notas |
|---|---|---|---|---|---|
| Línea base aleatoria (4 opciones) | - | - | 25,0 % | 25,0 % | Adivinación pura |
| ony-v1-base (este repositorio) | 84,17 M | ~2,14 B | 32,80 % (164/500) | 31,20 % (156/500) | Alucina entidades y números |
| Pythia-70M | 70 M | 300 B | ~36,9 % | ~26,6 % | Modelo más pequeño; supera a ony en ARC-Easy |
| SmolLM2-135M | 135 M | no disponible | 43,9 % (media ARC) | 42,1 % | Modelo pequeño correctamente sobreentrenado |

Nota: ony-v1-base se evaluó sobre subconjuntos de 500 muestras (`eval_mcq` en `src/train.rs`); Pythia-70M (lm-eval) y SmolLM2-135M (lighteval) son cifras publicadas sobre el benchmark completo. Los resultados de ony-v1-base están declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan 161 MB; en Q4_0, 46 MB; en híbrido Q8_0/Q4_0, 58 MB. Cabe holgadamente en cualquier GPU consumer, incluso en iGPU y en memoria unificada.
- GPU recomendadas: entrenado en una NVIDIA A10G (23 GB); para inferencia basta cualquier GPU con más de 1 GB de memoria, o directamente CPU.
- Cabe en GPU consumer: sí, en todas las RTX y en la mayoría de iGPU; también en Android mediante ony-edge.
- Opciones de despliegue: exclusivamente ony-edge (`ony_run`) para los pesos `.ony` y el binario Rust `ony` (`cargo run -- generate`) para los safetensors BF16. No hay soporte para llama.cpp, Ollama, vLLM, TGI ni transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Easy | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ony-v1-base | 84,17 M | 2.048 | 32,80 % | 31,20 % | MIT | Pesos en HF, motor propio en Rust |
| Pythia-70M | 70 M | 2.048 | ~36,9 % | ~26,6 % | Apache 2.0 | Ecosistema estándar (transformers, vLLM, llama.cpp) |
| SmolLM2-135M | 135 M | 8.192 | 43,9 % (media ARC) | 42,1 % | Apache 2.0 | Ecosistema estándar (transformers, GGUF, llama.cpp) |

ony-v1-base queda por debajo de Pythia-70M en ARC-Easy pese a tener más parámetros, y muy por debajo de SmolLM2-135M en ambas tareas. Su ventaja comparativa no es el rendimiento, sino la apertura total del proceso (código, motor, registro de entrenamiento y análisis de errores) y su licencia MIT permisiva.

## Limitaciones y advertencias

- Modelo etiquetado por el autor como experimento fallido: no debe usarse en producción.
- Alucinación elevada de entidades y números, según la propia model card.
- Rendimiento cercano al azar en tareas de razonamiento de elección múltiple (32,8 % frente a un 25 % de línea base).
- Solo inglés; sin capacidades multilingües.
- Contexto limitado a 2.048 tokens (1.024 en entrenamiento).
- Incompatible con llama.cpp, Ollama, vLLM y transformers; requiere el motor propietario ony-edge.
- El esquema de bucles no se entrenó correctamente: las filas 1 a 3 de `loop_emb` quedaron sin gradiente y la adaptación posterior a más bucles no superó la pérdida de validación de un solo bucle.
- Embeddings no atados que consumen cerca del 30 % de los parámetros en tablas de búsqueda.
- Licencia MIT: permite uso comercial, pero la calidad del modelo hace inviable ese escenario.
- Los benchmarks publicados son del autor, sobre subconjuntos de 500 muestras y no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhoidy/ony-v1-base
- Código fuente y entrenador en Rust: https://github.com/CoderBhoid/ony
- Motor de inferencia ony-edge: https://github.com/CoderBhoid/ony-edge
