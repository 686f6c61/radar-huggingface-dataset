# mradermacher/ablation-149-finalsft-shisa-v2-llama-3.3-70b-GGUF

## Resumen

Este repositorio contiene las cuantizaciones GGUF estáticas del modelo `shisa-ai/ablation-149-finalsft-shisa-v2-llama-3.3-70b`, un ajuste fino de tipo ablation y SFT final sobre Llama 3.3 70B desarrollado por Shisa AI. El modelo base subyacente es Llama 3.3 70B, un transformer denso de 70.553.706.560 parámetros (aproximadamente 70,6 mil millones), orientado a generación de texto conversacional en inglés.

El trabajo de cuantización lo realiza mradermacher, un conocido publicador de cuantizaciones GGUF en el ecosistema Hugging Face. El repositorio ofrece 11 variantes GGUF desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite ejecutar un modelo de 70B en hardware con VRAM limitada o en configuraciones de CPU+GPU mediante llama.cpp y herramientas compatibles.

La relevancia de esta ficha radica en que el modelo original es un checkpoint experimental de investigación (etiquetado como "ablation-149-finalsft"), no un modelo de producción. Su disponibilidad en GGUF facilita la evaluación local, pero debe tratarse con cautela: no hay información pública sobre licencia, benchmarks ni detalles de entrenamiento en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3 70B) |
| Parametros totales | 70.553.706.560 (~70,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.3 70B, un transformer denso autorregresivo con atención por grupos (GQA) y tokenizador BPE. El checkpoint `ablation-149-finalsft-shisa-v2-llama-3.3-70b` es un ajuste fino de Shisa AI sobre ese base, aparentemente parte de una serie de experimentos de ablation (el nombre incluye "ablation-149" y "finalsft"), lo que sugiere un proceso de SFT (supervised fine-tuning) final tras varias iteraciones experimentales.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Las cuantizaciones GGUF de mradermacher son estáticas (no se ofrecen variantes con imatrix/weighted en el momento de la publicación, según indica la propia model card).

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones derivadas del ajuste SFT sobre Llama 3.3 70B.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación local de checkpoints de investigación: investigadores que quieran comparar el efecto de ablaciones concretas sobre Llama 3.3 70B pueden descargar las cuantizaciones Q4_K_M o Q5_K_M y ejecutarlas en llama.cpp sin necesidad de infraestructura de servidor completa.
- Experimentación en hardware de consumo con cuantizaciones agresivas: las variantes Q2_K (26,5 GB) y Q3_K_S (31,0 GB) permiten probar el modelo en GPUs de 24-32 GB de VRAM o en configuraciones híbridas CPU+GPU, útil para prototipado rápido.
- Generación de texto conversacional en inglés para pruebas de calidad: el modelo puede emplearse en pipelines de evaluación interna de chatbots o asistentes en inglés, siempre que se asuma que es un checkpoint experimental sin garantías de producción.
- Benchmarking de cuantizaciones: el repositorio ofrece 11 variantes que permiten medir el impacto de la cuantización en perplejidad y calidad de generación sobre un mismo modelo base, un caso de uso típico para quienes estudian el trade-off calidad/tamaño en GGUF.
- Integración en flujos con llama.cpp u Ollama: al ser GGUF, el modelo puede cargarse en servidores locales compatibles con la API de OpenAI, útil para pruebas de integración de aplicaciones conversacionales en entornos aislados.
- Investigación sobre ajuste fino y ablation: el nombre del checkpoint sugiere que forma parte de una serie de experimentos; puede servir como referencia para estudiar cómo distintas estrategias de SFT afectan al comportamiento del modelo frente al Llama 3.3 70B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~26,5 GB de pesos; con overhead de contexto, ~28-30 GB.
  - Q3_K_S: ~31,0 GB; ~33-35 GB con contexto.
  - Q4_K_S / Q4_K_M: ~40,4-42,6 GB; ~44-46 GB con contexto.
  - Q5_K_M: ~50,0 GB; ~52-54 GB con contexto.
  - Q6_K: ~58,0 GB; ~60-62 GB con contexto.
  - Q8_0: ~75,1 GB; ~78-80 GB con contexto.
- GPU recomendadas: para Q4_K_M o superiores, GPUs de 48 GB o más (A6000, L40S, A100 80GB, H100). Para Q2_K/Q3_K_S, GPUs de 24-32 GB (RTX 3090/4090 con offload parcial, o A5000/A6000).
- Cabe en consumer GPU: solo en configuraciones híbridas CPU+GPU con cuantizaciones Q2_K/Q3_K_S; en una RTX 4090 de 24 GB no cabe completo ni siquiera en Q2_K sin offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no son compatibles directamente con GGUF (requieren safetensors).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ablation-149-finalsft-shisa-v2-llama-3.3-70b (GGUF) | ~70,6B | no disponible | no disponible | no disponible | Hugging Face (mradermacher) |
| Llama 3.3 70B Instruct (Meta) | ~70,6B | 128K (según documentación oficial de Meta) | benchmarks públicos de Meta | Llama 3.3 Community License | Hugging Face, ampliamente disponible |
| Qwen2.5 72B Instruct | ~72B | 128K | benchmarks públicos | Qwen License | Hugging Face |
| Mistral Large 2 (123B) | ~123B | 128K | benchmarks públicos | Mistral Research License | Hugging Face |

Nota: los datos de los modelos comparables provienen de conocimiento general; no se han verificado contra la información proporcionada en esta búsqueda. El modelo de esta ficha no tiene benchmarks ni licencia documentados en los metadatos, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Checkpoint experimental: el nombre "ablation-149-finalsft" indica que es un modelo de investigación, no un modelo de producción; no hay garantías de calidad ni de estabilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Al derivar de Llama 3.3 70B, es probable que herede la Llama 3.3 Community License, pero esto no está documentado en el repositorio.
- Solo inglés: los metadatos indican `language: en`; no hay evidencia de soporte multilingüe.
- Sin benchmarks: no hay datos públicos de rendimiento en MMLU, HumanEval, GSM8K ni similares para este checkpoint concreto.
- Riesgo de alucinación: inherente a los modelos de 70B ajustados con SFT sin datos de RLHF/DPO documentados; no hay información sobre mitigaciones.
- Sesgos: no documentados; al derivar de Llama 3.3 70B, es probable que herede sesgos del modelo base, pero no se han caracterizado.
- Cuantizaciones estáticas sin imatrix: la model card indica que no hay variantes weighted/imatrix disponibles, lo que puede implicar mayor pérdida de calidad en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas con imatrix.
- Tamaño del repo: 481,3 GB, lo que requiere espacio de almacenamiento considerable si se descargan todas las variantes.
- Sin soporte documentado de tool calling ni agentes: no se puede asumir que el modelo funcione bien en flujos agénticos sin validación previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ablation-149-finalsft-shisa-v2-llama-3.3-70b-GGUF
- Modelo base: https://huggingface.co/shisa-ai/ablation-149-finalsft-shisa-v2-llama-3.3-70b
- Página de descarga de mradermacher: https://hf.tst.eu/model#ablation-149-finalsft-shisa-v2-llama-3.3-70b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
