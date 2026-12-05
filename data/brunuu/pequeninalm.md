# brunuu/PequeninaLM

## Resumen

PequeninaLM es un modelo de lenguaje causal de tipo Llama con 51.786.240 parámetros (aproximadamente 52M), entrenado desde cero exclusivamente en portugués de Portugal (PT-PT) por el desarrollador independiente brunuu. Se distribuye bajo licencia MIT y su objetivo es servir como modelo ligero y educativo que pueda ejecutarse en portátiles sin GPU dedicada, además de permitir reproducir el ciclo completo de entrenamiento en una sola sesión de GPU alquilada.

El modelo parte de una arquitectura transformer tipo Llama con atención GQA, activación SwiGLU y embeddings posicionales RoPE, con un vocabulario de 32.000 tokens BPE byte-level y una ventana de contexto de 1.024 tokens. Se ha preentrenado con 275 millones de tokens procedentes de Wikipedia en portugués (filtrada y convertida a PT-PT), leídos en 8 épocas, y posteriormente se ha ajustado con supervisión (SFT) sobre 80.000 conversaciones en formato ChatML.

Su relevancia actual reside en el nicho de los modelos ultraligeros para edge y on-device: el repositorio ocupa 0,4 GB, se ofrece en safetensors y ONNX, es compatible con transformers.js y puede desplegarse con text-generation-inference. No obstante, su tamaño limita severamente el razonamiento factual y aritmético, como el propio autor documenta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (GQA, SwiGLU, RoPE) |
| Parametros totales | 51.786.240 (aproximadamente 51,8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (se distribuye en bf16; el repo incluye ONNX) |
| Idiomas soportados | Portugues de Portugal (pt-PT) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

PequeninaLM es un transformer decoder-only con arquitectura Llama: atención con query grouping (GQA), capa feed-forward con activación SwiGLU y codificación posicional rotatoria (RoPE). El vocabulario es de 32.000 tokens con tokenizador BPE byte-level, y el formato conversacional es ChatML, con delimitadores `<|im_start|>` e `<|im_end|>`.

El preentrenamiento se realizó desde cero sobre 275 millones de tokens de Wikipedia en portugués, tras un filtrado y una conversión a PT-PT, con 8 pasadas sobre el corpus (2h27 en una A100). Posteriormente se aplicó un ajuste supervisado (SFT) sobre 80.000 conversaciones escritas desde cero en portugués europeo (34 minutos en una RX 7800 XT). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en portugués de Portugal, con registro y variante léxica PT-PT.
- Mantenimiento de contexto conversacional multi-turno dentro de la ventana de 1.024 tokens (recuerda nombres y datos aportados por el usuario).
- Respuestas a preguntas simples de cultura general y geografía (por ejemplo, capitales).
- Formato ChatML con plantilla de chat integrada en el tokenizador.
- Capacidad de autopresentación e identificación como modelo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado: solo portugués (pt).

## Casos de uso

- Chatbot educativo de portugués europeo: el modelo puede mantener conversaciones sencillas multi-turno dentro de sus 1.024 tokens de contexto, útil para demostraciones didácticas sobre cómo funciona un LLM por dentro.
- Inferencia en dispositivo sin GPU: al ocupar 0,4 GB en safetensors y estar disponible en ONNX, puede ejecutarse en portátiles o navegador mediante transformers.js para prototipos de asistentes locales.
- Generación de texto en portugués de Portugal para tareas de relleno o completado breve: adecuado para completar frases o párrafos cortos en aplicaciones de bajo consumo.
- Fines docentes y de investigación: permite reproducir el ciclo completo de preentrenamiento y SFT en una sola sesión de GPU, sirviendo como banco de pruebas de tokenizadores, plantillas ChatML y pipelines de Hugging Face.
- Pruebas de integración en pipelines de text-generation-inference: el modelo es compatible con endpoints, lo que permite validar infraestructura de despliegue con un modelo pequeño antes de escalar a modelos mayores.
- Asistente conversacional de dominio acotado: con ajuste adicional (fine-tuning) sobre un corpus específico, puede adaptarse a tareas de atención al cliente muy simples en PT-PT donde no se requiera precisión factual.

## Benchmarks y rendimiento

La model card referencia tres gráficas de benchmark (benchmark PT-PT de AMALIA, P3B3 y PiQA) pero no incluye los valores numéricos en texto. Los datos de otros modelos citados provienen del informe técnico de AMALIA (arXiv:2603.26511) y del artículo de P3B3 (arXiv:2606.16753).

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (51,8M de parámetros); en torno a 0,2-0,5 GB con cuantización de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el SFT se realizó en una RX 7800 XT y el preentrenamiento en una A100, pero la inferencia no requiere hardware dedicado.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, text-generation-inference (endpoints compatibles) y llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks en la información proporcionada para establecer una comparativa cuantitativa. A continuación se comparan características estructurales con alternativas de tamaño similar o propósito equivalente, indicando "no disponible" donde no hay datos.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| PequeninaLM | 51,8M | 1.024 | MIT | pt-PT | safetensors, ONNX |
| Modelos tipo TinyLlama | aproximadamente 1,1B | 2.048 | Apache 2.0 | multilingue | safetensors, GGUF |
| Modelos tipo Qwen2.5-0.5B | aproximadamente 0,5B | 32.768 | Apache 2.0 | multilingue | safetensors, GGUF |
| Modelos PT-PT de AMALIA | no disponible | no disponible | no disponible | pt-PT | no disponible |

Los modelos de la comparativa se citan como referencia de categoría; los datos concretos de cada uno no forman parte de la información proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Razonamiento factual y aritmético muy limitado: la propia model card muestra errores en operaciones simples (por ejemplo, 7 × 8).
- Riesgo elevado de alucinación en preguntas de conocimiento general, especialmente fuera del dominio de Wikipedia.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Entrenado únicamente en portugués de Portugal; no se garantiza un comportamiento correcto en otras variantes del portugués ni en otros idiomas.
- Sesgos potenciales heredados del corpus de Wikipedia y de las conversaciones de SFT, no documentados en detalle.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para producción.
- No dispone de mecanismos documentados de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines que requieran esas capacidades.
- El tamaño del repositorio (0,4 GB) y el número de descargas (177) indican un modelo de nicho con validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brunuu/PequeninaLM
- Repositorio GitHub: https://github.com/brunu97/PequeninaLM
- Benchmark PT-PT de AMALIA (dataset): https://huggingface.co/datasets/amalia-llm/pt_text_completion
- Informe técnico de AMALIA (arXiv): https://arxiv.org/abs/2603.26511
- Benchmark P3B3 (GitHub): https://github.com/AMALIA-LLM/p3b3-benchmark
- Artículo de P3B3 (arXiv): https://arxiv.org/abs/2606.16753
- Dataset PiQA traducido a PT (AMALIA): https://huggingface.co/datasets/amalia-llm/piqa-mt-pt
