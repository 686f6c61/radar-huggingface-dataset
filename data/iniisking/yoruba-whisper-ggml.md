# iniisking/yoruba-whisper-ggml

## Resumen

`iniisking/yoruba-whisper-ggml` es una conversion al formato ggml de `LyngualLabs/yecs-asr-whisper-plain`, un modelo de reconocimiento automatico del habla (ASR) para yoruba. El autor original del modelo es LyngualLabs; iniisking se limita a transformar el formato de pesos y la precision numerica para que pueda ejecutarse con whisper.cpp en dispositivos con recursos limitados, como un telefono. No hubo reentrenamiento ni ajuste adicional.

La relevancia de esta publicacion es practica: el modelo original esta pensado para inferencia en servidor con librerias como faster-whisper, mientras que esta version cuantizada q8_0 (264 MB) permite transcripcion local en movil o en equipos sin GPU, a costa de una precision limitada en yoruba (en torno al 44 % de palabras erroneas sobre un subconjunto de FLEURS). Es, por tanto, un recurso para experimentar con ASR de bajo recurso en yoruba, no un modelo de calidad de produccion.

Se trata de una arquitectura Whisper de tamano no especificado en la informacion disponible, con soporte para yoruba (`yo`) e ingles (`en`), y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q8_0 (formato ggml) |
| Idiomas soportados | yoruba (`yo`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`yoruba-q8_0.bin`, 264 MB) |
| Modelo base | LyngualLabs/yecs-asr-whisper-plain (relacion: quantized) |
| Tamano del repositorio | 0,3 GB |
| Herramienta de conversion | whisper.cpp v1.9.6 |

## Arquitectura y entrenamiento

El modelo base `LyngualLabs/yecs-asr-whisper-plain` sigue la arquitectura Whisper estandar (encoder-decoder tipo transformer) orientada a reconocimiento automatico del habla. La informacion disponible no detalla el numero de parametros, los datos de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; todo ello debe considerarse no disponible.

La unica transformacion aplicada en este repositorio es la conversion de formato y precision: primero `convert-h5-to-ggml.py` sobre el modelo base y despues `whisper-quantize` a q8_0 con whisper.cpp v1.9.6, sin entrenamiento adicional. La cuantizacion q8_0 reduce el peso a 264 MB y permite ejecucion en CPU/movil, a cambio de una ligera degradacion respecto al modelo original (44 % frente a 43 % de palabras erroneas en la misma prueba).

## Capacidades

- Transcripcion de voz a texto en yoruba (`yo`) e ingles (`en`).
- Inferencia local en CPU mediante whisper.cpp, sin GPU.
- Ejecucion en dispositivos moviles o equipos de bajos recursos (fichero de 264 MB en q8_0).
- Procesamiento de audio de entrada en WAV mono a 16 kHz, ventana de 30 s propia de Whisper.
- Sin soporte documentado de tool calling, function calling, agentes ni decodificacion especulativa.
- Salida de texto plano por linea (`-nt` desactiva timestamps).

## Casos de uso

- Transcripcion local en movil: ejecutar `whisper-cli -m yoruba-q8_0.bin -l yo -nt -f recording.wav` en un telefono o Raspberry Pi para convertir notas de voz en yoruba sin depender de la nube.
- Prototipos de ASR de bajo recurso: investigar el rendimiento de Whisper cuantizado en yoruba con un fichero de 264 MB, util como linea base para estudios de idiomas poco representados.
- Aplicaciones offline de accesibilidad: dictado o subtitulado local en yoruba cuando no hay conectividad o no se pueden enviar audios a terceros.
- Validacion de pipelines whisper.cpp: probar la integracion de un modelo no ingles en el flujo `convert-h5-to-ggml` y `whisper-quantize` y comparar con el modelo base en faster-whisper.
- Investigacion linguistica comparativa: generar transcripciones automaticas de un corpus de lectura en voz alta (como FLEURS) para comparar el error con y sin marcas de tono.
- Educacion y demostraciones: mostrar en talleres el coste real de cuantizar un modelo ASR y el impacto en la tasa de error sobre yoruba.

## Benchmarks y rendimiento

| Prueba | Modelo | Resultado (palabras erroneas) |
|---|---|---|
| FLEURS, 57 clips de yoruba | `yoruba-q8_0.bin` (whisper.cpp, q8_0) | ~44 % (sin contar marcas de tono) |
| FLEURS, 57 clips de yoruba | modelo base con faster-whisper int8 | ~43 % (sin contar marcas de tono) |

Nota: la propia model card advierte que es una prueba pequena de habla leida y que los resultados pueden variar con otras grabaciones. Ademas, la cifra empeora al contar las marcas de tono. No hay datos de WER en otros conjuntos, ni resultados de MMLU, HumanEval o GSM8K (no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: no se usa GPU por defecto; con q8_0 de 264 MB cabe en unos cientos de MB de RAM en CPU.
- GPU recomendadas: no disponible; el formato ggml de whisper.cpp ejecuta principalmente en CPU, aunque existen backends opcionales (CUDA, Metal) no documentados en esta model card.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU (incluso integradas) por el tamano reducido, pero la model card apunta a ejecucion en CPU/movil.
- Opciones de despliegue: whisper.cpp (comando `whisper-cli`), con backend ggml. No se mencionan vLLM, Ollama (aunque Ollama puede usar ggml de Whisper indirectamente con modulos de terceros), TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del dispositivo y del backend de CPU.
- Audio de entrada: WAV mono a 16 kHz; desactivar timestamps (`-nt`) porque, segun el autor, el texto sale corrupto con ellos activados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iniisking/yoruba-whisper-ggml` | no disponible | 30 s por ventana (Whisper) | ASR en yoruba, ggml q8_0, 264 MB | Apache 2.0 | Hugging Face (0 descargas) |
| `LyngualLabs/yecs-asr-whisper-plain` | no disponible | 30 s por ventana (Whisper) | Mismo modelo base en safetensors/PyTorch | Apache 2.0 | Hugging Face |
| Whisper original de OpenAI (por tamano) | 39 M a 1,55 B (segun variante, dato general) | 30 s | ASR multilingue; rendimiento en yoruba no documentado aqui | MIT (modelo) / Apache 2.0 en implementaciones | OpenAI / Hugging Face |

La comparativa cuantitativa no disponible: no hay datos en la informacion proporcionada sobre WER de Whisper original ni de otros modelos ASR para yoruba.

## Limitaciones y advertencias

- Tasa de error alta: ~44 % de palabras erroneas en la prueba de FLEURS (sin contar marcas de tono); no es adecuado para produccion sin postprocesado o reentrenamiento.
- Peor con marcas de tono: el yoruba es una lengua tonal y la model card indica que las cifras empeoran al contar las marcas de tono.
- Prueba muy pequena: 57 clips de habla leida; el rendimiento en otros dominios (conversacional, ruido, acentos) es desconocido.
- Timestamps problemáticos: con `-nt` desactivado (timestamps activados), el texto sale corrupto segun el autor.
- Entrada restringida a WAV mono a 16 kHz; otras frecuencias o canales requieren preprocesado.
- Sin soporte de ingles contrastado: aunque la etiqueta incluye `en`, no hay evaluacion reportada en ingles.
- Sin informacion sobre sesgos, alucinaciones ni datos de entrenamiento.
- Licencia Apache 2.0, igual que el modelo base; concede uso comercial si se respetan las condiciones, aunque la calidad no lo recomienda para produccion.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/iniisking/yoruba-whisper-ggml
- Modelo base: https://huggingface.co/LyngualLabs/yecs-asr-whisper-plain
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
