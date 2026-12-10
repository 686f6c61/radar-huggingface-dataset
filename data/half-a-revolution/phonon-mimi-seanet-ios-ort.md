# Half-a-Revolution/phonon-mimi-seanet-ios-ort

## Resumen

Phonon's Mimi decoder (`mimi_seanet.ort`) es una adaptación del decodificador de audio Mimi de Kyutai, tal como lo distribuye Gradium dentro de su sistema de síntesis de voz Phonon (31M parámetros, inglés). El repositorio no contiene un modelo entrenado nuevo, sino un único grafo ONNX Runtime en formato ORT (16.007.480 bytes) que sustituye al original de Moonshine 0.1.6 para hacerlo compatible con las librerías mínimas de ONNX Runtime 1.23.2 que Moonshine embarca en iOS.

El problema que resuelve es concreto: el decodificador original emplea el operador `Elu` (opset 17) y el runtime mínimo de ONNX Runtime 1.23.2 en iOS no registra ese kernel, por lo que la voz falla al cargar en iPhone o iPad con el error "Could not find an implementation for Elu(6) node". Este repositorio reescribe cada nodo `Elu` con operadores que sí están registrados (`Greater`, `Exp`, `Sub`, `Where`), sin reentrenar ni modificar ningún peso.

Es relevante para desarrolladores que despliegan TTS en dispositivos Apple con builds reducidas de ONNX Runtime: es un reemplazo directo de `tts/phonon/mimi_seanet.ort` con las mismas entradas (`hidden`, `[1, 512, steps]`) y salida (`audio`), y el resto de los ocho ficheros de la voz se mantienen sin cambios desde Moonshine. El autor lo creó para lnxy, una aplicación que lee notas en voz alta con la voz Harper de Phonon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador neuronal de audio Mimi (Kyutai) exportado a ONNX/ORT; grafo Seanet con bloques residuales y 10 nodos `Elu` reescritos |
| Parametros totales | no disponible (el sistema Phonon completo se describe como 31M; este fichero pesa 16.007.480 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada `hidden` con forma `[1, 512, steps]`; `steps` variable, probado de 1 a 75 frames de latentes) |
| Tipos de cuantizacion | no disponible (pesos en el grafo ORT; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (la voz Phonon que decodifica es de inglés; el decodificador en sí es agnóstico al idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ORT (ONNX Runtime flatbuffer), opset 17, IR 8, 215 nodos, 55 inicializadores |

## Arquitectura y entrenamiento

El fichero es un grafo ONNX Runtime derivado del decodificador Mimi de Kyutai, en la build de Gradium (`gradium/phonon-mimi`, commit `33519be1a8e61c6fa00c6e154e2d38e76a367919`), que a su vez procede de `kyutai/mimi` (commit `89091b3e466eb6a9d11e537bf26b144f194978f7`, CC BY 4.0) y de Pocket TTS, sobre el que se construye Phonon. La exportación ONNX y la conversión a formato ORT las realizó Moonshine AI (`https://download.moonshine.ai/tts/phonon/mimi_seanet.ort`, también en `moonshine-ai/moonshine-voice-assets`).

No hubo entrenamiento ni ajuste: solo se modificó la activación. El proceso consistió en leer el `.ort` original de vuelta a ONNX (opset 17, IR 8, 215 nodos, 55 inicializadores), sustituir cada uno de los 10 nodos `Elu` (alpha 1.0, en `/seanet/layers.1`, `.4`, `.7`, `.10` y los dos de cada bloque residual `layers.3`, `.6` y `.9`) por su definición `Elu(x) = Where(Greater(x, 0), x, Exp(x) - 1)` —con el `Mul` por alpha omitido al valer 1— y guardar el resultado en formato ORT con una sesión CPU en ONNX Runtime 1.23.2 con `ORT_ENABLE_ALL` y `session.save_model_format = ORT`, igual que hace `scripts/convert-models-to-ort.py` de Moonshine. La conversión no es reproducible byte a byte, por lo que el fichero se fija por SHA-256.

## Capacidades

- Decodificación de latentes Mimi a audio PCM: recibe `hidden` con forma `[1, 512, steps]` y devuelve la señal `audio`, integrable en el pipeline TTS de Phonon.
- Compatibilidad con el runtime mínimo de ONNX Runtime 1.23.2 en iOS (485 kernels CPU registrados en `ios-arm64/libmoonshine.a`), sin el kernel `Elu`.
- Reemplazo directo del fichero `tts/phonon/mimi_seanet.ort` de Moonshine 0.1.6, manteniendo los otros ocho ficheros de la voz.
- Salida de audio a 24 kHz (verificado con la voz Harper: 10,4 s, 249.600 muestras).
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un decodificador de audio.
- No se documentan capacidades multilingües propias; el idioma depende del modelo TTS que produzca los latentes.

## Casos de uso

- Síntesis de voz en iOS con Moonshine: sustituir el decodificador original por este `.ort` para que la voz Phonon cargue en iPhone y iPad con la librería mínima de ONNX Runtime 1.23.2, evitando el fallo del kernel `Elu`.
- Lectura de notas en voz alta: es el caso real para el que se creó (lnxy, voz Harper); el decodificador convierte los latentes del TTS en audio reproducible en la app.
- Asistentes de voz offline en dispositivos Apple: al eliminar la dependencia de `Elu`, permite empaquetar un runtime reducido y mantener la inferencia local sin conexión.
- Integración en pipelines TTS existentes de Phonon: al conservar entradas, salidas y los otros ocho ficheros, se puede intercambiar sin cambios en el código de llamada.
- Verificación de compatibilidad de operadores: sirve como referencia de cómo reescribir `Elu` con operadores básicos para otros grafos ONNX destinados a runtimes mínimos.
- Pruebas de regresión de audio: los datos de comparación (diferencias de hasta 1,8e-7 en la señal completa, relación señal-diferencia de 134 dB) permiten usarlo como base para validar exportaciones alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas son de equivalencia numérica y verificación:

| Prueba | Resultado |
|---|---|
| Diferencia frente al decodificador original (5 entradas, 1 a 75 frames) | ≤ 7,2e-7 (≤ 6,3e-7 del pico; RMS del audio 0,013 a 0,28) |
| Voz completa Harper (10,4 s a 24 kHz, 249.600 muestras) | ≤ 1,8e-7 de diferencia; mismo RMS (0,0673) y pico (0,465); relación señal-diferencia 134 dB |
| Cobertura de kernels en el runtime iOS de Moonshine 0.1.6 | Ningún operador ausente en los seis grafos con este decodificador; el original falla solo en `Elu` a opset 17 |
| Prueba en iPhone físico | No realizada |

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ocupa 16.007.480 bytes y el sistema Phonon completo se describe como 31M de parámetros, por lo que la huella es reducida.
- GPU recomendadas: no aplica; el destino es CPU en dispositivos iOS mediante ONNX Runtime 1.23.2 (build mínima de Moonshine).
- Cabe en hardware consumer: sí, por tamaño; el objetivo declarado son iPhone y iPad, aunque no se ha probado en un iPhone físico.
- Opciones de despliegue: ONNX Runtime en formato ORT (sesión CPU con `ORT_ENABLE_ALL`); encaja en el pipeline de Moonshine Voice 0.1.6 y en el motor de lnxy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (`phonon-mimi-seanet-ios-ort`) | Decodificador Mimi en ORT sin `Elu` | no disponible (fichero de 16 MB) | `steps` variable | Apache 2.0 | Hugging Face |
| `gradium/phonon-mimi` | Decodificador Mimi original de Phonon | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `kyutai/mimi` | Códec neuronal Mimi | no disponible | no disponible | CC BY 4.0 | Hugging Face |
| `tts/phonon/mimi_seanet.ort` (Moonshine) | Exportación ONNX/ORT original con `Elu` | no disponible | `steps` variable | Apache 2.0 (según README de Phonon) | Moonshine AI |

La diferencia funcional frente a las tres alternativas es la compatibilidad con el runtime iOS mínimo: solo esta versión evita el kernel `Elu`. No se dispone de datos de rendimiento comparativo más allá de la equivalencia numérica indicada.

## Limitaciones y advertencias

- No probado en un iPhone físico; la validación se hizo con la librería iOS relinkada para macOS y con el motor de lnxy en macOS.
- Solo se modificó la activación: cualquier otro operador no registrado en un runtime distinto seguirá fallando; la comprobación cubre únicamente los 485 kernels CPU de Moonshine 0.1.6 en iOS.
- La conversión no es byte-reproducible (los grafos guardados por ONNX Runtime varían entre ejecuciones); hay que fijar el fichero por SHA-256 y por commit.
- Es un decodificador de audio, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El idioma de la voz resultante depende del TTS que produzca los latentes (Phonon es de inglés); no se documentan otros idiomas.
- Riesgo de uso indebido de la voz: la model card de Phonon pide no usarlo para suplantar a una persona real, engañar sobre quién habla ni clonar una voz sin consentimiento.
- Licencia Apache 2.0 para este fichero, pero el linaje incluye componentes con otras licencias (Mimi de Kyutai bajo CC BY 4.0); conviene revisar la cadena completa antes de un uso comercial.
- No se documentan sesgos ni tasas de alucinación propios; al no generar contenido lingüístico, esos riesgos recaen en el modelo TTS aguas arriba.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Half-a-Revolution/phonon-mimi-seanet-ios-ort
- Modelo base: https://huggingface.co/gradium/phonon-mimi
- Mimi de Kyutai: https://huggingface.co/kyutai/mimi
- Moonshine Voice (GitHub): https://github.com/moonshine-ai/moonshine
- Assets de voz de Moonshine: https://huggingface.co/moonshine-ai/moonshine-voice-assets
- Fichero original: https://download.moonshine.ai/tts/phonon/mimi_seanet.ort
- README de Phonon en Moonshine: https://github.com/moonshine-ai/moonshine/blob/d8d8fa29d05ca67441a7719e70099f9f48917a93/core/moonshine-tts/data/phonon/README.md
- Proyecto lnxy: https://halfarevolution.com
