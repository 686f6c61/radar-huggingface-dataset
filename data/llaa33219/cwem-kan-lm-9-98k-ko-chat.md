# llaa33219/CWEM-KAN-LM-9.98k-ko-chat

## Resumen

CWEM-KAN-LM-9.98k-ko-chat es un modelo de generación de texto de escala extrema desarrollado por el autor independiente llaa33219, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de lenguaje a nivel de byte (byte-level) para coreano que opera directamente sobre los 256 valores de byte UTF-8 sin ningún tokenizador, BPE ni vocabulario intermedio. Con exactamente 9.984 parámetros, es un experimento de investigación sobre los límites mínimos de la modelización del lenguaje más que una herramienta de producción.

La arquitectura combina un backbone CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix Kolmogorov-Arnold Network) como núcleo feed-forward, integrado en un arnés causal estilo TinyStories con dos mezcladores FIR depthwise y sin mecanismo de atención. El modelo es la variante "chat" de la serie coreana, obtenida por fine-tuning del checkpoint base sobre el corpus FreedomIntelligence/alpaca-gpt4-korean. Su relevancia es fundamentalmente científica: demuestra que es posible modelar estadísticas de bytes del coreano con un presupuesto paramétrico ridículo, a costa de una calidad de generación muy limitada.

El contexto máximo es de 128 bytes, lo que en coreano equivale a unos 42 caracteres (tres bytes por sílaba Hangul). El modelo está pensado para reproducir el formato de diálogo `User:` / `Assistant:` sin tokens especiales, evitando el sobreajuste a tokens de control tipo ChatML que sufren los modelos de byte minúsculos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CWEM-KAN V7 (Chebyshev-Wavelet Evaluation-Matrix Kolmogorov-Arnold Network) con arnés causal LM de 2 mezcladores FIR depthwise, sin atención |
| Parámetros totales | 9.984 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 bytes (aprox. 42 sílabas Hangul) |
| Tipos de cuantización | no disponible (pesos en fp32 según la model card) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Parámetros internos: `d_model=16`, `hidden_dim=16`, `degree=2` (orden local 2 por arista), `levels=2` (N=4 soportes wavelet por característica), contexto de 128 bytes, inicialización con semilla 0.

## Arquitectura y entrenamiento

El modelo es byte-level puro: el vocabulario son los 256 valores de byte UTF-8, sin tokenizador ni fichero de vocabulario. Los turnos se separan con el byte 0 (NUL) como EOS, que es un byte ordinario del vocabulario de 256 vías, no un token especial. El backbone V7 CWEM-KAN divide el dominio de entrada `[-1,1]` en `N = 2^levels` soportes wavelet compactos; la coordenada local en el soporte `n` es `z_n(x) = N*x - (2*n + 1 - N)` y la base local normalizada es `E_m(x) = s1 * T_m(z_n(x))`, con `T_m` el polinomio de Chebyshev de primera especie. La rejilla es aprendida mediante un warp free-knot (anchos de nudo softmax por característica de entrada) y un solver de continuidad c0 garantiza la continuidad de la función de arista en las fronteras de soporte. La evaluación es matricial (`Y = Psi @ W`), sin bucles Python por arista, y todo se ejecuta en fp32 con TF32 desactivado.

El arnés incluye embeddings de token y posición, dos mezcladores causales depthwise FIR (convoluciones 1D con padding izquierdo aprendido, sin atención) con LayerNorm, el FFN V7 dentro de conexiones residuales y una cabeza de salida atada que reutiliza la matriz de embeddings de byte como proyección de salida. El entrenamiento consta de dos fases: preentrenamiento sobre un subconjunto en streaming de 100 MB de `HuggingFaceFW/fineweb-2` (`kor_Hang`, 102.760.448 bytes) y fine-tuning sobre `FreedomIntelligence/alpaca-gpt4-korean` (unos 49.969 diálogos renderizados con la plantilla `User:` / `Assistant:`, 43.373.138 bytes totales, 42.505.675 de entrenamiento y 867.463 de validación) con lr 1e-4, batch 128, contexto 128 bytes y semilla 0. El fine-tuning completo consta de 2.600 pasos, 42.598.400 bytes vistos (aproximadamente una época) y 14,1 segundos de tiempo total de entrenamiento (0,05 ms por paso). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto a nivel de byte en coreano, prediciendo el siguiente byte UTF-8 en lugar de la siguiente sílaba.
- Formato de diálogo multi-turno con plantilla `User: {contenido}\nAssistant: {contenido}\n`, sin tokens especiales de tipo ChatML.
- Continuación de texto condicionada por un prefijo de hasta 128 bytes.
- Reproducción de estilo conversacional coreano aprendido del corpus alpaca-gpt4-korean.
- No dispone de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni capacidades de agente.
- No dispone de visión, audio ni modo thinking.
- Multilingüismo: únicamente coreano; no hay soporte declarado para otros idiomas.

## Casos de uso

- Investigación sobre modelos de lenguaje de escala mínima: sirve como referencia reproducible para estudiar cómo se comporta un LM byte-level de 9.984 parámetros en coreano, con tiempos de entrenamiento de segundos y pesos de tamaño despreciable.
- Estudio de arquitecturas KAN en NLP: permite evaluar el backbone CWEM-KAN V7 frente a alternativas transformer en una tarea controlada y con un presupuesto paramétrico fijo.
- Experimentos de tokenización byte-level: útil para analizar empíricamente las diferencias entre modelar bytes UTF-8 y sílabas Hangul, dado que cada sílaba coreana ocupa tres bytes.
- Docencia y divulgación: ejemplo didáctico de un pipeline completo de preentrenamiento más fine-tuning conversacional con un modelo que cabe en cualquier máquina.
- Pruebas de infraestructura de inferencia: al ser un modelo de 9.984 parámetros, sirve para validar pipelines de despliegue, plantillas de prompt y evaluación de perplejidad sin coste de cómputo.
- Generación de líneas base (baselines) en benchmarks de perplejidad byte-level para coreano: proporciona una cota inferior de referencia frente a la que comparar modelos mayores de la misma serie.
- No es adecuado para atención al cliente, generación de código, matemáticas ni ninguna aplicación de producción real, dado el carácter incoherente de sus salidas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de texto | FreedomIntelligence/alpaca-gpt4-korean | Perplejidad de validación byte-level | 5,514 |

Contexto comparativo dentro de la propia serie CWEM-KAN-LM (perplejidad de validación byte-level del mejor checkpoint):

| Modelo | Parámetros | Perplejidad |
|---|---:|---:|
| CWEM-KAN-LM-9.98k-ko-base | 9.984 | 7,76 |
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training | 9.984 | 5,49 |
| CWEM-KAN-LM-9.98k-ko-chat (este modelo) | 9.984 | 5,51 |
| CWEM-KAN-LM-100k-ko-chat | 100.048 | 3,59 |
| CWEM-KAN-LM-1.11M-ko-chat | 1.112.096 | 2,95 (entrenamiento extendido) |
| CWEM-KAN-LM-10.8M-ko-chat | 10.767.104 | 2,69 (entrenamiento extendido) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las muestras de generación incluidas en la model card muestran respuestas incoherentes incluso en preguntas sencillas, lo que es coherente con el presupuesto paramétrico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en fp32 (9.984 parámetros × 4 bytes ≈ 40 KB), más el estado de activaciones y el buffer de contexto de 128 bytes; en la práctica cabe en cualquier dispositivo.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) es sobradamente suficiente.
- Cabe en cualquier GPU consumer y en microcontroladores o entornos embebidos.
- Opciones de despliegue: al ser una arquitectura personalizada (CWEM-KAN con mezcladores FIR), no es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI. Requiere el código del repositorio del autor (llaa33219/cwem-kan) para cargar los safetensors y ejecutar la forward pass.
- Latencia y throughput: no disponibles de forma publicada; el coste de entrenamiento de 0,05 ms por paso sugiere una latencia de inferencia del orden de microsegundos a milisegundos en CPU, aunque no se han publicado mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (ko, byte-level) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CWEM-KAN-LM-9.98k-ko-chat (este) | 9.984 | 128 bytes | 5,51 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-100k-ko-chat | 100.048 | 256 bytes | 3,59 | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-1.11M-ko-chat | 1.112.096 | 256 bytes | 2,95 (entrenamiento extendido) | Apache 2.0 | Hugging Face |
| CWEM-KAN-LM-9.98k-ko-from-scratch-chat-training | 9.984 | 128 bytes | 5,49 | Apache 2.0 | Hugging Face |

Las alternativas comparables son exclusivamente los demás miembros de la serie CWEM-KAN-LM del mismo autor; no se dispone de información sobre modelos de byte-level de escala similar de otros desarrolladores para establecer una comparación cruzada.

## Limitaciones y advertencias

- Calidad de generación muy baja: las muestras de la model card producen texto incoherente en coreano incluso para preguntas triviales; no es utilizable para aplicaciones reales.
- Contexto extremadamente corto: 128 bytes equivalen a unas 42 sílabas Hangul, insuficiente para cualquier conversación multi-turno real.
- Riesgo elevado de alucinación y de continuaciones sin sentido, derivado del presupuesto paramétrico y de la modelización byte a byte.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre fineweb-2 (kor_Hang) y alpaca-gpt4-korean hereda los sesgos de ambos corpus.
- Idiomas: solo coreano; no se ha entrenado ni evaluado en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantías y la calidad del modelo hacen inviable su uso en producción.
- Dependencia de código personalizado: no es cargable con librerías estándar de inferencia; requiere el repositorio del autor y ejecución en fp32 con TF32 desactivado.
- Los resultados de perplejidad están declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- El tamaño del repo es de 0,0 GB, coherente con el reducido número de parámetros; no se han publicado mediciones de robustez, seguridad ni evaluación humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llaa33219/CWEM-KAN-LM-9.98k-ko-chat
- Repositorio del proyecto CWEM-KAN: https://github.com/llaa33219/cwem-kan
- Dataset de fine-tuning: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-korean
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
