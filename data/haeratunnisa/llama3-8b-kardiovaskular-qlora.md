# haeratunnisa/llama3-8b-kardiovaskular-qlora

## Resumen
`haeratunnisa/llama3-8b-kardiovaskular-qlora` es un ajuste fino (QLoRA) del modelo `unsloth/llama-3-8b-Instruct-bnb-4bit`, a su vez derivado de Llama 3 8B Instruct de Meta. El modelo lo publica el usuario haeratunnisa en Hugging Face y está orientado, segun se deduce del nombre del repositorio, a contenido cardiovascular o de salud ("kardiovaskular" en indonesio), aunque la model card no documenta el dataset ni el procedimiento de entrenamiento empleado.

Se trata de un fine-tuning ligero ejecutado con la librería Unsloth, que reduce el coste y el tiempo de entrenamiento en GPU mediante kernels optimizados y cuantización 4-bit. El repositorio ocupa 0,2 GB, lo que concuerda con un adaptador LoRA o con pesos cuantizados sobre la base 4-bit, no con un checkpoint completo en precisión nativa.

Su relevancia práctica es limitada: no presenta benchmarks, no documenta el corpus de entrenamiento y no incluye ejemplos de uso o prompts de sistema. Es util, por tanto, como referencia tecnica de un experimento de QLoRA sobre Llama 3 8B en el dominio medico, siempre que se valide su calidad antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (8B), derivada de `unsloth/llama-3-8b-Instruct-bnb-4bit` |
| Parametros totales | 8 000 millones (modelo base Llama 3 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No documentada en la model card; el base Llama 3 8B soporta 8192 tokens |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit) usada para el ajuste; el repo incluye `safetensors`. Otros formatos (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | Ingles (`language: en` declarado). No se declara soporte de otros idiomas |
| Licencia | Apache 2.0 (segun taxonomia del repo; debe revisarse la licencia del modelo base Llama 3 Meta) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3 8B Instruct de Meta: un transformer decoder-only con atención causal por cabezas agrupadas (GQA), normalización RMSNorm y capas de mezclador RoPE. En este repositorio no se documentan modificaciones estructurales ni de contexto. El ajuste se realizó sobre la variante cuantizada a 4-bit de Unsloth, que a su vez parte del checkpoint instruct oficial.

La model card no informa del número de tokens de entrenamiento, la composición del dataset cardiovascular ni si hubo etapas de SFT, DPO o RLHF. La única información verificable sobre el procedimiento es que se usó Unsloth, que según el propio README entrena "2x más rápido" que un flujo convencional, y que el repo se etiqueta con `trl`, indicando probablemente el uso de la librería TRL de Hugging Face para el ajuste supervisado. No se publican hiperparámetros (rank LoRA, learning rate, épocas), tampoco mergete de pesos ni evaluación posterior.

## Capacidades
- Generación de texto en inglés en un único turno o en conversación multi-turno heredada de Llama 3 8B Instruct.
- Razonamiento básico y respuesta a preguntas sobre temas generales, con especialización potencial (no evaluada) en contenido cardiovascular.
- Generación y explicación de código, heredada del modelo instruct base.
- Capacidades de tool calling y function calling heredadas del formato instruct de Llama 3, si se respeta su plantilla de chat.
- Habilidad multilingüe limitada: solo se declara inglés, aunque Llama 3 base tiene cobertura parcial de otros idiomas.
- No hay soporte declarado de visión, audio, modo "thinking" ni etiquetas think.

## Casos de uso
- Educación sanitaria en inglés: responder preguntas introductorias sobre prevención cardiovascular, con la advertencia de que el modelo no está validado clínicamente.
- Prototipado de asistentes médicos experimentales: punto de partida para iteraciones de QLoRA sobre un dominio sanitario en entornos de investigación.
- Generación de resúmenes divulgativos en inglés sobre literatura cardiaca, siempre con revisión humana.
- Extracción de entidades y estructuras de informes cardiológicos en pipelines de preprocesado en inglés.
- Experimentos académicos de comparación de fine-tunes QLoRA sobre Llama 3 8B en dominios específicos.
- Integración como endpoint compatible con Text Generation Inference: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en infraestructura HF Endpoints.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no documentada. El repo pesa 0,2 GB, coherente con adaptador LoRA o pesos cuantizados 4-bit; la inferencia completa sobre Llama 3 8B en 4-bit requiere del orden de 6-8 GB de VRAM.
- GPU recomendadas: no documentadas. Por el tamaño del modelo base, una RTX 4090 (24 GB) o A100/H100 son suficientes para el checkpoint completo en fp16/bf16; el base 4-bit podría ejecutarse en GPUs consumer de 8-12 GB (RTX 3060/4070).
- Cabe en GPU consumer: probable en GPUs con 8 GB o más si se usan los pesos cuantizados 4-bit base; no confirmado para la combinación publicada.
- Opciones de despliegue: `transformers` (librería declarada), Text Generation Inference (tag declarado) y, en principio, vLLM o llama.cpp previa conversión a GGUF; no hay conversión GGUF publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haeratunnisa/llama3-8b-kardiovaskular-qlora | 8B (base) | no documentado | sin benchmarks | apache-2.0 (declarado) | Hugging Face, 0 descargas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8192 | publicados (MMLU, HumanEval, etc.) | Llama 3 Community License | Hugging Face, amplia adopción |
| unsloth/llama-3-8b-Instruct-bnb-4bit | 8B (4-bit) | 8192 | equivalentes al base aprox. | Llama 3 Community License | Hugging Face, alta adopción |

## Limitaciones y advertencias
- Modelo sin evaluación publicada: no hay benchmarks ni conjunto de validación; su calidad real es desconocida.
- Sesgos: hereda los sesgos de Llama 3 8B Instruct y los amplifica en el dominio cardiovascular sin control documentado.
- Riesgo de alucinación alto en materia médica: no dispone de garantías de veracidad, y la ausencia de documentación del dataset agrava el riesgo.
- El nombre sugiere contenido en indonesio ("kardiovaskular") pero el idioma declarado es inglés; el soporte y la calidad en español o indonesio no están garantizados.
- Limitación de contexto: no documentada; se asume el máximo de 8192 tokens de Llama 3 8B.
- Restricción de licencia: el repo declara Apache 2.0, pero el modelo base Llama 3 tiene su propia licencia (Llama 3 Community License), con requisitos sobre uso comercial que conviene revisar.
- Uso clínico no soportado: no debe emplearse para diagnóstico, tratamiento ni toma de decisiones médicas sin supervisión profesional.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/haeratunnisa/llama3-8b-kardiovaskular-qlora
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- Git de Unsloth: https://github.com/unslothai/unsloth
