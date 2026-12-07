# Abkass/lfm2-tts-v3-android

## Resumen

LFM2.5-350M-TTS V3 for Android es un paquete de inferencia en formato ONNX pensado para ejecutar síntesis de voz (text-to-speech) en dispositivos Android. Lo publica el usuario Abkass en Hugging Face y redistribuye componentes de un modelo upstream denominado LFM2.5-350M-TTS V3, del que deriva un generador cuantizado a Q4 y un decodificador SNAC a 24 kHz. El objetivo es claro: ofrecer TTS local, sin dependencia de la nube, en hardware móvil.

El paquete combina tres piezas: el generador ONNX cuantizado (`model_q4.onnx` más sus pesos externos `model_q4.onnx_data`), el tokenizador (`tokenizer.json`) y el decodificador de audio SNAC de 24 kHz en ONNX. El generador ocupa unos 273 MB de pesos externos y el decodificador unos 52 MB, lo que da un total de repositorio de 0,3 GB. Esta estructura por bloques permite cargar el modelo con `onnxruntime` en Android.

La relevancia del artefacto está en su enfoque de despliegue: cuantización Q4, formato ONNX y decodificador neuronal de audio SNAC, una combinación habitual para TTS en el borde. No obstante, la información publicada por el autor es muy escasa: no se detallan parámetros totales, contexto, idiomas soportados ni licencia del generador, lo que limita cualquier evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (generador TTS en ONNX; decodificador SNAC) |
| Parametros totales | No disponible (el nombre sugiere 350M, sin confirmar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (generador); decodificador SNAC sin cuantizar declarada |
| Idiomas soportados | No disponible (la etiqueta "bambara" aparece en los tags) |
| Licencia | No disponible para el generador; decodificador SNAC bajo MIT |
| Formato de pesos | ONNX (con pesos externos `.onnx_data`) y tokenizer JSON |
| Tamano del repositorio | 0,3 GB |
| Frecuencia de muestreo de audio | 24 kHz (decodificador SNAC) |
| Runtime | onnxruntime |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del generador más allá de que se distribuye como grafo ONNX cuantizado a Q4. El nombre del modelo sugiere una variante de 350 millones de parámetros, pero el autor no confirma esta cifra ni describe la familia arquitectónica (transformer, híbrida u otra). Tampoco se documentan datos de entrenamiento, número de tokens, composición del corpus ni si hubo etapas de RLHF o DPO.

El componente de audio sí está identificado: un decodificador SNAC (un codec neuronal de audio) a 24 kHz, publicado por `onnx-community` bajo licencia MIT. SNAC convierte tokens discretos en forma de onda, lo que encaja con un generador que produce tokens de audio en lugar de muestras directas. El paquete incluye además un tokenizador de texto de unos 10 MB, pero no se especifica su vocabulario ni los idiomas cubiertos.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida de audio a 24 kHz.
- Ejecución local en Android mediante `onnxruntime`, sin llamadas a servicios externos.
- Generador cuantizado a Q4 para reducir huella de memoria y almacenamiento.
- Decodificación de audio mediante SNAC, orientada a tokens discretos.
- Posible soporte de bambara según los tags del repositorio (no confirmado en la model card).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de notificaciones en voz alta en una app Android: el paquete ONNX puede cargarse con `onnxruntime` y sintetizar el texto de la notificación en local, sin enviar contenido del usuario a un servidor.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla móviles que necesitan TTS de baja latencia y funcionamiento offline.
- Asistentes de voz embebidos en apps de productividad: dictado de recordatorios o respuestas habladas en un asistente que ya corre en el dispositivo y no puede depender de conectividad.
- Aprendizaje de idiomas: reproducción de frases en bambara (si se confirma el soporte) para apps de vocabulario con audio generado bajo demanda.
- Sistemas de navegación o conducción: instrucciones habladas generadas en el propio teléfono, con independencia de la cobertura de red.
- Prototipado de TTS en el borde: base para experimentar con cuantización Q4 y decodificadores SNAC en pipelines de investigación sobre síntesis de voz eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos del generador suman unos 273 MB (Q4) y el decodificador SNAC unos 52 MB; el consumo en ejecución depende del runtime y del buffer de audio, no documentado.
- GPU recomendadas: no aplica de forma específica; el destino declarado es Android con `onnxruntime`, por lo que se espera ejecución en CPU o en aceleradores móviles (NNAPI, GPU integrada).
- Compatibilidad con GPU de consumo: el tamaño reducido sugiere que podría ejecutarse en equipos de escritorio con CPU, pero no hay datos de latencia ni de soporte de aceleración.
- Opciones de despliegue: `onnxruntime` (Android, escritorio y servidor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información publicada no permite identificar alternativas comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia del generador no está declarada; el autor indica que se redistribuye "con permiso" y remite a la fuente upstream, pero no concreta los términos de uso comercial.
- El decodificador SNAC sí es MIT, pero eso no cubre el generador ni el tokenizador.
- No se documentan idiomas soportados de forma fiable; la etiqueta "bambara" no está confirmada en la model card.
- No hay información sobre sesgos, calidad de síntesis, naturalidad ni robustez ante texto fuera de dominio.
- Riesgo de alucinación o de pronunciación incorrecta inherente a cualquier TTS sin evaluación publicada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: no hay evidencia de uso en producción ni de validación por la comunidad.
- La estructura de rutas (`lfm2-tts-v3/df8dfe.../ort-q4/`) exige mantener el generador y sus pesos externos juntos; un empaquetado incorrecto rompe la carga.
- No se especifican requisitos de memoria en ejecución ni latencia, lo que impide garantizar un rendimiento aceptable en dispositivos de gama baja.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abkass/lfm2-tts-v3-android
- Fuente upstream del generador ONNX: https://huggingface.co/Panga-Azazia/LFM2.5-350M-TTS-v3-ONNX/tree/df8dfe3131e226b209a90d164138f37db6071de8
- Decodificador SNAC ONNX: https://huggingface.co/onnx-community/snac_24khz-ONNX/tree/f317cdff7efb7b2a63148c9e68bbb0320fe629a1
