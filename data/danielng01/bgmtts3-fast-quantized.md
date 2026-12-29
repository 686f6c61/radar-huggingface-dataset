# danielng01/bgmtts3-fast-quantized

## Resumen

bgmtts3-fast-quantized es un conjunto de cuantizaciones experimentales de baja precision (Q2, Q3, Q4, Q6 y Q8) del modelo de sintesis de voz búlgaro bgmtts3-fast, desarrollado originalmente por monydochev y cuantizado por Daniel Georgiev (danielng01). El objetivo es hacer accesible la sintesis de voz en búlgaro en equipos de gama baja, moviles y dispositivos con recursos limitados, mediante pesos ONNX empaquetados con cuantizacion weight-only y operadores ONNX estandar que permiten inferencia en CPU y sintesis offline.

El paquete completo incluye tres componentes: el modelo de texto, el modelo de sonido y el modelo de prediccion de acento (stress). Frente a la version Q8 original, estas cuantizaciones experimentales tambien comprimen el modelo de prediccion de acento. El modelo original en FP16 ocupa aproximadamente 77 MB y la version Q8 original unos 51 MB; los tamanos de las variantes personalizadas aparecen como "TBD" en la model card. La arquitectura se basa en Kartoffel-TinyVoca de Sebastian Bodza, dentro del proyecto Glas BG.

Es relevante ahora porque demuestra una via practica para llevar TTS de calidad razonable a entornos sin GPU, con scripts reproducibles y soporte de seis voces, aunque su caracter experimental implica riesgos de artefactos audibles y errores de pronunciacion en los niveles mas bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (basada en Kartoffel-TinyVoca; pesos ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2, Q3, Q4, Q6, Q8 (weight-only, pesos ONNX empaquetados) |
| Idiomas soportados | Bulgaro (bg), ingles (en) |
| Licencia | CC BY 4.0 (voces); modelo de acento original: MIT |
| Formato de pesos | ONNX |
| Tamano del original FP16 | ~77 MB |
| Tamano del original Q8 | ~51 MB |
| Tamano de variantes personalizadas | No disponible (TBD) |
| Tamano del repositorio | 0.2 GB |
| Voces | 6 (man, man2, man3, woman, woman2, woman3) |
| Libreria | ONNX |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se indica que bgmtts3-fast esta basado en Kartoffel-TinyVoca de Sebastian Bodza y forma parte del proyecto Glas BG, y que el pipeline completo consta de un modelo de texto, un modelo de sonido y un modelo de prediccion de acento. La version cuantizada conserva los tres componentes y aplica cuantizacion weight-only sobre pesos ONNX empaquetados con operadores estandar, lo que permite ejecutar la sintesis en CPU sin kernels personalizados.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y del empaquetado de pesos de baja precision.

## Capacidades

- Sintesis de voz (text-to-speech) en bulgaro e ingles mediante inferencia ONNX en CPU.
- Sintesis de voz offline, sin dependencia de servicios en la nube.
- Seis voces originales: tres masculinas (man, man2, man3) y tres femeninas (woman, woman2, woman3).
- Prediccion de acento (stress prediction) integrada como componente independiente, tambien cuantizado en estas variantes.
- Cuantizacion reproducible mediante script, con nivel seleccionable (Q2 a Q8) y pesos ONNX empaquetados.
- Ejecucion con un solo hilo (parametro `threads=1` en el ejemplo oficial), orientada a dispositivos de recursos limitados.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Sintetizador de voz en aplicaciones de escritorio o moviles sin GPU: el modelo ejecuta en CPU con pesos ONNX y permite generar audio offline en dispositivos con poca memoria, usando la variante Q4 o Q6 como compromiso entre tamano y calidad.
- Lectura de notificaciones y accesibilidad: integracion en lectores de pantalla o sistemas de avisos para usuarios invidentes en bulgaro, con seis voces seleccionables y funcionamiento sin conexion.
- Asistentes de voz embebidos en Raspberry Pi u otros equipos de gama baja: el ejemplo oficial usa `threads=1`, lo que facilita la ejecucion en entornos con un nucleo disponible y memoria reducida.
- Generacion de audiolibros o narracion por lotes: el script de linea de comandos (`bgmtts3-fast ... -o output.wav`) permite procesar textos en cola y exportar WAV, con la ventaja de la inferencia offline y de no depender de APIs.
- Prototipado rapido de interfaces de voz en bulgaro: al reducir el peso del modelo a decenas de megabytes, resulta viable distribuir la sintesis dentro de aplicaciones de prueba o demos web locales.
- Evaluacion comparativa de cuantizacion en TTS: el repositorio incluye muestras de audio por nivel (FP16, Q8 original, Q8, Q6, Q4, Q3 y Q2) con el mismo texto y la misma voz (man3), lo que permite medir la degradacion subjetiva por bits y elegir el nivel adecuado para produccion.
- Aplicaciones educativas o de prueba de idioma: generacion de frases en bulgaro para ejercicios de comprension auditiva o practica de pronunciacion, ejecutable en el equipo del estudiante sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece una comparacion de tamanos entre la version FP16 original (~77 MB), la Q8 original (~51 MB) y las variantes personalizadas, cuyos tamanos figuran como "TBD" (no disponibles). Tambien incluye muestras de audio enlazadas para comparacion subjetiva, pero sin metricas objetivas como MOS, WER ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; el modelo esta disenado para inferencia en CPU. El original FP16 ocupa ~77 MB y el Q8 original ~51 MB, por lo que las variantes low-bit deberian ser iguales o mas pequenas en disco, aunque la model card advierte que un ONNX mas pequeno no implica necesariamente menos memoria en tiempo de ejecucion.
- GPU recomendadas: no disponible; el modelo no esta dirigido a GPU y se distribuye en ONNX para CPU.
- Compatibilidad con GPU de consumo: no se documenta soporte GPU; el caso de uso declarado es CPU, moviles y dispositivos de gama baja.
- Opciones de despliegue: paquete Python `bgmtts3-fast` instalado desde el wheel del modelo original, mas los directorios `models/Q2` a `models/Q8` descargados con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El unico parametro de ejecucion mencionado es `threads=1` en el ejemplo de Python.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bgmtts3-fast-quantized | No disponible (TBD); base FP16 ~77 MB, Q8 ~51 MB | No disponible | Sin benchmarks publicados | CC BY 4.0 / MIT (stress model) | Hugging Face (ONNX) |
| bgmtts3-fast (original) | ~77 MB (FP16), ~51 MB (Q8) | No disponible | Sin benchmarks publicados en la informacion disponible | No disponible | Hugging Face |
| Kartoffel-TinyVoca | No disponible | No disponible | No disponible | No disponible | No disponible (referencia en model card) |

No se dispone de datos sobre otros modelos TTS búlgaros comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones son experimentales; la model card lo indica explicitamente.
- Los niveles de bits bajos (Q2, Q3) pueden introducir artefactos audibles, errores de pronunciacion, colocacion incorrecta del acento y reduccion de la inteligibilidad.
- Un archivo ONNX mas pequeno no implica necesariamente menor uso de memoria en ejecucion ni una inferencia mas rapida.
- Los tamanos de las variantes personalizadas (Q8 a Q2) no estan publicados (TBD), por lo que la comparacion de compresion es incompleta.
- No hay benchmarks objetivos publicados (MOS, WER ni latencia), solo muestras de audio.
- El modelo no esta orientado a GPU y las prestaciones en entornos con acelerador no estan documentadas.
- Licencia CC BY 4.0 sobre las voces: permite uso comercial con atribucion; el modelo de acento original es MIT. Debe conservarse la atribucion al modelo original y a su autor.
- Los idiomas documentados son bulgaro e ingles; el comportamiento en otros idiomas no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danielng01/bgmtts3-fast-quantized
- Modelo base original: https://huggingface.co/monydochev/bgmtts3-fast
- Wheel del paquete original: https://huggingface.co/monydochev/bgmtts3-fast/resolve/main/bgmtts3_fast-0.2.0-py3-none-any.whl
- Muestras de audio (FP16 original): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/original-fp16.wav
- Muestras de audio (Q8 original): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/original-q8.wav
- Muestras de audio (Q8 personalizado): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/Q8.wav
- Muestras de audio (Q6): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/Q6.wav
- Muestras de audio (Q4): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/Q4.wav
- Muestras de audio (Q3): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/Q3.wav
- Muestras de audio (Q2): https://huggingface.co/danielng01/bgmtts3-fast-quantized/resolve/main/samples/Q2.wav
