# myalla/myT-LLM-390M-v2

## Resumen

myT-LLM-390M-v2 es un modelo de lenguaje decoder-only de 392,2 millones de parámetros desarrollado por Mahanth Yalla (IISc Bengaluru) dentro del proyecto myT-LLM y publicado bajo el identificador `myalla/myT-LLM-390M-v2`. Se trata de un modelo entrenado desde cero (from-scratch) en PyTorch, con 24 capas, dimensión oculta de 1024 y una ventana de contexto de 2048 tokens, pensado como referencia educativa y de investigación para el diseño, ablación y preentrenamiento de LLMs a pequeña escala.

El autor lo presenta como el modelo insignia de la familia de 390M, con un equilibrio declarado entre razonamiento y modelado de lenguaje: 43,0 % de media en cinco tareas (Avg5), 64,3 % en PIQA y 1,000 BPB en WikiText-2. Su relevancia actual radica en que documenta de forma abierta todo el proceso de entrenamiento (informe técnico, ablaciones y benchmarks reproducibles) y ofrece pesos en `bfloat16` con licencia MIT, lo que facilita su uso en experimentos académicos y en despliegues ligeros sobre GPU de consumo.

El modelo está orientado únicamente al inglés, no es un MoE y no dispone de variantes cuantizadas oficiales publicadas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-like) con GQA y RoPE |
| Parametros totales | 392,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, `model_config.pt`) en bfloat16; no se publican safetensors ni GGUF |
| Capas | 24 |
| Dimension oculta | 1024 |
| Dimension FFN | 3072 (SwiGLU fusionado) |
| Cabezas de atencion (Q / KV) | 16 / 4 (GQA + RoPE) |
| Vocabulario | 100352 (`cl100k_maha`, BPE) |
| Tokens de entrenamiento | 10,3 B |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con 24 capas, dimensión oculta de 1024, FFN de 3072 con SwiGLU fusionado y atención con 16 cabezas de consulta y 4 de clave/valor (GQA) más codificación posicional rotatoria (RoPE). El vocabulario es de 100352 tokens mediante un tokenizador BPE propio denominado `cl100k_maha`. El modelo se entrenó desde cero sobre 10,3 B de tokens, según declara el autor en la model card y en el informe técnico asociado.

La model card no detalla la composición exacta del dataset de entrenamiento ni si se aplicaron fases de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El proyecto sí publica curvas de hitos, ablaciones y registros de entrenamiento en el repositorio de GitHub y en el informe técnico, lo que constituye el principal valor técnico del modelo más allá de sus pesos.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 2048 tokens.
- Modelado de lenguaje y razonamiento básico de sentido común (evaluado en PIQA, entre otras tareas del harness).
- Generación de código y matemáticas a nivel básico, limitada por el tamaño del modelo y el volumen de datos de entrenamiento (no se publican resultados específicos de HumanEval o GSM8K).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No dispone de modo de razonamiento extendido, visión, audio ni otras modalidades.

## Casos de uso

- Investigación y docencia en entrenamiento de LLMs: el modelo sirve como caso de estudio reproducible para analizar ablaciones de arquitectura, curvas de entrenamiento y evaluación con `lm-evaluation-harness`, gracias a que el autor publica informe técnico y registros.
- Experimentación académica con presupuesto reducido: con 392 M de parámetros y pesos en bfloat16, cabe en una GPU de consumo (el autor reporta evaluación en una RTX 4060) y permite iterar sobre técnicas de ajuste fino o evaluación sin infraestructura de datacenter.
- Generación de texto de dominio general en inglés: completado de prompts, resúmenes breves y redacción asistida en aplicaciones donde no se requiera calidad de frontera, aprovechando la licencia MIT para uso comercial.
- Prototipado de pipelines de evaluación: integrar el modelo en harnesses propios para validar métricas (BPB en WikiText-2, PIQA) antes de escalar a modelos mayores.
- Base para ajuste fino supervisado (SFT) en tareas concretas en inglés: al ser un modelo pequeño y con licencia permisiva, es adecuado como punto de partida para LoRA o fine-tuning completo en dominios acotados.
- Benchmarking de infraestructura: medir throughput y latencia de inferencia en GPU de consumo o CPU para comparar backends y configuraciones de precisión (bf16 frente a fp32).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (evaluación local en RTX 4060, bf16, `lm-evaluation-harness` v0.4.13):

| Metrica | Valor |
|---|---|
| Avg5 (media de cinco tareas) | 43,0 % |
| PIQA | 64,3 % |
| WikiText-2 BPB | 1,000 |

No se han publicado en la información disponible resultados desglosados de MMLU, HumanEval, GSM8K ni comparativas numéricas con modelos de terceros. El autor remite a `BENCHMARKS.md` y al informe técnico para métricas por checkpoint y curvas de ablación.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,8 GB para los pesos (392 M × 2 bytes) más overhead de activaciones y caché KV para 2048 tokens; en la práctica cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte bfloat16 (Ampere o superior), como RTX 3060, RTX 4060 (el autor evalúa en una RTX 4060), RTX 4090, A100 o H100. También puede ejecutarse en fp32 en GPU sin bf16 nativo o en CPU.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; incluso en GPUs con 4 GB de VRAM.
- Opciones de despliegue: el código de referencia es PyTorch puro (`architecture.py` y `tokenizer.py` incluidos en el repositorio de Hugging Face). No se publican pesos en GGUF ni safetensors, por lo que no hay integración directa con llama.cpp, Ollama, vLLM o TGI sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| myT-LLM-390M-v2 | 392,2 M | 2048 | MIT | PyTorch (bf16) | Entrenado desde cero, solo inglés, 10,3 B tokens |
| GPT-2 (355M / medium) | 355 M | 1024 | MIT | PyTorch / safetensors | Referencia clásica de tamaño similar; ampliamente soportado en ecosistema |
| SmolLM-360M | 360 M | 2048 | Apache 2.0 | safetensors / GGUF | Entrenado con más tokens y con soporte multilingüe parcial; integración en llama.cpp y transformers |
| Qwen2.5-0.5B | 494 M | 32768 | Apache 2.0 | safetensors / GGUF | Multilingüe, contexto mucho mayor y mejor rendimiento general |

La comparativa se basa en características públicas conocidas de esos modelos; no se dispone de resultados de benchmarks cruzados publicados en la información proporcionada para myT-LLM-390M-v2 frente a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse solo en inglés y con 10,3 B de tokens, es probable que reproduzca sesgos presentes en los datos.
- Riesgo de alucinación: alto en proporción a su tamaño (392 M) y a la ausencia de fases de alineación documentadas (RLHF/DPO no mencionados).
- Limitaciones de contexto e idioma: ventana de 2048 tokens y soporte exclusivo de inglés; no apto para tareas multilingües.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligación habitual de incluir el aviso de copyright y la licencia.
- Formato de pesos: solo se publican `model.pt` y `model_config.pt` en PyTorch; la carga requiere ejecutar código del repositorio (`architecture.py`, `tokenizer.py`), lo que implica revisar el código antes de usarlo en producción.
- Integración limitada: al no haber safetensors ni GGUF oficiales, no es directamente compatible con transformers, vLLM, llama.cpp u Ollama sin conversión.
- Documentación de entrenamiento incompleta en la model card: no se especifica la composición del dataset ni los detalles de alineación.
- Rendimiento modesto: con 43,0 % de Avg5, no es adecuado para tareas que requieran razonamiento complejo, código avanzado o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/myalla/myT-LLM-390M-v2
- Colección myT-LLM en Hugging Face: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Sitio del proyecto: https://mahanthyalla.in/myt-LLM/
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Benchmarks detallados: https://github.com/Mahanth-Maha/myt-LLM/blob/main/benchmarks/results/BENCHMARKS.md
- Perfil del autor: https://mahanthyalla.in
