# ggufvault/Qwen3.8-4B-Distill-i1-GGUF

## Resumen

Qwen3.8-4B-Distill-i1-GGUF es una cuantización GGUF del modelo empero-ai/Qwen3.8-4B-Distill, un modelo destilado de 4B parámetros derivado de la línea Qwen3.5 de Alibaba. La ficha la publica ggufvault, un repositorio centrado en cuantizaciones iMatrix (perfil IQ4_XS), orientada a despliegue local mediante llama.cpp, Ollama, LM Studio o Jan. El repositorio base pertenece a empero-ai y hereda la arquitectura Qwen3_5ForConditionalGeneration de Qwen3.5-4B.

El modelo está pensado para inferencia en hardware de consumo con un tamaño de repo de 2,8 GB y una ventana de razonamiento en cadena (etiquetas think) además de soporte de function calling mediante plantilla ChatML. Su relevancia actual radica en que combina destilación sobre un modelo de 4B con cuantización de baja precisión, permitiendo ejecutar cargas conversacionales y de uso de herramientas en GPUs de gama media o CPU.

La licencia es Apache 2.0, el idioma declarado es inglés y la versión cuantizada mantiene la plantilla de chat completa (7.756 caracteres, compatible con --jinja). El modelo base se entrenó con SFT y datos que incluyen razonamiento y llamadas a herramientas, según las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 4,33B segun metadatos del Hub; 4,66B segun la model card |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil kaggle_27b_q8); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo base en formato transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration de la familia Qwen3.5, un transformer denso de aproximadamente 4,3B parámetros (los metadatos del Hub indican 4.326.350.848 parámetros y la model card cita 4,66B; la discrepancia no se aclara en la información disponible). La plantilla de chat soporta contenido multimodal (etiquetas de imagen y vídeo con tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`), aunque el pipeline declarado es text-generation y no se detallan los módulos de visión.

El entrenamiento del modelo base, empero-ai/Qwen3.8-4B-Distill, se realizó mediante destilación (SFT) sobre Qwen/Qwen3.5-4B, según las referencias del repositorio. Las etiquetas incluyen distillation, sft y reasoning, pero no se publican el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización IQ4_XS se generó con llama.cpp empleando un corpus de calibración híbrido (bartowski_v6: Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), con protección de tensores de salida y embeddings en Q8_0.

## Capacidades

- Generación de texto en inglés con modo conversacional y plantilla ChatML.
- Razonamiento en cadena con etiquetas think (soporte de "thinking mode" heredado de Qwen3.5).
- Soporte de function calling y tool calling mediante el formato `<tool_call>` con argumentos JSON.
- Flujos de agentes multi-paso habilitados por el template de herramientas.
- Generación de código, dado el corpus de calibración con instrucciones de Python.
- Razonamiento matemático (gsm8k) y conocimiento general (mmlu) según los benchmarks del modelo base.
- Aceptación de tokens de imagen/vídeo en la plantilla Jinja, sin garantía de capacidades multimodales efectivas en la cuantización.
- Compatible con runners de llama.cpp, Ollama, LM Studio y Open WebUI.

## Casos de uso

- Asistente local de programación: integrado en editores o CLIs mediante llama.cpp u Ollama, el modelo responde instrucciones de código en inglés con 4B parámetros activos y cabe en GPUs de 8 GB con IQ4_XS.
- Automatización de herramientas internas: el formato `<tool_call>` permite que un agente llame a APIs JSON en pipelines de scripts sin servicio en la nube.
- Razonamiento asistido en entornos sin conexión: el modo think permite resolver problemas matemáticos y de lógica en portátiles con 8-16 GB de RAM.
- Chat conversacional embebido en aplicaciones de escritorio: la ventana de contexto no se publica, pero el tamaño compacto facilita respuestas de baja latencia en LM Studio o Jan.
- Evaluación académica de técnicas de cuantización: el repositorio i1-GGUF compara IQ4_XS frente a K-quants estándar para estudiar pérdida de precisión en modelos de 4B.
- Clasificación y extracción estructurada: generar salidas JSON en formato tool_call para pipelines de extracción de datos en repositorios de código o documentación técnica.
- Prototipado de agentes multi-paso: servir el GGUF con llama-server y el template --jinja para orquestar varias llamadas a herramientas con historial conversacional.

## Benchmarks y rendimiento

Los únicos datos publicados son los del modelo base antes de la cuantización, copiados en la model card:

| Tarea | Metrica | Qwen3.5-4B (base) | Qwen3.8-4B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,850 | 0,785 | -0,065 |
| gsm8k_cot | exact_match (strict) | 0,850 | 0,785 | -0,065 |
| mmlu CoT (57 asignaturas) | acc (flexible-extract) | 0,354 | 0,553 | +0,199 |
| mmlu CoT (57 asignaturas) | acc (strict-match) | 0,071 | 0,233 | +0,162 |

No se han publicado resultados de benchmarks en la información disponible para la versión cuantizada IQ4_XS; las cifras anteriores corresponden al modelo base destilado sin cuantizar.

## Requisitos de hardware

- VRAM estimada para Q4/IQ4_XS: alrededor de 2,5-3 GB para los pesos, más 1-2 GB para caché KV, según la longitud de contexto (no publicada); estimación práctica de 4-6 GB en total.
- GPU recomendadas para IQ4_XS: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y L4/A10G para varias instancias; A100/H100 sobredimensionadas para este tamaño.
- Inferencia en CPU: viable con llama.cpp por debajo de 4 GB de RAM para pesos; el throughput no se publica.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF; no se declara soporte de vLLM para GGUF en la información disponible.
- Alternativas de mayor tamaño: los K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M están en ggufvault/Qwen3.8-4B-Distill-GGUF para máquinas con más memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.8-4B-Distill-i1-GGUF | 4,33B / 4,66B | no disponible | Apache 2.0 | GGUF (IQ4_XS) | Cuantización iMatrix con Q8_0 en embeddings y salidas |
| ggufvault/Qwen3.8-4B-Distill-GGUF | 4,33B / 4,66B | no disponible | Apache 2.0 | GGUF (K-quants) | Mismas variantes K-quant estándar |
| empero-ai/Qwen3.8-4B-Distill | 4,33B / 4,66B | no disponible | Apache 2.0 | Transformers/safetensors | Modelo base destilado sin cuantizar |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible en la búsqueda | Transformers | Modelo original de Alibaba del que deriva |

No se dispone de datos de contexto, contexto efectivo ni rendimiento de modelos de terceros (por ejemplo Llama 3.2 3B o Gemma 2 2B) en la información proporcionada, por lo que no se incluye comparación numérica adicional.

## Limitaciones y advertencias

- El modelo está declarado solo en inglés; el rendimiento en castellano no se ha evaluado y previsiblemente será inferior.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base; el benchmark de la model card corresponde al modelo sin cuantizar.
- El tamaño del contexto no se publica, lo que impide dimensionar la caché KV y evaluar tareas de documento largo.
- Existe una discrepancia entre 4,33B (metadatos) y 4,66B (model card); conviene verificar en el repositorio base antes de planificar memoria.
- Riesgo de alucinación inherente a modelos de 4B; para código y matemáticas se observa una caída en gsm8k respecto a Qwen3.5-4B (-0,065).
- La plantilla acepta contenido de imagen y vídeo, pero la cuantización no declara capacidades visuales efectivas; no debe asumirse soporte multimodal.
- Licencia Apache 2.0 permite uso comercial con atribución y aviso de licencia; no se documentan restricciones adicionales de datos de entrenamiento.
- No se publican datos de latencia, throughput, ni resultados de seguridad o evaluación de sesgos.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Variante K-quants: https://huggingface.co/ggufvault/Qwen3.8-4B-Distill-GGUF
- Modelo original de la línea: https://huggingface.co/Qwen/Qwen3.5-4B
- Autores de la cuantización: https://huggingface.co/ggufvault
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
