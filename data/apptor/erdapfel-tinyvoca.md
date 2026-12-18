# apptor/Erdapfel-TinyVoca

## Resumen

Erdapfel-TinyVoca es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por el usuario apptor como un ajuste fino de Kartoffel-TinyVoca de Sebastian Bodza. Su particularidad es que añade un acento austriaco ajustable mediante un parámetro continuo (`accent`), de modo que en 0 habla alemán estándar (Hochdeutsch) y en valores cercanos a 1,6 aplica un acento austriaco marcado. El modelo tiene 6,8 millones de parámetros, genera audio a 24 kHz y conserva las 74 voces del modelo base, a las que suma una fila de estilo `AT`.

Arquitectónicamente se apoya en tiny-voca, un modelo TTS compacto con encoder de fonemas, decoder de frames a mel y un vocoder NSF-iSTFTNet congelado heredado de Kartoffel. Su relevancia práctica radica en que se ejecuta en CPU y en el navegador mediante ONNX Runtime Web, con un peso de descarga de unos 35 MB, lo que lo hace adecuado para síntesis de voz local y privada sin subir texto a servidores externos. La licencia es CC BY 4.0 y el modelo se distribuye con código Python y una demo web completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (encoder de fonemas, decoder a mel y vocoder NSF-iSTFTNet) |
| Parámetros totales | 6.799.528 (aproximadamente 6,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | alemán (de), con acento austriaco ajustable |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors), ONNX (encoder, decoder y vocoder) y voices.bin |
| Frecuencia de muestreo | 24 kHz |
| Voces | 74 voces de Kartoffel más una fila de estilo `AT` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, con dos componentes principales: un encoder que convierte fonemas en estados ocultos y duraciones, y un decoder que transforma frames en mel, pitch y voicing. El vocoder NSF-iSTFTNet y el postnet son los originales de Kartoffel-TinyVoca y permanecen congelados durante el ajuste fino. El front end fonético es dizione, el fonemizador propio de Kartoffel, sin eSpeak, con un léxico alemán construido a partir de Wiktionary y WikiPron.

El entrenamiento del acento se realizó con 3.239 clips de 26 hablantes austriacos de Mozilla Common Voice (CC0). Cada voz dispone de dos entradas: una a nivel de token, que modela pronunciación, duraciones y melodía, y otra a nivel de frame, que modela la identidad de la voz. Al hablar con acento `a`, la entrada de token de la voz `v` se interpola como `voices[v] + a * (voices[AT] - voices[v])`, mientras que la entrada de frame permanece fija. Además, se aplican reglas de sonido austriacas en `austrian.py` (s sorda, ä larga pronunciada como e, ch inicial como k y t/p/k suaves entre vocal y vocal átona) que se activan a partir de un acento de 0,5. Para preservar las voces originales se alternaron lotes austriacos con lotes de autodestilación en los que el Kartoffel congelado genera frases aleatorias con sus 74 voces. El ajuste duró 90.000 pasos en una única RTX 5060 Ti, aproximadamente 1,5 horas.

## Capacidades

- Síntesis de voz en alemán a 24 kHz con 74 voces predefinidas (por ejemplo, `m10` masculina grave, `f01` femenina clara, `m22` masculina informal, `f29` femenina cálida, `m07` narrador masculino).
- Acento austriaco controlable de forma continua mediante el parámetro `accent`: 0 corresponde a Hochdeutsch, 1,0 a acento leve y 1,6 a acento fuerte.
- Aplicación automática de reglas fonéticas austriacas a partir de `accent` 0,5.
- Ejecución en CPU y en navegador mediante ONNX Runtime Web 1.20.1, sin subir datos a servidores.
- Fonemización en Python (dizione) y en JavaScript (`dizione.js`), con equivalencia verificada en 3.030 de 3.030 frases de prueba.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Síntesis de voz local en el navegador: la demo `web/` permite generar audio sin backend, con descarga inicial de unos 35 MB que queda en caché; adecuado para aplicaciones de accesibilidad o lectura de textos donde la privacidad del contenido es prioritaria.
- Locución de contenidos en alemán estándar o austriaco: con 74 voces y control de acento se pueden generar narraciones, audiolibros o avisos adaptados a audiencias de Alemania o Austria sin grabar locutores.
- Prototipado rápido de interfaces de voz: al ejecutarse en CPU y pesar 6,8 M de parámetros, permite integrar TTS en entornos con recursos limitados o sin GPU dedicada.
- Generación de audio para pruebas automatizadas: el modelo puede producir clips de referencia en pipelines de test de sistemas de reconocimiento de voz o de evaluación de calidad.
- Aplicaciones educativas de alemán: el control de acento permite comparar pronunciación estándar y austriaca sobre el mismo texto para enseñanza de variantes.
- Integración en servicios web sin servidor de inferencia: los modelos ONNX (encoder, decoder y vocoder) y `voices.bin` pueden servirse como ficheros estáticos, reduciendo costes de infraestructura.
- Personalización de estilo por voz: la interpolación de la fila `AT` permite ajustar el grado de acento por voz, útil para simular hablantes de distintas regiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es una medición en Chrome headless: 12,5 segundos de habla se generaron en 1,9 segundos en una CPU de escritorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,8 M de parámetros y un repositorio de 0,1 GB, el modelo cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una RTX 5060 Ti, pero la inferencia está pensada para CPU.
- Cabe en GPU consumer: sí, por tamaño; también funciona íntegramente en CPU.
- Opciones de despliegue: Python con PyTorch, safetensors y soundfile; ONNX Runtime Web en navegador; servidor estático con `python web/serve.py` y cabeceras COOP/COEP para usar varios núcleos de CPU.
- Latencia y throughput estimados: 1,9 s para 12,5 s de audio en CPU de escritorio con Chrome headless (factor de tiempo real aproximado de 0,15).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erdapfel-TinyVoca | 6,8 M | no aplica (TTS) | alemán con acento austriaco | CC BY 4.0 | Hugging Face y demo web |
| Kartoffel-TinyVoca | no disponible en la información | no aplica (TTS) | alemán | CC BY 4.0 | Hugging Face (modelo base) |
| Otros modelos TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con Kartoffel-TinyVoca, del que Erdapfel hereda arquitectura, voces y vocoder, y al que añade la fila de estilo `AT` y las reglas austriacas. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El acento procede de frases leídas de Common Voice, por lo que es un acento de "voz lectora" y no de habla espontánea.
- Las reglas de sonido austriacas son reglas, no un diccionario, por lo que ocasionalmente alguna palabra se pronunciará de forma incorrecta.
- Las palabras y abreviaturas inglesas se leen según las reglas de dizione, lo que puede producir pronunciaciones no deseadas.
- Con `accent` en 1,6 el modelo supera el estilo `AT` entrenado; valores superiores distorsionan la voz.
- Es un acento de alemán estándar austriaco, no un dialecto (no es vienés ni tirolés).
- Las filas de voz de los hablantes de Common Voice se eliminaron de la publicación, por lo que solo están disponibles las 74 voces de Kartoffel más `AT`.
- La licencia CC BY 4.0 exige atribución; no es una publicación oficial de Kartoffel.
- No se documentan sesgos específicos ni tasas de alucinación, aunque al ser un modelo TTS el riesgo principal es de pronunciación incorrecta más que de contenido inventado.

## Enlaces

- Hugging Face: https://huggingface.co/apptor/Erdapfel-TinyVoca
- Modelo base Kartoffel-TinyVoca: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca
- Demo web: https://tiny-tts.apptor.at
- Arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Mozilla Common Voice (alemán): https://commonvoice.mozilla.org/de
