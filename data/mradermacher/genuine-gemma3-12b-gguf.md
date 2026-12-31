# mradermacher/Genuine-Gemma3-12B-GGUF

## Resumen

Genuine-Gemma3-12B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Genuine-Gemma3-12B, publicada por el usuario mradermacher. El modelo original, alojado en theprint/Genuine-Gemma3-12B, es un ajuste fino de la familia Gemma 3 de Google con aproximadamente 11.766 millones de parametros, orientado a generacion de texto conversacional en ingles y entrenado sobre el dataset theprint/Gentle-Pushback-v2-shareGPT.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en hardware de consumo mediante cuantizaciones de 2 a 8 bits (Q2_K hasta Q8_0), ademas de incluir ficheros mmproj para el componente multimodal de Gemma 3. El repositorio ocupa 83,9 GB en total y ofrece 13 variantes de cuantizacion, lo que permite elegir el equilibrio entre calidad y requisitos de memoria.

La ficha describe las caracteristicas conocidas a partir de los metadatos del repositorio y de la model card del cuantizador; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3), detalles exactos no disponibles |
| Parametros totales | 11.766.034.176 (~11,77 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base Genuine-Gemma3-12B deriva de Gemma 3, la familia de modelos abiertos de Google basada en arquitectura transformer. Los metadatos indican que fue ajustado con Unsloth (tag `unsloth`) sobre el dataset theprint/Gentle-Pushback-v2-shareGPT, cuyo contenido y volumen no se detallan en la informacion disponible. El nombre del dataset sugiere un enfoque en conversaciones con "empuje suave" (gentle pushback), es decir, respuestas que mantienen posiciones matizadas, aunque no se confirma en la documentacion.

La publicacion de mradermacher es exclusivamente un proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) del modelo original en transformers a GGUF. No se documenta en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion durante el entrenamiento del modelo base. Tampoco se detalla la composicion del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredados de la familia Gemma 3 (no verificado en la informacion disponible).
- Capacidad multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica soporte de entrada de imagen en el modelo base Gemma 3.
- Compatibilidad con endpoints (`endpoints_compatible`) y con text-generation-inference.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo usando las cuantizaciones Q4_K_M (7,4 GB) o Q5_K_M (8,5 GB), ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado de aplicaciones de chat con llama.cpp u Ollama: al estar en formato GGUF, se integra directamente en herramientas de inferencia local para pruebas de concepto y desarrollo.
- Analisis de imagenes en local: los ficheros mmproj permiten habilitar el componente multimodal de Gemma 3 en clientes compatibles con GGUF multimodal, para tareas de descripcion o preguntas sobre imagenes.
- Despliegue en entornos con restricciones de conectividad: al ser un modelo abierto con licencia Apache 2.0, puede usarse en instalaciones aisladas sin acceso a internet.
- Evaluacion de ajustes finos conversacionales: investigadores que quieran comparar el comportamiento del ajuste "Gentle-Pushback" frente al Gemma 3 original pueden desplegar ambas variantes en GGUF y comparar respuestas.
- Generacion de texto por lotes en CPU o GPU modestas: las cuantizaciones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecutar el modelo en equipos con 8 GB de VRAM o incluso en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 GB (Q2_K) y 13 GB (Q8_0) solo para los pesos; anadir margen para la cache KV y el contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K/Q8_0 con contexto amplio; RTX 3080/4070 (10-12 GB) para Q4_K_M/Q5_K_M; GPUs de 8 GB para Q3_K_S o Q2_K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun tags), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Genuine-Gemma3-12B-GGUF | ~11,77 B | No disponible | Apache 2.0 | GGUF | Ajuste conversacional en ingles de Gemma 3 |
| Gemma 3 12B (original) | ~12 B | No disponible | Gemma Terms | Safetensors/GGUF | Modelo base de Google, multilingue |
| Gemma 3 4B | ~4 B | No disponible | Gemma Terms | Safetensors/GGUF | Version mas pequena, menor huella |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento del ajuste Genuine-Gemma3-12B frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3 y de un dataset especifico, puede heredar sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles; no se garantiza un buen rendimiento en castellano.
- Restricciones de licencia: la publicacion indica Apache 2.0, pero el modelo base Gemma 3 de Google suele estar sujeto a los terminos de Gemma; conviene verificar la compatibilidad de licencias antes de uso comercial.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K degradan la calidad; se recomienda Q4_K_M o superior para produccion. El repositorio pesa 83,9 GB, por lo que hay que descargar solo la variante necesaria. No hay benchmarks publicados que avalen el rendimiento del ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Genuine-Gemma3-12B-GGUF
- Modelo base: https://huggingface.co/theprint/Genuine-Gemma3-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Genuine-Gemma3-12B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Genuine-Gemma3-12B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de entrenamiento: https://huggingface.co/datasets/theprint/Gentle-Pushback-v2-shareGPT
