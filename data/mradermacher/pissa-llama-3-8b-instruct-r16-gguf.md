# mradermacher/PiSSA-Llama-3-8B-Instruct-r16-GGUF

## Resumen

PiSSA-Llama-3-8B-Instruct-r16-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo fxmeng/PiSSA-Llama-3-8B-Instruct-r16, un ajuste fino de Llama 3 8B Instruct realizado mediante PiSSA (Principal Singular values and Singular vectors Adaptation), una variante de LoRA que inicializa las matrices de adaptación con la descomposición en valores singulares de los pesos originales para acelerar y mejorar la convergencia. El resultado es un modelo conversacional de 8.030.261.248 parámetros orientado a instrucciones en inglés.

El repositorio lo mantiene mradermacher, un conocido cuantizador de la comunidad que publica versiones estáticas de modelos populares en Hugging Face. La relevancia de esta ficha radica en que permite desplegar el modelo en hardware de consumo mediante llama.cpp u Ollama, con opciones que van desde 3,3 GB (Q2_K) hasta 16,2 GB (f16), lo que facilita su evaluación en entornos sin GPU de datacenter.

Se trata de un modelo derivado de Llama 3, por lo que hereda la arquitectura transformer decoder-only y el tokenizador de la familia Llama 3, con un contexto nominal de 8.192 tokens en la versión base. No se dispone de información detallada sobre el dataset de instrucciones utilizado en el ajuste PiSSA ni sobre la licencia aplicada al modelo derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B Instruct con adaptación PiSSA r16) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Llama 3 8B soporta 8.192 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base fxmeng/PiSSA-Llama-3-8B-Instruct-r16 parte de Llama 3 8B Instruct y aplica PiSSA con rango 16 (r16). PiSSA es una técnica de ajuste eficiente en parámetros que, a diferencia de LoRA, inicializa las matrices A y B a partir de los vectores singulares principales de la matriz de pesos original, de modo que el adaptador captura desde el inicio la dirección de mayor cambio y la matriz residual se congela. Esto suele traducirse en una convergencia más rápida y en un rendimiento final superior al de LoRA estándar con el mismo rango.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de instrucciones, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal. Las cuantizaciones publicadas por mradermacher son estáticas (no se ofrecen versiones con imatrix ponderada en el momento de la consulta), lo que implica que la calidad relativa de cada nivel depende únicamente del algoritmo estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés, orientada a instrucciones.
- Razonamiento de propósito general y respuesta a preguntas, heredado de Llama 3 8B Instruct.
- Generación de código y matemáticas básicas, con el nivel esperado de un modelo de 8B.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de tool calling y function calling: no documentadas en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional en inglés para atención al cliente: el modelo puede gestionar diálogos multi-turno con la plantilla de chat de Llama 3 y desplegarse en cuantización Q4_K_M (5,0 GB) en una GPU de consumo, lo que permite atender consultas con baja latencia sin infraestructura de datacenter.
- Generación de código en entornos de desarrollo local: con cuantizaciones Q5_K_M o Q6_K (5,8-6,7 GB) se obtiene calidad cercana a f16 y cabe en una RTX 4090, útil para autocompletado y explicación de código en IDE.
- Evaluación de técnicas PiSSA frente a LoRA: investigadores pueden comparar este checkpoint con el Llama 3 8B Instruct original usando los mismos prompts y medir diferencias en perplejidad y calidad de respuesta.
- Prototipado de chatbots en CPU: la cuantización Q2_K (3,3 GB) permite ejecutar el modelo en portátiles sin GPU mediante llama.cpp, adecuado para demos y pruebas de concepto.
- Fine-tuning posterior sobre el adaptador: al ser un modelo con adaptación PiSSA r16, puede servir como punto de partida para experimentos de ajuste eficiente en parámetros en tareas específicas de inglés.
- Servicio de inferencia con Ollama o llama.cpp en estaciones de trabajo: la disponibilidad de múltiples niveles de cuantización permite ajustar el equilibrio entre calidad y consumo de memoria según el hardware disponible.
- Generación de resúmenes y reescritura de documentos en inglés: el contexto de 8.192 tokens de la base Llama 3 permite procesar artículos y correos largos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 3,3 GB con Q2_K, 5,0 GB con Q4_K_M, 6,7 GB con Q6_K, 8,6 GB con Q8_0 y 16,2 GB con f16. Añadir entre 1 y 2 GB adicionales para la caché KV según la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 o f16 con contexto largo; A100 40 GB y H100 80 GB para despliegues de alta concurrencia con vLLM o TGI (aunque estas herramientas requieren el modelo en safetensors, no GGUF).
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q3_K_S hasta una RTX 4090 con Q8_0. En CPU, Q2_K y Q3_K_S son viables en portátiles con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo 8B en Q4_K_M suele generar entre 30 y 60 tokens por segundo en una RTX 4090 y entre 5 y 15 tokens por segundo en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PiSSA-Llama-3-8B-Instruct-r16-GGUF | 8,03 B | no disponible (base 8.192) | no disponible | GGUF | Ajuste PiSSA r16 sobre Llama 3 8B Instruct |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 | Llama 3 Community License | safetensors, GGUF | Modelo original; referencia de calidad |
| Llama 3.1 8B Instruct (Meta) | 8,03 B | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Contexto mucho mayor y mejor rendimiento general |
| Mistral 7B Instruct v0.3 | 7,24 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva y contexto mayor |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Llama 3 8B Instruct, incluidos sesgos de género, etnia y sesgos culturales del corpus de entrenamiento original; no se documenta mitigación específica.
- Riesgo de alucinación: presente como en cualquier modelo de 8B; no se han publicado evaluaciones de fidelidad factual para este checkpoint.
- Limitaciones de contexto e idioma: el modelo está etiquetado únicamente en inglés; el rendimiento en castellano no está garantizado. El contexto nominal de la base es de 8.192 tokens, insuficiente para documentos muy largos.
- Restricciones de licencia: la licencia no está disponible en la model card del repositorio GGUF. Dado que deriva de Llama 3, es probable que aplique la Llama 3 Community License, pero debe verificarse antes de uso comercial.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior. Las cuantizaciones son estáticas, sin imatrix ponderada, lo que puede reducir la calidad relativa frente a cuantizaciones dinámicas de otros repositorios.
- Al ser un ajuste PiSSA r16 de bajo rango, el modelo puede presentar deriva respecto al Llama 3 8B Instruct original en tareas fuera del dominio de instrucciones utilizado; no se documenta el dataset de ajuste.
- El repositorio tiene un número muy bajo de descargas (351) y cero likes, lo que indica poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PiSSA-Llama-3-8B-Instruct-r16-GGUF
- Modelo base: https://huggingface.co/fxmeng/PiSSA-Llama-3-8B-Instruct-r16
- Página de descargas de mradermacher: https://hf.tst.eu/model#PiSSA-Llama-3-8B-Instruct-r16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
