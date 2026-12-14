# CaptionSmith/indic-conformer-600m-int8-onnx

## Resumen

indic-conformer-600m-int8-onnx es una versión cuantizada a int8 del modelo de reconocimiento automático del habla ai4bharat/indic-conformer-600m-multilingual, desarrollado originalmente por AI4Bharat (IIT Madras). El repositorio lo publica el usuario CaptionSmith y su única aportación es el repackaging: convierte el encoder ONNX de 2,4 GB en fp32 (con datos externos) a un único fichero int8 autocontenido de 0,62 GB, manteniendo intactos el decodificador CTC, las cabezas por idioma, el preprocesador y el código remoto.

El objetivo es claro y práctico: el encoder original en fp32 requiere unos 2,6 GB residentes, lo que resulta inviable en dispositivos de 8 GB que además tienen que alojar un LLM. La cuantización dinámica reduce el pico de memoria (RSS) a aproximadamente 1,1 GB y acelera la carga unas 3 veces, con un coste medido de en torno a +0,5 puntos de WER en uno de seis clips conversacionales comprobados (el resto idénticos bit a bit).

El modelo base es un Conformer de aproximadamente 600 millones de parámetros especializado en ASR multilingüe para 12 idiomas indios, con licencia MIT. Esta variante hereda esa licencia y está pensada para escenarios de inferencia en el borde con memoria limitada, no para entrenamiento ni para ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder convolucional + autoatención) con decodificador CTC y cabezas por idioma |
| Parametros totales | ~600 M (modelo base); tamaño del encoder int8: 0,62 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | int8 dinamica (QInt8 sobre pesos) via onnxruntime; encoder empaquetado en un unico fichero |
| Idiomas soportados | hi, bn, ta, as, gu, kn, ml, mr, or, pa, te, ur (12 idiomas indios) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder int8 autocontenido); requiere trust_remote_code |
| Tamano del repo | 0,8 GB |
| Modelo base | ai4bharat/indic-conformer-600m-multilingual |

## Arquitectura y entrenamiento

El modelo base es un Conformer, una arquitectura que combina bloques convolucionales con autoatención para capturar dependencias locales y globales en la señal de audio. Sobre el encoder se sitúa un decodificador CTC y cabezas específicas por idioma, lo que permite transcribir habla en 12 lenguas indias con un único modelo multilingüe. Esta variante no reentrena ni modifica el modelo: solo cuantiza dinámicamente los pesos del encoder a int8 con onnxruntime y lo empaqueta en un fichero único.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del corpus, ni si hubo etapas de ajuste supervisado adicional. La innovación técnica de este repositorio es exclusivamente de despliegue: la cuantización dinámica QInt8 reduce el tamaño del encoder de 2,4 GB a 0,62 GB y el pico de memoria de ~2,6 GB a ~1,1 GB, acelerando la carga ~3×. El coste de calidad medido es de aproximadamente +0,5 puntos de WER en uno de seis clips de verificación.

## Capacidades

- Reconocimiento automático del habla (ASR) en 12 idiomas indios: hindi, bengalí, tamil, asamés, guyaratí, canarés, malabar, maratí, oriya, panyabí, telugu y urdu.
- Decodificación CTC mediante el método `"ctc"` expuesto en la interfaz del modelo.
- Selección de idioma explícita en la llamada de inferencia (segundo argumento del modelo).
- Entrada de audio mono a 16 kHz en forma de tensor.
- Ejecución en memoria limitada gracias al encoder int8 autocontenido.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de notas de voz en el borde: el caso original del proyecto voice-note-digester, donde el modelo convive con un LLM en un dispositivo de 8 GB; el encoder int8 deja margen de memoria para el modelo de lenguaje.
- Subtitulado de reuniones en lenguas indias: el soporte de 12 idiomas permite transcribir conversaciones multilingües con una sola instancia y seleccionar el idioma por segmento.
- Asistentes de voz para atención al cliente: la inferencia con ~1,1 GB de pico de memoria permite desplegar el ASR junto a otros servicios en servidores modestos o en el dispositivo.
- Digitalización de archivos de audio históricos en hindi, tamil o telugu: el decodificador CTC produce transcripciones alineadas temporalmente que facilitan la indexación y búsqueda.
- Aplicaciones móviles o embebidas de dictado: la reducción de tamaño a 0,62 GB y la carga ~3× más rápida encajan en arranques en frío de apps en dispositivos con poca RAM.
- Pipelines de moderación de contenido en audio: transcripción rápida de clips cortos para clasificación posterior, con el menor coste de memoria posible.
- Prototipado de investigación en ASR multilingüe indio: al ser una copia fiel del modelo base con licencia MIT, sirve como punto de partida sin necesidad de descargar los 2,4 GB en fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una medición interna de calidad: un incremento de WER de aproximadamente +0,5 puntos en uno de seis clips conversacionales comprobados, con el resto de clips idénticos bit a bit respecto al modelo en fp32.

## Requisitos de hardware

- VRAM/RAM estimada: pico de memoria (RSS) de ~1,1 GB con el encoder int8, frente a ~2,6 GB del encoder fp32.
- Cabe en dispositivos de 8 GB junto a un LLM, que es precisamente el escenario para el que se creó.
- GPU recomendadas: no especificadas en la información; al ejecutarse con onnxruntime, puede correr en CPU y en GPU compatibles con ONNX Runtime.
- Opciones de despliegue: transformers con `trust_remote_code=True` y onnxruntime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica una carga ~3× más rápida respecto al fp32.
- Tamaño en disco: 0,8 GB de repositorio, con encoder int8 de 0,62 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CaptionSmith/indic-conformer-600m-int8-onnx | ~600 M | no disponible | 12 indios | MIT | ONNX int8 |
| ai4bharat/indic-conformer-600m-multilingual (base) | ~600 M | no disponible | 12 indios | MIT | fp32 (2,4 GB encoder) |
| Whisper large-v3 (referencia ASR multilingüe) | ~1,55 B | 30 s de audio | ~99 | MIT | safetensors, etc. |
| Whisper small | ~244 M | 30 s de audio | ~99 | MIT | safetensors, etc. |

La comparativa con Whisper es orientativa: Whisper cubre muchos más idiomas y tiene benchmarks públicos amplios, mientras que esta variante está especializada en lenguas indias y optimizada para memoria. No se dispone de datos de rendimiento comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre 12 idiomas indios; no soporta castellano ni otras lenguas.
- El WER puede degradarse ligeramente respecto al fp32 (≈ +0,5 puntos en uno de seis clips medidos); no hay evaluación sistemática publicada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene auditar antes de usarlo en producción.
- El modelo está pensado para inferencia, no para entrenamiento ni ajuste fino.
- No se documentan sesgos específicos, pero al ser un ASR multilingüe indio puede presentar diferencias de rendimiento entre idiomas y acentos.
- Riesgo de alucinación inherente a los modelos CTC en audio con ruido o silencios largos; no se han publicado métricas al respecto.
- La licencia MIT permite uso comercial, pero el crédito del modelo corresponde a AI4Bharat; este repositorio solo repaqueta.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CaptionSmith/indic-conformer-600m-int8-onnx
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- AI4Bharat: https://ai4bharat.iitm.ac.in/
- Proyecto voice-note-digester: https://github.com/yashwork-byte/voice-note-digester
