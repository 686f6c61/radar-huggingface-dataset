# kweiza/cohere-transcribe-2.0-encoder-w8-sm8750

## Resumen

Este repositorio contiene una conversion no oficial del **encoder** del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, compilado como binarios de contexto de Qualcomm QNN para ejecutarse en la NPU Hexagon del Snapdragon 8 Elite (SM8750, HTP v79). Lo publica el usuario kweiza y no esta respaldado ni desarrollado por Cohere ni por Qualcomm.

El paquete no transcribe por si solo: solo incluye el encoder, dividido en 8 partes de 6 bloques cada una, con los pesos MatMul cuantizados a 8 bits simetricos en grupos de 32. La computacion permanece en FP16 y las activaciones no se cuantizan. El decoder debe ejecutarse en otro lugar, por ejemplo en la CPU del dispositivo.

Su relevancia radica en que permite ejecutar la parte mas costosa del encoder de un modelo ASR en la NPU de un movil Android de gama alta con ventana fija de 35 segundos. Al ser una conversion experimental sin dispositivo fisico de prueba, los datos de velocidad, memoria y precision en un SM8750 real no estan medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de transformer (solo encoder; decoder externo) compilado a QNN, dividido en 8 partes de 6 bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de entrada fija de 35 segundos de audio |
| Tipos de cuantizacion | Pesos MatMul en int8 simetrico por grupos de 32; computacion y activaciones en FP16 |
| Idiomas soportados | ko (coreano), segun la metadata del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (`partN_ctx_qnn.bin`) y ONNX (`partN_ctx.onnx`), empaquetados en un unico `.bin` de 2.319.948.873 bytes con `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0, del que esta conversion conserva unicamente el encoder, partido en 8 segmentos de 6 bloques. Los pesos de las multiplicaciones matriciales se cuantizaron a int8 simetrico con grupos de 32, manteniendo los calculos en FP16 sin cuantizar activaciones. La compilacion se hizo con QNN SDK 2.53.0 para el HTP v79 del SM8750 y la revision base del modelo es `e7a14c47621a0b2f905fe22e42f601ac0e218201`.

No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni sobre tecnicas de alineacion como RLHF o DPO, ya que la model card no los detalla para esta conversion. Tampoco se indica decodificacion especulativa ni atencion lineal. El paquete no incluye bibliotecas de Qualcomm; los 16 ficheros resultantes se cargan con ONNX Runtime usando el QNN Execution Provider en modo EPContext.

## Capacidades

- Extraccion de caracteristicas de audio para reconocimiento automatico del habla (encoder), con ventana fija de 35 segundos.
- Ejecucion acelerada en la NPU Hexagon del Snapdragon 8 Elite (SM8750).
- No realiza transcripcion completa: requiere un decoder ejecutado fuera de la NPU, por ejemplo en la CPU.
- Soporte de carga via ONNX Runtime con QNN Execution Provider (modelos EPContext).
- Idioma: coreano (ko) segun la metadata; capacidades multilingues adicionales no disponibles.
- Tool calling, agentes, vision y audio directo: no disponibles (es solo un encoder de audio para ASR).

## Casos de uso

- Transcripcion en coreano en moviles Android de gama alta: integrando el encoder en la NPU y el decoder en la CPU para construir una app de dictado o subtitulado sin enviar el audio a la nube.
- Asistentes de voz en dispositivo: reducir el consumo y la latencia al ejecutar la parte mas pesada del ASR en la NPU mientras el resto corre en CPU.
- Procesamiento por lotes en el propio movil: dividir grabaciones de hasta 35 segundos mediante el esquema de 8 partes para achicar el uso de memoria por etapa.
- Prototipado de pipelines ASR hibridos NPU/CPU: usar los ficheros ONNX y QNN con ONNX Runtime para validar la integracion antes de desplegar en un dispositivo real.
- Aplicaciones de accesibilidad en tiempo cuasi real: transcripcion de mensajes de voz largos fraccionados en ventanas de 35 s.
- Investigacion de cuantizacion y compilacion para NPU: este repositorio sirve como referencia reproducible de cuantizacion int8 por grupos y particionado de un encoder grande en el SM8750.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no se midio en un telefono SM8750 real. En el simulador HTP x86 de QNN SDK 2.53.0, una entrada sintetica de 3 segundos produjo una salida byte a byte identica a la compilacion SM8650; el simulador no informa de velocidad y puede no reproducir el redondeo de la NPU fisica. Los mismos pesos, cuantizacion y particionado se midieron en una Galaxy S24 Ultra en la compilacion SM8650, enlazada en la model card.

## Requisitos de hardware

- Chip objetivo: Snapdragon 8 Elite (SM8750, HTP v79). Los binarios de contexto solo se ejecutan en ese chip.
- VRAM/RAM: no medida en dispositivo; el paquete de archivos ocupa 2,3 GB y los pesos estan en int8 por lo que se espera que la memoria en NPU sea sensiblemente menor que en FP16.
- GPUs recomendadas: no aplica (NPU Hexagon), no disponible.
- Ejecucion en GPU de consumo: no; requiere el chip compatible SM8750.
- Despliegue: ONNX Runtime con QNN Execution Provider (EPContext), cargando las 8 partes `partN_ctx_qnn.bin`.
- Latencia y throughput: no disponibles (no se midio en dispositivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-encoder-w8-sm8750 | no disponible | 35 s de audio | no medido en SM8750 | Apache-2.0 | Hugging Face (este repo) |
| cohere-transcribe-2.0-encoder-w8-sm8650 | no disponible | 35 s de audio | medido en Galaxy S24 Ultra | Apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Solo se dispone de comparaciones indirectas con la compilacion SM8650 del mismo autor y con el modelo base; no hay datos publicados de modelos alternativos equivalentes para cuantizar.

## Limitaciones y advertencias

- Conversion no oficial, sin respaldo de Cohere ni de Qualcomm.
- Solo contiene el encoder; sin decoder no produce transcripciones.
- Los binarios de contexto son especificos del SM8750 (HTP v79) y no se ejecutan en otros chips, incluido el SM8650.
- Sin pruebas en hardware real: el rendimiento, la temperatura, la memoria y la precision en un Snapdragon 8 Elite real son desconocidos; verificar la salida en el dispositivo antes de confiar en ella.
- Ventana de entrada fija de 35 segundos; audios mas largos requieren fragmentacion.
- Idioma declarado: coreano (ko); no disponible el rendimiento en otros idiomas.
- Riesgo de alucinacion y sesgos: no disponibles (no se reportan en la model card).
- Licencia Apache-2.0 permite uso comercial, siempre que se mantengan las atribuciones de la licencia; al ser un derivado, revisar la licencia del modelo base.
- No se incluyen bibliotecas de Qualcomm en el repositorio; el usuario debe disponer de ellas correctamente licenciadas.

## Enlaces

- Hugging Face: https://huggingface.co/kweiza/cohere-transcribe-2.0-encoder-w8-sm8750
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Compilacion SM8650 del mismo autor: https://huggingface.co/kweiza/cohere-transcribe-2.0-encoder-w8-sm8650
