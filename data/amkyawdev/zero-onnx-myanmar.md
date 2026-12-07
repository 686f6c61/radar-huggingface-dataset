# amkyawdev/zero-onnx-myanmar

## Resumen

Zero ONNX es un modelo de síntesis de voz (text-to-speech) de una sola voz llamado `lwan-way`, desarrollado por el usuario amkyawdev y publicado en Hugging Face. Convierte texto en birmano (myanmar) e inglés en audio de 24 kHz y está empaquetado en formato ONNX para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU ni conexión a internet. El repositorio ocupa aproximadamente 0,2 GB y se distribuye con licencia Apache-2.0.

El modelo se estructura en dos grafos ONNX: un encoder que procesa texto, duraciones y prosodia, y un decoder que genera la forma de onda a 24 kHz. La voz se parametriza mediante un fichero `voice.json` que contiene el vocabulario, siete vectores de estilo y los centros de bins de longitud. Es relevante para escenarios de síntesis de voz birmana en dispositivos con recursos limitados, un idioma con escasa cobertura en el ecosistema TTS open source.

La información disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es muy limitada: la model card solo describe el contrato de entrada/salida y las limitaciones de las funciones de estilo. No se han publicado resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder en dos grafos ONNX (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentación por frases, párrafos y líneas en el toolkit) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | birmano (my) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `voice.json`) |

## Arquitectura y entrenamiento

El modelo se distribuye como dos sesiones ONNX independientes: `encoder.onnx`, que recibe el texto junto con duraciones y parámetros de prosodia, y `decoder.onnx`, que sintetiza la forma de onda a 24 kHz. La voz `lwan-way` se define en `voice.json`, que incluye el vocabulario, siete vectores de estilo y los centros de bins de longitud usados para el ajuste temporal. No se especifica si la arquitectura subyacente es un transformer, un modelo acústico tipo VITS o Tacotron, ni el número de parámetros.

En el preprocesado, el inglés usa G2P basado en misaki y eSpeak, mientras que el birmano incorpora su propio G2P. El toolkit asociado realiza detección de idioma, normalización de números y símbolos, segmentación por frases, párrafos y líneas, y generación de tiempos para subtítulos SRT. No hay información pública sobre volumen de datos de entrenamiento, composición del corpus ni si se aplicaron técnicas de RLHF o ajuste fino con preferencias. Los estilos y emociones son controles de prosodia DSP, no tokens nativos del modelo.

## Capacidades

- Síntesis de voz en birmano e inglés con una única voz (`lwan-way`) a 24 kHz.
- Detección automática de idioma y normalización de números y símbolos dependiente del idioma.
- G2P integrado para birmano y G2P inglés mediante misaki y eSpeak.
- Segmentación de texto en frases, párrafos y líneas.
- Generación de marcas de tiempo para subtítulos SRT.
- Siete vectores de estilo y presets de emoción implementados como controles DSP de prosodia.
- Ejecución offline en CPU mediante ONNX Runtime, con guía específica para Android.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de TTS.
- No dispone de tokens nativos de emoción ni de expresiones no verbales (risa, llanto, suspiro, respiración).

## Casos de uso

- Lectura de contenidos en birmano para aplicaciones móviles offline: al ejecutarse en CPU con ONNX Runtime y ocupar 0,2 GB, puede integrarse en apps Android para leer noticias o artículos sin conexión.
- Accesibilidad para personas con discapacidad visual: síntesis de texto en birmano e inglés con segmentación por frases, adecuada para lectores de pantalla en dispositivos de gama baja.
- Generación de subtítulos SRT: el toolkit produce marcas de tiempo por frase y línea, útil para doblaje o subtitulado automático de vídeo en birmano.
- Asistentes de voz embebidos: la voz única y el bajo consumo permiten integrar respuestas habladas en dispositivos IoT o sistemas de navegación sin GPU.
- Localización de contenido educativo bilingüe birmano-inglés: la detección de idioma y la normalización de números facilitan la lectura de materiales mixtos.
- Prototipado de interfaces conversacionales: los siete vectores de estilo permiten variar la prosodia (aunque de forma aproximada vía DSP) para pruebas de experiencia de usuario.
- Generación de audio para audiolibros de bajo coste: la segmentación por párrafos y la ejecución en CPU abaratan el procesado por lotes de textos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecución en CPU mediante ONNX Runtime.
- Tamaño del repositorio: aproximadamente 0,2 GB, lo que sugiere un modelo ligero apto para dispositivos con poca memoria.
- GPU recomendadas: no son necesarias; no se documenta aceleración por GPU.
- Cabe en cualquier dispositivo consumer con CPU moderna y al menos unos cientos de MB de RAM libre; se documenta soporte para Android.
- Opciones de despliegue: ONNX Runtime (Python y Android según `docs/android.md`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamaño | Licencia | Ejecución |
|---|---|---|---|---|---|
| Zero ONNX (este) | TTS encoder-decoder ONNX | my, en | ~0,2 GB (repo) | Apache-2.0 | CPU, ONNX Runtime |
| Piper | TTS ONNX | múltiples (sin birmano documentado) | variable, decenas de MB por voz | MIT | CPU, ONNX Runtime |
| Coqui TTS (XTTS) | TTS multiidioma | múltiples | cientos de MB a GB | MPL-2.0 / CPML | CPU/GPU |
| eSpeak NG | TTS formántico | múltiples, incluido birmano | muy pequeño | GPL-3.0 | CPU |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo que permitan una comparación cuantitativa con Piper, XTTS o eSpeak NG. La principal ventaja de Zero ONNX frente a Piper y XTTS es el soporte nativo de birmano con licencia permisiva; frente a eSpeak NG, la salida es una forma de onda neuronal a 24 kHz en lugar de síntesis formántica.

## Limitaciones y advertencias

- Una sola voz (`lwan-way`): no hay clonación ni selección de hablante.
- Los estilos y emociones son aproximaciones DSP, no tokens nativos; `breathiness` e `intonation` son solo metadatos y no afectan a la síntesis de forma real.
- Las expresiones no verbales (risa, llanto, suspiro, respiración) requieren assets grabados externos.
- El cambio de tono requiere ffmpeg en el toolkit Python y DSP nativo en Android.
- Riesgo de alucinación o artefactos acústicos en textos largos o fuera de dominio: no se documenta evaluación de calidad.
- Cobertura limitada a birmano e inglés; otros idiomas no están soportados.
- No hay información sobre sesgos del corpus de entrenamiento ni sobre la calidad de la G2P en casos ambiguos.
- Licencia Apache-2.0 permite uso comercial, pero deben conservarse los ficheros `LICENSE` y `NOTICE`; la voz se usa con consentimiento del hablante, lo que conviene verificar para usos derivados.
- Sin benchmarks publicados: la idoneidad para producción debe validarse con pruebas propias de inteligibilidad y naturalidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/amkyawdev/zero-onnx-myanmar
- Documentación de contrato de entrada/salida para Android: `docs/android.md` dentro del repositorio
- ONNX Runtime: https://onnxruntime.ai/
- misaki (G2P inglés): https://github.com/hexgrad/misaki
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
