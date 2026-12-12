# lanretto/llm-assignment1-v2

## Resumen

`lanretto/llm-assignment1-v2` es un paquete de dos modelos de lenguaje decoder-only entrenados desde cero por Olaniyi Moluga para la asignatura *Fundamentals of LLMs* de la Universidad de Graz. No es un modelo pensado para uso en produccion, sino un experimento academico de ablacion de profundidad: dos variantes con arquitectura, datos, tokenizer, semilla y esquema de entrenamiento identicos que difieren unicamente en el numero de capas (8 frente a 12).

Ambos modelos siguen el estilo GPT/nanoGPT con pre-norm, RMSNorm, RoPE sobre Q y K, FFN con gating tipo SwiGLU y proyeccion de salida atada a la embedding de entrada. La variante de 8 capas tiene 27,8 M de parametros y la de 12 capas 40,6 M, con una longitud de contexto de solo 512 tokens y un vocabulario de 4.096 tokens BPE byte-level.

El objetivo del trabajo es medir el efecto aislado de la profundidad sobre la calidad del modelado, evaluada en bits per byte (bpb). El modelo de 12 capas obtiene 1,3231 bpb frente a 1,3453 del de 8 capas tras 500 M de tokens de entrenamiento, una mejora del 1,65 % a costa de un 46 % mas de parametros y un 46 % mas de FLOPs por token. Es relevante como referencia educativa reproducible, no como herramienta de inferencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm, estilo GPT/nanoGPT, con RoPE y SwiGLU |
| Parametros totales | 27.795.968 (8 capas) / 40.645.120 (12 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`best.pt`); no hay safetensors ni GGUF |
| Ancho del modelo (`d_model`) | 512 |
| Cabezas de atencion | 8 (64 dimensiones por cabeza) |
| Vocabulario | 4.096 (BPE byte-level) |
| FFN | Gated tipo SwiGLU, ancho oculto 1.408 |
| Normalizacion | RMSNorm en ambos subloques (pre-norm) |
| Activacion | SiLU |
| Dropout | Ninguno |
| Proyeccion de salida | Atada a la embedding de entrada |
| FLOPs por token | 191,9 M (8 capas) / 281,6 M (12 capas) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

Cada bloque sigue el esquema `x = x + attention(attn_norm(x))` seguido de `h = ffn_norm(x)` y `x = x + down(activation(gate(h)) * up(h))`. La atencion es causal con RoPE aplicado solo a Q y K, y la inicializacion escala las proyecciones residuales por `0.02/sqrt(2·layers)`, por lo que el cambio de profundidad tambien altera esa constante (los pesos no son identicos bit a bit entre variantes, aunque semilla y resto de ajustes se mantienen fijos).

El entrenamiento usa el subconjunto en ingles de FineWeb `idealab-cs2/fundamentals-of-llms-training-data` (541.041 documentos, 535.601 de entrenamiento y 5.440 de validacion, separados por documento completo). El tokenizer BPE byte-level de 4.096 tokens es compartido y produce 456.968.855 tokens de entrenamiento (4,448 bytes por token). Se optimiza con AdamW (beta 0,9/0,95, weight decay 0,1 solo en parametros 2D), LR pico 1e-3 con 500 pasos de warmup y decaimiento coseno hasta el 10 %, batch de 32 secuencias de 512 tokens (16.384 tokens por paso), 30.518 pasos y un presupuesto total de 500.006.912 tokens (aproximadamente 1,09 pasadas sobre el split de entrenamiento). Precisión float32, clipping de norma global 1,0 y semilla 0.

Ambos modelos se entrenaron secuencialmente en una unica NVIDIA A100-SXM4-80GB: 2,50 h para el de 8 capas y 3,65 h para el de 12. El autor documenta una desviacion respecto al entorno por defecto del curso (una RTX 2080 Ti de 11 GB) porque el modelo de 12 capas no cabe en esa tarjeta con batch 32 y contexto 512 (OOM medido con 10,05 GiB de 10,57 GiB). No hay RLHF, DPO ni ajuste de instrucciones: son modelos base preentrenados unicamente con objetivo de modelado de lenguaje.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, limitada a continuaciones cortas por el contexto de 512 tokens.
- Modelado de lenguaje y estimacion de probabilidad de secuencias (util para calcular bits per byte o perplejidad sobre texto en ingles).
- Razonamiento basico y coherencia local dentro de ventanas cortas; sin capacidades emergentes de razonamiento multi-paso fiables a esta escala.
- Generacion de codigo muy limitada y no fiable; no se ha entrenado con datos especificos de codigo ni matematicas.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso estructurado.
- Multilingue: solo ingles; el vocabulario de 4.096 tokens y los datos de entrenamiento estan orientados a texto web en ingles.
- Sin modo thinking, sin vision, sin audio y sin capacidades multimodales.
- No es un modelo instruct; no sigue instrucciones ni mantiene dialogos multi-turno de forma fiable.

## Casos de uso

- Docencia y estudio de arquitecturas Transformer: el paquete incluye el codigo fuente exacto (`model.py`, `train.py`, `tools.py`, `helpers/`), los logs por paso y el entorno, lo que permite reproducir el entrenamiento y analizar cada componente.
- Ablacion de profundidad reproducible: sirve como referencia para comparar el efecto del numero de capas manteniendo constantes datos, tokenizer, semilla y esquema de optimizacion.
- Analisis de eficiencia computacional: los datos de FLOPs por token (191,9 M frente a 281,6 M) y los tiempos de pared (2,50 h frente a 3,65 h en A100) permiten estudiar el compromiso entre calidad y coste.
- Estimacion de bits per byte y perplejidad sobre texto en ingles: util para validar pipelines de evaluacion o como baseline en experimentos de modelado de lenguaje a pequena escala.
- Prototipado de pipelines de preentrenamiento: el repositorio documenta separacion por documento, checksums, manifiesto y tests, y puede servir de plantilla para montar un flujo de entrenamiento minimo.
- Generacion de texto de relleno o pruebas de integracion en sistemas que necesiten un modelo causal pequeno y rapido con contexto corto, sin expectativas de calidad conversacional.
- Estudio de inicializacion y estabilidad: la nota sobre el escalado `0.02/sqrt(2·layers)` y la comparacion de perdidas en el paso 0 permiten analizar el efecto de la inicializacion al variar profundidad.

## Benchmarks y rendimiento

Los unicos datos publicados son de validacion en bits per byte (bpb) y perdida, no benchmarks estandar como MMLU, HumanEval o GSM8K.

| Paso | Tokens | bpb 8 capas | bpb 12 capas | Delta bpb |
|---|---|---|---|---|
| 0 | 0 | 3,4789 | 3,4787 | −0,0002 |
| 1.000 | 16.384.000 | 1,8219 | 1,8523 | +0,0304 |
| 4.000 | 65.536.000 | 1,5708 | 1,5699 | −0,0009 |
| 12.000 | 196.608.000 | 1,4545 | 1,4409 | −0,0136 |
| 24.000 | 393.216.000 | 1,3676 | 1,3472 | −0,0205 |
| 30.518 | 500.006.912 | 1,3453 | 1,3231 | −0,0222 |

La perdida de validacion final es 3,2551 para el modelo de 8 capas y 3,2014 para el de 12. El modelo de 12 capas cruza al de 8 alrededor del paso 4.000 (unos 65 M tokens, el 13 % del presupuesto) y amplia su ventaja hasta el −1,65 % en bpb. Como referencia, una prediccion uniforme sobre 4.096 tokens daria aproximadamente 2,70 bpb en estos datos. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,8 M y 40,6 M de parametros en float32, los pesos ocupan aproximadamente 111 MB y 163 MB respectivamente, mas activaciones para contexto de 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor uso una A100-SXM4-80GB solo por comodidad y para igualar hardware entre ejecuciones.
- Cabe en GPU consumer: si, incluidas tarjetas con 4-8 GB de VRAM; el limite documentado es de entrenamiento (la RTX 2080 Ti de 11 GB no admite el modelo de 12 capas con batch 32 y contexto 512).
- Opciones de despliegue: no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI porque los pesos son checkpoints PyTorch personalizados; la via documentada es cargar `best.pt` con el codigo fuente incluido (`model.py`) usando PyTorch y `tokenizers==0.22.2`.
- Latencia y throughput: no disponibles de forma medida; los tiempos registrados son de entrenamiento (2,50 h y 3,65 h en A100), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lanretto/llm-assignment1-v2` (12 capas) | 40,6 M | 512 | 1,3231 bpb en validacion | MIT | Hugging Face, pesos PyTorch |
| `lanretto/llm-assignment1-v2` (8 capas) | 27,8 M | 512 | 1,3453 bpb en validacion | MIT | Hugging Face, pesos PyTorch |
| GPT-2 small (referencia nanoGPT) | 124 M | 1.024 | No comparable directamente (otro dataset y metrica) | MIT | Hugging Face, safetensors |
| Modelos tipo Pythia-70M | 70 M | 2.048 | No comparable directamente (otro dataset y metrica) | Apache 2.0 | Hugging Face, safetensors |

La comparacion con GPT-2 small y Pythia-70M es solo orientativa: usan tokenizers, datasets y metricas distintos, por lo que sus valores de perplejidad o bpb no son directamente equiparables a los de este paquete. No se dispone de una comparacion controlada con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo puramente educativo: no esta ajustado con instrucciones ni con RLHF/DPO, por lo que no sigue ordenes ni mantiene conversaciones coherentes de forma fiable.
- Contexto muy corto (512 tokens), insuficiente para documentos largos, dialogos extensos o tareas de recuperacion.
- Solo ingles; el vocabulario de 4.096 tokens esta optimizado para texto web en ingles y penaliza otros idiomas.
- Escala muy reducida (27,8 M y 40,6 M de parametros): alta tasa de alucinacion, coherencia limitada y sin capacidades emergentes de razonamiento, matematicas o codigo.
- Entrenado con aproximadamente 1,09 pasadas sobre un subconjunto de FineWeb; puede reproducir sesgos y toxicidad presentes en texto web en ingles.
- Pesos en formato PyTorch personalizado (`best.pt`) que requieren el codigo fuente del repositorio; no hay safetensors, GGUF ni integracion con pipelines estandar de Hugging Face.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por sus limitaciones de calidad y contexto.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad; cualquier uso en produccion requeriria evaluacion adicional.
- El autor documenta que el modelo de 12 capas no cabe en una RTX 2080 Ti de 11 GB con batch 32 y contexto 512, lo que condiciona la reproducibilidad del entrenamiento en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lanretto/llm-assignment1-v2
- Codigo y memoria del trabajo: https://github.com/niyimoluga/Pretraining_LLM_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/idealab-cs2/fundamentals-of-llms-training-data
- Curso *Fundamentals of LLMs*, Universidad de Graz: no disponible (no se proporciona URL en la informacion)
