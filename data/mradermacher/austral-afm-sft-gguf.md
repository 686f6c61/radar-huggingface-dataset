# mradermacher/Austral-AFM-SFT-GGUF

## Resumen

Austral-AFM-SFT-GGUF es la versión cuantizada en formato GGUF del modelo Austral-AFM-SFT, publicado por el usuario mradermacher, conocido por distribuir cuantizaciones de modelos open source para su uso con llama.cpp y herramientas compatibles. El modelo original, Austral-AFM-SFT, ha sido desarrollado por Delta-Vector y se presenta como un modelo conversacional de aproximadamente 4.619 millones de parámetros (4,6B), lo que lo sitúa en la gama media de modelos densos utilizables en hardware de consumo.

Esta ficha se centra en la versión GGUF, que es la que está disponible públicamente en el repositorio indicado. La cuantización permite ejecutar el modelo en GPUs de consumo con requisitos de VRAM moderados, desde aproximadamente 2 GB en Q2_K hasta 9,3 GB en f16. El repositorio ofrece un conjunto completo de cuantizaciones estáticas (Q2_K a Q8_0, además de IQ4_XS y f16) y remite a una variante con imatrix para cuantizaciones ponderadas de mayor calidad.

La relevancia de esta ficha radica en que facilita la evaluación rápida del modelo para desarrolladores que necesitan desplegar un modelo conversacional de 4,6B parámetros en entornos con recursos limitados. No obstante, la información pública disponible sobre el modelo base es escasa: no se detallan la arquitectura interna, la longitud de contexto, el dataset de entrenamiento ni los resultados de benchmarks, por lo que muchos apartados de esta ficha deben indicar "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer denso, inferido por el formato de pesos y el tamaño) |
| Parámetros totales | 4.619.189.760 (4,6B) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes imatrix en repositorio separado) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en transformers/safetensors |
| Tamaño del repositorio | 41,8 GB (incluye todas las cuantizaciones) |
| Modelo base | Delta-Vector/Austral-AFM-SFT |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Austral-AFM-SFT. Por el número de parámetros (4,6B) y el formato de pesos (transformers/safetensors en el modelo original, GGUF en esta versión), se trata presumiblemente de un transformer denso de tipo decoder-only, pero no se confirma en la información proporcionada. Tampoco se detallan innovaciones técnicas como atención lineal, decodificación especulativa o arquitecturas híbridas.

En cuanto al entrenamiento, la model card no especifica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "SFT" en el nombre sugiere que el modelo ha pasado por una fase de fine-tuning supervisado (supervised fine-tuning), pero no se aportan detalles sobre los datos utilizados ni sobre el proceso. La única información disponible sobre el proceso de cuantización es que se han generado cuantizaciones estáticas (quantize_version 2) con tensores cuantizados en la salida, y que existe una variante con imatrix para cuantizaciones ponderadas de mayor calidad.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y orientado a diálogo multi-turno.
- Idiomas: soporte limitado al inglés según la model card; no se declaran capacidades multilingües.
- Razonamiento y código: no se documentan capacidades específicas de razonamiento, matemáticas o generación de código en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta "endpoints_compatible", lo que indica que puede desplegarse en infraestructuras de inferencia compatibles con Hugging Face Endpoints.

## Casos de uso

- Asistentes conversacionales ligeros en local: con cuantizaciones Q4_K_M (3,0 GB) o Q5_K_M (3,4 GB), el modelo puede ejecutarse en GPUs de consumo como una RTX 3060 de 12 GB o incluso en equipos con 8 GB de VRAM, ofreciendo un asistente de chat en inglés para uso personal o prototipado.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (2,0 GB) permite ejecutar el modelo en hardware muy modesto, útil para pruebas de concepto o entornos embebidos donde el espacio es crítico.
- Prototipado rápido de aplicaciones de chat: al estar en formato GGUF, se integra fácilmente con llama.cpp, Ollama o servidores compatibles, lo que acelera la validación de ideas antes de invertir en modelos mayores.
- Generación de texto en inglés para tareas generales: el modelo puede emplearse para redacción, resumen o reescritura de textos en inglés en aplicaciones donde no se requiera un rendimiento de vanguardia.
- Evaluación comparativa de modelos pequeños: sirve como referencia en pruebas internas para comparar calidad frente a otros modelos de 4-5B parámetros en tareas conversacionales.
- Inferencia en CPU: las cuantizaciones más pequeñas (Q2_K, Q3_K_S) permiten ejecución en CPU con llama.cpp, útil para entornos sin GPU dedicada o para pruebas de integración en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~2,0 GB
  - Q3_K_S: ~2,2 GB
  - Q3_K_M: ~2,5 GB
  - IQ4_XS: ~2,7 GB
  - Q3_K_L: ~2,7 GB
  - Q4_K_S: ~2,8 GB
  - Q4_K_M: ~3,0 GB
  - Q5_K_S: ~3,3 GB
  - Q5_K_M: ~3,4 GB
  - Q6_K: ~3,9 GB
  - Q8_0: ~5,0 GB
  - f16: ~9,3 GB
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) son suficientes. Para f16, se recomienda una GPU con al menos 12 GB de VRAM (RTX 4070 Ti, RTX 4080) o una A100/H100 si se busca máximo throughput.
- ¿Cabe en GPU de consumo? Sí, todas las cuantizaciones hasta Q8_0 caben en GPUs de consumo con 8 GB o más de VRAM; f16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (p. ej., llama-cpp-python, text-generation-webui). No se recomienda vLLM ni TGI para GGUF, ya que estos priorizan pesos en safetensors.
- Latencia y throughput estimados: no disponibles. Dependen en gran medida del hardware y del backend; en una RTX 3060 con Q4_K_M se puede esperar una generación interactiva, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Austral-AFM-SFT (GGUF) | 4,6B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Llama 3.2 3B Instruct | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (Meta) |
| Qwen2.5 3B Instruct | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face (Alibaba) |
| Phi-3.5-mini Instruct | 3,8B | 128K | MIT | safetensors, GGUF | Hugging Face (Microsoft) |

La comparativa se ofrece a título orientativo, ya que no se dispone de datos de benchmarks del modelo Austral que permitan una comparación cuantitativa. Los modelos alternativos citados cuentan con documentación pública extensa, licencias claras y comunidades activas, mientras que Austral-AFM-SFT carece de información pública sobre contexto, licencia y rendimiento, lo que dificulta su adopción en producción frente a estas alternativas.

## Limitaciones y advertencias

- Información pública muy limitada: no se documentan arquitectura, contexto, dataset de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Licencia no disponible: no se especifica la licencia del modelo base ni de la cuantización, por lo que no se puede confirmar si el uso comercial está permitido. Se recomienda contactar con el autor del modelo base (Delta-Vector) antes de usarlo en producción.
- Idioma: solo se declara soporte para inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Sesgos: no se documentan evaluaciones de sesgo ni mitigaciones aplicadas.
- Contexto desconocido: se desconoce la longitud máxima de contexto, lo que limita el diseño de aplicaciones que requieran ventanas largas.
- Madurez: el repositorio tiene pocas descargas (100) y ningún "like", lo que sugiere una adopción muy limitada y poca validación por parte de la comunidad.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Austral-AFM-SFT-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Austral-AFM-SFT
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Austral-AFM-SFT-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Austral-AFM-SFT-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
