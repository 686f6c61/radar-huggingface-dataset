# mangaba-ai/Mangaba-Base-91M

## Resumen
Mangaba-Base-91M es un modelo de lenguaje de 91,25 millones de parámetros entrenado desde cero (pesos y tokenizador propios) por Mangaba AI, con foco exclusivo en portugués de Brasil. Resuelve el problema de contar con un modelo base pequeño y ligero, entrenado íntegramente en Brasil sobre hardware local (una NVIDIA L40S), que sirva tanto para experimentación como de profesor en la destilación del modelo Mangaba-Nano-1M.

Arquitectura decoder-only transformer estándar (layering tipo Qwen3/Llama, cargado con `Qwen3ForCausalLM`) con 14 capas, dimensión oculta 768, FFN SwiGLU de 2.048, atención con GQA (12 cabezas de query, 4 de key/value), QK-norm, RoPE y embeddings atados. Ventana de contexto de 512 tokens y vocabulario BPE byte-level de 4.096 tokens.

Es relevante porque demuestra que con solo 2,52 mil millones de tokens y 4h52m de GPU en una L40S se puede superar en BPB sobre el dominio de entrenamiento a un modelo 1,8× mayor (Tucano-160m), usando optimizador Muon y una agenda Warmup-Stable-Decay. Licencia Apache-2.0 y pesos en safetensors y GGUF (F16 y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer (diseño Qwen3/Llama, `Qwen3ForCausalLM`), GQA, QK-norm, RoPE, RMSNorm pre-capa, SwiGLU, embeddings atados |
| Parametros totales | 91.250.176 (3.145.728 de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF F16 y Q8_0; safetensors en bf16/float32 para transformers |
| Idiomas soportados | portugués (pt), portugués de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
Modelo decoder-only con 14 capas, dimensión oculta 768, FFN SwiGLU con 2.048 intermedios, 12 cabezas de query y 4 de key/value (GQA) con head_dim 64 y QK-norm, posición RoPE con θ = 10.000. Normalización RMSNorm pre-capa, embeddings atados entre entrada y salida, vocabulario BPE byte-level de 4.096 tokens entrenado desde cero (compartido con Mangaba-Nano). El `config.json` declara `model_type: qwen3` únicamente porque esa clase implementa el diseño; no se usó ningún peso de Qwen.

Entrenamiento desde inicialización aleatoria durante 9.621 pasos con lotes de 262.144 tokens, totalizando 2,52 mil millones de tokens sobre GigaVerbo-v2 (`edu_high`) y GigaVerbo-v2-synth (~24% sintético, muestreo proporcional al tamaño de cada archivo), con validación separada que nunca entró en el entrenamiento. Optimizador Muon (Newton-Schulz, momentum de Nesterov) a LR 0,02 en matrices internas y AdamW a LR 0,006 en embeddings y normas; agenda Warmup-Stable-Decay con decaimiento 1−√t en el último 25%. Coste de cómputo: 4h52m en una NVIDIA L40S (~145 mil tokens/s), bf16 con `torch.compile`. Código de entrenamiento disponible en `train2.py` del repositorio.

## Capacidades
- Generación de texto en portugués de Brasil con continuidad temática y fluidez gramatical razonable para su tamaño.
- Modelado de lenguaje base (perplejidad/BPB) y tareas de comprensión tipo CALAME-PT y Story Cloze PT.
- Capacidad como profesor de destilación para modelos más pequeños (Mangaba-Nano-1M).
- Inferencia en CPU (float32) y en GPU, vía transformers, text-generation-inference y llama.cpp con GGUF.
- No soporta tool calling / function calling ni agentes multi-paso (modelo base sin ajuste de instrucción).
- No dispone de modo de razonamiento explícito ni etiquetas think, visión, audio ni multimodalidad.
- Multilingüe limitado: el entrenamiento es monolingüe en portugués.

## Casos de uso
- Modelado de lenguaje y evaluación de tokenizadores en portugués: sirve como referencia pequeña y reproducible (91M parámetros) para medir BPB independiente de tokenizador sobre corpus predefinidos como GigaVerbo-v2.
- Destilación de modelos más pequeños: se emplea como modelo profesor para generar distribuciones o pseudo-etiquetas que entrenen al Mangaba-Nano-1M u otros modelos sub-millón.
- Investigación en optimizador Muon: el repositorio incluye `train2.py` y un pipeline reproducible con Muon + AdamW, útil como banco de pruebas académico.
- Completado y autocompletado de texto corto en portugués: con contexto de 512 tokens y 4.096 vocabulario, puede usarse en tareas de continuar frases, sugerir títulos o completar párrafos breves.
- Prototipado y benchmarking on-device: al ocupar ~0,6 GB en GGUF F16 (y menos en Q8_0) y correr en CPU float32, permite experimentación en máquinas sin GPU.
- Educación y divulgación en IA: modelo pequeño entrenado desde cero en Brasil, con cancelería translúcida sobre datos, hiperparámetros y coste real, ideal para talleres de entrenamiento de LLMs.
- Base para fine-tuning específico: al ser un modelo base con licencia Apache-2.0, puede adaptarse con SFT o LoRA a dominios concretos en portugués antes de llevarlo a producción.

## Benchmarks y rendimiento
Los resultados declarados por el autor (`verified: false` en el model-index) son los siguientes:

| Modelo | Parametros | Tokens de entrenamiento | BPB GigaVerbo ↓ | BPB Wikipedia PT ↓ | CALAME-PT ↑ | Story Cloze PT ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Mangaba-Base-91M | 91M | 2,5B | 0,886 | 1,091 | 45,7% | 57,8% |
| Tucano-160m | 162M | no disponible | 0,929 | 0,955 | 45,6% | 61,7% |
| Mangaba-Nano-1M | 1,41M | 2,85B | 1,282 | 1,593 | 17,1% | 56,2% |

BPB (bits por byte) es independiente del tokenizador; GigaVerbo es la validación separada del corpus de entrenamiento y Wikipedia PT son 400 artículos fuera de ese dominio. Mangaba-Base-91M supera a Tucano-160m (1,8× más grande) en el dominio de entrenamiento y empata en CALAME-PT, pero queda por detrás en Wikipedia y Story Cloze, atribuido por el autor al menor número de tokens vistos (2,5B) y a menos fuentes. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,35 GB en GGUF Q8_0, ~0,6 GB en F16; en bf16/fp32 con transformers aproximadamente 0,2–0,4 GB de pesos más activaciones/KV cache para 512 tokens.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso integrada; en la práctica funciona igualmente en CPU. Entrenamiento original en NVIDIA L40S.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference, llama.cpp con GGUF (F16 y Q8_0), y compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput: en entrenamiento el autor reporta ~145 mil tokens/s en una L40S; no se han publicado cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB GigaVerbo ↓ | CALAME-PT ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Mangaba-Base-91M | 91M | 512 | 0,886 | 45,7% | Apache-2.0 | weights safetensors + GGUF |
| Tucano-160m | 162M | no disponible | 0,929 | 45,6% | no disponible en la informacion | weights (Hugging Face) |
| Mangaba-Nano-1M | 1,41M | no disponible | 1,282 | 17,1% | no disponible en la informacion | weights (Hugging Face) |

## Limitaciones y advertencias
- Es un modelo base: no tiene ajuste de instrucción ni alineamiento; no debe usarse para responder preguntas factuales.
- Alto riesgo de alucinación y errores factuales: el propio autor muestra en la model card un ejemplo donde atribuye incorrectamente la química de la fotosíntesis.
- Contexto muy corto (512 tokens) y vocabulario pequeño (4.096 tokens, ≈3,5 caracteres por token), lo que limita tareas de razonamiento multi-turno o documentos largos.
- Entrenado solo en portugués de Brasil: no soporta castellano ni otros idiomas.
- Hereda los sesgos del texto web en portugués.
- Licencia Apache-2.0 para pesos, tokenizador y código; los datos siguen las licencias de las fuentes del GigaVerbo-v2, que deben revisarse antes de uso comercial.
- El autor declara la propiedad intelectual del modelo y del card; la titularidad está registrada a nombre del fundador (Dheiver Santos) pendiente de cesión a la empresa.
- Benchmarks declarados por el autor con `verified: false`; conviene reproducirlos antes de usarlos como referencia de producción.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Base-91M
- Informe técnico: https://huggingface.co/spaces/mangaba-ai/mangaba-base-91m-artigo
- Comparativa Tucano-160m: https://huggingface.co/TucanoBR/Tucano-160m
- Mangaba-Nano-1M: https://huggingface.co/mangaba-ai/Mangaba-Nano-1M
- Dataset GigaVerbo-v2: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2
- Dataset GigaVerbo-v2-synth: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-synth
- Dataset CALAME-PT: https://huggingface.co/datasets/Polygl0t/CALAME-PT
- Colección de modelos base de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-base-do-zero-6b0c19c808e24bb8c2fa4471
- Sitio de Mangaba AI: https://mangaba.ia.br
