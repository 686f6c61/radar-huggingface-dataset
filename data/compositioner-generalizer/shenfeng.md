# Compositioner-Generalizer/shenfeng

## Resumen

Shenfeng es un repositorio de checkpoints intermedios de ajuste fino supervisado (SFT) construido sobre Qwen2.5-7B-Instruct. Lo publica el usuario Compositioner-Generalizer como parte de un proyecto denominado OMEGA, en el que se entrena al modelo base sobre un conjunto de datos de "habilidades atomicas" (atomic-skill training set). No se trata de un modelo final pulido, sino de los cinco puntos de control de la primera etapa de entrenamiento (Step 1), mas el checkpoint base original, pensados como material de partida para una segunda etapa (Step 2).

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con aproximadamente 7.600 millones de parametros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). Los pesos se distribuyen en BF16 junto con la configuracion y el tokenizer, en formato safetensors y bajo licencia Apache 2.0.

Su relevancia es acotada: el repositorio tiene muy pocas descargas y carece de model card descriptiva mas alla de la tabla de checkpoints. Resulta util para quien quiera reproducir o continuar el pipeline OMEGA desde el epoch 5 (`global_step_635`), pero no es un modelo recomendado para uso en produccion tal cual, dado que no se documentan datos de entrenamiento, evaluacion ni comportamiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | ~7.600 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredado de Qwen2.5-7B-Instruct; no confirmado en este repo) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings de tipo rotary (RoPE). El repositorio no aporta cambios estructurales; se limita a publicar los pesos resultantes del ajuste fino.

El entrenamiento documentado es una etapa de SFT (Step 1) sobre el "OMEGA atomic-skill training set", un dataset que no se describe en la model card. Se publican cinco epochs con sus pasos globales correspondientes: epoch 1 (step 127), epoch 2 (step 254), epoch 3 (step 381), epoch 4 (step 508) y epoch 5 (step 635). El epoch 5, identificado como `W`, es el punto de inicializacion de la Step 2. No se especifican hiperparametros, numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas posteriores de RLHF o DPO. Tampoco se indica ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y matematicas, como capacidades del modelo base (no verificadas en este ajuste).
- Soporte de tool calling y function calling, heredado de Qwen2.5-Instruct.
- Capacidad de continuar el pipeline de entrenamiento: el checkpoint epoch-5 sirve como inicializacion de la Step 2.
- Capacidades multilingues: no disponibles de forma especifica en este repositorio.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino por etapas: usar los checkpoints `epoch-1` a `epoch-5` para estudiar como evoluciona el modelo a lo largo del SFT y comparar comportamiento entre epochs.
- Reproduccion del pipeline OMEGA: cargar `epoch-5` (`global_step_635`) como punto de partida de la Step 2 para continuar el entrenamiento tal como indica el autor.
- Baseline experimental: comparar el checkpoint `base/` (Qwen2.5-7B-Instruct original) con los ajustados para medir el efecto del dataset atomic-skill.
- Desarrollo de evaluaciones propias: al no haber benchmarks publicados, el repositorio sirve como material para que el investigador disene sus propias pruebas sobre habilidades atomicas.
- Ajuste fino adicional sobre tareas especificas: partir de un checkpoint intermedio en lugar del modelo original para experimentar con dominios concretos.
- Estudio de estabilidad del entrenamiento: analizar diferencias entre epochs para detectar sobreajuste o degradacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 24 GB o mas para inferencia comoda con contexto largo.
- Cuantizacion: el repositorio no publica GGUF ni otros formatos cuantizados; habria que generarlos a partir de los safetensors BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue; RTX 4090 (24 GB) o RTX 3090 pueden alojar el modelo en BF16 con contexto moderado.
- Consumer GPU: si cabe en RTX 4090/3090 en BF16; en GPUs de 16 GB requeriria cuantizacion (no incluida en el repo).
- Opciones de despliegue: transformers (carga via `subfolder`), vLLM, TGI o llama.cpp tras convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shenfeng (este repo) | ~7,6 B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 23 descargas | Checkpoints SFT intermedios, sin benchmarks |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 (hasta 131.072) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base de referencia, con benchmarks publicados |
| Mistral-7B-Instruct | ~7,2 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa 7B con ecosistema maduro |
| Llama-3.1-8B-Instruct | ~8 B | 131.072 | Llama 3.1 Community License | Hugging Face | Contexto mayor, licencia con restricciones |

## Limitaciones y advertencias

- No es un modelo final: son checkpoints intermedios de SFT sin evaluacion publicada; no se recomienda su uso directo en produccion.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares para estos pesos.
- Dataset de entrenamiento no documentado: se desconoce la composicion del "OMEGA atomic-skill training set", lo que impide evaluar sesgos o calidad.
- Riesgo de alucinacion: inherente al modelo base y no mitigado de forma documentada en este ajuste.
- Idiomas: no se especifican; se asume el comportamiento del Qwen2.5-7B-Instruct original, pero no esta confirmado.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar tambien las condiciones del modelo base.
- Repositorio de 91,4 GB: incluye multiples checkpoints BF16, lo que exige espacio de almacenamiento considerable.
- Fecha de creacion y actualizacion (diciembre de 2026) y escasa traccion (23 descargas, 0 likes) sugieren un proyecto en fase temprana o experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Compositioner-Generalizer/shenfeng
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Checkpoint base usado en Step 1: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/tree/a09a35458c702b33eeacc393d103063234e8bc28
- Directorio epoch-5 (inicializacion de Step 2): https://huggingface.co/Compositioner-Generalizer/shenfeng/tree/main/epoch-5
- Directorio base: https://huggingface.co/Compositioner-Generalizer/shenfeng/tree/main/base
