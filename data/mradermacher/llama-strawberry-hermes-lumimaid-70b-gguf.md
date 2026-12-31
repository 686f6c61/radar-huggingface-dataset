# mradermacher/Llama-Strawberry-Hermes-Lumimaid-70B-GGUF

## Resumen

Llama-Strawberry-Hermes-Lumimaid-70B-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base Llama-Strawberry-Hermes-Lumimaid-70B, publicado por el usuario mradermacher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión estática a GGUF pensada para facilitar la inferencia local con herramientas como llama.cpp, Ollama o LM Studio.

El modelo original, alojado bajo el usuario mrcuddle, combina en su nombre referencias a la familia Llama, a técnicas de razonamiento tipo "Strawberry" (asociadas habitualmente a cadenas de razonamiento extendidas) y a los datasets de ajuste fino Hermes y Lumimaid. Con 70.553.706.560 parámetros (~70,5 mil millones), se sitúa en la categoría de modelos densos de gran tamaño, adecuados para tareas conversacionales y de razonamiento complejo.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas listas para usar de un modelo de 70B, lo que reduce drásticamente los requisitos de memoria frente a los pesos en precisión completa y permite su despliegue en hardware de consumo de gama alta o en servidores con una o dos GPU profesionales. La información disponible sobre el modelo original es muy limitada: no se especifican licencia, idiomas, arquitectura detallada ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Llama, según el nombre) |
| Parametros totales | 70.553.706.560 (~70,5B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo original en la documentación proporcionada. Por el nombre y el tamaño (70,5B parámetros), se trata presumiblemente de un transformer denso de la familia Llama, pero no se confirma en la model card. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

La model card del repositorio GGUF es mínima: únicamente indica que se trata de cuantizaciones estáticas del modelo `mrcuddle/Llama-Strawberry-Hermes-Lumimaid-70B`, generadas con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. No se documentan innovaciones técnicas, métodos de decodificación especulativa ni detalles de atención.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento multi-paso, inferido del nombre "Strawberry" (asociado a cadenas de razonamiento extendidas), aunque no se documenta explícitamente.
- Ajuste fino orientado a instrucciones y diálogo, según las referencias a Hermes y Lumimaid en el nombre.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión, audio o modo thinking explícito: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en local mediante llama.cpp u Ollama usando las cuantizaciones Q4_K_M o Q5_K_M, ofreciendo diálogo multi-turno sin depender de APIs externas.
- Razonamiento complejo en entornos aislados: la referencia "Strawberry" sugiere capacidad para tareas de razonamiento encadenado; útil en entornos con requisitos de privacidad donde no se pueden enviar datos a la nube.
- Prototipado de agentes conversacionales: la etiqueta `endpoints_compatible` facilita su integración en servidores compatibles con la API de OpenAI (por ejemplo, vLLM o llama.cpp server) para probar flujos de agente.
- Evaluación comparativa de cuantizaciones: al ofrecer 12 variantes (desde Q2_K hasta x-f16), permite medir el impacto de la cuantización en calidad y velocidad sobre un mismo modelo base.
- Generación de texto en servidores con GPU única: la versión Q4_K_M (~40 GB de repo completo, pesos individuales menores) puede caber en una A100 80GB o en dos RTX 4090, permitiendo despliegues de un solo nodo.
- Investigación sobre ajuste fino conversacional: al estar basado en datasets Hermes/Lumimaid, puede servir como punto de partida para estudiar el efecto de dichos datasets en modelos de 70B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización):
  - Q2_K: ~25-28 GB
  - Q3_K_M: ~32-35 GB
  - Q4_K_M: ~40-42 GB
  - Q5_K_M: ~48-50 GB
  - Q6_K: ~55-58 GB
  - Q8_0: ~72-75 GB
  - x-f16: ~140 GB
- GPU recomendadas: A100 80GB, H100 80GB o 2x RTX 4090 (24GB cada una) para cuantizaciones Q4/Q5; para Q8_0 se requiere una A100/H100 80GB o dos GPU de 48GB.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU (2x RTX 4090 o 2x RTX 3090) con cuantizaciones Q4_K_M o inferiores; no cabe en una única GPU de consumo de 24GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), llama-cpp-python.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama-Strawberry-Hermes-Lumimaid-70B-GGUF | ~70,5B | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.1 70B Instruct | 70B | 128K | Llama 3.1 Community | safetensors, GGUF | Hugging Face / Meta |
| Qwen2.5 72B Instruct | 72B | 128K | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Hugging Face / Alibaba |
| Mistral Large 2 | 123B | 128K | Mistral Research / comercial | safetensors | Mistral AI |

No se dispone de datos de rendimiento del modelo para comparar benchmarks con estas alternativas.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe verificarse en el repositorio del modelo base (`mrcuddle/Llama-Strawberry-Hermes-Lumimaid-70B`).
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- No se especifica la longitud de contexto, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- El modelo es una cuantización de terceros: la calidad puede degradarse respecto al modelo original, especialmente en cuantizaciones bajas (Q2_K, Q3_K).
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-31) es anómala y podría reflejar un error de metadatos.
- Al estar basado en ajustes finos conversacionales (Hermes, Lumimaid), puede presentar sesgos heredados de dichos datasets y de la familia Llama.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama-Strawberry-Hermes-Lumimaid-70B-GGUF
- Modelo base: https://huggingface.co/mrcuddle/Llama-Strawberry-Hermes-Lumimaid-70B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
