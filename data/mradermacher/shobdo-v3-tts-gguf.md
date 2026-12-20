# mradermacher/shobdo-v3-tts-GGUF

## Resumen

Shobdo v3 TTS es un modelo de síntesis de voz (text-to-speech) orientado a bengalí (bangla), bengalí romanizado (banglish) e inglés, desarrollado originalmente por muhib-karim y distribuido en formato GGUF por mradermacher. El modelo está construido sobre la arquitectura Qwen3-TTS, con unos 602 millones de parámetros, y ofrece capacidades de clonación de voz y síntesis zero-shot a 24 kHz. Su entrenamiento se apoya en los conjuntos de datos SUBAK.KO (SUST-CSE-Speech) e IndicTTS_Bengali (SPRINGLab).

La relevancia de esta ficha radica en que se trata de una de las pocas alternativas open source específicamente optimizadas para bengalí, un idioma con escasa cobertura en los sistemas TTS comerciales. La versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, con cuantizaciones desde Q2_K (0,3 GB) hasta f16 (1,3 GB), lo que facilita el despliegue local en entornos sin GPU dedicada.

La licencia Apache 2.0 y la disponibilidad de hasta 11 tipos de cuantización convierten este modelo en una opción práctica para aplicaciones de accesibilidad, doblaje y asistentes de voz en bengalí, aunque con las limitaciones propias de un modelo de 600 millones de parámetros y de un ecosistema de cuantización GGUF pensado principalmente para inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (transformer, text-to-speech) |
| Parámetros totales | 602.341.376 (~0,6 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Bengalí (bn), inglés (en); etiquetas adicionales: bangla, bengali, banglish |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-TTS, un diseño de text-to-speech de tipo transformer adaptado para síntesis de voz con capacidad de clonación zero-shot. Con 602 millones de parámetros, el modelo opera a una frecuencia de muestreo de 24 kHz y está orientado a la generación de voz natural en bengalí e inglés. La model card no proporciona detalles sobre el número de tokens de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO), por lo que estos datos deben considerarse no disponibles.

El entrenamiento se apoya en dos conjuntos de datos: SUBAK.KO (de SUST-CSE-Speech) e IndicTTS_Bengali (de SPRINGLab), ambos orientados a voz en bengalí. La distribución GGUF realizada por mradermacher es una conversión estática del modelo base `muhib-karim/shobdo-v3-tts`; no se dispone de cuantizaciones ponderadas o con imatrix en el momento de la publicación, según indica la propia model card.

## Capacidades

- Síntesis de voz (text-to-speech) en bengalí, bengalí romanizado (banglish) e inglés.
- Clonación de voz zero-shot: el modelo puede imitar una voz de referencia sin reentrenamiento.
- Generación de audio a 24 kHz.
- Soporte multilingüe limitado a bengalí e inglés (aunque los metadatos del Hub listan otros idiomas, la model card solo declara bn y en).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: el modelo puede leer en voz alta contenido en bengalí o inglés a 24 kHz, integrándose en lectores de pantalla y aplicaciones de asistencia.
- Doblaje y locución automatizada: permite generar narraciones en bengalí para vídeos, audiolibros o contenidos educativos sin necesidad de un locutor humano, usando clonación de voz para mantener una voz consistente.
- Asistentes de voz para atención al cliente: puede integrarse en sistemas IVR o chatbots de voz para responder en bengalí, un idioma con poca cobertura en soluciones comerciales.
- Sistemas de megafonía y avisos públicos: generación de anuncios en bengalí e inglés para transporte, aeropuertos o comercios, con despliegue local en hardware modesto gracias a las cuantizaciones GGUF.
- Aplicaciones educativas de aprendizaje de idiomas: síntesis de pronunciación en bengalí y banglish para plataformas de enseñanza, con la ventaja de poder ejecutarse en el dispositivo del usuario.
- Prototipado de productos de voz en local: gracias a las cuantizaciones Q4_K_S (0,4 GB) y Q8_0 (0,7 GB), los desarrolladores pueden probar el modelo en portátiles sin GPU dedicada mediante llama.cpp.
- Generación de audiolibros y pódcast en bengalí: la clonación zero-shot permite mantener una voz de narrador coherente a lo largo de horas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K) y 1,3 GB (f16) para los pesos; el consumo real depende del runtime y del búfer de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere hardware de gama alta. En CPU, las cuantizaciones Q4_K_S y Q8_0 son las más adecuadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4090, incluso iGPU con memoria compartida) y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF), transformers (modelo base), y compatibilidad con endpoints de inferencia del Hub. No se documenta soporte específico para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 0,6 B de parámetros, se espera una inferencia rápida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Shobdo v3 TTS (este) | 602 M | no disponible | bn, en | Apache 2.0 | GGUF, safetensors |
| Qwen3-TTS (base) | no disponible | no disponible | multilingüe | no disponible | transformers |
| IndicTTS / modelos Indic | no disponible | no disponible | idiomas índicos | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La principal ventaja diferencial de Shobdo v3 TTS es su especialización en bengalí y la disponibilidad de cuantizaciones GGUF para despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets específicos de bengalí (SUBAK.KO, IndicTTS_Bengali), puede heredar sesgos de dichos corpus.
- Riesgo de alucinación: en TTS, el riesgo se manifiesta como pronunciación incorrecta o artefactos de audio en texto fuera de dominio; no hay evaluación publicada al respecto.
- Limitaciones de contexto o idioma: la model card declara solo bengalí e inglés, aunque los metadatos del Hub listan otros idiomas (zh, ja, ko, de, fr, ru, pt, es, it); no hay evidencia de que esos idiomas funcionen correctamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (SUBAK.KO e IndicTTS_Bengali), que no se detallan en la información disponible.
- Caveats para producción: las cuantizaciones son estáticas (no ponderadas/imatrix), lo que puede degradar la calidad del audio en cuantizaciones bajas (Q2_K, Q3_K_M). La model card recomienda Q4_K_S, Q4_K_M y Q8_0 para un equilibrio calidad/velocidad.
- El modelo base (`muhib-karim/shobdo-v3-tts`) no está incluido en esta ficha; la información sobre su entrenamiento y evaluación es limitada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/shobdo-v3-tts-GGUF
- Modelo base: https://huggingface.co/muhib-karim/shobdo-v3-tts
- Página de overview de cuantizaciones: https://hf.tst.eu/model#shobdo-v3-tts-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Dataset SUBAK.KO: https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO
- Dataset IndicTTS_Bengali: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Bengali
