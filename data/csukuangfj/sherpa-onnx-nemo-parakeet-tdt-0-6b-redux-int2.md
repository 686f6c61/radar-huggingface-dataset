# csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int2

## Resumen
Este repositorio contiene un paquete de reconocimiento automatico del habla (ASR) en formato ONNX Runtime listo para usarse con la libreria sherpa-onnx. Se trata de una exportacion de Moondream Parakeet Redux, una variante de 1,58 bits del modelo NVIDIA parakeet-tdt-0.6b-v3 con la misma arquitectura TDT (Token-and-Duration Transducer) y un vocabulario de 8193 tokens. El paquete concreto, identificado como `int2`, corresponde a la variante experimental en la que el encoder usa pesos MatMul cuantizados a 2 bits por bloques, mientras que decoder y joiner se cuantizan a INT8.

El modelo base es un transductor offline compuesto por encoder, decoder y joiner que procesa audio mono a 16 kHz y cubre 25 idiomas europeos (entre ellos espanol, ingles, aleman, frances, italiano, portugues, neerlandes, polaco, sueco, ruso y ucraniano). Su relevancia practica radica en el despliegue en dispositivos con recursos limitados: el paquete completo ocupa unos 0,2 GB, permite inferencia local sin GPU dedicada y mantiene la compatibilidad con el ecosistema sherpa-onnx y su amplia API multi-lenguaje.

Es importante senalar que el paquete `int2` es experimental segun su propio autor, y que las evaluaciones publicadas en la model card corresponden principalmente a la variante INT8; la variante INT2 requiere validacion propia de precision y rendimiento antes de llevarla a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (Token-and-Duration Transducer) tipo NeMo, con encoder, decoder y joiner |
| Parametros totales | Aproximadamente 0,6 mil millones (heredado de parakeet-tdt-0.6b-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio offline sin limite fijo; se recomienda trocear en segmentos de 15-20 s separados por silencios |
| Tipos de cuantizacion | INT2 (encoder, bloques de 2 bits), INT8 (decoder y joiner); el repositorio base ofrece tambien FP32 e INT4 |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int2.onnx + encoder.int2.weights, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura TDT de NVIDIA NeMo: un encoder que procesa el audio en frames de espectrograma, un decoder autorregresivo que predice el token siguiente y un joiner que combina ambos estados y ademas predice la duracion del token (de ahi la "d" de TDT). Redux, la variante de Moondream, sobrescribe los pesos lineales y de convolucion pointwise del encoder con valores ternarios (-1, 0, +1) y una escala unica por grupo de 128 columnas, lo que reduce el checkpoint original a unos 178 MB. En esta exportacion, el autor reconstruye los pesos ternarios empaquetados a un grafo denso (ONNX Runtime carece de kernels ternarios) y posteriormente aplica cuantizacion INT2 o INT8 a las MatMul constantes del encoder; las convoluciones depthwise, subsampling y todas las activaciones permanecen en float32. Las capas pointwise Conv1d sin agrupacion se reescriben como MatMul equivalentes antes de cuantizar.

No se incluyen en la informacion disponible datos sobre el corpus de entrenamiento, numero de tokens vistos, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo hereda el entrenamiento de NVIDIA parakeet-tdt-0.6b-v3, sobre el que Moondream aplico la transformacion ternaria, pero los detalles exactos de ese proceso no se detallan en la model card.

## Capacidades
- Transcripcion automatica del habla (ASR offline) en audio mono a 16 kHz.
- Reconocimiento multilingue en 25 idiomas europeos sin necesidad de especificar el idioma (la model card indica que el modelo no informa del idioma detectado, aunque transcirbe).
- Modelo multi-lenguaje tipo transducer que combina prediccion de tokens y duracion (TDT), lo que permite alineaciones temporales mas eficientes que un transducer convencional.
- Integracion nativa con sherpa-onnx mediante `OfflineRecognizer.from_transducer`, con API en varios lenguajes (la libreria soporta Python, C++, C#, Java, Kotlin, Swift, Go, Rust y otros).
- Inferencia totalmente local sin dependencia de GPU ni de servicios en la nube.
- No soporta tool calling, agentes, vision, audio bidireccional ni modos de razonamiento extendido (no es un modelo generativo general, sino un ASR especializado).

## Casos de uso
- Transcripcion de reuniones y entrevistas multicenter: el modelo procesa audio offline por segmentos de 15-20 s cortados en silencios, por lo que puede integrarse en pipelines de post-procesado de grabaciones sin requerir GPU.
- Subtitulado y generacion de actas en tiempo diferido: adecuado para aplicaciones donde se graba primero y se transcribe despues, dado su caracter offline y su soporte para 25 idiomas europeos.
- Reconocimiento de voz en dispositivos edge (Raspberry Pi, moviles, electronica embebida): el paquete de 0,2 GB y la cuantizacion INT2/INT8 permiten ejecutar inferencia local con consumo de memoria reducido.
- Asistentes de voz con privacidad por diseno: al ejecutarse completamente en local con sherpa-onnx, no se envia audio a servidores externos, lo que encaja con casos regulados (sanidad, banca, administracion publica).
- Motor ASR para aplicaciones de transcripcion de podcasts o contenido multimedia internacional: cubre un rango amplio de idiomas europeos con una sola instalacion.
- Integracion en sistemas de analitica de audio (call centers, atencion al cliente): permite transcribir grandes volumenes de llamadas en servidores CPU al no necesitar GPU.

## Benchmarks y rendimiento
Los datos publicados por el autor corresponden al paquete INT8 (no al INT2, cuya evaluacion queda pendiente) sobre FLEURS test, 300 clips deterministas por idioma, sin puntuacion ni mayusculas. WER en porcentaje:

| Idioma | Redux int8 | Redux fp32 | v3 int8 | Ultra int8 |
|---|---|---|---|---|
| Ingles | 13.86 | 7.62 | 11.16 | 8.51 |
| Aleman | 11.00 | — | 6.84 | 5.20 |
| Frances | 10.97 | — | 8.69 | 7.48 |
| Espanol | 5.04 | — | 4.55 | 3.81 |
| Maltes | 39.74 | — | 56.41 | 44.74 |
| Griego | 49.46 | — | 46.64 | 45.19 |
| Promedio de los seis | 21.68 | — | 22.38 | 19.16 |

Estos numeros son mediciones propias del autor del repositorio y no son directamente comparables con benchmarks publicados por NVIDIA. Para el paquete INT2 no hay resultados de WER publicados en la informacion disponible.

## Requisitos de hardware
- RAM estimada para inferencia: el paquete ocupa aproximadamente 0,2 GB en disco; el grafo denso expandido y las activaciones en tiempo de ejecucion consumen mas memoria que el fichero en disco, aunque la huella tipica se situa en un rango de cientos de MB a ~1 GB, segun la variante (FP32 consume mas que INT2/INT8). No hay cifras publicadas exactas en la model card.
- GPU recomendadas: no se requiere GPU; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime. Para mayores volumenes se puede usar cualquier GPU compatible con ONNX Runtime, pero no se especifican modelos concretos en la informacion disponible.
- Compatible con hardware consumer y edge: si, cabe en Raspberry Pi, moviles y equipos sin GPU dedicada.
- Opciones de despliegue: sherpa-onnx (libreria nativa con API multi-lenguaje), ONNX Runtime (ejecutando manualmente los grafos), y en general cualquier runtime compatible con ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR transducer).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento (WER prom. 6 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Redux int8 (este proyecto) | ~0,6 B | Audio offline; export ONNX | 21,68 | CC-BY-4.0 | HF / sherpa-onnx |
| Redux int2 (esta ficha) | ~0,6 B | Audio offline; export ONNX | No publicado (experimental) | CC-BY-4.0 | HF / sherpa-onnx |
| parakeet-tdt-0.6b-v3 int8 | ~0,6 B | Audio offline; export ONNX | 22,38 | CC-BY-4.0 | HF / sherpa-onnx |
| Ultra int8 | ~0,6 B | Audio offline; export ONNX | 19,16 | CC-BY-4.0 | HF / sherpa-onnx |

Redux gana a v3 en maltes (16,7 puntos) y en promedio en los seis idiomas evaluados, pero queda por detras en ingles, aleman, frances y griego; frente a Ultra pierde en todos salvo maltes. La comparativa se limita a los idiomas que el autor publico.

## Limitaciones y advertencias
- El paquete INT2 es experimental segun el propio autor: es necesario evaluar su precision y su rendimiento para cada carga de trabajo antes de produccion. Las cifras de WER publicadas corresponden a la variante INT8, no a INT2.
- El audio largo debe trocearse por silencios en fragmentos de 15-20 s: no usar ventanas fijas. Decodificar una grabacion completa como un solo clip degrada la precision y aumenta el uso de memoria (limitacion heredada del decoder offline de v3).
- El modelo no informa del idioma detectado; solo transcribe. En audio con mezcla de idiomas o ruido puede degradar la precision.
- Los WER son elevados en idiomas como maltes (~40 %) y griego (~49 %), y no es una sustitucion general de Ultra para produccion multilingue.
- Sesgos: no se documenta en la model card analisis de sesgos; al ser un ASR heredado de NeMo, puede presentar sesgos regionales o de acento, especialmente en idiomas con menos datos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion. Es necesario revisar y cumplir los terminos de atribucion del modelo base (NVIDIA parakeet-tdt-0.6b-v3) y de Moondream Parakeet Redux.
- La cuantizacion a INT2 puede afectar de forma notable a la precision frente a INT8/FP32; conviene realizar una evaluacion propia sobre un conjunto representativo del dominio de uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int2
- Modelo base Moondream Parakeet Redux: https://huggingface.co/moondream/parakeet-redux
- Modelo base NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx (libreria): no disponible en la informacion proporcionada
- Paper o blog tecnico del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
