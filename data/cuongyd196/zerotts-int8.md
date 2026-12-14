# cuongyd196/ZeroTTS-int8

## Resumen

ZeroTTS-int8 es una copia cuantizada a int8 del modelo ZeroTTS de ZeroWeight AI, un sistema de síntesis de voz (text-to-speech) para vietnamita. La cuantización la ha realizado el usuario cuongyd196, no es una release oficial de ZeroWeight AI, y se publica principalmente para que la aplicación CIT Voice Studio pueda descargarla. El repositorio ocupa 0,3 GB y contiene los grafos ONNX cuantizados, el `config.json`, el `tokenizer.json` y ocho voces predefinidas.

La relevancia de esta ficha es doble: por un lado, muestra un caso de cuantización int8 aplicada a un pipeline TTS con ONNX Runtime, reduciendo los tres grafos de generación de 858 MB a 309 MB; por otro, sirve como ejemplo de redistribución no oficial de pesos bajo licencia MIT. El modelo original está pensado para generar voz sintética en vietnamita y esta copia mantiene la misma interfaz de configuración y voces, aunque no incluye el decodificador de códec, el codificador de voz, las previsualizaciones de voz ni la voz incondicional.

Al tratarse de una copia cuantizada y no evaluada, los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no están disponibles en la información proporcionada; esta ficha se limita a lo que el autor de la copia documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ZeroTTS; esta copia se distribuye como grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica, solo MatMul (tres grafos de generacion) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT (Copyright (c) 2026 ZeroWeight AI) |
| Formato de pesos | ONNX (grafos en `onnx/`), `config.json`, `tokenizer.json` |

Datos adicionales del repositorio: tamano de 0,3 GB, libreria `onnx`, pipeline `text-to-speech`, modelo base `zeroweight-ai/ZeroTTS`, relacion `quantized`. El decodificador de codec no esta incluido y procede de `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX` (Apache-2.0).

## Arquitectura y entrenamiento

No disponible. La model card de esta copia no describe la arquitectura interna de ZeroTTS (tipo de red, capas, atencion, codec, etc.) ni los datos de entrenamiento, tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: los tres grafos de generacion en `onnx/` se cuantizaron a int8 de forma dinamica y limitada a operaciones MatMul, usando el script `tools/quantize_onnx_int8.py` del repositorio original de ZeroWeight AI, a partir de la revision `18d6681518a4becaed3c125ceb3c7db59905fe86` de los pesos originales. El resultado es una reduccion de 858 MB a 309 MB en esos grafos.

El decodificador de codec utilizado por el pipeline es el de `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX`, sin modificar y bajo licencia Apache-2.0. No se incluyen el codificador de voz, las previsualizaciones de voz ni la voz incondicional.

## Capacidades

- Sintesis de voz (text-to-speech) en vietnamita a partir de texto.
- Ocho voces predefinidas incluidas en el repositorio (copias sin cambios respecto al modelo original).
- Inferencia mediante ONNX Runtime con grafos cuantizados a int8 para reducir el tamano en disco y, presumiblemente, el coste de computo.
- Integracion prevista con CIT Voice Studio, que descarga esta copia para generar audio.
- No se documentan capacidades de clonacion de voz, control de emociones, multilingue, tool calling, agentes ni modos de razonamiento.
- No se documenta soporte de streaming ni de marcas de tiempo.

## Casos de uso

- Integracion en CIT Voice Studio: la aplicacion descarga esta copia int8 y ejecuta los grafos ONNX para convertir texto en audio en vietnamita, con un tamano de repositorio de 0,3 GB que facilita la distribucion.
- Generacion de voz para contenido en vietnamita en local: al ser ONNX int8, puede ejecutarse en equipos sin GPU dedicada usando ONNX Runtime, lo que resulta adecuado para prototipos y aplicaciones de escritorio.
- Lectura de texto en aplicaciones educativas o de accesibilidad en vietnamita: el modelo puede narrar textos cortos con las ocho voces predefinidas, sin necesidad de servicios en la nube.
- Pruebas de pipelines TTS en entornos con recursos limitados: la reduccion de 858 MB a 309 MB de los grafos de generacion permite validar la integracion completa (tokenizer, config y voces) antes de decidir si se usa el modelo original.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion int8 dinamica en calidad de audio y latencia frente a los pesos originales, aunque esta copia no ha sido evaluada por el autor.
- Generacion de avisos o locuciones sinteticas con divulgacion: en escenarios donde se indique explicitamente que la voz es sintetica, el modelo puede producir locuciones en vietnamita con las voces incluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion del repositorio original corresponde a los pesos originales y que esta copia int8 no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,3 GB y los tres grafos de generacion cuantizados suman 309 MB, por lo que la huella en memoria es pequena; el decodificador de codec de MOSS-Audio-Tokenizer-Nano-ONNX anade un consumo no cuantificado en esta informacion.
- GPU recomendadas: no disponibles. Al ser ONNX int8, es plausible su ejecucion en CPU con ONNX Runtime, pero no se documenta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnx`); integracion con CIT Voice Studio. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline TTS ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| ZeroTTS-int8 (esta copia) | TTS ONNX int8 | vietnamita | 0,3 GB (grafos de generacion: 309 MB) | MIT | Copia no oficial, no evaluada |
| ZeroTTS original (`zeroweight-ai/ZeroTTS`) | TTS | vietnamita | grafos de generacion: 858 MB | MIT | Release oficial con evaluacion |
| MOSS-Audio-Tokenizer-Nano-ONNX | Decodificador de codec | no disponible | no disponible | Apache-2.0 | Componente usado por el pipeline |

No se dispone de datos de parametros, contexto ni rendimiento de estos modelos en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Es una copia no oficial: no ha sido publicada ni validada por ZeroWeight AI.
- No ha sido evaluada: no hay mediciones de calidad de audio ni de inteligencia respecto a los pesos originales.
- Solo vietnamita: no se documenta soporte de otros idiomas.
- Componentes ausentes: no incluye el decodificador de codec (debe obtenerse de MOSS-Audio-Tokenizer-Nano-ONNX), el codificador de voz, las previsualizaciones de voz ni la voz incondicional.
- Uso etico: los autores del modelo original prohiben usarlo para suplantar a personas reales, generar voz atribuida a alguien sin su consentimiento o enganar; se debe divulgar que la voz es sintetica cuando el oyente pueda asumir lo contrario.
- Licencia: MIT para los pesos de ZeroTTS; el decodificador de codec externo esta bajo Apache-2.0 y conserva sus propios terminos.
- Riesgo de alucinacion y sesgos: no disponible; no hay informacion sobre sesgos linguisticos ni sobre errores de pronunciacion en vietnamita.
- En produccion: al ser una cuantizacion int8 dinamica limitada a MatMul, puede haber degradacion de calidad no medida; conviene validar el audio antes de desplegar.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/cuongyd196/ZeroTTS-int8
- Modelo original: https://huggingface.co/zeroweight-ai/ZeroTTS
- Repositorio de codigo de ZeroTTS: https://github.com/zeroweight-ai/ZeroTTS
- Script de cuantizacion: https://github.com/zeroweight-ai/ZeroTTS/blob/main/tools/quantize_onnx_int8.py
- CIT Voice Studio: https://github.com/Cuongyd196/cit-voice-studio
- Decodificador de codec: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
