# mradermacher/Arabic-llama3-GGUF

## Resumen

Arabic-llama3-GGUF es la versión cuantizada en formato GGUF del modelo HeshamHaroon/Arabic-llama3, publicada por mradermacher. Se trata de un ajuste fino (SFT) del modelo Llama 3 de 8.000 millones de parámetros orientado a instrucciones en árabe, entrenado sobre el dataset Yasbok/Alpaca_arabic_instruct. El modelo base conserva la arquitectura transformer densa de Llama 3, con 8.030.261.248 parámetros totales según los pesos en safetensors del modelo original.

La relevancia de esta ficha reside en que el repositorio no contiene los pesos originales, sino una colección de cuantizaciones estáticas en GGUF (desde Q2_K hasta f16) que permiten ejecutar el modelo en hardware modesto mediante llama.cpp y herramientas compatibles. El modelo está pensado para generación de texto e instrucciones en árabe e inglés, y su licencia Apache 2.0 facilita el uso comercial.

El autor de la cuantización, mradermacher, es un conocido publicador de cuantizaciones GGUF para la comunidad open source. El repositorio ocupa 71,8 GB e incluye tanto cuantizaciones estáticas como una variante separada con cuantización ponderada/imatrix (Arabic-llama3-i1-GGUF). La ficha se centra en la versión GGUF aquí descrita, dado que el modelo base no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Llama 3, ajuste fino SFT) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino supervisado (SFT) de Llama 3 de 8.000 millones de parámetros, realizado con las librerías Unsloth y TRL según las etiquetas de la model card. El entrenamiento se llevó a cabo sobre el dataset Yasbok/Alpaca_arabic_instruct, un conjunto de instrucciones en árabe en formato Alpaca, lo que orienta el modelo hacia el seguimiento de instrucciones en ese idioma. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT.

La arquitectura corresponde a la familia Llama 3 (transformer decoder-only denso con atención multi-cabeza estándar). No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas. El repositorio aquí descrito no contiene el modelo entrenado, sino las cuantizaciones GGUF generadas a partir de él mediante el proceso de conversión de mradermacher (convert_type hf, quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generación de texto e instrucciones en árabe e inglés.
- Seguimiento de instrucciones (instruction following) gracias al ajuste SFT sobre Alpaca árabe.
- Generación de respuestas conversacionales de un solo turno o multi-turno según el prompt.
- Capacidad de razonamiento básico y respuesta a preguntas derivada del modelo Llama 3 subyacente.
- Soporte de cuantizaciones que permiten inferencia local en CPU y GPU.
- Compatibilidad con text-generation-inference y transformers según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistentes conversacionales en árabe: el modelo puede gestionar diálogos de atención al cliente o soporte en árabe gracias a su ajuste sobre instrucciones en ese idioma, desplegado con llama.cpp u Ollama en servidores modestos.
- Generación de contenido en árabe: redacción de textos, resúmenes y respuestas a preguntas en árabe para blogs, documentación o correo electrónico, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Traducción asistida árabe-inglés: el modelo bilingüe (en, ar) puede emplearse como borrador de traducción o para reformular textos entre ambos idiomas, siempre con revisión humana.
- Procesamiento de instrucciones en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (4,8 y 5,0 GB) permiten ejecutar el modelo en GPUs de consumo de 8 GB o en CPU, adecuado para prototipos y estaciones de trabajo sin GPU dedicada.
- Chatbots de dominio acotado: integración en aplicaciones web o de mensajería para responder preguntas frecuentes en árabe, usando la variante Q5_K_M o Q6_K para mayor calidad.
- Investigación y evaluación de modelos árabes: servir como línea base cuantizada para comparar el rendimiento de Llama 3 ajustado en árabe frente a otros modelos en tareas de instrucción, con despliegue rápido mediante llama.cpp.
- Generación de texto en inglés: aunque el foco es el árabe, el modelo conserva capacidades en inglés heredadas de Llama 3, útil para tareas mixtas bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q4_K_S ~4,8 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB.
- GPU recomendadas: para Q4_K_M basta una GPU de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070); para Q8_0 se recomienda 12 GB o más (RTX 3060 12 GB, RTX 4070); para f16 se requiere 24 GB (RTX 3090, RTX 4090, A100).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 en GPUs de 8-12 GB; f16 requiere GPU de gama alta o profesional.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (con soporte GGUF), transformers con el modelo base, y servidores compatibles con la API de endpoints (endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arabic-llama3-GGUF (este) | 8,03 B | no disponible | Apache 2.0 | GGUF | Ajuste SFT en árabe, cuantizaciones estáticas |
| HeshamHaroon/Arabic-llama3 | 8,03 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Arabic-llama3-i1-GGUF | 8,03 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones ponderadas/imatrix del mismo modelo |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este ajuste.
- Sesgos potenciales heredados de Llama 3 y del dataset Alpaca árabe; no se documentan análisis de sesgo.
- Limitaciones de contexto e idioma: solo se declaran inglés y árabe; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no se especifica en la información disponible; conviene verificarla en el modelo base antes de usos con documentos largos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; el propio autor recomienda Q4_K_S/Q4_K_M como equilibrio y Q6_K para alta calidad.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones de la licencia del modelo base Llama 3 subyacente.
- El repositorio contiene únicamente cuantizaciones GGUF; para uso con transformers es necesario acudir al modelo base.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arabic-llama3-GGUF
- Modelo base: https://huggingface.co/HeshamHaroon/Arabic-llama3
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Arabic-llama3-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Arabic-llama3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Yasbok/Alpaca_arabic_instruct
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
