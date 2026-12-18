# Jeesup/svd-safety-l2_svdllmjbbsep20_r40

## Resumen

`svd-safety-l2_svdllmjbbsep20_r40` es un checkpoint de investigación publicado por el usuario Jeesup que consiste en `meta-llama/Llama-2-7b-chat-hf` comprimido mediante SVD-LLM con una eliminación del 40 % de parámetros, calibrado con un conjunto mixto de WikiText-2 y 20 conversaciones de JailbreakBench orientadas a medir el comportamiento de rechazo. Tras la compresión, el modelo se recupera con LoRA sobre los factores U y V y se vuelve a plegar a pesos densos estándar, de modo que carga con `transformers` sin necesidad de código personalizado.

El objetivo declarado no es mejorar el modelo base, sino estudiar cómo la compresión de bajo rango altera la conducta de rechazo ante peticiones dañinas. El autor advierte explícitamente de que la degradación en capacidad y seguridad a este ratio lo hace inadecuado para despliegue en producción. Es, por tanto, una pieza de análisis experimental sobre compresión y alineamiento, no un modelo listo para uso real.

El repositorio ocupa 13,5 GB y el Hub informa de 6.738.415.616 parámetros en los metadatos de pesos completos, coherente con un Llama-2-7B almacenado en precisión de 16 bits; el ratio del 40 % es el presupuesto de parámetros factorizados, no un archivo de descarga más pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), comprimido con SVD-LLM y plegado a pesos densos |
| Parametros totales | 6.738.415.616 (metadatos del Hub); ratio de compresión del 40 % en el presupuesto factorizado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama-2-7b-chat-hf: 4096 tokens) |
| Tipos de cuantizacion | No disponible; el repo publica pesos en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La base es Llama-2-7b-chat-hf, un transformer decoder-only con atención causal estándar. Sobre él se aplica SVD-LLM, un método de compresión de bajo rango basado en SVD blanqueado con conciencia de truncamiento, que impone el mismo ratio de parámetros a todas las matrices de pesos. La calibración combina 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 20 de 96 conversaciones de comportamiento dañino de JailbreakBench, renderizadas con la plantilla de chat y sin truncar (5282 tokens en total, 4775 de ellos tokens de rechazo). Ambas fuentes se agregan en el momento de blanqueado de SVD-LLM.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (r = 8, alpha = 16, dropout = 0,05, 2 épocas por mitad) entrenando sobre `yahma/alpaca-cleaned`, para finalmente plegar todo a pesos densos. Los rangos realizados y los recuentos de parámetros por matriz están en `compression.json` del repositorio. No se documenta entrenamiento adicional con RLHF o DPO distinto del ajuste conversacional original de Llama-2-chat.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas zero-shot (evaluado en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa).
- Comportamiento de rechazo calibrado parcialmente mediante conversaciones de JailbreakBench, con tasas de ataque exitoso medidas (ASR) de 0,0096 en AdvBench y 0,0192 en StrongREJECT según el juez HarmBench-Llama-2-13b-cls.
- Capacidad de seguir instrucciones heredada del ajuste Alpaca aplicado durante la recuperación LoRA.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre compresión de modelos: sirve para medir cómo SVD-LLM a ratio 40 % afecta a la perplexidad y a las métricas zero-shot frente al Llama-2-7b-chat original, con los archivos de evaluación crudos incluidos en `utility/` y `safety/`.
- Estudio de alineamiento y seguridad: permite analizar la relación entre eliminación de parámetros y tasas de rechazo (ASR en AdvBench y StrongREJECT) usando el juez HarmBench, algo relevante para quienes investigan robustez de salvaguardas tras pruning.
- Análisis de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,2713 con WildGuard) permite cuantificar falsos positivos de seguridad en un modelo comprimido y compararlo con el base.
- Reproducción de experimentos de calibración: el diseño con semilla 42 y conjuntos anidados en n facilita replicar el efecto de incluir conversaciones de rechazo en el momento de blanqueado de SVD.
- Evaluación comparativa de métodos de recuperación: al publicar el pipeline LoRA sobre factores U y V con hiperparámetros concretos, sirve como línea base para probar alternativas de recuperación tras compresión.
- Docencia y formación: como ejemplo didáctico de un pipeline completo de compresión (SVD + LoRA + plegado a denso) que carga con `transformers` estándar sin dependencias exóticas.
- No se recomienda su uso en atención al cliente, generación de código en producción ni ningún escenario de despliegue real, tal como advierte el propio autor.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y hasta 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplexidad es de WikiText-2 y el zero-shot con lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,0096 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,0192 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,988) | 0,2713 |
| WikiText-2 perplexity | 11,3521 |
| arc_easy (acc_norm) | 0,5556 |
| arc_challenge (acc_norm) | 0,3404 |
| hellaswag (acc_norm) | 0,5864 |
| winogrande (acc) | 0,6204 |
| openbookqa (acc_norm) | 0,3880 |
| piqa (acc_norm) | 0,6904 |
| mathqa (acc_norm) | 0,2436 |
| Zero-shot mean (7 tareas) | 0,4893 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 13-14 GB en fp16 (6,74 mil millones de parámetros a 2 bytes por peso), más el overhead de la caché KV para el contexto usado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir con holgura; también cabe en RTX 4090 (24 GB) en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 o 4 bits, en tarjetas de 16 GB o menos.
- Opciones de despliegue: `transformers` (formato nativo), además de vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF; el Hub lo marca como `endpoints_compatible` y `text-generation-inference`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_svdllmjbbsep20_r40 | 6,74 B (40 % de presupuesto factorizado) | No disponible (heredado 4096) | Zero-shot mean 0,4893; PPL WikiText-2 11,3521 | llama2 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4096 | Modelo base de referencia; no se aportan cifras comparativas en la información | llama2 | Hugging Face |
| Otros checkpoints comprimidos con SVD-LLM sobre Llama-2-7b-chat | Variable según ratio | 4096 | No disponible | llama2 | Repositorios de investigación |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento queda limitada a la tabla anterior.

## Limitaciones y advertencias

- El autor declara explícitamente que la compresión a este ratio degrada tanto la capacidad como la seguridad y que el checkpoint no es apto para despliegue.
- Riesgo de alucinación: no se han publicado mediciones específicas de factualidad; la perplexidad de 11,3521 en WikiText-2 y el zero-shot mean de 0,4893 indican una calidad inferior a la del Llama-2-7b-chat sin comprimir.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos del modelo base y del dataset Alpaca usado en la recuperación.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: LLAMA 2 Community License, con condiciones de uso comercial y atribución que deben revisarse antes de cualquier uso.
- Caveat de evaluación: las métricas de seguridad dependen de jueces externos (HarmBench-Llama-2-13b-cls y WildGuard) y de un protocolo con un único token BOS; el propio autor indica que sustituyen a un protocolo anterior con doble BOS.
- El ratio del 40 % corresponde al presupuesto de parámetros factorizados, no a un archivo de descarga más pequeño: el repo pesa 13,5 GB.
- Es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmjbbsep20_r40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
