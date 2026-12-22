# LAfricaMobile/mina-whisper-small

## Resumen

mina-whisper-small es un modelo de reconocimiento automático del habla (ASR) obtenido mediante ajuste fino (fine-tuning) de openai/whisper-small sobre el conjunto de datos abdouaziiz/mina-ex. Lo publica el usuario LAfricaMobile en Hugging Face y está orientado a la transcripción de audio en mina, una lengua hablada en África Occidental. El modelo se distribuye con licencia Apache 2.0 y acceso restringido (gated), lo que exige aceptar las condiciones del repositorio antes de descargarlo.

Con 241.734.912 parámetros, hereda la arquitectura encoder-decoder de tipo transformer de Whisper-small y un tamaño de repositorio de 1,0 GB en formato safetensors. Su relevancia radica en que amplía la cobertura de Whisper a una lengua de bajos recursos, un caso de uso habitual en proyectos de inclusión lingüística y en aplicaciones de voz para comunidades con poca representación en los corpus ASR convencionales.

El autor declara un WER de 0,2619 sobre el conjunto abdouaziiz/mina-ex, un dato no verificado que debe interpretarse con cautela dado el escaso soporte documental del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper-small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en metadatos; orientado a mina segun el dataset de entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para ASR con entradas de audio convertidas a espectrogramas log-Mel. El ajuste fino se realizo con la libreria transformers (etiqueta generated_from_trainer) sobre el dataset abdouaziiz/mina-ex, configuracion default. No se dispone de informacion sobre el numero de tokens de audio, la composicion exacta del dataset, la duracion total de las grabaciones ni si se aplicaron tecnicas de aumento de datos o regularizacion.

Tampoco hay datos publicados sobre el esquema de entrenamiento (tasa de aprendizaje, epochs, precision mixta) ni sobre posibles etapas posteriores de alineacion o correccion. El pipeline declarado es automatic-speech-recognition y el modelo es compatible con los endpoints de Hugging Face.

## Capacidades

- Transcripcion de audio a texto (ASR) en mina, segun el dataset de ajuste fino.
- Generacion de transcripciones con marcas de tiempo, heredadas de la arquitectura Whisper (no confirmado en la model card).
- Deteccion de idioma y traduccion: capacidades nativas de Whisper-small, aunque no se documenta su comportamiento tras el ajuste fino.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento.
- No se documenta soporte multilingue especifico mas alla del idioma objetivo.
- No se documentan capacidades de vision, audio generativo ni agentes.

## Casos de uso

- Transcripcion de reuniones y entrevistas en mina: el modelo convierte grabaciones de audio en texto plano, util para documentar reuniones comunitarias o entrevistas de campo en zonas donde se habla esta lengua.
- Subtitulado de contenido audiovisual: genera transcripciones que pueden sincronizarse con video para programas locales, noticias o material educativo en mina.
- Atencion ciudadana y servicios publicos: permite transcribir llamadas o mensajes de voz para su posterior clasificacion o derivacion a agentes humanos.
- Archivado y preservacion linguistica: facilita la digitalizacion de grabaciones orales historicas y su indexacion para busqueda textual.
- Accesibilidad: convierte audio en texto para personas con discapacidad auditiva en comunidades hablantes de mina.
- Investigacion linguistica: proporciona transcripciones base para estudios de fonetica, morfologia o analisis de corpus en una lengua de bajos recursos.
- Integracion en asistentes de voz: puede servir como modulo ASR en pipelines de reconocimiento de voz para aplicaciones moviles o de telefonia.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Automatic Speech Recognition | abdouaziiz/mina-ex (default) | WER | 0,2619 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parametros), mas overhead de activaciones y buffers de audio; en la practica, entre 1,5 y 2,5 GB.
- En fp16/bf16: alrededor de 0,5 GB de pesos, con un total estimado de 1 a 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para cargas moderadas. Para alto throughput, A100 o H100 con vLLM o TGI, aunque Whisper-small no suele requerir hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado). vLLM y TGI soportan Whisper con configuracion especifica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LAfricaMobile/mina-whisper-small | 241,7 M | Ventanas de 30 s (heredado) | Apache 2.0 | Gated en HF | Ajustado a mina; WER declarado 0,2619 |
| openai/whisper-small | 244 M | Ventanas de 30 s | MIT | Publico | Modelo base multilingue; sin ajuste especifico a mina |
| openai/whisper-medium | 769 M | Ventanas de 30 s | MIT | Publico | Mayor capacidad, mayor coste computacional |
| openai/whisper-tiny | 39 M | Ventanas de 30 s | MIT | Publico | Menor precision, mucho mas rapido |

No se dispone de datos comparativos de WER entre estos modelos en el dataset abdouaziiz/mina-ex.

## Limitaciones y advertencias

- El WER declarado (0,2619) no esta verificado y procede del propio autor; la evaluacion puede no ser representativa de condiciones reales.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatizacion en produccion.
- Documentacion escasa: no se detallan composicion del dataset, condiciones de grabacion ni dominio de aplicacion, lo que limita la evaluacion de sesgos y robustez.
- Riesgo de alucinacion en ASR: como cualquier modelo Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos con ruido, silencios o audio fuera de dominio.
- Cobertura linguistica limitada: entrenado para mina; su rendimiento en otros idiomas o en mezcla de codigos no esta documentado.
- Sin datos sobre sesgos demograficos, acentos o variantes dialectales del mina.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- No se documenta soporte de cuantizacion ni formatos alternativos (GGUF, ONNX), lo que puede requerir conversion manual para despliegues optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LAfricaMobile/mina-whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/abdouaziiz/mina-ex
