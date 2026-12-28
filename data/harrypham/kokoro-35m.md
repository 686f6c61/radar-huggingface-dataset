# harrypham/kokoro-35m

## Resumen
Kokoro-35M English es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado por Harry Pham en Melipy AI Labs, derivado mediante destilacion y recorte de `hexgrad/Kokoro-82M` (licencia Apache-2.0). Su objetivo es reducir el coste computacional de la sintesis neuronal para permitir inferencia en tiempo real en CPU de telefonos y portatiles, sin GPU ni NPU.

Aunque la denominacion comercial es "35M", el modelo final tiene 43.4 millones de parametros: conserva 28.5M del lado de texto de Kokoro-82M (fonemas, timing, prosodia) y sustituye el decodificador de audio por uno nuevo de 14.9M entrenado para reproducir el audio del profesor. Se distribuye como un unico fichero ONNX de 45.6 MB con pesos INT8 (algunas capas sensibles en FP16), seis voces predefinidas y salida a 24 kHz.

Es relevante porque reduce a la mitad el tamano del modelo original manteniendo el pipeline de fonemizacion (misaki) y logrando factores de tiempo real (RTF) inferiores a 1 en CPU de movil (0.36-0.53 en un Galaxy S22 con 4 hilos), lo que habilita TTS neuronal en dispositivos sin acelerador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; derivada de StyleTTS 2 (modulo de texto/prosodia de Kokoro-82M + decodificador de audio destilado) |
| Parametros totales | 43.4 millones (28.5M conservados de Kokoro-82M + 14.9M del nuevo decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto textual; limite de 508 fonemas por llamada |
| Tipos de cuantizacion | INT8 con capas sensibles en FP16 (fichero ONNX incluido) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, 45.6 MB), tablas de voz en `voices.bin` (float32, forma 6 x 510 x 1 x 256) |

## Arquitectura y entrenamiento
El modelo parte de Kokoro-82M, que a su vez se basa en la arquitectura StyleTTS 2. Kokoro-35M conserva sin cambios el lado de texto de Kokoro-82M (conversion de texto a fonemas via misaki, modelado de timing y prosodia) y sustituye unicamente el decodificador que genera la forma de onda por uno mas pequeno de 14.9M de parametros, entrenado mediante destilacion para imitar el audio producido por el decodificador original de Kokoro-82M (el "profesor").

La compresion posterior aplica cuantizacion INT8 a los pesos, manteniendo en FP16 las capas consideradas sensibles para preservar la calidad. Las tablas de voz (`voices.bin`) se toman directamente de Kokoro-82M (float32, 6 x 510 x 1 x 256). El codigo de datos, entrenamiento, exportacion y compresion se publica en la carpeta `training/` del repositorio. No se especifica el numero de tokens, composicion del dataset ni si se empleo RLHF/DPO; la model card remite a la de Kokoro-82M para los datos de audio del modelo base.

## Capacidades
- Sintesis de voz (text-to-speech) en ingles a 24 kHz a partir de texto.
- Seis voces preentrenadas: tres femeninas americanas (`af_heart`, `af_bella`, `af_sarah`), una masculina americana (`am_michael`), una femenina britanica (`bf_emma`) y una masculina britanica (`bm_george`).
- Ejecucion en CPU sin GPU ni NPU; la libreria Python no requiere PyTorch.
- Inferencia en tiempo real o superior en CPU de movil (RTF 0.36-0.53 en Galaxy S22 con 4 hilos).
- Fonemizacion con misaki (descarga `en_core_web_sm` de spaCy en el primer uso); fallback opcional a eSpeak NG para palabras fuera de diccionario.
- No soporta control de emociones, clonacion de voz, tool calling ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso
- Accesibilidad en movil: leer en voz alta notificaciones, mensajes o pantallas para usuarios con discapacidad visual, aprovechando que el modelo cabe en 45.6 MB y funciona en CPU sin acelerador.
- Aprendizaje de idiomas: generacion de audios de pronunciacion en ingles americano y britanico con distintas voces para practicar comprension y repeticion en aplicaciones offline.
- Asistentes de voz on-device: sintetizar respuestas de un asistente local en telefonos sin enviar texto a la nube, con latencia inferior al tiempo real en la mayoria de CPUs modernas.
- Videojuegos y avatares: voces sinteticas para dialogos de NPC en juegos moviles o de escritorio donde el presupuesto de rendimiento y memoria es limitado.
- Lectura de documentos y articulos: convertir texto a audio en portatiles o e-readers, dividiendo el texto por frases para respetar el limite de 508 fonemas por llamada.
- Pruebas y prototipado de interfaces conversacionales: generar audios de prueba rapidos para validar flujos de UX de voz sin depender de servicios externos.

## Benchmarks y rendimiento
Evaluacion publicada por el autor: 82 palabras sueltas y 16 frases por voz, transcritas con Whisper base.en (INT8), en una unica ejecucion. El RTF se midio en CPU de Apple M5 Pro (valores <1 indican mas rapido que tiempo real); se indica ademas un RTF de 0.36-0.53 en Galaxy S22 con 4 hilos y de 1.8-2.2 usando solo los nucleos lentos.

| Voz | Palabras correctas | Palabras dificiles correctas | WER en frases | RTF (2 hilos) | RTF (4 hilos) |
|---|---|---|---|---|---|
| `af_heart` | 84% | 80% | 0.0% | 0.141 | 0.090 |
| `bf_emma` | 79% | 80% | 0.0% | No disponible | No disponible |
| `af_bella` | 76% | 72% | 1.4% | No disponible | No disponible |
| `am_michael` | 76% | 72% | 1.4% | 0.192 | 0.093 |
| `af_sarah` | 67% | 65% | 0.0% | No disponible | No disponible |
| `bm_george` | 50% | 50% | 0.0% | 0.127 | 0.097 |

El autor advierte que las puntuaciones de palabras incluyen errores del propio reconocedor y solo son comparables dentro de esta tabla. No hay comparativa directa con Kokoro-82M ni prueba de escucha ciega.

## Requisitos de hardware
- Almacenamiento: fichero ONNX de 45.6 MB; repositorio completo de aproximadamente 0.1 GB.
- RAM: el programa de benchmark en Galaxy S22 uso 360 MB; en portatil y escritorio el consumo sera menor en la practica pero no se detalla cifra concreta.
- GPU: no requiere GPU ni NPU; funciona en CPU. No se especifican GPU recomendadas porque el diseno es CPU-first.
- Cabe en cualquier dispositivo consumer (telefonos Android como Galaxy S22, portatiles Apple M5 Pro, etc.); no se han medido telefonos de gama baja ni iPhone.
- Opciones de despliegue: runtime ONNX (la libreria `onnx` de Python y `infer.py` del repositorio usando el paquete `onnx` o `onnxruntime`; la model card no detalla el runtime exacto). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un TTS.
- Latencia: RTF 0.090-0.097 con 4 hilos en Apple M5 Pro y 0.36-0.53 en Galaxy S22 con 4 hilos; en los nucleos lentos del S22, RTF 1.8-2.2 (mas lento que tiempo real). Throughput no especificado.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el propio modelo declara su relacion con Kokoro-82M (mismo pipeline, 43.4M frente a 82M parametros, mismo licencia Apache-2.0, mismo limite de fonemas).

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kokoro-35M (este) | 43.4M | 24 kHz, 6 voces, <=508 fonemas | Apache-2.0 | HF `harrypham/kokoro-35m` |
| Kokoro-82M | 82M | 24 kHz, voces base | Apache-2.0 | HF `hexgrad/Kokoro-82M` |
| Otros modelos TTS comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo soporta ingles.
- No ofrece control emocional ni clonacion de voz.
- Pronunciacion dependiente de misaki; nombres raros pueden pronunciarse mal. eSpeak NG es opcional y su licencia es GPL-3.0-or-later, no incluida en el repo.
- Limite de 508 fonemas por llamada: hay que dividir textos largos en frases.
- `bm_george` rinde mal en palabras sueltas (50%); `af_sarah` es la siguiente mas debil. El autor no usa `bm_george` en sus aplicaciones.
- En los nucleos lentos del Galaxy S22 el modelo es mas lento que tiempo real (RTF 1.8-2.2); telefonos de gama baja e iPhone no medidos.
- La evaluacion no es una prueba ciega y las puntuaciones de palabras incluyen errores del reconocedor Whisper; no hay comparacion directa de calidad subjetiva frente a Kokoro-82M.
- Riesgo de alucinacion de pronunciacion no evaluado; la model card pide indicar a los oyentes que la voz es sintetica y prohibe su uso para suplantar personas o enganar.
- Licencia Apache-2.0 permisiva, compatible con uso comercial, pero se debe conservar el aviso y atribucion a Kokoro-82M, StyleTTS 2 y misaki.
- No es un lanzamiento oficial de hexgrad; el autor declara no estar afiliado.

## Enlaces
- [Modelo en Hugging Face: harrypham/kokoro-35m](https://huggingface.co/harrypham/kokoro-35m)
- [Modelo base: hexgrad/Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M)
- [misaki (texto a fonemas)](https://github.com/hexgrad/misaki)
- [StyleTTS 2 (arquitectura base)](https://github.com/yl4579/StyleTTS2)
