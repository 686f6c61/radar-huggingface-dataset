# ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2

## Resumen

Este repositorio contiene un adaptador PEFT/QLoRA sobre el modelo base meta-llama/Llama-3.1-8B-Instruct, desarrollado por el usuario ahmedelgebaly en el contexto de un trabajo academico (denominado "AAST Scenario 3.2"). No se trata de un modelo completo, sino de un conjunto de pesos LoRA entrenados para tareas de respuesta a preguntas (question answering) sobre dominios cientificos y de comprension lectora. El adaptador se entrena en dos etapas: primero sobre el dataset SciQ y despues sobre SQuAD v1, partiendo de un adaptador padre ya entrenado en SciQ.

El modelo base subyacente, Llama 3.1 8B Instruct, es un transformer decoder-only de 8 mil millones de parametros desarrollado por Meta, con una ventana de contexto de 128 000 tokens. Este adaptador anade un ajuste fino ligero (LoRA con r=16) que especializa el modelo en responder preguntas factuales de tipo cientifico y de comprension de pasajes, manteniendo las capacidades generales del modelo base.

La relevancia de esta ficha es limitada: se trata de un experimento academico con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados mas alla de la perdida de validacion. Resulta util como referencia para quienes investigan el ajuste secuencial de adaptadores LoRA (entrenamiento continuado sobre un adaptador previo) y el efecto del sobreajuste en etapas multiples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA/QLoRA |
| Parametros totales | 8 030 millones (modelo base); adaptador LoRA con r=16, alpha=32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada del modelo base); entrenamiento con secuencia de 512 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se distribuye en safetensors (el modelo base admite cuantizacion GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | no disponible (no declarados en la model card; el modelo base soporta principalmente ingles y varios idiomas) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE. El ajuste se realiza mediante QLoRA con cuantizacion 4-bit NF4 del modelo base, aplicando matrices LoRA de rango 16, alpha 32 y dropout 0.05. El entrenamiento es secuencial: parte del adaptador padre `Llama-3.1-8B-Instruct-SciQ-QLoRA-e2` (ya ajustado en SciQ) y continua sobre un fichero `seq_sciq_then_squad.jsonl` en formato Alpaca, con validacion sobre SQuAD v1. Se ejecutan 2 epocas de esta segunda etapa, con 5578 pasos, longitud de secuencia 512, learning rate 2e-4 con scheduler cosine y batch efectivo de 16, usando Axolotl 0.17.0.dev0 y PEFT 0.19.1.

La innovacion tecnica principal es el propio esquema de entrenamiento continuado sobre un adaptador previo (continued via `lora_model_dir`), que permite medir el olvido catastrofico y el sobreajuste entre etapas. La model card advierte de que la perdida de validacion alcanza su minimo en el paso 1500 (0.9486) y asciende despues, por lo que el checkpoint final (perdida 0.9873, perplejidad 2.6841) no es el de menor perdida. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la mencion a SciQ y SQuAD v1.

## Capacidades

- Generacion de texto y respuesta a preguntas de tipo cientifico (SciQ) y de comprension lectora sobre pasajes (SQuAD v1).
- Respuesta extractiva y generativa a preguntas factuales en ingles.
- Conversacion multi-turno heredada del modelo base Instruct.
- Razonamiento basico y generacion de codigo heredados del modelo base (no reforzados por el adaptador).
- Soporte de tool calling y function calling heredado del modelo base Llama 3.1 Instruct.
- Capacidades multilingues limitadas, heredadas del modelo base; el adaptador se entrena solo con datos en ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Evaluacion de ajuste secuencial de adaptadores: el repositorio sirve como caso de estudio para medir el sobreajuste al continuar un adaptador LoRA sobre un segundo dataset, comparando la perdida en el paso 1500 frente al checkpoint final.
- Respuesta a preguntas cientificas en entornos educativos: el adaptador puede responder preguntas de ciencia de nivel basico, aprovechando el entrenamiento previo en SciQ, en un chatbot de apoyo al estudiante.
- Comprension lectora automatizada: dado un pasaje y una pregunta, el adaptador genera la respuesta, util para sistemas de evaluacion de lectura o resumen extractivo.
- Investigacion sobre olvido catastrofico: permite comparar el rendimiento en SciQ tras el ajuste en SQuAD para cuantificar cuanto conocimiento previo se pierde en la segunda etapa.
- Prototipado rapido de QA especializado: al ser un adaptador ligero (0.2 GB), se puede cargar junto al modelo base para experimentar con dominios de QA sin reentrenar el modelo completo.
- Reproduccion de experimentos academicos: el escenario "AAST 2026 SciQ-then-SQuAD 10% Replay Scenario 3.2" y sus hermanos (e3, e4, e5) permiten reproducir barridos de epocas y comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la perdida de validacion sobre SQuAD v1:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (SQuAD val) | 0.9873 |
| Perplejidad de validacion final | 2.6841 |
| Perdida de validacion minima | 0.9486 (paso 1500) |
| Pasos de entrenamiento | 5578 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 16 GB; en cuantizacion 4-bit (NF4) unos 5-6 GB, mas el adaptador (0.2 GB).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en RTX 3090, 4080 o 4090 con cuantizacion 4-bit u 8-bit; en GPUs de 8-12 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM (previa fusion del adaptador), llama.cpp/Ollama (requiere fusionar el adaptador y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (SciQ-then-SQuAD QLoRA) | 8B (base) + LoRA r=16 | 128k (base) | Adaptador PEFT | Llama 3.1 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Modelo completo | Llama 3.1 | Hugging Face, ampliamente usado |
| Adaptador padre SciQ-QLoRA-e2 | 8B (base) + LoRA | 128k (base) | Adaptador PEFT | Llama 3.1 | Hugging Face |
| Adaptadores hermanos (e3, e4, e5) | 8B (base) + LoRA | 128k (base) | Adaptador PEFT | Llama 3.1 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint final no es el de menor perdida de validacion (el minimo se alcanza en el paso 1500); usarlo tal cual puede implicar sobreajuste.
- Entrenado exclusivamente con datos en ingles (SciQ y SQuAD v1); el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el adaptador.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez.
- La licencia Llama 3.1 Community License impone restricciones al uso comercial y requiere aceptar los terminos de Meta para descargar los pesos base (gated).
- El adaptador depende del modelo base; no es un modelo autonomo y requiere cargar ambos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- La model card menciona que se debe citar los papers originales de SciQ y SQuAD al usar este trabajo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador padre (SciQ-QLoRA-e2): https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-QLoRA-e2
- Adaptador hermano e3: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e3
- Adaptador hermano e4: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e4
- Adaptador hermano e5: https://huggingface.co/ahmedelgebaly/Llama-3.1-8B-Instruct-SciQ-then-SQuAD-QLoRA-e5
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Framework Axolotl: https://github.com/axolotl-ai-cloud/axolotl
- Libreria PEFT: https://github.com/huggingface/peft
