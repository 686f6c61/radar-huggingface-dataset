# bobgant/eblan-bluesky-4b

## Resumen

EBLAN Bluesky 4B es un ajuste fino supervisado (SFT) del modelo base Qwen3.5-4B-Base, desarrollado por el usuario bobgant. Se trata de un LoRA de rango 64 fusionado con los pesos base, entrenado sobre un corpus de publicaciones de Bluesky para generar texto con el estilo y la voz característicos de esa red social. El modelo resuelve la tarea de generar publicaciones cortas al estilo Bluesky, reutilizando el formato de chat de la familia eblan.

El modelo parte de la arquitectura híbrida de Qwen3.5 (que el autor describe como "hybrid architecture" en las notas de despliegue) y cuenta con 4.539.265.536 parámetros totales, empaquetados en safetensors y también en cuantizaciones GGUF. El entrenamiento se realizó sobre 1.067.989 publicaciones filtradas (de un total de 3,09 millones) que suman 22,2 millones de tokens, con una ventana de secuencia de 512 tokens y 400 pasos de entrenamiento.

Es relevante ahora como ejemplo de ajuste fino ligero y de bajo coste sobre un modelo base reciente, con artefactos listos para producción (safetensors y GGUF) y métricas de entrenamiento publicadas (val_loss 3.819, perplejidad 45,6). No obstante, se trata de un modelo muy especializado, con cero descargas y cero likes en el momento de la ficha, y sin evaluación de benchmarks publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (base Qwen3.5-4B-Base) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenado con secuencia de 512 tokens) |
| Tipos de cuantizacion | bf16 (safetensors), Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (rango 64) fusionado sobre unsloth/Qwen3.5-4B-Base, un transformer de la familia Qwen3.5 que el autor califica de arquitectura híbrida. El entrenamiento se realizó con el script stage-1 SFT de eblan (`train.py`) sobre el dataset grm/three-million-bluesky-posts, que contiene 3,09 millones de publicaciones. Tras aplicar los filtros de limpieza de eblan (descarte de basura, longitud, idioma y relleno), sobrevivieron 1.067.989 publicaciones, que suman 22,2 millones de tokens.

Cada publicación se entrenó como un único turno `B:` (el formato de chat que genera eblan), ya que el CSV de origen solo contiene los campos `(text, is_reply)` y carece de autor, publicación padre o hilo. La configuración fue de 400 pasos con 8192 tokens por paso, learning rate 1e-4 con decaimiento coseno y secuencia de 512 tokens. La pérdida de validación final fue 3,819 (perplejidad 45,6) y la pérdida de entrenamiento descendió de 6,0 a 3,74. No se aplicaron las etapas tóxicas de eblan, ya que el corpus no contiene estructura de insulto-respuesta.

## Capacidades

- Generación de texto corto con estilo de publicación de Bluesky, a partir del prefijo `B:`.
- Generación de respuestas y publicaciones de una sola intervención (turno único), no conversaciones multi-turno.
- Capacidad multilingüe: no disponible (los filtros de idioma del dataset no se detallan).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Modo thinking: no disponible.
- Visión o audio: no disponible (el ejemplo de vLLM desactiva explícitamente la entrada multimodal con `limit_mm_per_prompt={'image':0}`).

## Casos de uso

- Generación de publicaciones sintéticas al estilo Bluesky: el modelo produce textos cortos partiendo del prefijo `B:`, útil para aumentar datasets de redes sociales o para pruebas de carga de pipelines de moderación.
- Prototipado de asistentes de redacción para redes descentralizadas: dado su formato de turno único, encaja en flujos donde se genera una publicación a partir de un contexto breve.
- Investigación sobre estilos de escritura en redes sociales: permite estudiar la distribución de vocabulario y estructura de publicaciones de Bluesky mediante muestreo controlado.
- Generación de datos de aumentación para clasificadores de contenido: las publicaciones generadas pueden servir como ejemplos negativos o positivos en tareas de detección de spam o de estilo.
- Despliegue en hardware de consumo: con las cuantizaciones Q2_K (1,97 GB) y Q3_K_M (2,30 GB) puede ejecutarse en GPUs de gama media mediante llama.cpp, lo que facilita experimentación local de bajo coste.
- Pruebas de integración de modelos híbridos en vLLM: el autor documenta un modo eager estable (`enforce_eager=True`) para esta arquitectura, útil como referencia para despliegues de Qwen3.5 en producción.
- Evaluación comparativa de técnicas de ajuste fino: sirve como caso de estudio de LoRA fusionado con métricas de pérdida publicadas y artefactos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento: val_loss 3,819 (perplejidad 45,6), train loss de 6,0 a 3,74, y velocidades medidas en una RTX 4070 SUPER: aproximadamente 50 tok/s con vLLM en modo eager (bf16) y aproximadamente 18 tok/s con llama.cpp CUDA en Q2_K (unos 2,5 GB de GPU). No se realizó evaluación de perplejidad sobre las cuantizaciones, solo una comprobación de coherencia en muestras cortas.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 9 GB para los pesos (4,54 mil millones de parámetros a 2 bytes), más overhead de caché KV; el autor limita la caché KV a 2 GB en el ejemplo de vLLM.
- VRAM estimada en GGUF: Q2_K aproximadamente 2,5 GB de GPU (medido por el autor), Q3_K_M aproximadamente 2,8-3 GB, Q4_K_M aproximadamente 3,2-3,5 GB (estimación a partir del tamaño de archivo).
- GPU recomendadas: RTX 4070 SUPER verificada por el autor; cabe en GPUs de consumo con 8 GB o más en cuantizaciones Q2_K/Q3_K_M; para bf16 se recomienda 12-16 GB (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización; en bf16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM (con `enforce_eager=True`, `max_num_seqs=1`, ya que la captura de CUDA graph se cuelga en esta arquitectura híbrida según el autor), llama.cpp (`llama-cli -m merged-Q3_K_M.gguf -ngl 99`), y presumiblemente Ollama y TGI a partir de los GGUF y safetensors, aunque no se documentan explícitamente.
- Latencia y throughput: aproximadamente 50 tok/s en vLLM eager bf16 y aproximadamente 18 tok/s en llama.cpp CUDA Q2_K sobre RTX 4070 SUPER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EBLAN Bluesky 4B | 4,54 B | no disponible | Apache 2.0 | safetensors, GGUF | Ajuste fino especializado en Bluesky; sin benchmarks |
| Qwen3.5-4B-Base (unsloth) | 4 B | no disponible | Apache 2.0 (presumible) | safetensors | Modelo base sin ajuste; capacidades generales |
| Modelos de 4B de propósito general | 3-4 B | 8K-32K típicamente | varía | safetensors, GGUF | No disponible comparación directa de rendimiento |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación con el modelo base es la más directa: EBLAN Bluesky 4B hereda la arquitectura y capacidades de Qwen3.5-4B-Base, pero su ajuste lo especializa en la generación de publicaciones de Bluesky, lo que probablemente degrada su rendimiento en tareas generales de razonamiento o código.

## Limitaciones y advertencias

- Modelo altamente especializado: genera publicaciones cortas al estilo Bluesky; no está diseñado para razonamiento, código, matemáticas ni conversaciones multi-turno.
- Sin evaluación de benchmarks publicada: no hay datos de MMLU, HumanEval, GSM8K ni similares; el autor solo reporta pérdida de validación.
- Riesgo de alucinación y de contenido incoherente: la perplejidad de validación (45,6) es relativamente alta, y solo se comprobó coherencia en muestras cortas.
- Sesgos del corpus: entrenado sobre publicaciones reales de Bluesky, puede reproducir sesgos, toxicidad o jerga presentes en esa plataforma; el autor aclara que no se aplicaron las etapas tóxicas de eblan.
- Restricciones de uso del dataset: el dataset de origen está sujeto a los Términos de Servicio de Bluesky, lo que puede afectar a la redistribución o al uso comercial de los pesos derivados, aunque la licencia del modelo sea Apache 2.0.
- Contexto de entrenamiento corto (512 tokens): no se garantiza buen comportamiento con entradas largas; la longitud de contexto efectiva del modelo base no se documenta.
- Idiomas soportados no documentados: los filtros de idioma del dataset no se detallan, por lo que el rendimiento multilingüe es incierto.
- Problemas de despliegue conocidos: la captura de CUDA graph en vLLM se cuelga con esta arquitectura híbrida en la configuración del autor; se requiere modo eager y `max_num_seqs=1`.
- Madurez: cero descargas y cero likes en el momento de la ficha; sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bobgant/eblan-bluesky-4b
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/grm/three-million-bluesky-posts
