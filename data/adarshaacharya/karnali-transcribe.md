# adarshaacharya/karnali-transcribe

## Resumen
Karnali Transcribe es un modelo de reconocimiento automático del habla (ASR) en nepalí e inglés, desarrollado por adarshaacharya y publicado en Hugging Face. Se trata de un ajuste fino del modelo SraVaani 1.0 de ARTPARK-IISc, con aproximadamente 444 millones de parámetros, distribuido en formato GGUF (cuantización Q5 de 389 MB) para ejecución local en equipos convencionales.

El modelo está orientado a la transcripción de voz en nepalí con un diseño centrado en la privacidad y el uso sin conexión. Según la model card, logra mejoras sustanciales frente a su modelo base en dominios como números (97,2 % frente a 62,4 %) y frases mixtas nepalí-inglés (86,0 % frente a 49,9 %). Su relevancia actual radica en ofrecer una alternativa ligera y offline para un idioma con escasa cobertura en sistemas ASR comerciales, con soporte para vocabularios personalizados de nombres propios.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR ajustado a partir de SraVaani 1.0; el metadata del Hub no especifica el tipo exacto) |
| Parámetros totales | 443.657.230 (≈444 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q5 (fichero `karnali-transcribe-1.0-q5.gguf`); no disponible si existen otras |
| Idiomas soportados | nepalí y inglés |
| Licencia | CC BY-SA 4.0 (el fichero de nombres asociado, ODbL 1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del modelo base SraVaani 1.0, desarrollado por ARTPARK e IISc bajo licencia MIT. La arquitectura interna no se detalla en la información disponible; los metadatos del Hub indican únicamente un total de 443.657.230 parámetros y el pipeline `automatic-speech-recognition`, y la model card especifica la entrada de audio a 16.000 Hz, mono y 16 bits.

El entrenamiento utiliza datos de habla procedentes de OpenSLR 54 (Google, CC BY-SA 4.0) y de Mozilla Common Voice (CC0), mientras que el vocabulario de nombres propios opcional se apoya en datos de OpenStreetMap (ODbL 1.0), Wikidata (CC0) y la Wikipedia nepalí (CC BY-SA 4.0). La model card no indica el número de horas o tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. Como innovación práctica, el modelo admite un vocabulario de nombres externo (`nepali-names.txt`) que mejora la ortografía de nombres propios durante la transcripción.

## Capacidades
- Transcripción de voz en nepalí e inglés en un único modelo.
- Soporte de vocabulario personalizado de nombres propios para mejorar la ortografía.
- Ejecución completamente offline en equipos convencionales.
- Reconocimiento de números, topónimos, oraciones cotidianas y audio con mezcla de nepalí e inglés.
- Uso mediante la librería `transcribe.cpp` (instalable con `pip install transcribe-cpp numpy`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni visión; no disponible en la información proporcionada.

## Casos de uso
- Transcripción offline de reuniones en nepalí: el modelo, con sus 389 MB en GGUF Q5, se integra en aplicaciones locales para convertir grabaciones a 16 kHz en texto sin enviar audio a servicios en la nube.
- Subtitulado y archivo de contenido rural: adecuado para transcribir entrevistas o podcasts en nepalí, con la ventaja de reconocer topónimos gracias al vocabulario de nombres.
- Sistemas de atención ciudadana en nepalí: permite registrar solicitudes o llamadas telefónicas de forma local y privada con dependencia mínima de hardware.
- Investigación lingüística y crowdsourcing: sirve para transcribir corpus de OpenSLR 54 o Common Voice en procesos de etiquetado, con un rendimiento del 97,2 % en números y 88,7 % en topónimos.
- Insertar una nota más de uso formativo.
- Educación y formación bilingüe: permite transcribir audio mixto nepalí-inglés (86,0 % de acierto en este escenario según la model card) en aulas o materiales docentes.
- Herramientas de accesibilidad para hablantes de nepalí sin conexión: permite dictado o transcripción de voz en dispositivos modestos usando la interacción por `transcribe.cpp`.

## Benchmarks y rendimiento
La model card publica comparativas de porcentaje de acierto (100 menos la tasa de error) frente al modelo base SraVaani 1.0:

| Test | Clips | SraVaani 1.0 | Karnali Transcribe |
|---|---:|---:|---:|
| Números | 327 | 62,4 | **97,2** |
| Topónimos | 300 | 73,0 | **88,7** |
| Inglés | 200 | 84,8 | **86,5** |
| Nepalí e inglés juntos | 150 | 49,9 | **86,0** |
| Oraciones cotidianas (FLEURS) | 105 | 71,5 | **72,4** |

La model card advierte de que, aunque ningún clip de test estuvo en el entrenamiento, la mayoría de los hablantes de los clips de topónimos sí aparece en otros datos de entrenamiento.

## Requisitos de hardware
- Tamaño del fichero GGUF Q5: 389 MB; con pesos completos en fp32 los metadatos indican ≈444 M parámetros.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño en Q5 debería caber en GPU de consumo de 4–6 GB o incluso en CPU.
- GPU recomendadas: no disponible; el diseño está pensado para equipos convencionales y ejecución offline.
- Opciones de despliegue: `transcribe.cpp` (Python) y ficheros GGUF; no se documentan otros runners como vLLM, llama.cpp, Ollama o TGI para este formato ASR.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---:|---|---|
| Karnali Transcribe | ≈444 M | nepalí, inglés | CC BY-SA 4.0 | Hugging Face, GGUF Q5 (389 MB) | Mejoras en números y mezcla nepalí-inglés según su model card |
| SraVaani 1.0 (ARTPARK-IISc) | no disponible | no disponible | MIT | Hugging Face | Modelo base del ajuste; obtiene 62,4 en números y 49,9 en mezcla |
| Otros ASR multilingües | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos para comparar |

## Limitaciones y advertencias
- El habla rápida es un punto débil: a 1,6 veces la velocidad normal acierta 64 de cada 100 palabras según la model card.
- Las palabras inglesas incrustadas en nepalí presentan confusión (por ejemplo, `जर्नल` transcrito como `जनरल`).
- Solo admite nepalí e inglés; no cubre otros idiomas.
- Riesgo de alucinación y errores en nombres propios si no se proporciona un vocabulario de referencia.
- Restricción de licencia: CC BY-SA 4.0 exige atribución y compartir modificaciones bajo la misma licencia; el uso comercial está permitido según la model card, pero con esas condiciones. El vocabulario de nombres asociado se rige por ODbL 1.0.
- En los tests de topónimos la mayoría de hablantes estaba presente en el entrenamiento, por lo que la mejora puede sobreestimar el rendimiento en condiciones reales.
- No se especifican los speakers ni dominios fuera de los conjuntos OpenSLR 54, Common Voice y FLEURS.

## Enlaces
- [Hugging Face: adarshaacharya/karnali-transcribe](https://huggingface.co/adarshaacharya/karnali-transcribe)
- [Modelo base: ARTPARK-IISc/SraVaani-1.0](https://huggingface.co/ARTPARK-IISc/SraVaani-1.0)
- [transcribe.cpp (GitHub)](https://github.com/handy-computer/transcribe.cpp)
- [OpenSLR 54](https://www.openslr.org/54/)
- [Common Voice (Mozilla)](https://commonvoice.mozilla.org/en/datasets)
- [FLEURS](https://huggingface.co/datasets/google/fleurs)
- [OpenStreetMap copyright](https://www.openstreetmap.org/copyright)
- [Wikipedia nepalí](https://ne.wikipedia.org)
- [Licencia CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
