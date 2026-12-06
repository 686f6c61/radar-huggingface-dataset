# Gensyn/open-1b-sft

## Resumen

open-1b-sft es la variante de ajuste supervisado (SFT) del modelo open-1b de Gensyn, un transformer decoder-only de 1.608 millones de parametros (1,08B sin contar embeddings) entrenado sobre 400.000 millones de tokens. Este repositorio concreto parte del checkpoint intermedio `Gensyn/open-1b-midtrained-93B` (pretraining continuado sobre 93.000 millones de tokens adicionales) y lo afina sobre el dataset `allenai/tulu-3-sft-olmo-2-mixture-0225`, lo que le confiere capacidad conversacional mediante una plantilla de chat propia.

Su rasgo diferencial no es el rendimiento, sino la verificabilidad: es el primer modelo de lenguaje cuyo entrenamiento puede auditarse de forma independiente. Gensyn publica el dataset de pretraining completo, el codigo de entrenamiento y evaluacion, checkpoints intermedios cada 100 pasos y un hash canonico del estado para cada uno de los 80.957 pasos del optimizador. Cualquiera puede cargar un checkpoint previo, replicar un paso en su hardware, calcular el hash y compararlo con la huella publicada.

La relevancia actual reside en que esta propiedad se disena desde el primer paso y no puede anadirse a posteriori, lo que convierte a open-1b en una referencia metodologica para equipos que necesitan trazabilidad en la cadena de entrenamiento. La ventana de contexto es de 4.096 tokens y el modelo esta orientado a ingles, con presencia de codigo y texto STEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con QK-norm sin ganancia, RMSNorm en embeddings y atencion hibrida de ventana deslizante alineada por bloques |
| Parametros totales | 1.608.011.776 (1,08B sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Entrenado con QAT int8 W8A8 (LSQ) con escalas por canal incluidas en el checkpoint; el forward emula la rejilla int8 por defecto (`config.quantized_forward=True`), desactivable para GEMM en bf16 sobre pesos maestros |
| Idiomas soportados | Ingles, con codigo y texto STEM |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,4 GB) con codigo de modelado propio (`modeling_open1b.py`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con innovaciones que lo alejan de las clases estandar de `transformers`: QK-norm sin parametro de ganancia, RMSNorm aplicado a los embeddings y un esquema de atencion hibrida con ventana deslizante alineada por bloques. El pretraining cubre 400.000 millones de tokens distribuidos en 80.957 pasos, ejecutados en un cluster de 6 nodos con 48 GPU NVIDIA H100. Sobre esa base se realizo un midtraining con 93.000 millones de tokens adicionales, y finalmente el SFT sobre la mezcla Tulu-3 de OLMo 2.

El entrenamiento incorpora cuantizacion-aware training int8 W8A8 con estimador LSQ, y los tensores `weight_scale` por canal aprendidos se distribuyen dentro del checkpoint. El forward de inferencia emula por defecto la rejilla int8 del entrenamiento; los logits resultantes son numericamente proximos pero no identicos bit a bit al stack de entrenamiento (acumulacion GEMM en fp32 y atencion bf16 frente al kernel flash int8 P·V original), ya que la replicacion exacta es responsabilidad de la herramienta de auditoria. No se aplico RLHF, DPO ni otro ajuste de preferencias: es exclusivamente un modelo SFT. La reproducibilidad se extiende a la tokenizacion, por lo que se desaconseja activar `fix_mistral_regex=True` al cargar el tokenizer.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat propia basada en los tokens especiales `<|start_header|>`, `<|end_header|>` y `<|eot|>`.
- Razonamiento basico y resolucion de problemas de tipo STEM, dado el sesgo del corpus hacia texto cientifico y matematico.
- Generacion y comprension de codigo, con presencia explicita de codigo en los datos de entrenamiento.
- Instruccion following derivada del SFT sobre la mezcla Tulu-3.
- Capacidad de auditoria y replicacion del entrenamiento: checkpoints intermedios, hashes por paso y dataset publico permiten verificar la procedencia del modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues limitadas al ingles como idioma principal.

## Casos de uso

- Investigacion en verificabilidad de IA: el modelo sirve como banco de pruebas para validar pipelines de auditoria, replicando pasos del optimizador y comparando hashes de estado con el registro publico de Gensyn.
- Experimentacion academica con presupuesto reducido: sus 1,6B parametros permiten ejecutar fine-tunes completos o LoRA en una sola GPU de gama alta, facilitando estudios de ablacion reproducibles sobre una base cuyo historial de entrenamiento es conocido.
- Generacion de codigo en entornos controlados: puede integrarse en asistentes de autocompletado o explicacion de fragmentos para dominios internos donde la trazabilidad del modelo sea un requisito de cumplimiento.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat y el terminador `<|eot|>` como token de fin de generacion simplifican la integracion en pipelines de dialogo sin post-procesado adicional.
- Educacion y divulgacion tecnica: al publicarse dataset, codigo y checkpoints, el modelo es util para cursos que ensenen el ciclo completo de entrenamiento de un LLM, desde la tokenizacion hasta el SFT.
- Base para estudiar cuantizacion int8: los tensores de escala por canal incluidos permiten comparar el comportamiento del forward emulado en int8 frente a bf16 sobre los pesos maestros, un caso practico para investigacion en QAT.
- Evaluacion de sesgos y alineamiento en modelos pequenos: al no existir RLHF, es un sujeto limpio para medir cuanto del comportamiento conversacional proviene exclusivamente del SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB en bf16 para los pesos (1,6B parametros), mas overhead de activaciones y cache KV; en int8 emulado el peso efectivo ronda 1,6 GB.
- Cache KV para 4.096 tokens: moderada, manejable en GPUs de 8 GB o superiores segun el numero de secuencias concurrentes.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues con concurrencia; RTX 4090, RTX 4080 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16 o int8, incluidas RTX 3060 Ti, RTX 4060 Ti y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via soportada de forma nativa, dado que la arquitectura no coincide con ninguna clase estandar. La conversion a GGUF para llama.cpp u Ollama requeriria portar el codigo de modelado y no esta documentada. vLLM y TGI no tienen soporte confirmado para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rasgo diferencial |
|---|---|---|---|---|
| Gensyn open-1b-sft | 1,61B | 4.096 | Apache 2.0 | Entrenamiento auditable paso a paso con hashes publicos |
| TinyLlama 1.1B | 1,1B | 2.048 | Apache 2.0 | Base ampliamente adoptada en la comunidad, sin trazabilidad de entrenamiento |
| OLMo 1B (AI2) | 1,2B | 2.048 | Apache 2.0 | Dataset y codigo abiertos, sin verificacion criptografica por paso |
| Qwen2.5 1.5B | 1,5B | 32.768 | Apache 2.0 | Contexto muy superior y mejor soporte multilingue, sin auditoria de entrenamiento |

La comparacion de rendimiento con estas alternativas no esta disponible en la informacion proporcionada. La ventaja de open-1b-sft es la verificabilidad; su desventaja frente a Qwen2.5 1.5B es una ventana de contexto ocho veces menor y ausencia de soporte multilingue.

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado para responder con calidad en castellano ni en otros idiomas distintos del ingles.
- Ventana de contexto de 4.096 tokens, insuficiente para tareas de recuperacion sobre documentos largos o conversaciones muy extensas.
- Sin RLHF ni DPO: el alineamiento depende exclusivamente del SFT, por lo que es esperable una mayor tasa de respuestas no deseadas, menor rechazo de peticiones problematicas y mayor facilidad para producir contenido danino que en modelos con ajuste de preferencias.
- Riesgo de alucinacion elevado por su tamano reducido y por la ausencia de etapas de preferencia que penalicen afirmaciones no fundamentadas.
- Sesgos inhererentes al corpus de pretraining y a la mezcla Tulu-3, no evaluados en la informacion disponible.
- Requiere `trust_remote_code=True` y ejecucion de codigo de modelado incluido en el repositorio, lo que implica revisar dicho codigo antes de desplegarlo en produccion.
- Los logits de inferencia no son identicos bit a bit a los del entrenamiento; la verificacion exacta exige la herramienta de auditoria, no el forward estandar.
- No debe activarse `fix_mistral_regex=True` en el tokenizer, ya que rompe la equivalencia de tokenizacion con el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia sobre el comportamiento del modelo en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gensyn/open-1b-sft
- Modelo base midtrained: https://huggingface.co/Gensyn/open-1b-midtrained-93B
- Checkpoint de pretraining: https://huggingface.co/Gensyn/open-1b-base
- Dataset de SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Registro de verificacion: https://open1b.gensyn.ai
- Busqueda del dataset de pretraining: https://open1b.gensyn.ai/#/data/search
- Herramienta de auditoria: https://github.com/gensyn-ai/pretraining-audit-cli
- Informe tecnico: https://open1b.gensyn.ai/open1b-tech-report.pdf
- Codigo de entrenamiento y RepOps: https://github.com/gensyn-ai/open-transformers
