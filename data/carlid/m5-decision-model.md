# carlid/m5-decision-model

## Resumen

m5-decision-model es un modelo de decisión de tipo "System-1" desarrollado por el usuario carlid, entrenado y servido con un stack propio escrito en CUDA y C++ puro, sin PyTorch ni frameworks de terceros. No es un modelo generativo: recibe una descripción de estado no estructurada, una pregunta estructurada y una lista ordenada de entre 2 y 8 opciones, y devuelve en una única pasada forward una distribución de probabilidad calibrada sobre esas opciones, sin decodificación autorregresiva.

Con 1.071.488 parámetros (aproximadamente 1,07 M), una longitud máxima de secuencia de 256 tokens y un vocabulario de 162 tokens, el modelo está diseñado específicamente para enrutamiento dentro de bucles de agentes, triaje y puntuación de alternativas. Su relevancia radica en la calibración: se entrena contra la posterior exacta de Bayes y reporta un error de calibración (ECE) de 0,0116 y una NLL de validación de 0,7129, situándose a 0,019 nats del suelo teórico de Bayes.

El checkpoint publicado corresponde a una ejecución canónica de 38.400 pasos (aproximadamente 12,3 épocas) sobre una Tesla T4, con una latencia de 1,538 ms por pasada en batch 1. El modelo solo soporta inglés y su licencia es "other", sin términos comerciales detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (4 capas, d_model 128, FF 512, 4 cabezas MHA) |
| Parametros totales | 1.071.488 (aproximadamente 1,07 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_len) |
| Tipos de cuantizacion | No disponible (pesos en float32 sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | `checkpoint.bin` (volcado plano float32 little-endian, sin cabecera, 4.285.952 bytes) + `vocab.json` + `meta.json` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder bidireccional implementado con 35 kernels CUDA propios en `src/model.cu`. Usa pre-RMSNorm, MLP SwiGLU, sin sesgos (biases) y RoPE con base 10000. La atención es alternante: atención completa cada tercera capa y ventana deslizante de 128 en el resto. La codificación de opciones es listwise, con el formato `[CLS] state [SEP] question [SEP] (option [SEP])* [DECIDE]`; la lectura se realiza en la posición `[DECIDE]`, produciendo logits de forma `[d_model, K_MAX]` que se enmascaran para k ≥ K y se normalizan con softmax sobre las K opciones. La entrada de tokens es uint16 y no se usa atomicAdd: todas las reducciones tienen orden fijo, de modo que ejecuciones repetidas con la misma semilla son bit-idénticas (verificado).

El entrenamiento emplea un bucle CUDA propio (`src/train.cpp`) con entropía cruzada sobre objetivos suaves (soft targets) calculados contra la posterior exacta de Bayes mediante cuadratura de Simpson, verificada a 2e-10 frente a una referencia independiente. El optimizador es un híbrido Muon + AdamW (Muon para matrices 2D, AdamW para embeddings, normas y cabeza), con momentum 0,95, Newton-Schulz de 5 iteraciones y muon_lr de 0,00125. La ejecución canónica usa 38.400 pasos sobre una Tesla T4 (Modal), con un presupuesto de tiempo de 7.200 s y aproximadamente 4.800 s de entrenamiento real. El proceso es determinista dado (semilla, número de pasos). El ajuste de muon_lr a 0,00125 se confirmó mediante validación pareada con semillas 42 y 123, mejorando la NLL media pareada de 0,7595 a 0,7222.

## Capacidades

- Clasificación y puntuación de opciones: devuelve una distribución de probabilidad calibrada sobre entre 2 y 8 opciones en una sola pasada forward.
- Razonamiento de tipo System-1: decisiones rápidas sin cadena de pensamiento ni decodificación autorregresiva.
- Calibración de probabilidades: entrenado contra la posterior exacta de Bayes, con ECE de 0,0116 en validación.
- Enrutamiento dentro de bucles de agentes: selección de la siguiente acción o herramienta entre un conjunto finito de alternativas.
- Triaje y scoring: asignación de probabilidades a categorías o alternativas en tareas de clasificación estructurada.
- Inferencia determinista: resultados bit-idénticos para la misma semilla y número de pasos.
- No soporta tool calling, ni generación de texto libre, ni visión, ni audio, ni razonamiento multi-paso en el sentido de un LLM generativo.

## Casos de uso

- Enrutamiento de agentes: el modelo recibe el estado actual del entorno y la pregunta sobre qué acción tomar, y devuelve la distribución sobre las K herramientas o acciones candidatas. Su latencia de 1,5 ms en batch 1 lo hace apto para bucles de decisión de alta frecuencia.
- Triaje de tickets o incidencias: con una descripción del problema y una lista de categorías, el modelo asigna probabilidades calibradas que permiten umbralizar y derivar a revisión humana cuando la confianza es baja (ECE de 0,0116).
- Puntuación de alternativas en ranking: dado un estado y varias respuestas o candidatos, el modelo produce la probabilidad relativa de cada uno, útil para reordenar salidas de un modelo generativo mayor.
- Filtro previo en pipelines de LLM: como primera etapa de bajo coste que descarta opciones antes de invocar un modelo grande, reduciendo el coste computacional en sistemas con muchas consultas.
- Simulación y evaluación de políticas: en entornos sintéticos con posterior conocida, el modelo sirve como política de referencia calibrada para comparar agentes.
- Clasificación con conjuntos de etiquetas variable: al soportar entre 2 y 8 opciones por consulta sin reentrenamiento, se adapta a esquemas de etiquetado que cambian entre peticiones.

## Benchmarks y rendimiento

| Metrica | Valor | Significado |
|---|---|---|
| val_nll | 0,712889 | Entropía cruzada sobre objetivos suaves frente a la posterior exacta de Bayes (menor es mejor) |
| val_brier | 0,006673 | Media de sum_k (p_k − target_k)² (menor es mejor) |
| val_kl | 0,018840 | Media de KL(target \|\| model) (menor es mejor) |
| val_acc | 0,940000 | Concordancia del argmax con el objetivo (mayor es mejor) |
| val_ece | 0,011643 | Error de calibración con bins de masa igual (menor es mejor) |
| latency_ms | 1,538 | Pasada forward batch 1, media de 100 iteraciones |
| peak_vram_mb | 743,6 | Pico de VRAM durante entrenamiento |
| params | 1.071.488 | Número de parámetros |

El suelo teórico de Bayes sobre el split de validación es E[H(target)] = 0,694048 nats; este checkpoint se sitúa 0,019 nats por encima. En la semilla 123, la ejecución del mismo checkpoint reporta nll 0,731565, brier 0,015943, kl 0,037516, acc 0,902 y ece 0,022118. La curva de escalado de presupuesto (semilla 42) muestra nll de 0,8257 a 2.387 pasos, 0,7900 a 4.738, 0,7857 a 9.563, 0,7759 a 17.386 y 0,7437 a 38.402, mejorando a 0,7129 con muon_lr 0,00125 a 38.400 pasos. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico de entrenamiento es de 743,6 MB en una Tesla T4, por lo que la inferencia en float32 con 1,07 M de parámetros ocupa unos pocos MB de pesos más activaciones.
- GPU recomendadas: Tesla T4 (usada en entrenamiento e inferencia de referencia); cualquier GPU con soporte CUDA es suficiente dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, con amplio margen en cualquier GPU NVIDIA con CUDA (el modelo completo pesa 4,29 MB en float32).
- Opciones de despliegue: el modelo no usa formatos estándar (safetensors, GGUF) ni es compatible con vLLM, llama.cpp, Ollama o TGI. El despliegue requiere compilar el código CUDA/C++ del repositorio (`src/model.cu`, `src/infer.cpp`).
- Latencia y throughput: 1,538 ms por pasada forward en batch 1 sobre Tesla T4 (media de 100 iteraciones). Throughput para batches mayores no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (modelos de decisión System-1 con salida de distribución calibrada sobre opciones) en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre problemas sintéticos de decisión con posterior exacta generada por `prepare.py`; su generalización a datos reales no está evaluada.
- Solo inglés: el vocabulario de 162 tokens y el entrenamiento en inglés limitan su uso a ese idioma.
- Longitud de contexto muy corta: 256 tokens, insuficiente para estados o preguntas extensas.
- Número de opciones acotado: entre 2 y 8 opciones por consulta (K_MAX 8).
- Sin generación de texto: no puede producir explicaciones ni cadenas de razonamiento; solo devuelve probabilidades.
- Licencia "other": no se detallan los términos de uso comercial en la información disponible; es necesario consultar el repositorio antes de un uso en producción.
- Formato de pesos propietario: `checkpoint.bin` sin cabecera y con layout dependiente del constructor `CudaModel` en `src/model.cu`; no es portable a ecosistemas estándar sin adaptación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de sobreconfianza fuera de la distribución de entrenamiento; la calibración reportada es sobre el split sintético de validación.
- Repositorio de Hugging Face con 0 descargas y 0 likes, creado en diciembre de 2026: proyecto de investigación en fase temprana, sin soporte comunitario ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/carlid/m5-decision-model
- Repositorio de código: https://github.com/devteapot/m5-flash-decision (rama `autoresearch/dec20`)
- Especificación de implementación: `docs/implementation-spec.md` en el repositorio de código
