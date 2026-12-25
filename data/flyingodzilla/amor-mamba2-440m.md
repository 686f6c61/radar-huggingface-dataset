# FlyinGodzilla/AMOR-Mamba2-440M

## Resumen
AMOR-Mamba2-440M es un modelo base de lenguaje de 448.650.496 parámetros desarrollado por FlyinGodzilla (con código asociado del repositorio de HaoranZhengRaul) que implementa la arquitectura AMOR (Adaptive Metacognitive Output Router, "enrutador de salida metacognitivo adaptativo"). Se trata de un backbone recurrente Mamba2 de 24 capas y ancho 1024 al que se añaden tres bloques de atención con compuerta por entropía: cada bloque lee la entropía normalizada de la salida del modelo, la compara con un umbral congelado en inferencia y solo aplica una actualización de atención allí donde la compuerta se activa.

El modelo se ha entrenado desde cero sobre FineWeb-Edu con 8.973.017.088 tokens y una longitud de contexto de entrenamiento de 3.072 tokens, con un vocabulario de tokenizador de 128.256 entradas. Es un modelo preentrenado de tipo base, no ajustado a instrucciones, y su relevancia es principalmente de investigación: propone un mecanismo de "pensar rápido y despacio" (recurrencia barata más refinamiento atencional selectivo) y publica resultados en ocho tareas de sentido común con una media del 39,6 % de exactitud bruta.

La distribución es poco convencional: pesos en safetensors con la precisión original, carga mediante un loader propio en PyTorch y kernels de Mamba2 (mamba-ssm + causal-conv1d), sin integración en Transformers `AutoModel` ni paquetes GGUF. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone recurrente Mamba2 (24 capas mixer-MLP, ancho 1024) + 3 bloques de atención apilados con compuerta por entropía |
| Parametros totales | 448.650.496 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 3.072 tokens en entrenamiento |
| Tipos de cuantizacion | No disponible (no se distribuyen versiones cuantizadas; pesos en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors, precisión original; carga con código PyTorch propio (`load_model`, `generate.py`) |
| Vocabulario del tokenizador | 128.256 |
| Tokens de entrenamiento | 8.973.017.088 |
| Corpus de entrenamiento | FineWeb-Edu |
| Tipo de modelo | Base preentrenado, no instruction-tuned |

## Arquitectura y entrenamiento
AMOR combina un backbone recurrente Mamba2 completo con tres bloques de atención añadidos después del backbone. El bloque 0 recibe la salida normalizada final del backbone; los bloques 1 y 2 aplican su propia pre-normalización. Una cabeza LM compartida y atada a los embeddings suministra las tres evaluaciones de entropía y la predicción final. En inferencia, cada bloque compara la entropía normalizada con un umbral congelado y añade una actualización de atención solo donde la compuerta se dispara; las claves y valores provienen de proyecciones del residual stream y se conservan en todas las posiciones para recuperación futura. El entrenamiento del backbone y de los bloques de atención es conjunto desde cero; "post-hoc" describe únicamente la posición de los bloques, no un entrenamiento posterior. El entrenamiento usa atención densa con máscara de salida, de modo que el gating no reduce FLOPs de atención durante el entrenamiento.

El run registrado se completó en 18.255 pasos finales con semilla 42, contexto de 3.072 tokens y el corpus FineWeb-Edu. La configuración detallada y el resumen de entrenamiento están en `training_config.json` y `training_summary.json` del repositorio. El paquete incluye, además, tres routers destilados de ancho 512 (predictores SiLU con atajos lineales, en fp32 con autocast) que estiman la entropía desde el mismo residual normalizado y reutilizan los umbrales congelados originales; se activan con `--router` o `load_model(..., use_router=True)` para inferencia de secuencia completa, prefill y decodificación con caché. La calibración va incluida en los pesos del router y el loader verifica el checksum de los pesos base y la configuración del router. La compuerta por entropía nativa sigue siendo el modo por defecto, y el entrenamiento del modelo base usa la compuerta nativa. El tokenizador se referencia desde teknium/Llama-3.1-AlternateTokenizer y está fijado en `config.json` a la revisión de empaquetado del release.

## Capacidades
- Generación de texto autoregresiva en modo completion greedy con caché (`generate.py`), no como asistente conversacional.
- Razonamiento de sentido común y comprensión lectora en tareas de tipo LAMBADA, HellaSwag, PIQA, ARC, WinoGrande, OpenBookQA y TruthfulQA.
- Ruteo adaptativo del cómputo de atención mediante compuerta de entropía nativa, con opción de routers destilados más rápidos.
- Soporte multilingüe: solo inglés, según los metadatos del modelo.
- Tool calling / function calling: no disponible (modelo base, sin ajuste de instrucciones).
- Uso como agente o razonamiento multi-paso: no disponible.
- Modo "pensar rápido y despacio" implementado a nivel arquitectónico (recurrencia Mamba2 barata + refinamiento atencional selectivo).
- No incluye visión, audio ni otras modalidades.

## Casos de uso
- Investigación sobre enrutamiento adaptativo de cómputo: el modelo permite medir, sobre un backbone de 448M parámetros, cuántas posiciones activan la compuerta de entropía en cada bloque y qué efecto tiene sobre la perplejidad y la exactitud en sentido común, usando `--router` frente a la compuerta nativa.
- Línea base de modelos recurrentes en comparativa de arquitecturas: sirve para contrastar Mamba2 puro frente a híbridos Mamba2 + atención en un mismo presupuesto de entrenamiento (8,97 mil millones de tokens sobre FineWeb-Edu), a escala 440M y con seed y configuración documentados.
- Estudio de routers destilados para despliegue: los tres predictores SiLU de ancho 512 permiten evaluar cuánto se degrada la exactitud al sustituir la entropía real por una estimación, en prefill y en decodificación con caché.
- Continuación de texto de dominio educativo: al estar entrenado sobre FineWeb-Edu, es adecuado para experimentos de completado de texto técnico y divulgativo en inglés con prompts planos y ventanas de hasta 3.072 tokens.
- Análisis de latencia y ahorro de FLOPs de atención en servidores con GPU NVIDIA: el nuevo camino con `--router` hace posible comparar coste de inferencia con y sin gating en cargas de secuencia completa.
- Reproducción de resultados de un paper (ICLR 2027): el repositorio incluye `training_config.json`, `training_summary.json` y `benchmark_results.json`, lo que facilita replicar el run con semilla 42 y contrastar las ocho tareas publicadas.

## Benchmarks y rendimiento

| Tarea | Exactitud (%) |
|---|---:|
| LAMBADA | 29,3 |
| HellaSwag | 31,4 |
| PIQA | 65,9 |
| ARC-Easy | 55,4 |
| ARC-Challenge | 24,7 |
| WinoGrande | 52,4 |
| OpenBookQA | 21,0 |
| TruthfulQA-mc2 | 36,4 |
| **Media de las ocho tareas** | **39,6** |

Los valores son estimaciones puntuales con exactitud bruta; la figura del repositorio reporta la dispersión de repeticiones de evaluación (desviación estándar de cinco reevaluaciones del mismo modelo fijo, centradas en la puntuación canónica), que mide repetibilidad de la evaluación y no variabilidad entre entrenamientos independientes. El resto de resultados por tarea está en `benchmark_results.json`.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión original: el repositorio ocupa 3,6 GB, de los cuales los pesos de 448.650.496 parámetros suponen aproximadamente 0,9 GB en fp16/bf16; el desglose exacto de precisión por tensor no está disponible en la información proporcionada.
- GPU recomendadas: el autor indica que el entorno acelerado previsto es una máquina Linux con GPU NVIDIA compatible; los smoke tests de CUDA se hicieron con PyTorch 2.6.0+cu124, Transformers 5.0.0, Triton 3.2.0, safetensors 0.7.0, mamba-ssm 2.3.0 y causal-conv1d 1.6.0.
- GPU de consumo: no hay datos publicados sobre si cabe o no en tarjetas consumer concretas (RTX 4090 y similares); los kernels requieren compilación de mamba-ssm y causal-conv1d, lo que añade dependencia de versión de drivers y CUDA.
- Opciones de despliegue: script propio `generate.py` con decodificación greedy cacheada; no es una integración de Transformers `AutoModel.from_pretrained`, ni un endpoint de chat, ni un paquete GGUF/PocketPal, por lo que no está soportado vía vLLM, llama.cpp, Ollama o TGI con el formato actual.
- CPU: Mamba2 tiene un fallback lento en CPU (`--device cpu`), probado en la ruta de referencia con PyTorch 2.6.0 y Transformers 4.51.3; Gated DeltaNet requiere kernels acelerados compatibles.
- Latencia y throughput: no disponibles.
- Nota de instalación: el autor advierte que los comandos de instalación del README no se han comprobado en un entorno limpio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMOR-Mamba2-440M | 448.650.496 | 3.072 tokens | Mamba2 + 3 bloques de atención con compuerta por entropía | MIT | Hugging Face, código PyTorch propio |
| AMOR-Mamba2-1.5B (misma familia) | No disponible | No disponible | Misma arquitectura AMOR, escala mayor | No disponible | Hugging Face (FlyinGodzilla) |
| Alternativa Transformer de ~400-500M (p. ej. clase GPT-2/pythia equivalentes) | No disponible | No disponible | Transformer denso | No disponible | No disponible |
| Alternativa estado-espacial pura tipo Mamba2 de ~400M | No disponible | No disponible | Mamba2 recurrente sin refinamiento atencional | No disponible | No disponible |

La información proporcionada solo permite comparar de forma fiable dentro de la propia familia AMOR (440M frente a 1.5B); los datos concretos de modelos externos comparables no estaban disponibles en la búsqueda.

## Limitaciones y advertencias
- Es un modelo base preentrenado: no sigue instrucciones, no mantiene formato de chat y no debe usarse como asistente sin un ajuste posterior.
- Solo inglés; no hay soporte declarado de otros idiomas.
- Contexto limitado a 3.072 tokens en entrenamiento; las ventanas más largas no están validadas.
- Puntuaciones bajas en tareas de conocimiento y razonamiento (ARC-Challenge 24,7 %, OpenBookQA 21,0 %, HellaSwag 31,4 %): riesgo alto de respuestas incorrectas o alucinaciones en uso factual.
- El gating no reduce FLOPs de atención durante el entrenamiento (atención densa con máscara de salida); los ahorros solo se aplican en inferencia.
- Los routers destilados se entrenaron con un modelo concreto y umbrales congelados; cambiar los pesos base invalida la calibración, y el loader comprueba el checksum y la configuración por esta razón.
- Grants de instalación: requiere compilación de mamba-ssm y causal-conv1d, versiones exactas de kernels y de PyTorch/Triton; el propio README reconoce que los comandos de instalación no se han verificado en un entorno limpio.
- No hay versiones cuantizadas, GGUF ni integración en ecosistemas estándar, lo que limita el despliegue en producción.
- Es un modelo de investigación con 34 descargas y 1 like en el Hub; no hay evidencia externa de adopción ni soporte.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantías ni evaluación de seguridad, sesgos o impacto societal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-440M
- Archivos del repositorio: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-440M/tree/main
- Modelo de mayor escala de la familia: https://huggingface.co/FlyinGodzilla/AMOR-Mamba2-1.5B
- Paper (ICLR 2027): https://arxiv.org/abs/2602.13215
- Código: https://github.com/HaoranZhengRaul/AMOR
- Tokenizador de referencia: https://huggingface.co/teknium/Llama-3.1-AlternateTokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Instalación de PyTorch: https://pytorch.org/get-started/locally/
