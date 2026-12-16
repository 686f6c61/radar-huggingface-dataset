# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3

## Resumen

Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3 es un adaptador PEFT/QLoRA de tipo LoRA que se aplica sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Lo publica el usuario ahmedelgebaly como parte de una coleccion academica denominada "AAST 2026 SciQ-then-SQuAD 10% Replay Scenario 4.2", orientada a evaluar el ajuste secuencial en dos fases: primero sobre el conjunto de ciencias SciQ (version v2 del adaptador) y despues sobre SQuAD v1 para respuesta a preguntas extractiva.

El adaptador no contiene pesos completos, sino unicamente los pesos LoRA (aproximadamente 0,4 GB en el repositorio), que se cargan junto al modelo base de 8.000 millones de parametros. La relevancia de esta publicacion es metodologica: documenta un experimento de ajuste continuado con QLoRA de 4 bits (NF4) y reutilizacion de un adaptador padre mediante `lora_model_dir`, con trazabilidad de perdidas de validacion por paso y una advertencia explicita de que el checkpoint final no es el de menor perdida (el minimo se alcanza en el paso 500, con 0,9715, frente a 1,2528 al final).

Es una pieza de investigacion reproducible mas que un modelo listo para produccion: el propio autor recomienda el hermano e1 por tener la menor perdida final de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre atencion y proyecciones; cuantizacion QLoRA 4-bit NF4 durante el entrenamiento |
| Parametros totales | 8.030 millones en el modelo base (parametros del adaptador: no disponibles en la informacion proporcionada; rango LoRA r=32, alpha=64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base Llama 3.1; durante el entrenamiento del adaptador se uso longitud de secuencia 512 |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se distribuye en safetensors de precision completa y puede aplicarse sobre el base en bf16/fp16 o cuantizado (GGUF/AWQ/GPTQ del base, no disponible en el repo) |
| Idiomas soportados | no disponibles en la ficha del adaptador; el base Llama 3.1 soporta oficialmente 8 idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con Axolotl 0.17.0.dev0 y PEFT 0.19.1 sobre el modelo base Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA), RoPE y activaciones SwiGLU. El metodo es QLoRA con cuantizacion de 4 bits NF4 del base durante el entrenamiento y adaptadores LoRA de rango 32, alpha 64 y dropout 0,05, aplicados sobre las matrices de proyeccion del transformer.

El entrenamiento es secuencial en dos etapas: la etapa 1 ajusta el adaptador SciQ v2 y la etapa 2 lo continua cargandolo con `lora_model_dir` sobre el fichero `seq_sciq_then_squad.jsonl` en formato Alpaca. La etapa 2 dura 3 epocas, 8.370 pasos, con longitud de secuencia 512, tasa de aprendizaje 2e-4 con decaimiento coseno y tamano de lote efectivo 16. La validacion se realiza sobre SQuAD v1 (`squad_val.jsonl`). La perdida final de validacion es 1,2528 (perplejidad 3,5002), pero el minimo durante el entrenamiento fue 0,9715 en el paso 500, lo que indica sobreajuste en los pasos posteriores. El escenario se etiqueta como "AAST Scenario 4.2" con un 10 % de replay segun el nombre de la coleccion.

## Capacidades

- Generacion de texto y respuesta a preguntas extractiva sobre pasajes, heredada del ajuste con SQuAD v1.
- Respuesta a preguntas de ciencias basicas, procedente del ajuste previo con SciQ.
- Conversacion multi-turno y seguimiento de instrucciones, heredados del modelo base Llama 3.1 Instruct.
- Razonamiento y generacion de codigo basicos del base (no reforzados por el adaptador).
- Soporte de tool calling y function calling del base Llama 3.1 Instruct (no evaluado tras el ajuste).
- Capacidad de agentes y razonamiento multi-paso del base, no verificada en el adaptador.
- Multilingue segun el base (8 idiomas oficiales); el adaptador se entreno con datos en ingles.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion academica de ajuste secuencial: reproduccion del escenario 4.2 comparando las epocas e1-e5 para estudiar olvido catastrofico entre SciQ y SQuAD, usando la perdida de validacion como metrica.
- Respuesta a preguntas sobre documentacion tecnica en ingles: el adaptador se especializa en extraer respuestas de pasajes, por lo que encaja en pipelines de QA extractiva sobre manuales o articulos.
- Prototipado de asistentes de ciencias en educacion: con el ajuste previo de SciQ, puede responder preguntas de fisica, quimica o biologia de nivel escolar, siempre con verificacion humana.
- Banco de pruebas de tecnicas QLoRA: sirve como referencia reproducible (Axolotl + PEFT, r=32, alpha=64) para calibrar hiperparametros en adaptadores de 8B.
- Investigacion sobre replay de datos: el nombre de la coleccion indica un 10 % de replay, util para estudiar estrategias de retencion de conocimiento al cambiar de dominio.
- Generacion aumentada por recuperacion (RAG) en ingles: combinado con un recuperador, el adaptador puede formular respuestas citando el pasaje, aunque la calidad no esta medida en benchmarks publicos.
- Fine-tuning posterior: al ser un adaptador ligero (0,4 GB), se puede continuar con mas datos o fusionar con el base para tareas especificas de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion y la perplejidad sobre SQuAD v1:

| Metrica | Valor |
|---|---|
| Perdida final de validacion (SQuAD v1) | 1,2528 |
| Perplejidad final de validacion | 3,5002 |
| Menor perdida de validacion durante el entrenamiento | 0,9715 (paso 500) |
| Pasos de entrenamiento (etapa 2) | 8.370 |
| Epocas (etapa 2) | 3 |

No hay datos de MMLU, HumanEval, GSM8K ni F1/EM de SQuAD en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16 del base 8B: aproximadamente 16 GB, mas el adaptador (menos de 1 GB).
- VRAM en cuantizacion 8 bits: aproximadamente 9-10 GB.
- VRAM en cuantizacion 4 bits (GGUF Q4_K_M del base): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4080 o superiores para 8 bits; GPUs consumer de 8 GB para 4 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantizacion 4 u 8 bits.
- Opciones de despliegue: transformers + PEFT (carga oficial documentada), vLLM y TGI tras fusionar el adaptador con el base (`merge_and_unload`), llama.cpp/Ollama solo si se fusiona y convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA v2-e3) | 8B base + LoRA r=32 | 131.072 (base) | Val loss 1,2528; PPL 3,5002 en SQuAD v1 | Llama 3.1 Community | Hugging Face, 48 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 | Benchmark oficial de Meta (no replicado aqui) | Llama 3.1 Community | Hugging Face, gated |
| Adaptador hermano v2-e1 | 8B base + LoRA r=32 | 131.072 (base) | Menor val loss final que e3 segun el autor | Llama 3.1 Community | Hugging Face |
| Adaptador padre SciQ-QLoRA-v2-e3 | 8B base + LoRA r=32 | 131.072 (base) | Solo etapa SciQ, sin validacion SQuAD reportada | Llama 3.1 Community | Hugging Face |

No se dispone de comparativas con otros adaptadores de QA de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida: el minimo (0,9715) se alcanza en el paso 500 y la perdida sube hasta 1,2528 al final, senal de sobreajuste.
- El autor recomienda explicitamente el hermano e1 en lugar de e3.
- Entrenado solo con datos en ingles (SciQ y SQuAD v1); el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Longitud de secuencia de entrenamiento de 512 tokens: el adaptador no ha visto contextos largos, aunque el base soporte 131.072.
- Riesgo de alucinacion propio de un modelo de 8B sin datos de evaluacion de fidelidad; en QA extractiva puede inventar respuestas si el pasaje no contiene la respuesta.
- Licencia Llama 3.1 Community: requiere aceptar los terminos de Meta, incluye clausulas de uso aceptable y obligaciones de atribucion; el uso comercial esta permitido con condiciones.
- El modelo base es gated en Hugging Face: hay que solicitar acceso antes de descargar los pesos.
- Repositorio con 48 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente.
- El dataset de entrenamiento (`seq_sciq_then_squad.jsonl`) es local al run y no se distribuye, lo que limita la reproduccion exacta.
- Al ser un adaptador PEFT, no se puede usar directamente con llama.cpp u Ollama sin fusionarlo y convertirlo antes.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ v2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-v2-e3
- Hermano recomendado (e1): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e1
- Hermano e2: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e2
- Hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e4
- Hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-v2-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Paper de SciQ: no disponible en la informacion proporcionada
- Paper de SQuAD: no disponible en la informacion proporcionada
- Repositorio de Axolotl: no disponible en la informacion proporcionada
- Repositorio de PEFT: no disponible en la informacion proporcionada
