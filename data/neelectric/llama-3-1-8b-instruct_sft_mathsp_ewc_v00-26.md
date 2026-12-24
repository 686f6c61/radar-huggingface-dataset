# Neelectric/Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.26

## Resumen

Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.26 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.1-8B-Instruct publicado por el usuario Neelectric en Hugging Face. El modelo se ha entrenado sobre el dataset Neelectric/OpenR1-Math-220k_all_Llama3_4096toks, una variante de OpenR1-Math-220k preparada para secuencias de hasta 4096 tokens con Llama 3, orientada a tareas de razonamiento matematico.

Se trata de un modelo de 8.030.261.248 parametros (aproximadamente 8.000 millones) en formato safetensors, con la arquitectura transformer decoder-only propia de la familia Llama 3.1. El entrenamiento se ha realizado con TRL 1.1.0.dev0, Transformers 4.57.6, PyTorch 2.9.0 y Datasets 5.0.1. El sufijo "ewc" del nombre sugiere el uso de elastic weight consolidation para mitigar el olvido catastrofico durante el ajuste, aunque la model card no lo detalla de forma explicita.

Es relevante como ejemplo de especializacion matematica sobre un modelo generalista de 8B, dentro del ecosistema Open-R1, con un objetivo de preservar las capacidades conversacionales del modelo base mientras se mejora el razonamiento matematico en un contexto de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el dataset de entrenamiento usa 4096 tokens de contexto |
| Tipos de cuantizacion | no disponible; pesos originales en safetensors (se puede cuantizar con herramientas estandar como llama.cpp o bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin concreto) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B Instruct: transformer decoder-only con atencion por atencion de multiples cabezas con RoPE, activaciones SwiGLU, normalizacion RMSNorm y tokenizer de Llama 3. La model card no aporta detalles adicionales sobre modificaciones estructurales.

El entrenamiento es un ajuste fino supervisado (SFT) realizado con TRL, sobre el dataset Neelectric/OpenR1-Math-220k_all_Llama3_4096toks, una version adaptada a 4096 tokens de contexto de OpenR1-Math-220k. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni el uso de RLHF o DPO adicionales. El sufijo "ewc" apunta a elastic weight consolidation, una tecnica de regularizacion contemplada en la literatura para evitar el olvido catastrofico, pero la model card no describe su implementacion. El enlace a Weights & Biases de CoreWeave indica la ejecucion de entrenamiento (open-r1_math, run 7h1v31hg).

## Capacidades

- Generacion de texto conversacional en formato de chat multi-turno (el ejemplo de la model card usa mensajes role/content).
- Razonamiento matematico y resolucion de problemas de matematicas, gracias al ajuste sobre OpenR1-Math-220k.
- Soporte de razonamiento paso a paso y modo "thinking" (etiquetas think), heredado del dominio de OpenR1 y Llama 3.1.
- Generacion de codigo y matematicas basicas tipicas de un Llama 3.1 8B Instruct.
- Tool calling y function calling en la medida en que los ofrezca el modelo base Llama 3.1 Instruct (no documentado de forma explicita en la model card de este fine-tuning).
- Capacidades de agentes y razonamiento multi-paso derivadas del modelo base.
- Capacidades multilingues: no disponibles de forma declarada en esta ficha; se presumen las del modelo base, sin confirmacion.
- Sin capacidades de vision ni audio.

## Casos de uso

- Tutor matematico conversacional: el modelo puede gestionar dialogos multi-turno resolviendo problemas aritmeticos, algebraicos y de razonamiento matematico paso a paso en una ventana de 4096 tokens, adecuado para entornos educativos.
- Generacion de soluciones razonadas en cadena: util para producir soluciones detalladas con justificacion intermedia, aprovechando el entrenamiento sobre datos OpenR1-Math.
- Evaluacion y comparacion de tecnicas de ajuste fino: el modelo sirve como referencia para medir el efecto de SFT y de tecnicas tipo EWC sobre el olvido de capacidades generales frente al modelo base.
- Integracion en pipelines de generacion de problemas y respuestas matematicas sinteticas: con 8B de parametros y 4096 tokens de contexto es viable desplegarlo con vLLM o TGI para generar grandes lotes de soluciones.
- Asistente de resolucion de problemas en entornos de trabajo tecnico: combinando el modelo base con el ajuste matematico para consultas de calculo y razonamiento estructurado.
- Base para experimentos de RL o DPO posteriores: el checkpoint SFT puede usarse como punto de partida (policy inicial) en pipelines Open-R1 para experimentos de refuerzo sobre tareas matematicas.
- Prototipado de chatbots conversacionales en ambito cientifico-educativo: el formato de chat del modelo base permite desplegarlo en interfaces conversacionales con poco esfuerzo de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 18-20 GB en total).
- VRAM estimada con cuantizacion INT8: aproximadamente 8-9 GB de pesos; con cuantizacion INT4 (GGUF Q4_K_M) alrededor de 5-6 GB.
- GPU recomendadas para inferencia en bf16: NVIDIA A100 40/80 GB, H100, L40S; en configuracion de una sola GPU de 24 GB (RTX 4090) cabe en precision completa con margen ajustado o con cuantizacion.
- Cabe en GPU de consumo: si, por ejemplo RTX 4090 (24 GB), RTX 3090 (24 GB), y con cuantizacion INT4 en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (pipeline text-generation), vLLM, TGI (text-generation-inference, segun los tags endpoints_compatible), llama.cpp para cuantizaciones GGUF, Ollama si se convierte a GGUF; el checkpoint es compatible con TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependerian del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neelectric/Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.26 | 8.03B | 4096 tokens en entrenamiento (no documentado el maximo de inferencia) | SFT sobre OpenR1-Math-220k adaptado | no disponible | Hugging Face (287 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8.03B | 128K tokens (modelo base) | Instruct base | Llama 3.1 Community License | Hugging Face |
| OpenR1-Math-220k checkpoints (derivados de Llama 3.1 8B) | ~8B | 4096-8192 tokens tipico | SFT/RL sobre matematicas | no disponible | Hugging Face |
| Qwen2.5-Math-7B-Instruct | ~7.6B | 32K tokens | SFT/RL matematicas | licencia propia (Apache 2.0 en Qwen2.5-Math) | Hugging Face |

Nota: la comparativa con Qwen2.5-Math-7B-Instruct y con el modelo base sirve como referencia de categoria; no se dispone de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al derivar de Llama 3.1 8B Instruct hereda los sesgos conocidos del modelo base, agravados potencialmente por la especializacion en datos matematicos.
- Riesgo de alucinacion: presente como en todo LLM; en problemas matematicos largos puede producir pasos intermedios plausibles pero incorrectos.
- Limitaciones de contexto: el dataset de entrenamiento usa 4096 tokens; aunque el modelo base admite 128K, el fine-tuning puede degradar el rendimiento mas alla de 4096 tokens. No hay datos que confirmen esto.
- Restricciones de licencia: la licencia no figura en la ficha del modelo; el modelo base Llama 3.1 tiene su propia licencia comunitaria que impone condiciones (incluida la politica de nombres y restricciones de uso). Cualquier uso comercial debe verificar ambas.
- Caveats para produccion: el modelo tiene 287 descargas y 0 likes, lo que sugiere poca validacion comunitaria; conviene evaluar en tareas propias antes de emplearlo en produccion. No hay benchmarks publicados ni model card detallada de evaluacion.
- El ajuste SFT sobre datos matematicos puede erosionar capacidades generales de conversacion (olvido catastrofico); el sufijo "ewc" sugiere que se ha intentado mitigar, pero no se aportan mediciones.
- El repositorio ocupa 32.1 GB, lo que sugiere la posible presencia de multiples checkpoints o archivos adicionales; verificar el contenido antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neelectric/Llama-3.1-8B-Instruct_SFT_mathsp_ewc_v00.26
- Dataset de entrenamiento: https://huggingface.co/datasets/Neelectric/OpenR1-Math-220k_all_Llama3_4096toks
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Run de entrenamiento en Weights & Biases (CoreWeave): https://forge.coreweave.com/wandb/neelectric/open-r1_math/runs/7h1v31hg
