# MatiasLin/whisper-medium-qnn-sm8850

## Resumen

Whisper medium QNN para SM8850 es un espejo (mirror) de los binarios de contexto QNN del modelo de reconocimiento automatico del habla Whisper medium de OpenAI, empaquetados por el proyecto k2-fsa/sherpa-onnx para su ejecucion en la NPU Hexagon del SoC Qualcomm SM8850 (Snapdragon 8 Elite Gen 5). No se trata de un modelo nuevo ni de un reentrenamiento: el autor, MatiasLin, publica los ficheros sin modificar extraidos del archivo oficial `sherpa-onnx-qnn-SM8850-binary-whisper-medium.tar.bz2`, correspondiente a la release `asr-models-qnn-binary-2` del repositorio GitHub de sherpa-onnx, para permitir la descarga fichero a fichero.

El modelo base es Whisper medium de OpenAI, un transformer encoder-decoder de aproximadamente 769 millones de parametros orientado a transcripcion y traduccion de voz, con soporte multilingue. Lo relevante aqui es el formato: los binarios QNN estan compilados para un chip concreto y una version concreta del SDK de Qualcomm Neural Processing, de modo que solo cargan en el SM8850 y no son portables a otros SoC ni a GPU o CPU de proposito general.

Su interes practico es acotado pero especifico: despliegue de ASR de calidad media-alta en dispositivos moviles con Snapdragon 8 Elite Gen 5, con aceleracion por NPU, usando el runtime sherpa-onnx. Para cualquier otro hardware o para inferencia en servidor, este repositorio no es utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium de OpenAI), compilado a binarios de contexto QNN |
| Parametros totales | Aproximadamente 769 millones (Whisper medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los binarios QNN incorporan la cuantizacion fijada en la compilacion para la NPU Hexagon |
| Idiomas soportados | No disponible en la informacion proporcionada (Whisper medium base es multilingue) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (.bin) para sherpa-onnx; no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 1,7 GB |
| Hardware objetivo | Qualcomm SM8850 (Snapdragon 8 Elite Gen 5), NPU Hexagon |
| Runtime | sherpa-onnx con backend QNN |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium de OpenAI: un encoder-decoder transformer con atencion completa, entrenado sobre audio de 30 segundos remuestreado a 16 kHz y representado como espectrograma log-Mel de 80 canales. Whisper se entreno con supervision debil sobre un corpus muy amplio y heterogeneo de audio y transcripciones de internet, con una etapa de ajuste fino supervisado; no se detallan en la informacion disponible el numero exacto de tokens de audio, la composicion del dataset ni si hubo etapas de RLHF o DPO, que en el Whisper original no forman parte del pipeline.

La innovacion relevante de este repositorio no esta en el modelo sino en el proceso de despliegue: la conversion de los pesos a grafos QNN compilados para la NPU Hexagon del SM8850, realizada por k2-fsa/sherpa-onnx. Estos binarios de contexto son especificos de chip y de version de SDK QNN, por lo que no admiten reutilizacion fuera del SM8850. No se describen en la informacion proporcionada tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Transcripcion multilingue y traduccion al ingles, heredadas del modelo Whisper medium base (aunque el repositorio no enumera los idiomas concretos).
- Procesamiento de segmentos de audio de hasta 30 segundos por pasada, con la ventana caracteristica de Whisper.
- Ejecucion acelerada en la NPU Hexagon del SM8850 a traves de sherpa-onnx con backend QNN.
- Incluye `test_wavs/` con audio de muestra del archivo original para validar el despliegue.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion en tiempo real en dispositivos moviles con Snapdragon 8 Elite Gen 5: integracion en aplicaciones Android que necesiten dictado o subtitulado local, aprovechando la NPU Hexagon para reducir consumo y latencia frente a ejecucion en CPU.
- Subtitulado offline de grabaciones de voz: procesamiento por lotes de notas de voz o reuniones en el propio dispositivo, sin enviar audio a la nube, lo que resulta adecuado por privacidad y por la ventana de 30 s de Whisper.
- Asistentes de voz embebidos: alimentar un pipeline de comandos o transcripcion previa a un modulo de comprension, con la ventaja de que el modelo corre en local y no depende de conectividad.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en directo en aplicaciones de mensajeria o videollamada sobre hardware SM8850.
- Investigacion en despliegue de ASR en NPU: banco de pruebas para medir latencia y throughput de Whisper medium compilado con QNN frente a variantes en CPU o GPU en el mismo SoC.
- Validacion de pipelines sherpa-onnx: uso de los binarios y de `test_wavs/` como referencia para verificar la integracion del backend QNN en una aplicacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware imprescindible: SoC Qualcomm SM8850 (Snapdragon 8 Elite Gen 5). Los binarios de contexto QNN no cargan en ningun otro chip ni en GPU/CPU de proposito general.
- VRAM: no aplica; el modelo se ejecuta en la NPU Hexagon y en la memoria del dispositivo movil. No se dispone de cifras de memoria requerida en la informacion proporcionada.
- GPU recomendadas: no aplica; no hay soporte para A100, H100, RTX 4090 ni otras GPU.
- Compatibilidad con GPU de consumo: no.
- Despliegue: exclusivamente mediante sherpa-onnx con backend QNN sobre SM8850. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que ademas no son runtimes de ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper medium QNN SM8850 (este repo) | ~769 M | Segmentos de 30 s (Whisper) | Binarios QNN para SM8850 | MIT | Hugging Face, solo para SM8850 |
| Whisper medium original (OpenAI) | ~769 M | Segmentos de 30 s | PyTorch / safetensors, convertible a GGUF | MIT | GitHub de OpenAI, ampliamente disponible |
| Whisper large-v3 (OpenAI) | ~1550 M | Segmentos de 30 s | PyTorch / safetensors | MIT | Ampliamente disponible |
| whisper.cpp (implementacion) | Depende del modelo cargado | Segmentos de 30 s | GGUF | MIT | GitHub, multiplataforma |

La diferencia clave frente a las alternativas es la portabilidad: el modelo original y whisper.cpp funcionan en multiples plataformas, mientras que este repositorio solo es utilizable en el SM8850 con sherpa-onnx. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de hardware total: los binarios QNN estan compilados para el SM8850 y una version concreta de SDK QNN; no funcionan en otros SoC, emuladores ni servidores.
- No es un modelo entrenado ni ajustado por el autor: es un espejo de ficheros de una release de sherpa-onnx; cualquier problema de calidad recae en Whisper medium y en la conversion original.
- Riesgo de alucinacion: Whisper tiende a inventar texto en silencios, ruido o audio musical, comportamiento conocido del modelo base.
- Sesgos: los sesgos de Whisper medium en acentos, dialectos y variedades linguisticas se heredan sin cambios; no se documentan evaluaciones especificas.
- Idiomas: el repositorio no enumera los idiomas soportados; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de licencia incluido en el repositorio.
- Sin mantenimiento ni soporte: cero descargas y cero likes en el momento de la consulta; el autor no ofrece garantias de actualizacion.
- Sin datos de rendimiento: no hay benchmarks ni mediciones de latencia publicadas, por lo que la evaluacion en produccion debe hacerse de forma empirica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MatiasLin/whisper-medium-qnn-sm8850
- Whisper de OpenAI (codigo y pesos): https://github.com/openai/whisper
- sherpa-onnx (proyecto que realiza la conversion): https://github.com/k2-fsa/sherpa-onnx
- Release de sherpa-onnx con los binarios QNN (`asr-models-qnn-binary-2`): https://github.com/k2-fsa/sherpa-onnx/releases
