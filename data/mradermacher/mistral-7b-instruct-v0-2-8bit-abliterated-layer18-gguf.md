# mradermacher/Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas de `grimjim/Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18`, un modelo derivado de Mistral-7B-Instruct-v0.2 de Mistral AI que ha sido sometido a un proceso de "abliteration" (eliminación selectiva de la dirección de rechazo en los pesos) y posteriormente cuantizado a 8 bits antes de generar las versiones GGUF. El modelo base tiene 7.241.732.096 parámetros (aproximadamente 7,24 mil millones) y está orientado a conversación en inglés.

La relevancia de este repositorio es práctica: ofrece el modelo en múltiples niveles de cuantización (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB) para su uso con llama.cpp y derivados, permitiendo ejecutar un modelo de 7B en GPUs de consumo. El autor de las cuantizaciones es mradermacher, que publica versiones estáticas sin imatrix de modelos populares.

Se trata de un modelo derivado con fines de investigación sobre alineación y censura, no de un modelo oficial de Mistral AI. La licencia declarada es Apache 2.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-Instruct-v0.2; detalles de capas y atención no disponibles en la información proporcionada) |
| Parámetros totales | 7.241.732.096 (aproximadamente 7,24B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q2_K (2,8 GB), Q3_K_S (3,3 GB), Q3_K_M (3,6 GB), Q3_K_L (3,9 GB), IQ4_XS (4,0 GB), Q4_K_S (4,2 GB), Q4_K_M (4,5 GB), Q5_K_S (5,1 GB), Q5_K_M (5,2 GB), Q6_K (6,0 GB), Q8_0 (7,8 GB), f16 (14,6 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible el modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.2, un transformer decoder-only denso de 7,24B parámetros desarrollado por Mistral AI, ajustado para instrucciones. Sobre esa base, el autor `grimjim` aplicó un proceso de abliteration a nivel de la capa 18 (según el nombre del modelo) y una cuantización a 8 bits, generando `Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18`. La abliteration consiste en identificar la dirección en el espacio de activaciones que media en los comportamientos de rechazo y proyectarla fuera de los pesos, reduciendo la tendencia del modelo a negarse a responder ciertas peticiones.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original de Mistral-7B-Instruct-v0.2, el número de tokens, ni sobre el procedimiento exacto de abliteration (método de cálculo de la dirección, capas intervenidas más allá de la 18, o si hubo ajuste posterior). Tampoco se documenta si el proceso de cuantización a 8 bits previo a la generación de GGUF fue GPTQ, AWQ u otro método. Las cuantizaciones GGUF de este repositorio son estáticas (sin imatrix), según indica el autor.

## Capacidades

- Generación de texto conversacional en inglés, con formato de instrucciones heredado de Mistral-7B-Instruct-v0.2.
- Razonamiento y respuesta a preguntas de propósito general.
- Generación de código y matemáticas básicas (capacidades heredadas del modelo base; no se documentan métricas específicas).
- Comportamiento de rechazo reducido en comparación con el modelo alineado original, debido a la abliteration.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información proporcionada.
- No se documentan capacidades multimodales (visión, audio) ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al inglés según los metadatos del repositorio.

## Casos de uso

- Investigación sobre alineación y censura en LLM: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas, comparándolo con Mistral-7B-Instruct-v0.2 original en un entorno controlado.
- Evaluación de cuantizaciones GGUF: el repositorio ofrece 12 niveles de cuantización del mismo modelo, lo que permite medir el impacto de Q2_K frente a Q8_0 en perplejidad y calidad de generación en una GPU de consumo.
- Despliegue local en estaciones de trabajo: con Q4_K_M (4,5 GB) el modelo cabe en GPUs de 8 GB de VRAM y se ejecuta con llama.cpp u Ollama para prototipos de chat en inglés.
- Generación de texto creativo sin filtros comerciales: para proyectos de escritura donde se requiere menor tasa de rechazo, usando Q5_K_M o Q6_K para preservar calidad.
- Pruebas de seguridad y red teaming: servir el modelo con llama.cpp server para generar respuestas a prompts adversarios y analizar los límites de la abliteration.
- Integración en pipelines de evaluación comparativa: usar el modelo como baseline "sin alinear" frente a modelos alineados en benchmarks de toxicidad y rechazo, con la ventaja de que el formato GGUF simplifica la ejecución reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K aproximadamente 2,8 GB; Q4_K_M aproximadamente 4,5 GB; Q8_0 aproximadamente 7,8 GB; f16 aproximadamente 14,6 GB. Añadir entre 1 y 2 GB para la caché KV según longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q5_K_M/Q6_K con contexto moderado; RTX 4090 24 GB para Q8_0 o f16 con contexto largo; A100/H100 solo si se necesita alto throughput por lotes.
- Cabe en GPU de consumo: sí, desde Q2_K (2,8 GB) en GPUs de 4 GB, hasta Q8_0 (7,8 GB) en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF (koboldcpp, llamafile). El modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18-GGUF (este) | 7,24B | No disponible | Apache 2.0 | GGUF (12 cuantizaciones) | Derivado abliterated, solo inglés, cuantizaciones estáticas |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32K (según documentación de Mistral AI; no verificado en esta ficha) | Apache 2.0 | safetensors, GGUF (terceros) | Modelo oficial alineado, multilingüe |
| grimjim/Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18 | 7,24B | No disponible | Apache 2.0 | safetensors | Modelo base del que derivan estas cuantizaciones |
| Modelos 7B abliterated de terceros (p. ej. variantes de Llama-3-8B abliterated) | 7-8B | Variable | Variable | GGUF | Alternativas de la misma categoría; datos concretos no disponibles en esta búsqueda |

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no elimina los sesgos del modelo original; puede aumentar la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinación presente, como en cualquier modelo de 7B; no hay datos de benchmarks que cuantifiquen su fiabilidad.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Mistral-7B-Instruct-v0.2 y la abliteration puede afectar a la calidad y a la seguridad en producción; se recomienda evaluación propia antes de desplegarlo.
- Las cuantizaciones son estáticas (sin imatrix), por lo que los niveles bajos (Q2_K, Q3_K_S) pueden degradar la calidad más que cuantizaciones con imatrix.
- El modelo base intermedio está cuantizado a 8 bits antes de generar los GGUF, lo que introduce una pérdida adicional de precisión respecto al modelo original en f16.
- No hay información sobre la longitud de contexto efectiva tras la abliteration ni sobre posibles artefactos introducidos en la capa 18.
- El repositorio tiene pocas descargas (280) y 0 likes; no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18-GGUF
- Modelo base: https://huggingface.co/grimjim/Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18
- Página de descargas del autor: https://hf.tst.eu/model#Mistral-7B-Instruct-v0.2-8bit-abliterated-layer18-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
