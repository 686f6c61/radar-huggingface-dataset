# amkyawdev/zero-onnx-myanmar

## Resumen

Zero ONNX es un paquete de síntesis de voz neuronal (text-to-speech) offline y bilingüe para birmano (Myanmar) e inglés, publicado por el usuario amkyawdev en Hugging Face bajo licencia Apache-2.0. El modelo se distribuye como grafos ONNX que se ejecutan en CPU mediante ONNX Runtime, sin necesidad de GPU ni de llamadas a API externas en tiempo de inferencia. El repositorio ocupa 0,9 GB e incluye los frontends de texto necesarios para la normalización y la conversión grafema-fonema.

La arquitectura sigue el esquema StyleTTS2: un encoder que produce duraciones, prosodia y representaciones de texto, y un decoder que genera la forma de onda a 24 kHz en mono. Incorpora cuatro voces en birmano (Shoon, Thazin, Ko Banyar y Htet Myat), procedentes de Nara Mini v1, que también pueden leer texto en inglés. Además, el paquete permite cargar voces Piper/VITS desde el repositorio amkyawdev/zero-lite-v1 con la misma cadena de frontend y mejora de audio.

Su relevancia radica en cubrir un caso poco atendido: TTS neuronal de calidad para birmano que funciona completamente en local y en CPU, con control de prosodia (velocidad, tono y volumen) y postprocesado de audio integrado (denoise espectral, filtro paso alto a 60 Hz, shelf de presencia y normalización de sonoridad). El modelo se publicó en diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2-style encoder/decoder exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx), JSON de metadatos por voz |
| Frecuencia de muestreo | 24 kHz mono |
| Voces incluidas | 4 (Shoon, Thazin, Ko Banyar, Htet Myat) |
| Runtime | ONNX Runtime (CPU) |
| Dependencias | numpy, onnxruntime y dependencias de G2P en inglés |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo StyleTTS2 exportada a grafos ONNX. El encoder recibe el texto procesado y genera duraciones, parámetros de prosodia y representaciones de texto; el decoder convierte esas representaciones en una forma de onda de 24 kHz. Cada voz dispone de un archivo voice.json con su vocabulario, vectores de estilo y centros de bins de longitud, lo que permite cambiar de voz sin recargar la arquitectura. Las cuatro voces provienen de Nara Mini v1 (Apache-2.0).

El frontend de texto incluye G2P para birmano, verbalización de números, manejo de nombres y léxico; para inglés se apoya en misaki y eSpeak. La normalización es consciente del idioma, de modo que números, símbolos, URLs y correos electrónicos se leen en el idioma correcto. En el postprocesado se aplican denoise espectral, filtro paso alto a 60 Hz, shelf de presencia y normalización de sonoridad en el momento de la síntesis.

Para las voces Piper/VITS, el backend pliega consonante + asat en un único token de coda (rango U+E000..), por lo que el texto debe pasar por el mismo plegado que en entrenamiento; run.py lo hace automáticamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz neuronal offline en birmano e inglés en un mismo paquete.
- Cuatro voces en birmano (Shoon, Thazin, Ko Banyar y Htet Myat), todas capaces de leer texto en inglés.
- Control de prosodia: velocidad, tono y volumen aplicados tras la síntesis.
- Normalización consciente del idioma para números, símbolos, URLs y correos electrónicos.
- Postprocesado de audio integrado: denoise espectral, filtro paso alto a 60 Hz, shelf de presencia y normalización de sonoridad.
- Soporte de voces Piper/VITS desde amkyawdev/zero-lite-v1, con selección de persona mediante --speaker y control de variación de voz y ritmo con --noise-scale y --noise-w.
- Ejecución en CPU mediante ONNX Runtime, sin llamadas a API en inferencia.
- API de Python (synthesize_voice, synthesize_to_file, voices) y CLI (run.py).
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento, al ser un modelo exclusivamente TTS.

## Casos de uso

- Lectura de noticias y contenidos en birmano: el modelo puede convertir artículos o boletines en audio con una de las cuatro voces disponibles, ejecutándose en local sin coste por petición ni dependencia de servicios externos.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, permite leer texto birmano e inglés en tiempo real en CPU, lo que facilita su despliegue en equipos sin GPU.
- Atención al cliente y avisos automáticos: generación de mensajes de voz pregrabados o dinámicos en birmano para sistemas de telefonía o notificaciones, con control de velocidad y volumen para adaptarse al canal.
- Aprendizaje de idiomas: reproducción de frases en birmano e inglés con ajuste de velocidad (por ejemplo, --speed 0.95) para práctica de pronunciación y dictado.
- Doblaje y locución de bajo coste: producción de pistas de voz para vídeos, audiolibros o material formativo con varias voces y control de tono, usando el postprocesado integrado para obtener audio limpio.
- Integración en pipelines de datos: uso de la API de Python para sintetizar lotes de texto en servidores sin GPU, por ejemplo para generar datasets de audio o pruebas automatizadas de sistemas de reconocimiento de voz.
- Sistemas embebidos y aplicaciones offline: al ejecutarse con ONNX Runtime en CPU y sin conexión, es adecuado para dispositivos con recursos limitados o entornos sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; el modelo está diseñado para funcionar sin GPU.
- VRAM estimada: no disponible (no requiere GPU para la inferencia estándar).
- GPU recomendadas: no disponible; no se documenta aceleración por GPU.
- Cabe en cualquier equipo con CPU moderna y suficiente RAM para cargar los grafos ONNX y el repositorio de 0,9 GB.
- Opciones de despliegue: ONNX Runtime (Python), CLI run.py y API de Python; soporte de voces Piper/VITS mediante el motor piper.
- Latencia y throughput estimados: no disponible. El parámetro threads de la API permite ajustar el paralelismo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Runtime | Licencia |
|---|---|---|---|---|---|
| Zero ONNX (amkyawdev) | TTS StyleTTS2 en ONNX | birmano, inglés | 4 | ONNX Runtime (CPU) | Apache-2.0 |
| Nara Mini v1 | TTS (origen de las voces) | birmano | no disponible | no disponible | Apache-2.0 |
| Piper/VITS (zero-lite-v1) | TTS VITS en ONNX | birmano | múltiples (packs) | ONNX Runtime (CPU) | no disponible |
| eSpeak NG | TTS basado en reglas | birmano, inglés y otros | 1 por idioma | CPU | GPL-3.0 |

La comparativa se limita a los proyectos mencionados en la documentación del modelo; no se dispone de datos de benchmarks que permitan comparar calidad objetiva entre ellos. Frente a eSpeak NG, Zero ONNX ofrece síntesis neuronal con prosodia controlable y postprocesado de audio, aunque su licencia Apache-2.0 es más permisiva que la GPL-3.0 de eSpeak NG.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones subjetivas (MOS) en la información disponible, por lo que la calidad percibida no está cuantificada.
- El modelo solo cubre birmano e inglés; no soporta otros idiomas.
- Las cuatro voces provienen de Nara Mini v1; no se documenta el proceso de entrenamiento ni los datos utilizados, lo que impide evaluar sesgos o cobertura lingüística.
- Riesgo de errores de pronunciación en nombres propios, siglas o texto no cubierto por el léxico y la normalización.
- Las voces Piper/VITS requieren que el texto pase por el plegado de consonante + asat; usar el backend sin run.py puede producir errores de síntesis.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- Aunque la licencia Apache-2.0 permite uso comercial, las voces Piper/VITS procedentes de zero-lite-v1 deben verificarse individualmente, ya que su licencia no se detalla en la información disponible.
- No se documentan límites de longitud de texto por síntesis ni comportamiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkyawdev/zero-onnx-myanmar
- Space de demostración: https://huggingface.co/spaces/amkyawdev/zero-onnx-space
- Repositorio de voces Piper/VITS: https://huggingface.co/amkyawdev/zero-lite-v1
