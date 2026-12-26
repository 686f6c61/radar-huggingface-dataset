# hspatel/vantage-smart-turn-v3

## Resumen

Vantage Smart Turn V3 es un espejo (mirror) no modificado del fichero `smart-turn-v3.2-cpu.onnx` publicado por el equipo de Pipecat/Daily dentro del repositorio `pipecat-ai/smart-turn-v3`. No se trata de un modelo entrenado por el autor del repositorio (hspatel), sino de una copia byte a byte con hash SHA-256 verificado (`2bb026316b14a660486a75b1733cd3fbab8c2fd0314dc9af7be49f8cca967e4f`, tamano 8.679.182 bytes) que sirve de fuente de descarga alternativa para la aplicacion de escritorio Vantage.

El modelo resuelve la deteccion de fin de turno (*smart turn detection*) en conversaciones de voz: decide si el usuario ha terminado de hablar o si hara una pausa breve dentro de la misma intervencion. Es una tarea distinta de la deteccion clasica de actividad de voz (VAD) por energia o silencio, porque emplea senal acustica y prosodica para anticipar el final real del turno, algo critico en agentes de voz en tiempo real construidos sobre frameworks como Pipecat.

Su relevancia practica radica en que se distribuye en ONNX listo para inferencia en CPU, con un peso de fichero inferior a 9 MB, y bajo licencia BSD 2-Clause, lo que permite integrarlo en pipelines de voz sin GPU y sin restricciones de uso comercial. La model card no documenta arquitectura, parametros, contexto ni dataset; esta ficha remite a los datos disponibles en el repositorio y en el proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo upstream: `pipecat-ai/smart-turn-v3`) |
| Parametros totales | no disponible (peso ONNX de 8,67 MB, variante CPU v3.2) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de turnos sobre audio) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es la variante CPU en ONNX (`smart-turn-v3.2-cpu.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | BSD 2-Clause (`bsd-2-clause`) |
| Formato de pesos | ONNX |
| Pipeline declarado | voice-activity-detection |
| Modelo base | `pipecat-ai/smart-turn-v3` (revision `f766f81d3cfdf7737ac64aad813d91bbfd56bf93`) |
| Tamano del repositorio | 0,0 GB (fichero de 8.679.182 bytes) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento: es un mirror sin cambios de `smart-turn-v3.2-cpu.onnx`. El autor indica explicitamente que hay que consultar la model card original de `pipecat-ai/smart-turn-v3` y el repositorio de GitHub `pipecat-ai/smart-turn` para conocer como se entreno el modelo y como se usa.

Lo que si se puede afirmar con los datos disponibles es que se trata de un modelo de clasificacion aplicado a audio conversacional, exportado en formato ONNX y optimizado para inferencia en CPU, con un unico fichero de 8,67 MB. No consta informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas. Tampoco se documentan detalles de cuantizacion mas alla de la etiqueta CPU de la variante publicada.

## Capacidades

- Deteccion de fin de turno (*smart turn detection*) en conversaciones habladas: clasificacion del audio entrante para decidir si el hablante ha terminado o continuara.
- Inferencia en CPU mediante ONNX, sin necesidad de GPU ni de frameworks de pesos tipo safetensors.
- Integracion en pipelines de voz de baja latencia, pensados para agentes conversacionales en tiempo real.
- Verificacion de integridad: el fichero se distribuye con SHA-256 y tamano explicitos, lo que permite comprobar la descarga en un cliente de escritorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, razonamiento, codigo, vision, audio generativo o modo de razonamiento: no disponibles (el modelo no esta orientado a esas tareas).

## Casos de uso

- Agentes de voz en tiempo real con Pipecat: sustituir heuriticas basadas en silencio por un clasificador de fin de turno, de modo que el asistente responda cuando el usuario termina de hablar y no en una pausa intermedia. Encaja por su formato ONNX y su ejecucion en CPU.
- Atendedores telefonicos automatizados: determinar cuando cerrar la captura de voz del usuario antes de pasar el texto a un ASR y a un LLM, reduciendo cortes prematuros en llamadas con ruido o vacilaciones.
- Transcripcion y segmentacion de audio en tiempo real: usar la probabilidad de fin de turno para dividir el audio antes de enviarlo a un sistema de reconocimiento de voz, disminuyendo frases partidas.
- Aplicaciones de escritorio con inferencia local (como la propia Vantage): distribuir un espejo fiable del ONNX con hash conocido para no depender de la disponibilidad del repositorio upstream en el primer arranque.
- Sistemas embebidos o de borde: el fichero ONNX de 8,67 MB y la ejecucion en CPU permiten desplegar la deteccion de turno en dispositivos con recursos limitados.
- Entornos con requisitos de licencia permisiva: al estar bajo BSD 2-Clause, puede redistribuirse en productos comerciales siempre que se conserve el aviso de copyright y la licencia.
- Control de calidad de datasets de voz: etiquetar automaticamente puntos de final de intervencion en grabaciones para entrenar o evaluar otros modelos de dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas y remite al repositorio upstream para cualquier detalle sobre el modelo.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto, segun la denominacion `smart-turn-v3.2-cpu.onnx`.
- VRAM estimada: no aplica (variante CPU); no se detalla en la informacion disponible un requisito de memoria GPU equivalente.
- GPU recomendadas: no disponible; no es necesario GPU para esta variante.
- Compatibilidad con GPU de consumo: irrelevante en esta variante CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) u otro ejecutor compatible con ONNX; integracion en Pipecat y en la aplicacion Vantage. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de clasificacion de audio en ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada; por tanto, la comparativa se limita a aspectos formales y verificables.

| Modelo | Tamano del artefacto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `hspatel/vantage-smart-turn-v3` (mirror) | 8.679.182 bytes | ONNX | BSD 2-Clause | https://huggingface.co/hspatel/vantage-smart-turn-v3 |
| `pipecat-ai/smart-turn-v3` (upstream) | no disponible | ONNX (variante CPU v3.2) | BSD 2-Clause | https://huggingface.co/pipecat-ai/smart-turn-v3 |
| Otros modelos de deteccion de fin de turno o VAD | no disponible | no disponible | no disponible | no disponible |

La unica diferencia verificable entre este repositorio y el upstream es el rol de espejo: contenido byte a byte identico, con hash y tamano explicitados.

## Limitaciones y advertencias

- Es un espejo sin cambios: no aporta mejoras, fine-tuning ni correcciones respecto a `pipecat-ai/smart-turn-v3`. Cualquier issue o mejora debe dirigirse al proyecto upstream.
- El modelo no genera texto ni razona: es un clasificador binario de fin de turno, y no debe evaluarse con benchmarks de LLM.
- Arquitectura, parametros, datos de entrenamiento, idiomas y benchmarks no estan documentados en este repositorio.
- La exactitud de la deteccion de turno depende del idioma, acento, calidad de audio y ruido de fondo; la model card no publica evaluaciones por idioma o entorno.
- El autor recomienda usar y citar el repositorio upstream; la redistribucion debe respetar la BSD 2-Clause (aviso de copyright y texto de licencia).
- La aplicacion que lo consuma deberia verificar el SHA-256 indicado antes de usarlo, tal como hace Vantage.
- Actualmente el repositorio registra 0 descargas y 0 likes, y no consta validacion externa de la integridad del espejo mas alla del hash declarado.

## Enlaces

- Repositorio del espejo en Hugging Face: https://huggingface.co/hspatel/vantage-smart-turn-v3
- Modelo base / original: https://huggingface.co/pipecat-ai/smart-turn-v3
- Repositorio de codigo upstream: https://github.com/pipecat-ai/smart-turn
- Fichero original en revision concreta: https://huggingface.co/pipecat-ai/smart-turn-v3 (revision `f766f81d3cfdf7737ac64aad813d91bbfd56bf93`)
- Licencia licencia BSD 2-Clause reproducida en el repositorio: fichero `LICENSE` del propio repositorio
