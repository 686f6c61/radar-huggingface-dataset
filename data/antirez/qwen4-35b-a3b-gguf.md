# antirez/qwen4-35b-a3b-gguf

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba). Se trata de un transformer con arquitectura Mixture-of-Experts (MoE), con 56.376.690.560 parámetros totales según los pesos safetensors del checkpoint oficial y, por el sufijo "A3B" del nombre, del orden de 3.000 millones de parámetros activos por token. Combina un codificador visual con capas de lenguaje y una capa MTP (multi-token prediction), lo que lo sitúa en la categoría de modelos multimodales de gran tamaño pensados para razonamiento, generación de texto y comprensión de imágenes.

La ficha que nos ocupa no es el checkpoint original, sino una conversión a GGUF publicada por el desarrollador Salvatore Sanfilippo (antirez) bajo el identificador `antirez/qwen4-35b-a3b-gguf`, orientada a su motor de inferencia DwarfStar (`ds4`). El autor distribuye dos ficheros: una versión con los expertos enrutados cuantizados en Q4_K (23,56 GiB de pesos sin la tabla n-gram) y una versión íntegra en BF16 (67,76 GiB sin la tabla n-gram). Ambos incluyen el codificador visual original en BF16, las 40 capas de lenguaje, la capa MTP y una tabla n-gram de 38,15 GiB en BF16.

Su relevancia actual es doble: por un lado, permite ejecutar localmente un MoE multimodal de más de 56.000 millones de parámetros con requisitos de memoria contenidos gracias a la activación dispersa y a la cuantización selectiva; por otro, ilustra una tendencia de empaquetado en la que el fichero GGUF incorpora el codificador visual completo y un mecanismo de predicción n-gram leída desde disco, algo poco habitual en el ecosistema GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificador visual y capa MTP |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (deducido del sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y Q4_K (solo en las proyecciones gate, up y down de los expertos enrutados de la version pequena) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: Q4_K-Routed-BF16 y BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal. La conversión GGUF conserva el codificador visual original en BF16, 40 capas de lenguaje, la capa MTP (multi-token prediction, útil para decodificación especulativa o generación de varios tokens por paso) y una tabla n-gram de 38,15 GiB en BF16 que DwarfStar lee desde disco bajo demanda o mantiene en RAM con la opción `--ngrams-in-ram`. En el fichero Q4_K solo se cuantizan las proyecciones gate, up y down de los expertos enrutados; el resto de pesos permanece en BF16. El fichero BF16 mantiene todos los pesos en precisión completa.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de atención más allá de la propia arquitectura MoE y la capa MTP. El autor indica que las conversiones se construyeron a partir del checkpoint oficial de Qwen (revisión `849378c8db0d4537b7c6731738147378729d8920`) y que se validaron con `llama-imatrix` y con comprobaciones de calidad documentadas en la guía Qwen4 de DwarfStar.

## Capacidades

- Generación de texto conversacional multirretorno, con soporte de plantilla de chat (`conversational` en los tags).
- Comprensión de imágenes: pipeline image-text-to-text con codificador visual BF16; entrada de imagen vía `/read image.png` en DwarfStar, `view_image` en `ds4-agent` y entrada de imagen en `ds4-server`.
- Razonamiento y generación de código: capacidades propias del modelo base Qwen4, aunque no se detallan en la información disponible.
- Decodificación con MTP: el flag `--mtp` habilita la capa de predicción multi-token.
- Predicción asistida por n-gram: tabla n-gram de 38,15 GiB consultada desde disco o en RAM.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la información disponible.

## Casos de uso

- Asistente multimodal local: el modelo puede recibir imágenes y texto en la misma conversación y responder en lenguaje natural; encaja en estaciones de trabajo con GPU de 24-48 GB usando el fichero Q4_K, que ocupa 23,56 GiB de pesos más la tabla n-gram.
- Análisis de documentos escaneados y capturas: con el codificador visual en BF16 se pueden procesar diagramas, tablas e interfaces para extraer descripciones o responder preguntas sobre ellos.
- Desarrollo asistido por agente: `ds4-agent` expone la herramienta `view_image`, lo que permite construir flujos de agente que inspeccionan imágenes intermedias y razonan sobre ellas en varios pasos.
- Servicio de inferencia con API compatible: `ds4-server` admite entrada de imagen y texto, de modo que se puede desplegar como backend conversacional multimodal para aplicaciones internas.
- Prototipado e investigación en MoE multimodal: la disponibilidad de una versión BF16 y otra Q4_K permite comparar el impacto de la cuantización selectiva de expertos en calidad y latencia sobre el mismo checkpoint.
- Generación aumentada por recuperación con n-gramas: la tabla n-gram de 38,15 GiB puede aprovecharse para acelerar la decodificación en dominios con vocabulario repetitivo, como código o documentación técnica.
- Evaluación en hardware de consumo y estaciones compactas: el autor probó ambos ficheros en un M5 Max (Metal), un DGX Spark (CUDA) y un Gorgon Halo (ROCm), lo que sirve como referencia para despliegues en Apple Silicon y aceleradores de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para el fichero Q4_K: 23,56 GiB de pesos (sin tabla n-gram) más 38,15 GiB de tabla n-gram si se carga completa, más contexto y buffers de ejecución. Con `--ngrams-in-ram` la tabla se mantiene en memoria; sin ese flag se lee desde disco.
- VRAM/RAM para el fichero BF16: 67,76 GiB de pesos (sin tabla n-gram) más la tabla n-gram y el contexto.
- GPU recomendadas: el autor valida Metal (M5 Max), CUDA (DGX Spark) y ROCm (Gorgon Halo). Para el fichero Q4_K se necesita un acelerador con al menos 24 GB de memoria dedicada si se prescinde de la tabla n-gram en RAM; para BF16 se requieren 80 GB o más.
- GPU de consumo: el fichero Q4_K no cabe en una RTX 4090 de 24 GB si se suma la tabla n-gram y el contexto; sí puede caber en configuraciones con memoria unificada amplia (Apple Silicon de gama alta) o en GPUs profesionales de 48-80 GB.
- Opciones de despliegue: DwarfStar (`ds4`, `ds4-agent`, `ds4-server`) es el motor de referencia del autor. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible; el autor menciona que herramientas como `llama-imatrix` pueden leer los pesos de lenguaje del fichero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 56,38 mil millones | ~3.000 millones (A3B) | No disponible | Apache 2.0 | GGUF (BF16 y Q4_K) | Incluye codificador visual BF16, capa MTP y tabla n-gram de 38,15 GiB |
| Qwen/Qwen4-35B-A3B (checkpoint original) | 56,38 mil millones | ~3.000 millones (A3B) | No disponible | Apache 2.0 | Safetensors | Referencia oficial; sin tabla n-gram ni empaquetado DwarfStar |
| Alternativas MoE multimodales de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La información disponible no incluye datos sobre sesgos, alucinación, cobertura idiomática ni evaluación de seguridad; deben asumirse los riesgos habituales de un modelo multimodal de gran tamaño.
- El fichero Q4_K solo cuantiza las proyecciones de los expertos enrutados; el resto de pesos, incluido el codificador visual, permanece en BF16, por lo que el ahorro de memoria es parcial y la huella total sigue siendo elevada.
- La tabla n-gram de 38,15 GiB domina el consumo de memoria si se carga en RAM; sin `--ngrams-in-ram` la inferencia depende de la latencia de disco.
- La carga del codificador visual embebido es una funcionalidad específica de DwarfStar; otros motores GGUF pueden no interpretar el fichero completo.
- Los ficheros reemplazan a las versiones anteriores solo-texto con los mismos nombres; si se actualiza, el descargador debe volver a ejecutarse para obtener los 861 MiB añadidos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B y de los datos de entrenamiento originales.
- El número de parámetros activos (~3.000 millones) se deduce del sufijo del nombre y no está confirmado explícitamente en la información proporcionada.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que impide estimar su rendimiento relativo frente a alternativas.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del checkpoint usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Motor DwarfStar: https://github.com/antirez/ds4
- Guía Qwen4 de DwarfStar: https://github.com/antirez/ds4/blob/main/docs/QWEN4_35B.md
