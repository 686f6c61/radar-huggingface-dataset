# eliehabib/cohere-transcribe-2.0-nano-localscribe-trellis

## Resumen

Local Scribe Nano (v2) es un paquete de reconocimiento automatico del habla (ASR) derivado de CohereLabs/cohere-transcribe-2.0-nano y empaquetado por eliehabib para su ejecucion local sobre Apple Silicon mediante Metal. Forma parte de Local Scribe, una aplicacion de transcripcion on-device, y su proposito es ofrecer reconocimiento de voz sin conexion a la nube en equipos Mac con chips de la serie M.

El artefacto publicado no es un modelo nuevo entrenado desde cero, sino un fine-tune y reconversion del modelo base de CohereLabs a un formato propio de Local Scribe v2 compuesto por tres ficheros: `weights.bin`, `index.json` y `vocab.json`. El repositorio ocupa 0,2 GB y el bundle completo pesa 191 MB, lo que indica un modelo muy compacto orientado a transcripcion en tiempo real o casi real en hardware de consumo.

Su relevancia actual es practica: demuestra una via de distribucion de modelos ASR en formato cerrado orientado a aceleracion Metal, con licencia Apache 2.0 y uso completamente local, algo util para desarrolladores que necesitan privacidad de datos de audio y baja latencia en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de CohereLabs/cohere-transcribe-2.0-nano; el empaquetado se distribuye como bundle Local Scribe v2 con aceleracion Metal) |
| Parametros totales | no disponible (el bundle `weights.bin` ocupa parte de los 191 MB totales del paquete) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuye el formato propietario Local Scribe v2; no se ofrecen pesos safetensors ni GGUF en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | bundle Local Scribe v2 (`weights.bin`, `index.json`, `vocab.json`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura especificos en la informacion disponible. El modelo es un fine-tune de `CohereLabs/cohere-transcribe-2.0-nano`, segun los metadatos de Hugging Face (`base_model:finetune:CohereLabs/cohere-transcribe-2.0-nano`). El autor lo presenta como un bundle preconfeccionado para Apple Silicon con aceleracion Metal, pero la model card no detalla el tipo de red (transformer, encoder-decoder, etc.), el numero de capas ni la dimension de los estados ocultos.

Tampoco se documentan datos de entrenamiento: no hay informacion sobre numero de horas de audio, composicion del dataset, tecnicas de aumentacion, ni si hubo etapas de ajuste fino supervisado, distillation o RLHF. Lo unico verificable es el resultado del empaquetado: un artefacto de 191 MB con tres ficheros (`weights.bin`, `index.json`, `vocab.json`) destinado a inferencia on-device en Local Scribe.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`).
- Transcripcion local sobre Apple Silicon con aceleracion Metal, sin necesidad de conexion a red.
- Integracion con la aplicacion Local Scribe mediante el formato de bundle v2.
- Derivado de un modelo base de CohereLabs, por lo que hereda las capacidades del modelo original, aunque no estan desglosadas en la model card.
- Soporte de tool calling, agentes, vision, audio bidireccional o modo de razonamiento: no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Transcripcion de reuniones en local: el modelo permite pasar audio a texto directamente en un Mac con Apple Silicon, evitando enviar grabaciones a servicios en la nube y reduciendo el riesgo de fuga de informacion sensible.
- Notas de voz en aplicaciones de productividad: integrado en una app de notas, el bundle de 191 MB permite transcribir dictados cortos con latencia baja gracias a la aceleracion Metal.
- Subtitulado de videos personales o internos: al ejecutarse on-device, se puede procesar audio de forma masiva sin coste por minuto ni limites de cuota de API.
- Accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas, aprovechando que el peso reducido del bundle facilita el despliegue en portatiles.
- Investigacion cualitativa con entrevistas: transcripcion de grabaciones de campo manteniendo los datos dentro del equipo del investigador, algo critico cuando hay consentimiento informado que restringe el tratamiento por terceros.
- Pipelines de ASR en prototipos macOS: desarrolladores que ya usan Local Scribe pueden sustituir el modelo por esta variante Nano para entornos con poca memoria unificada.
- Evaluacion comparativa de bundles Metal: el repositorio sirve como referencia para medir el rendimiento de un bundle de 191 MB frente a otros modelos ASR en el mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, CER, latencia ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. El bundle pesa 191 MB y esta pensado para memoria unificada de Apple Silicon, pero no se especifica el consumo real en inferencia.
- GPU recomendadas: chips de Apple Silicon con soporte Metal (la model card menciona explicitamente `apple-silicon` y `metal`), sin modelos concretos indicados.
- Cabe en GPU de consumo: si, siempre que el equipo sea un Mac con Apple Silicon; no hay soporte documentado para GPUs NVIDIA o AMD.
- Opciones de despliegue: Local Scribe (formato v2); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Local Scribe Nano (v2) | no disponible | no disponible | apache-2.0 | bundle Local Scribe v2 | Derivado de CohereLabs/cohere-transcribe-2.0-nano, solo para Apple Silicon/Metal |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible en esta informacion | no disponible | Modelo base original |
| Otros modelos ASR on-device (por ejemplo Whisper de OpenAI) | no disponible | no disponible | no disponible | no disponible | No se ha incluido informacion de comparativas en la fuente |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; se recomienda validar el modelo en el dominio real antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026, por lo que no existe evidencia publica de uso ni de calidad en produccion.
- El formato de pesos es propietario de Local Scribe v2; no se puede cargar directamente en runtimes estandar como vLLM, llama.cpp o TGI sin conversion.
- La inferencia esta orientada solo a Apple Silicon con Metal; no hay soporte documentado para Linux/Windows ni GPUs NVIDIA.
- Existe una dependencia importante respecto al modelo base CohereLabs/cohere-transcribe-2.0-nano: cualquier limitacion de idioma o de precision del modelo original se traslada a este fine-tune.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que no se detallan en este repositorio; conviene revisar el repo original antes de desplegarlo.
- No se especifica el impacto de la cuantizacion aplicada en el bundle, por lo que no se puede asumir la misma precision que el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-trellis
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicacion Local Scribe: https://localscribe.app
