# mradermacher/Lythri-Wink-2B-i1-GGUF

## Resumen

Lythri-Wink-2B-i1-GGUF es una colección de cuantizaciones GGUF del modelo Lythri-Wink-2B, un modelo de lenguaje de 2.522.816.415 parámetros (aproximadamente 2,5 mil millones) desarrollado por Lythri y cuantizado por mradermacher. El modelo base está orientado a tareas de apoyo emocional, acompañamiento conversacional, conversación general y escritura creativa, con un enfoque explícito en el despliegue en dispositivo (on-device). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Esta ficha cubre específicamente el repositorio de cuantizaciones i1 (imatrix) publicado por mradermacher, que ofrece un abanico amplio de tipos de cuantización desde IQ1_S hasta Q6_K, con tamaños que van de 2,2 GB a 2,8 GB. El repositorio incluye además el fichero imatrix empleado para generar las cuantizaciones ponderadas, lo que permite reproducir el proceso o generar cuantizaciones propias. Existe también un repositorio hermano con cuantizaciones estáticas (Lythri-Wink-2B-GGUF).

La relevancia de esta publicación radica en que reduce un modelo conversacional de 2,5 mil millones de parámetros a ficheros que caben con holgura en GPUs de consumo e incluso en sistemas con poca VRAM, manteniendo la posibilidad de ejecución local mediante llama.cpp u Ollama. No obstante, la información técnica publicada sobre el modelo base es muy limitada: no se detallan la arquitectura interna, la longitud de contexto ni los datos de entrenamiento, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detalle publicado) |
| Parametros totales | 2.522.816.415 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 generadas con imatrix); el modelo base en safetensors |
| Tamano del repo | 56,6 GB (incluye todas las cuantizaciones) |
| Rango de tamano por cuantizacion | 2,2 GB (IQ1_S) a 2,8 GB (Q6_K) |
| Modelo base | Lythri/Lythri-Wink-2B |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-11-16 |
| Ultima actualizacion | 2026-12-07 |
| Descargas | 9858 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base Lythri-Wink-2B en la información disponible. Por el tamaño de parámetros (2,5 mil millones) y la librería declarada (transformers), se trata con toda probabilidad de un transformer decoder-only, pero no se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto nativa. Tampoco se detalla si emplea alguna innovación como atención lineal, decodificación especulativa o mezcla de expertos; los tags no indican que sea un modelo MoE.

Respecto al entrenamiento, la model card no documenta el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Los tags del repositorio (emotional-support, companion, on-device, conversational, emotion, creative-writing) sugieren un ajuste orientado a conversación empática y escritura creativa, pero no se aportan detalles metodológicos. La cuantización i1 realizada por mradermacher emplea ficheros imatrix (matriz de importancia) para ponderar la cuantización y preservar mejor la calidad en tipos de baja precisión; el proceso de conversión se realizó desde el formato Hugging Face (convert_type: hf) con tensores de salida cuantizados.

## Capacidades

- Generación de texto conversacional en inglés, con orientación declarada a apoyo emocional y acompañamiento (emotional-support, companion).
- Escritura creativa (tag creative-writing): relatos, textos narrativos y composición libre.
- Conversación multi-turno de carácter empático, según los tags emotion y conversational.
- Despliegue en dispositivo (on-device): los tamaños de cuantización permiten ejecución local en hardware modesto.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integración en servicios compatibles con la API de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La model card menciona de forma genérica que "este es un modelo de visión" y que los ficheros mmproj, si existen, estarían en el repositorio estático, pero no se confirma que el modelo base tenga capacidades de visión ni se aportan ficheros mmproj en este repositorio.

## Casos de uso

- Chatbot de apoyo emocional en local: el modelo puede mantener conversaciones empáticas multi-turno en inglés ejecutándose íntegramente en el dispositivo del usuario, lo que resulta adecuado para aplicaciones de bienestar que requieren privacidad y no pueden enviar datos a la nube.
- Compañero conversacional en aplicaciones de escritorio o móviles: con cuantizaciones de 2,2 a 2,8 GB, puede integrarse en apps de acompañamiento personal que funcionan sin conexión, usando llama.cpp u Ollama como motor de inferencia.
- Asistente de escritura creativa: útil para generar borradores de relatos, sugerir continuaciones narrativas o explorar ideas, aprovechando el ajuste declarado para creative-writing en un entorno local sin coste por token.
- Prototipado rápido de producto conversacional: al ser Apache 2.0 y caber en GPUs de consumo, permite a equipos pequeños validar ideas de producto conversacional sin infraestructura dedicada.
- Educación y práctica de conversación en inglés: puede emplearse como interlocutor de práctica para estudiantes, con la ventaja de ejecutarse en hardware asequible y sin depender de servicios externos.
- Evaluación de cuantizaciones: el repositorio incluye el fichero imatrix y 24 variantes de cuantización, lo que permite a investigadores comparar la degradación de calidad entre tipos IQ y K en un modelo pequeño orientado a conversación.
- Integración en pipelines compatibles con endpoints: el tag endpoints_compatible facilita desplegarlo tras una API compatible con Hugging Face para pruebas internas de asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB con i1-IQ1_S y hasta 2,8 GB con i1-Q6_K; en la práctica conviene añadir entre 0,5 y 1 GB adicional para el contexto KV y overhead del runtime.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar las cuantizaciones mayores; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para mayor throughput en servidor, A100 o H100 son válidas pero sobredimensionadas para un modelo de 2,5 mil millones de parámetros.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; incluso GPUs integradas con suficiente memoria compartida pueden ejecutar las variantes IQ2 e IQ3.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con la API de Hugging Face gracias al tag endpoints_compatible. vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del tipo de cuantización elegido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. A continuación se indica la información estructural disponible frente a modelos pequeños de propósito general ampliamente conocidos, sin comparar rendimiento:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Lythri-Wink-2B (esta ficha) | 2.522.816.415 | no disponible | Apache 2.0 | Sí (i1 y estáticas) | Orientado a apoyo emocional y escritura creativa; solo inglés |
| Qwen2.5-1.5B / 3B | 1,5B / 3B | 32.768 tokens (según model card pública) | Apache 2.0 | Sí | Propósito general, multilingüe |
| Llama-3.2-1B / 3B | 1B / 3B | 128.000 tokens (según model card pública) | Llama 3.2 Community License | Sí | Propósito general, multilingüe |
| Gemma-2-2B | 2B | 8.192 tokens (según model card pública) | Gemma Terms of Use | Sí | Propósito general |

La comparación de rendimiento entre estos modelos y Lythri-Wink-2B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés; su uso en castellano u otros idiomas no está respaldado y probablemente degrade la calidad.
- Contexto: se desconoce la longitud de contexto nativa, lo que impide garantizar conversaciones largas o procesamiento de documentos extensos.
- Alucinación: al ser un modelo pequeño orientado a conversación empática, el riesgo de afirmaciones inventadas es relevante; no debe usarse como fuente de hechos sin verificación.
- Sesgos: no se documentan evaluaciones de sesgo; los modelos de acompañamiento entrenados con datos conversacionales pueden reproducir estereotipos o respuestas inadecuadas en temas sensibles.
- Uso en salud mental: aunque los tags incluyen emotional-support, no hay evidencia publicada de validación clínica; no debe presentarse como sustituto de atención profesional.
- Cuantizaciones de baja precisión: las variantes IQ1 e IQ2 (etiquetadas como "for the desperate" o "lower quality") degradan la coherencia; para producción se recomienda i1-Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Lythri-Wink-2B mantiene la misma licencia y que no existen restricciones adicionales en su model card original.
- Capacidades de visión: la model card menciona genéricamente que es un modelo de visión y remite a ficheros mmproj en el repositorio estático, pero no se confirma ni se aportan dichos ficheros aquí; no asumir capacidades multimodales.
- Repositorio pesado: 56,6 GB en total; descargar solo los ficheros de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/Lythri-Wink-2B-i1-GGUF
- Modelo base: https://huggingface.co/Lythri/Lythri-Wink-2B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Lythri-Wink-2B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Lythri-Wink-2B-i1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- DOI asociado: https://doi.org/10.5281/zenodo.23179311
