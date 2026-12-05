# mradermacher/PhoneAgent-1.7B-i1-GGUF

## Resumen

PhoneAgent-1.7B-i1-GGUF es una cuantizacion en formato GGUF del modelo PhoneAgent-1.7B, publicada por el usuario mradermacher bajo su coleccion de quants "i1" (imatrix/weighted). El modelo base, alojado en alexc09/PhoneAgent-1.7B, esta orientado por su nombre a tareas de agentes conversacionales telefonicos, aunque la model card original no esta incluida en la informacion disponible y no permite confirmar detalles de entrenamiento o capacidades.

El repositorio contiene unicamente los pesos cuantizados en multiples variantes (desde IQ1_S hasta Q6_K), generados con el pipeline de cuantizacion de llama.cpp a partir de los pesos en precision original del modelo base. La metadata extraida indica `convert_type: hf`, `output_tensor_quantised: 1` y `quantize_version: 2`, lo que confirma un proceso de conversion desde safetensors a GGUF con cuantizacion de tensores de salida.

No se dispone de informacion sobre licencia, idiomas, pipeline ni benchmarks. El dato de parametros reportado en la metadata de Hugging Face (899.013) es inconsistente con el nombre del modelo (1.7B) y probablemente corresponde a un recuento parcial o erroneo; se debe tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el pipeline GGUF) |
| Parametros totales | 1.7B segun el nombre del modelo; la metadata de HF reporta 899.013 (dato inconsistente) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (multiples ficheros por variante de cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base PhoneAgent-1.7B. Por el nombre y el proceso de conversion (`convert_type: hf`), se trata de un transformer decoder-only convertido desde pesos Hugging Face a GGUF mediante llama.cpp. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas.

El proceso de cuantizacion aplicado por mradermacher utiliza tecnicas de imatrix (importance matrix) y cuantizacion ponderada, que mejoran la calidad de las variantes de baja precision (IQ1, IQ2, IQ3) respecto a la cuantizacion uniforme tradicional. La metadata indica `output_tensor_quantised: 1`, lo que implica que los tensores de salida tambien se cuantizan, algo relevante para el tamano final de los ficheros.

## Capacidades

- No se dispone de informacion verificada sobre las capacidades del modelo base.
- Por el nombre (PhoneAgent) se infiere una orientacion a agentes conversacionales telefonicos, pero no hay confirmacion en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 permiten ejecutar un modelo de 1.7B en CPU o GPUs de gama baja con pocos GB de VRAM, util para prototipos de agentes conversacionales.
- Pruebas de concepto de agentes telefonicos: el nombre del modelo sugiere su uso en flujos de atencion telefonica automatizada, aunque sin model card no se puede garantizar su idoneidad.
- Inferencia en local con llama.cpp u Ollama: al estar en GGUF, se integra directamente en estas herramientas para experimentacion offline.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes, lo que permite medir el impacto de la precision en la calidad de salida para un mismo modelo base.
- Fine-tuning posterior sobre el modelo base: los pesos originales en safetensors (alexc09/PhoneAgent-1.7B) son el punto de partida recomendado, no las variantes GGUF.
- Educacion y experimentacion: modelo pequeno adecuado para aprender a desplegar LLMs cuantizados en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (1.7B parametros):
  - IQ1_S/IQ2: aproximadamente 0.5-0.8 GB
  - Q3_K: aproximadamente 0.9-1.1 GB
  - Q4_K_M: aproximadamente 1.1-1.3 GB
  - Q5_K_M: aproximadamente 1.3-1.5 GB
  - Q6_K: aproximadamente 1.5-1.7 GB
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluso integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; en CPU se esperan decenas de tokens por segundo para este tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PhoneAgent-1.7B-i1-GGUF | 1.7B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct-GGUF | 1.5B | 32K | Apache 2.0 | GGUF | Hugging Face |
| Llama-3.2-1B-Instruct-GGUF | 1.2B | 128K | Llama 3.2 Community | GGUF | Hugging Face |
| SmolLM2-1.7B-Instruct-GGUF | 1.7B | 8K | Apache 2.0 | GGUF | Hugging Face |

La comparativa se ofrece a titulo orientativo por tamano; no hay datos de rendimiento del modelo PhoneAgent que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no se puede verificar licencia, idiomas, contexto ni capacidades reales.
- El dato de parametros de la metadata de HF (899.013) es inconsistente con el nombre (1.7B); posible error de recuento o de publicacion.
- Riesgo elevado de alucinacion en modelos pequenos (1.7B) sin informacion sobre el entrenamiento.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- No se puede confirmar el uso comercial: la licencia del modelo base no esta disponible.
- El modelo base tiene 0 descargas y 0 likes, lo que sugiere escasa validacion por la comunidad.
- Fecha de creacion futura (2026-12-05) en la metadata, posiblemente erronea o indicativa de un repositorio de prueba.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhoneAgent-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-1.7B
