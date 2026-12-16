# mradermacher/yonko-tts-0.6b-ta-en-tanglish-emo-GGUF

## Resumen

`mradermacher/yonko-tts-0.6b-ta-en-tanglish-emo-GGUF` es una colección de cuantizaciones en formato GGUF del modelo de síntesis de voz `GTKING/yonko-tts-0.6b-ta-en-tanglish-emo`, publicado por el usuario mradermacher. Se trata de un modelo text-to-speech (TTS) de 0,6 mil millones de parámetros (602.341.376 pesos según los metadatos del Hub) orientado a la generación de voz en tamil, inglés y tanglish (tamil romanizado), con soporte de clonación de voz y múltiples emociones.

El modelo base emplea la arquitectura Qwen3-TTS, según las etiquetas de la model card, y forma parte del proyecto Project Yonko. Su relevancia radica en cubrir un nicho poco atendido: la síntesis de voz de calidad para tamil y tanglish, un caso de uso frecuente en contenidos para audiencias del sur de la India, doblaje y asistentes de voz bilingües.

Esta ficha describe la versión cuantizada en GGUF, que facilita el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles, con cuantizaciones desde Q2_K (0,3 GB) hasta f16 (1,3 GB), además de ficheros mmproj para el componente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (según etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 602.341.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | tamil (ta), inglés (en); tanglish por etiqueta del modelo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en formato transformers/HF |
| Pipeline | text-to-speech |
| Tamano del repositorio | 6,7 GB |
| Modelo base | GTKING/yonko-tts-0.6b-ta-en-tanglish-emo |

## Arquitectura y entrenamiento

La model card de esta cuantización no aporta detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas indican que el modelo base se basa en Qwen3-TTS, un sistema de síntesis de voz de la familia Qwen3, y que incorpora capacidad de clonación de voz y de control multi-emoción.

La única información técnica diferencial de esta ficha es la relativa al proceso de cuantización: mradermacher ha generado cuantizaciones estáticas (no ponderadas por imatrix) del modelo base, incluyendo ficheros `mmproj` para el componente multimodal. No se dispone de datos sobre innovaciones técnicas específicas del modelo (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en tamil e inglés.
- Soporte de tanglish (tamil escrito con alfabeto latino), según las etiquetas del modelo.
- Clonación de voz (voice cloning), según las etiquetas de la model card.
- Control multi-emoción (multi-emotion), según las etiquetas de la model card.
- Componente multimodal incluido en los ficheros mmproj (Q8_0 y f16), aunque la model card no detalla su función concreta.
- No se indica soporte de tool calling, agentes ni razonamiento multi-paso.
- No se indica modo de pensamiento (thinking mode) ni capacidades de audio de entrada (ASR).

## Casos de uso

- Doblaje y locución para contenido en tamil: el modelo puede generar voz sintética a partir de guiones en tamil, adecuado para vídeos, audiolibros o contenido educativo dirigido a audiencias tamiles.
- Asistentes de voz bilingües tamil-inglés: integración en aplicaciones de atención al cliente o asistentes personales que necesiten responder en tamil o inglés con una sola pila de TTS.
- Contenido en tanglish para redes sociales: generación de voz para publicaciones y vídeos donde el público escribe y consume contenido en tamil romanizado, un formato muy extendido en el sur de la India.
- Clonación de voz para personalización: creación de voces sintéticas con timbre controlado para marcas, personajes o narradores, aprovechando la capacidad de voice cloning declarada en las etiquetas.
- Locución con matices emocionales: generación de voz con distintas emociones (multi-emotion) para audiolibros, dramatizaciones o publicidad, donde el tono es parte del producto.
- Despliegue en dispositivos con recursos limitados: gracias a las cuantizaciones GGUF (desde 0,3 GB en Q2_K), el modelo puede ejecutarse en equipos de consumo o en entornos embebidos mediante llama.cpp.
- Prototipado rápido de aplicaciones TTS: el tamaño reducido (0,6B) y la disponibilidad de cuantizaciones permiten iterar en local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K) y 1,3 GB (f16) solo para los pesos; hay que sumar el overhead de la pila de inferencia y los ficheros mmproj (0,7-0,9 GB) si se usan.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder ejecutar las cuantizaciones más pequeñas. GPU de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en equipos con poca VRAM usando cuantizaciones Q2_K-Q4_K.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (Ollama, entre otras). La model card no detalla recetas específicas para vLLM o TGI con estos ficheros GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo compite en la categoría de TTS ligeros (0,6B) multilingües con foco en lenguas del sur de la India, pero no se han encontrado en la información disponible modelos comparables concretos con datos verificables.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| yonko-tts-0.6b-ta-en-tanglish-emo (GGUF) | 602.341.376 | no disponible | ta, en, tanglish | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al estar entrenado para tamil, inglés y tanglish, su comportamiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación en TTS: no aplica en el sentido habitual de generación de texto, pero sí puede haber errores de pronunciación, entonación o fidelidad al texto de entrada; no hay métricas publicadas (MOS, WER) que lo cuantifiquen.
- La model card de esta cuantización no documenta limitaciones de contexto, duración máxima de audio ni restricciones de uso.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base `GTKING/yonko-tts-0.6b-ta-en-tanglish-emo` por si añade restricciones adicionales.
- Las cuantizaciones estáticas (no imatrix) pueden degradar la calidad respecto al modelo base, especialmente en Q2_K y Q3_K; la propia model card advierte que Q3_K_M es de "lower quality".
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en producción.
- No se dispone de información sobre latencia, throughput ni requisitos de audio de salida (frecuencia de muestreo, formato).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/yonko-tts-0.6b-ta-en-tanglish-emo-GGUF
- Modelo base: https://huggingface.co/GTKING/yonko-tts-0.6b-ta-en-tanglish-emo
- Página de descargas del cuantizador: https://hf.tst.eu/model#yonko-tts-0.6b-ta-en-tanglish-emo-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
