# megaice/whisper-medium-cs-mikr

## Resumen

whisper-medium-cs-mikr es un modelo de reconocimiento automatico del habla (ASR) para checo, derivado de Whisper medium de OpenAI y ajustado por la comunidad. El autor del repositorio, megaice, ha tomado el fine-tune checo mikr/whisper-medium-cs-cv11 y lo ha convertido al formato CTranslate2 para su uso con la libreria faster-whisper, lo que reduce el coste computacional de inferencia y permite ejecutarlo en CPU.

El modelo resuelve la transcripcion de audio en checo con un tamano contenido: los pesos en CTranslate2 ocupan aproximadamente 769 MB y el repositorio completo 0,8 GB. Conserva el vocabulario BPE multilingue estandar de Whisper (51.865 tokens), pero la inferencia se condiciona al idioma checo mediante el parametro `language="cs"`.

Es relevante para quienes necesitan transcripcion en checo en entornos sin GPU, ya que funciona con cuantizacion int8 sobre CPU. La arquitectura subyacente es el encoder-decoder transformer de Whisper medium, con aproximadamente 764 millones de parametros, aunque la model card no explicita el numero de tokens de entrenamiento ni la composicion del dataset del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) convertido a CTranslate2 |
| Parametros totales | no disponible (Whisper medium estandar: ~764 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | int8 (segun la model card); CTranslate2 soporta float32, float16, int8 e int8_float16 |
| Idiomas soportados | checo (cs); vocabulario BPE multilingue de 51.865 tokens |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (`model.bin`), `config.json`, `vocabulary.json` |

## Arquitectura y entrenamiento

El modelo parte de Whisper medium de OpenAI, un transformer encoder-decoder con atencion completa disenada para transcripcion y traduccion de voz. Sobre esa base, la comunidad (mikr) realizo un fine-tune especifico para checo (whisper-medium-cs-cv11), y posteriormente megaice lo convirtio a CTranslate2 con la herramienta ct2-whisper. La conversion a CTranslate2 no altera los pesos aprendidos, sino que optimiza el grafo de computo para inferencia eficiente, habilitando cuantizacion int8 y ejecucion en CPU.

La model card no detalla el numero de tokens de audio usados en el fine-tune, la composicion del dataset (aunque el sufijo "cv11" sugiere Common Voice 11), ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia conversion a CTranslate2 y el uso de decodificacion por haz configurable (`beam_size`).

## Capacidades

- Transcripcion automatica de voz en checo a partir de audio de 16 kHz.
- Generacion de segmentos con marcas temporales (timestamps) por defecto en faster-whisper.
- Decodificacion por haz configurable (beam search) para mejorar la precision.
- Ejecucion en CPU con cuantizacion int8, sin necesidad de GPU.
- Aprovecha el vocabulario multilingue de Whisper, aunque la salida esta condicionada al checo.
- No se documentan capacidades de traduccion, diarizacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones en checo en servidores sin GPU: con int8 y CPU, el modelo permite procesar grabaciones de audio de forma economica en infraestructura convencional.
- Subtitulado de contenido audiovisual checo: los segmentos con timestamps que devuelve faster-whisper facilitan la generacion de subtitulos sincronizados.
- Archivado y busqueda de audio corporativo: transcribir llamadas o notas de voz en checo para indexarlas y hacerlas consultables por texto.
- Investigacion linguistica y sociolinguistica: obtencion de transcripciones en checo para analisis de corpus orales con coste de computo bajo.
- Prototipado rapido de asistentes de voz en checo: integracion en pipelines de Python mediante faster-whisper para pruebas de concepto sin hardware especializado.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en checo, ejecutable en equipos de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU en la configuracion documentada (int8 sobre CPU); en GPU, los pesos de ~769 MB caben holgadamente en cualquier tarjeta con 2 GB o mas.
- GPU recomendadas: no especificadas; cualquier GPU compatible con CTranslate2 (por ejemplo, RTX 3060 en adelante) puede acelerar la inferencia.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano reducido de los pesos.
- Opciones de despliegue: faster-whisper (documentado), CTranslate2; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este formato ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-medium-cs-mikr | ~764 M (Whisper medium) | 30 s por segmento (estandar Whisper) | Checo | apache-2.0 | CTranslate2 |
| mikr/whisper-medium-cs-cv11 | ~764 M | 30 s por segmento | Checo | no disponible en la informacion | safetensors (Transformers) |
| Whisper medium original (OpenAI) | ~764 M | 30 s por segmento | Multilingue | MIT (modelo original) | safetensors, CTranslate2, GGUF |

La ventaja principal de esta version frente al fine-tune original es el formato CTranslate2, que permite inferencia int8 en CPU con faster-whisper. Frente a Whisper medium original, esta especializado en checo, aunque no se dispone de datos de benchmarks que cuantifiquen la mejora.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en checo; no es fiable para otros idiomas aunque el vocabulario sea multilingue.
- No se documentan evaluaciones de sesgo ni de robustez ante acentos, ruido o audio telefónico.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos con silencio o ruido.
- La model card no detalla el dataset de fine-tune ni el proceso de entrenamiento, lo que limita la reproducibilidad.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (Whisper original) y del fine-tune intermedio.
- El repositorio no incluye tokenizer de Transformers ni pesos safetensors; solo es utilizable con faster-whisper/CTranslate2.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/megaice/whisper-medium-cs-mikr
- Modelo base del fine-tune: https://huggingface.co/mikr/whisper-medium-cs-cv11
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
