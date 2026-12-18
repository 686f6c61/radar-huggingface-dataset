# HY-2012/paradee-zh.AXERA

## Resumen

Paradee-zh.AXERA es un paquete de despliegue para el modelo de síntesis de voz Paradee-zh de 8 millones de parámetros, adaptado específicamente para ejecutarse en el acelerador NPU AX650N de AXera. El autor, HY-2012, parte del modelo base `greenerdalii/paradee-zh-8m-bilingual` y lo convierte a un pipeline híbrido NPU/CPU que combina varios submodelos ONNX ejecutados en CPU mediante ONNX Runtime con un cabezal final compilado a formato `axmodel` para la NPU de tres núcleos.

El modelo resuelve la síntesis de voz bilingüe chino-inglés en hardware de borde con un tamaño de repositorio de apenas 0,1 GB y un factor de tiempo real (RTF) entre 0,053 y 0,11 según el backend y la longitud de la frase. Es relevante porque demuestra que un TTS neuronal de calidad razonable puede ejecutarse en tiempo real sobre un SoC con NPU de gama baja, sin GPU y con una huella de memoria mínima, algo poco habitual en modelos de síntesis de voz.

La arquitectura es de tipo híbrido (front-end de texto y duración en CPU, decoder en CPU con cuantización int8 y cabezal iSTFT en NPU), con soporte para chino y inglés, salida a 24 kHz mono en WAV s16 y licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido NPU/CPU (submodelos ONNX en CPU + cabezal iSTFT en formato axmodel para NPU) |
| Parámetros totales | 8 M (según el modelo base Paradee-zh 8M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | int8 (QLinearConv en decoder), U16/S8 en el cabezal NPU; opción FP32 de respaldo |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (CPU) y axmodel (NPU); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

El pipeline se divide en cuatro etapas: `subA.onnx` (front-end de texto y predicción de duración), `subB1.onnx` (features de F0, energía y características por trama), `decoder_only.onnx` (decoder acústico con cuantización int8 QLinearConv y longitud dinámica) y un cabezal `head_h512.axmodel` o `head_h1024.axmodel` que realiza la transformada iSTFT sobre la NPU. Las tres primeras etapas corren en CPU mediante ONNX Runtime y la última se descarga en la NPU AX650N (NPU3, tres núcleos). Existe una variante opcional compilada para NPU1 (`models/npu1/`) con idéntica cuantización U16/S8 y calidad equivalente.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. El modelo base es Paradee-zh v2.0.0 de 8 millones de parámetros, y la adaptación consiste en conversión de formato (ONNX a axmodel mediante Pulsar2), cuantización y orquestación híbrida. La precisión reportada frente al modelo host es de 0,9976 a 0,9996 en la métrica mel para el decoder int8.

## Capacidades

- Síntesis de voz (text-to-speech) bilingüe chino-inglés con salida a 24 kHz mono en WAV s16.
- Pipeline de inferencia híbrido NPU/CPU con SDK en C++ (`bin/paradee_ax650`) y Python (`python/paradee_ax`).
- Conversión de grafos (G2P) offline incluida en el paquete Python, sin necesidad de conexión a red en el dispositivo.
- Soporte de frases cortas y largas mediante dos variantes de cabezal (`head_h512` para uso general y `head_h1024` para frases largas).
- Segmentación adaptativa para entradas de varias frases (hasta 10,2 s de audio en las pruebas publicadas).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo puede sintetizar respuestas en chino e inglés en tiempo real sobre un AX650N con RTF de 0,053 a 0,087, lo que permite integrarlo en altavoces inteligentes, paneles de control o terminales industriales sin GPU.
- Anuncios y avisos en transporte público o comercio: con 0,1 GB de repositorio y ejecución en NPU, se puede desplegar en cartelería digital o megafonía programada para leer mensajes dinámicos en chino e inglés con latencia inferior a 300 ms por frase.
- Lectura de notificaciones y accesibilidad: integración en sistemas embebidos que convierten texto en voz para personas con discapacidad visual, aprovechando la huella reducida y la licencia Apache-2.0 para uso comercial.
- Generación de locuciones para contenidos cortos: creación de clips de voz para vídeos, tutoriales o interfaces de usuario en entornos sin conectividad, con la opción de usar el SDK de Python para procesamiento por lotes.
- Sistemas de información en vehículos o kioscos interactivos: síntesis de respuestas a consultas de usuario en un SoC con NPU de bajo consumo, con la ventaja de no requerir servicios en la nube.
- Evaluación y prototipado de pipelines TTS en hardware AXera: el repositorio incluye scripts de conversión (`model_convert/README.md`) y ejemplos de despliegue que sirven como referencia para adaptar otros modelos TTS a la NPU AX650N.
- Investigación en TTS de bajo coste: el modelo permite experimentar con cuantización int8 y partición NPU/CPU en un caso real de 8 M de parámetros, con métricas de precisión mel y RTF publicadas.

## Benchmarks y rendimiento

Los datos publicados en la model card son de velocidad de inferencia y precisión mel, no de benchmarks estándar de TTS como MOS o WER. Se presentan a continuación:

| Caso | Audio | Tiempo total (C++) | RTF (C++) | Tiempo total (Python) | RTF (Python) |
|---|---:|---:|---:|---:|---:|
| Frase corta | 1,35 s | 111–118 ms | 0,082–0,087 | 132 ms | 0,098 |
| Frase normal | 4,35 s | 256–262 ms | 0,059–0,060 | no disponible | no disponible |
| Frase de reunión | 5,27 s | 281–285 ms | 0,053–0,054 | 329 ms | 0,062 |
| Frase larga (dos frases) | 10,20 s | 556 ms | 0,055 | no disponible | no disponible |

Precisión mel frente al modelo host: 0,9976–0,9996 (decoder int8).

Comparativa NPU3 frente a NPU1 (C++, decoder int8):

| Caso | NPU3 (por defecto) | NPU1 (opcional) |
|---|---:|---:|
| Frase corta 1,35 s | 111–118 ms / RTF 0,082–0,087 | 149–156 ms / RTF 0,110–0,115 |
| Frase normal 4,35 s | 256–262 ms / RTF 0,059–0,060 | 268–290 ms / RTF 0,062–0,067 |
| Frase de reunión 5,27 s | 281–285 ms / RTF 0,053–0,054 | 309–330 ms / RTF 0,059–0,063 |
| Frase larga 10,20 s | 556 ms / RTF 0,055 | 603–608 ms / RTF 0,059–0,060 |

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo el runtime de ONNX Runtime y el modelo).
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en NPU AX650N (tres núcleos NPU3) y CPU, sin requisito de GPU.
- Cabe en GPU de consumo: no es el objetivo del paquete; el pipeline está orientado a SoC con NPU AXera, no a GPU NVIDIA o AMD.
- Opciones de despliegue: SDK en C++ (`bin/paradee_ax650`), SDK en Python con `axengine` (disponible en el dispositivo AX650 o vía wheel de `pyaxengine`), ONNX Runtime en CPU para los submodelos `subA`, `subB1` y `decoder_only`, y ejecución del cabezal en NPU mediante `axmodel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: RTF de 0,053 a 0,11 según backend y longitud; el cabezal NPU3 tarda aproximadamente 15 ms por llamada, frente a unos 42 ms en NPU1. En C++ con subA a 8 hilos y B1/decoder a 4 hilos se obtienen los tiempos de la tabla anterior.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS en la información proporcionada. Como referencia cualitativa, el modelo base Paradee-zh 8M bilingual es el punto de partida directo, y la adaptación AXERA añade el soporte NPU y la cuantización int8. No se han encontrado en la información disponible alternativas comparables con métricas publicadas en el mismo hardware.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paradee-zh.AXERA (este) | 8 M | no aplica (TTS) | RTF 0,053–0,11 en AX650N; mel 0,9976–0,9996 | Apache-2.0 | Hugging Face + GitHub |
| Paradee-zh 8M bilingual (base) | 8 M | no aplica (TTS) | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado sobre datos bilingües chino-inglés, es previsible un sesgo hacia esos idiomas y sus variantes.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero un TTS puede producir prosodia incorrecta, errores de pronunciación en nombres propios o siglas, y artefactos en frases fuera de distribución.
- Limitaciones de contexto o idioma: solo chino e inglés; no se documenta soporte para otros idiomas ni para mezcla de idiomas dentro de una misma frase más allá de los ejemplos publicados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar las condiciones del modelo base `greenerdalii/paradee-zh-8m-bilingual` y de las dependencias de G2P incluidas en `python/pylib/`.
- Caveats para producción: el paquete está acoplado al hardware AX650N y a la versión de `axengine`; la variante NPU1 es solo de compatibilidad y es más lenta (RTF 0,11–0,115 en frases cortas). La calidad subjetiva (MOS) no está publicada, por lo que se recomienda evaluar con audios propios antes de desplegar. El repositorio tiene pocas descargas (24) y ningún "like", lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/paradee-zh.AXERA
- Modelo base: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual
- GitHub del proyecto: https://github.com/ZY-2012/paradee-zh.AXERA
- Scripts de conversión: https://github.com/ZY-2012/paradee-zh.AXERA/tree/main/model_convert
- Repositorio de AXera Platform: https://github.com/AXERA-TECH
- Documentación de Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- pyaxengine (releases): https://github.com/AXERA-TECH/pyaxengine/releases/latest
