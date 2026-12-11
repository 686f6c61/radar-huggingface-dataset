# ArikaisAllie/yueyu-whisper-small-lora-v1

## Resumen

Yueyu Whisper-small LoRA v1 es un adaptador LoRA publicado por Alice Chen (Chen Jiachen) bajo el paraguas del proyecto Yueyu Detecting, orientado al reconocimiento automatico del habla (ASR) de yueyu, entendido en la model card como opera Yue (越剧) y variedades relacionadas. Se construye sobre el modelo base openai/whisper-small, un transformer encoder-decoder de aproximadamente 244 millones de parametros, y no redistribuye pesos completos: el repositorio contiene unicamente los pesos del adaptador en formato safetensors con PEFT, lo que reduce el tamano del artefacto a unos 0,1 GB.

El problema que aborda es la baja disponibilidad de recursos ASR para dominios linguisticos y artisticos de bajos recursos: el habla cantada o escenificada de opera regional presenta prosodia, timbre y vocabulario alejados del mandarin estandar, y los modelos Whisper genericos degradan su calidad en ese dominio. El adaptador se entrena con clips alineados a transcripciones del propio archivo del proyecto, con el objetivo de reducir la tasa de error de caracteres (CER) sobre ese material.

Es relevante ahora como ejemplo de adaptacion eficiente y de bajo coste computacional (200 pasos en una GPU T4 de Colab) sobre un modelo abierto pequeno, pero debe tratarse como un piloto experimental y no como un sistema ASR de produccion: el conjunto de evaluacion es muy reducido (27 clips, unos 18,4 minutos de audio) y el autor lo declara explicitamente. La licencia es "other" y restringe la reclamacion de derechos comerciales sobre las interpretaciones de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) con adaptadores LoRA en las proyecciones q_proj y v_proj |
| Parametros totales | No disponible para el adaptador; el modelo base openai/whisper-small tiene aproximadamente 244 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Whisper-small (ventana de audio de 30 segundos por segmento) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos safetensors del adaptador; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Chino (zh) segun los metadatos; dominio objetivo: yueyu / opera Yue |
| Licencia | other (investigacion y reutilizacion educativa con atribucion a Alice Chen / Yueyu Detecting; sin derechos comerciales sobre las interpretaciones de origen) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base openai/whisper-small |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Whisper-small, un transformer encoder-decoder con atencion completa entrenado originalmente por OpenAI para transcripcion y traduccion multilingue sobre segmentos de audio de 30 segundos. La intervencion consiste en LoRA con rango r=16, alpha=32 y modulos objetivo q_proj y v_proj, es decir, se inyectan matrices de bajo rango en las proyecciones de consulta y valor de la atencion, dejando congelados el resto de pesos. El resultado es un delta de pesos pequeno y cargable con la libreria peft junto al modelo base.

El entrenamiento se realizo durante 200 pasos en una GPU T4 de Google Colab, con clips de oro alineados a las transcripciones del archivo del proyecto Yueyu Detecting. No se documentan en la informacion disponible el numero total de tokens de audio, la composicion exacta del dataset, ni si hubo etapas de ajuste adicionales como RLHF o DPO; en un adaptador ASR supervisado estas etapas no son el procedimiento habitual. Tampoco se describen innovaciones de decodificacion especulativa ni atencion lineal: la arquitectura subyacente es la estandar de Whisper y la unica modificacion es el adaptador LoRA.

## Capacidades

- Transcripcion de audio a texto en el dominio yueyu / opera Yue, con salida en caracteres chinos.
- Reconocimiento de habla cantada y escenificada, un dominio donde los modelos genericos rinden peor.
- Reutilizacion del pipeline automatic-speech-recognition de Hugging Face y de la API de Transformers con PeftModel.
- Procesamiento con el procesador de Whisper configurado con language="chinese" y task="transcribe".
- Capacidad multilingue heredada del modelo base, aunque el adaptador solo ha sido ajustado para el dominio chino/yueyu.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio generativo ni modo de razonamiento explicito. El modelo es exclusivamente ASR.

## Casos de uso

- Investigacion en ASR de bajos recursos: servir como punto de partida reproducible para experimentos de adaptacion LoRA sobre dominios linguisticos poco representados, dado su coste de entrenamiento minimo (200 pasos en T4).
- Archivado y catalogacion de grabaciones de opera Yue: transcribir material de archivo para generar indices buscables y metadatos, aprovechando el ajuste al vocabulario y la prosodia del genero.
- Documentacion linguistica y preservacion cultural: producir transcripciones preliminares de interpretaciones que despues un especialista revisa y corrige, reduciendo el trabajo manual inicial.
- Prototipado de subtitulado asistido: generar borradores de subtitulos para fragmentos de 30 segundos, con revision humana obligatoria dada la tasa de error reportada.
- Evaluacion comparativa de adaptadores: usar el adaptador como referencia en estudios que comparen LoRA con ajuste completo o con modelos ASR comerciales en dominios artisticos.
- Educacion y demostraciones: integrarlo en cuadernos o demos docentes que ilustren el flujo completo de PEFT sobre un modelo multimodal de audio, sin necesidad de GPUs de gama alta.
- Linea base para futuras versiones: el autor menciona un LoRA v2 de mayor duracion de entrenamiento con CER medio de 1,1 en la evaluacion emparejada por tamano, lo que convierte a v1 en referencia historica del proyecto.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a un conjunto de test reservado de 27 clips con separacion por pieza completa (祥林嫂, 何文秀). El autor distingue entre una evaluacion emparejada por tamano y una evaluacion temprana no emparejada.

| Modelo | CER medio bruto | Notas |
|---|---:|---|
| openai/whisper-tiny | 7,3 | Evaluacion emparejada por tamano |
| openai/whisper-small sin LoRA | 10,7 | Evaluacion emparejada por tamano |
| LoRA v2 local de mayor duracion sobre whisper-small | 1,1 | Evaluacion emparejada por tamano |
| Delta (LoRA v2 menos small sin ajuste) | -9,6 | Mejora absoluta en CER |
| openai/whisper-tiny (linea base del sitio) | 42,9 | Evaluacion temprana, no emparejada |
| Este adaptador v1 sobre whisper-small | 18,7 | Evaluacion temprana, no emparejada |
| Este adaptador v1 (decodificacion posterior emparejada) | 5,55 | Archivo cer-v2.json |

La coincidencia exacta (exact match) se mantiene en el 0 % en este conjunto de evaluacion. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR, ni resultados en conjuntos publicos de ASR en chino o yueyu.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un delta minimo; el coste dominante es el modelo base Whisper-small, que en fp16 ocupa aproximadamente 0,5 GB de pesos y en torno a 1-2 GB con activaciones y buffers para segmentos de 30 segundos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento se realizo en una T4 de 16 GB. Para lotes grandes o evaluacion masiva, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia puntual, con latencias mayores.
- Opciones de despliegue: Transformers con peft (flujo documentado en la model card), integracion en pipelines de Hugging Face, y servidores de inferencia compatibles con modelos Whisper como TGI o vLLM. No se documentan variantes GGUF ni Ollama para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, Whisper-small procesa segmentos de 30 segundos en decenas o centenas de milisegundos en GPU moderna, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v1) | Delta LoRA sobre ~244 M | Segmentos de 30 s | 18,7 (no emparejado) / 5,55 (emparejado) | other | Hugging Face, 7 descargas |
| openai/whisper-small | ~244 M | Segmentos de 30 s | 10,7 (emparejado) | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| openai/whisper-tiny | ~39 M | Segmentos de 30 s | 7,3 (emparejado) / 42,9 (no emparejado) | Apache 2.0 | Hugging Face |
| LoRA v2 del mismo proyecto | Delta LoRA sobre ~244 M | Segmentos de 30 s | 1,1 (emparejado) | No disponible | Referenciado en la model card, no como artefacto separado en esta informacion |

La comparacion debe leerse con cautela: los resultados de whisper-tiny y whisper-small sin ajuste en la tabla emparejada no siguen el orden esperado por tamano, lo que sugiere alta varianza con solo 27 clips. No se dispone de comparaciones con modelos ASR comerciales ni con otros adaptadores yueyu publicos.

## Limitaciones y advertencias

- Conjunto de evaluacion muy reducido: 27 clips y aproximadamente 18,4 minutos de audio de referencia, insuficiente para conclusiones robustas sobre calidad en produccion.
- El propio autor declara que el adaptador no es un sistema ASR de produccion para yueyu y que la funcion de habla del sitio en vivo sigue usando una linea base generica.
- Exact match del 0 % en el test reservado: incluso con CER bajo, la transcripcion literal exacta no se alcanza, lo que obliga a revision humana en usos sensibles.
- Inconsistencia entre metricas: el mismo adaptador v1 aparece con CER 18,7 en una evaluacion no emparejada y 5,55 en una emparejada por tamano, lo que dificulta comparaciones directas entre tablas.
- Sesgos y cobertura: el entrenamiento se limita a clips alineados de un archivo concreto de opera Yue; el rendimiento fuera de ese dominio, en habla conversacional yueyu o en otras variedades, no esta documentado.
- Idiomas: los metadatos declaran solo zh; no hay evidencia de generalizacion a otros idiomas pese a la naturaleza multilingue del modelo base.
- Licencia "other": se permite reutilizacion para investigacion y educacion con atribucion, pero se prohibe reclamar derechos comerciales sobre las interpretaciones de origen. Es necesario revisar los terminos completos antes de cualquier uso comercial.
- Uso de herramientas de IA generativa: el autor indica que se emplearon solo para tareas mecanicas de formateo y redaccion, con verificacion contra fuentes primarias.
- Riesgo de alucinacion en la transcripcion: como todo modelo Whisper, puede generar texto plausible no presente en el audio, especialmente en pasajes cantados o con ruido de archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArikaisAllie/yueyu-whisper-small-lora-v1
- Modelo base: https://huggingface.co/openai/whisper-small
- Proyecto Yueyu Detecting: https://yueyudetecting.com
- Repositorio del proyecto con informe tecnico y artefactos de evaluacion (docs/TECHNICAL_REPORT.md, data/corpus/asr/runs/cer-v2.json, cer-v2b.json): no disponible como URL publica en la informacion proporcionada
- Libreria PEFT: https://github.com/huggingface/peft
