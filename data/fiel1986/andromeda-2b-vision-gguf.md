# fiel1986/Andromeda-2B-Vision-GGUF

## Resumen

Andromeda-2B-Vision-GGUF es la version cuantizada a Q4_K_M del modelo multimodal Andromeda-2B-Vision, desarrollado por el autor independiente fiel1986 (Mexico). Se trata de un fine-tune con QLoRA de Qwen2-VL-2B-Instruct orientado a convertir capturas de pantalla, bocetos y errores visuales en codigo util, con soporte para conversacion en espanol e ingles. El modelo se distribuye en formato GGUF y esta pensado para ejecutarse en CPU sin necesidad de GPU dedicada.

La relevancia de esta ficha radica en que ofrece un pipeline de vision-lenguaje de ~2B parametros (1.543.714.304 pesos en metadatos del Hub) ejecutable en equipos de consumo con 4-8 GB de RAM, algo poco comun en modelos multimodales. Al estar empaquetado en GGUF con un proyector de vision separado (mmproj), puede desplegarse con llama.cpp o LM Studio en Windows, Linux y macOS.

El repositorio ocupa 2,3 GB e incluye dos archivos: el modelo cuantizado Q4_K_M (986 MB) y el proyector de vision en F16 (1,33 GB). La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2-VL-2B-Instruct (vision-lenguaje) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo) y F16 (proyector de vision mmproj) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo + mmproj separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-2B-Instruct, un transformer multimodal con codificador de vision y proyector hacia el espacio del modelo de lenguaje. Sobre esa base, el autor aplico un fine-tune con QLoRA para especializarlo en tareas de vision-a-codigo: interpretar capturas de pantalla, bocetos de interfaces y errores visibles para generar codigo, HTML/CSS o explicaciones. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion practica de esta publicacion es el empaquetado GGUF con proyector de vision separado (mmproj en F16), que permite ejecutar inferencia multimodal en llama.cpp y LM Studio sin GPU. El modelo base Qwen2-VL incorpora de serie procesamiento de imagenes de resolucion variable y soporte conversacional multi-turno, aunque la model card no detalla configuraciones concretas de atencion o decodificacion.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Comprension de imagenes (image-text-to-text): descripcion de imagenes, lectura de capturas de pantalla y bocetos.
- Generacion de codigo a partir de imagenes: HTML, CSS y explicaciones de errores visibles en capturas.
- Explicacion de codigo que aparece en fotografias o capturas.
- Soporte de conversacion multi-turno (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Depuracion de errores a partir de capturas: el usuario envia una screenshot de una traza de error y el modelo identifica el problema y propone una correccion, aprovechando su fine-tune especifico en errores visuales.
- Prototipado rapido de interfaces: a partir de un boceto dibujado a mano, el modelo genera HTML y CSS iniciales, reduciendo el tiempo de maquetacion en fases tempranas.
- Descripcion y accesibilidad de imagenes en espanol: generacion de texto alternativo o descripciones para contenidos visuales, util en CMS y plataformas con requisitos de accesibilidad.
- Asistente de documentacion tecnica: el modelo explica fragmentos de codigo que aparecen en fotos o capturas de documentacion impresa o en pantalla.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 4-8 GB de RAM via llama.cpp o LM Studio, es adecuado para estaciones de trabajo modestas, portatiles antiguos o entornos educativos.
- Clasificacion y extraccion de informacion visual: lectura de capturas de formularios, paneles o tablas para extraer texto y estructurarlo, aunque con las limitaciones propias de un modelo de 2B.
- Integracion en pipelines locales de automatizacion: mediante llama-mtmd-cli o LM Studio, puede incorporarse a scripts que procesen imagenes por lotes en local sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU necesita 4 GB de RAM minimo y 8 GB recomendados (segun la model card).
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU. Cualquier GPU con al menos ~2-3 GB de VRAM libre podria cargar los pesos Q4_K_M y el mmproj F16, aunque no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 4 GB o mas de VRAM, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli), LM Studio; compatible con endpoints. No se menciona soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Tamano en disco: 986 MB (modelo Q4_K_M) + 1,33 GB (mmproj F16) = ~2,3 GB totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Andromeda-2B-Vision-GGUF | ~1,54B | no disponible | Apache 2.0 | GGUF | Fine-tune QLoRA de Qwen2-VL-2B, es/en, vision-a-codigo |
| Qwen2-VL-2B-Instruct | ~2B | no disponible | Apache 2.0 | safetensors, GGUF (comunidad) | Modelo base original de Alibaba; vision-lenguaje generalista |
| Andromeda-2B-Vision | ~1,54B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Andromeda-3B-GGUF | no disponible | no disponible | no disponible | GGUF | Asistente personal ligero de la misma familia, sin vision |

El modelo se posiciona como una alternativa ligera y en espanol frente al Qwen2-VL-2B-Instruct original, con la ventaja del empaquetado GGUF listo para CPU. No hay datos de benchmarks que permitan comparar rendimiento numerico con las alternativas.

## Limitaciones y advertencias

- Tamano reducido (~1,54B parametros): capacidad limitada para razonamiento complejo, matematicas avanzadas y tareas de codigo extensas; riesgo elevado de alucinacion en contenidos visuales ambiguos.
- Contexto maximo no documentado en la informacion disponible; no se recomienda asumir ventanas largas.
- Idiomas limitados a espanol e ingles; el rendimiento fuera de esos idiomas no esta garantizado.
- El fine-tune QLoRA sobre un modelo de 2B puede degradar capacidades generales del Qwen2-VL original en tareas no relacionadas con vision-a-codigo.
- Es obligatorio descargar y usar conjuntamente el archivo mmproj; sin el, el modelo no procesa imagenes.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantias ni soporte.
- Modelo de autor independiente con 0 likes y 464 descargas en el momento de la consulta: ecosistema y validacion comunitaria muy limitados; conviene evaluar en propio banco de pruebas antes de produccion.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/fiel1986/Andromeda-2B-Vision-GGUF
- Modelo base sin cuantizar: https://huggingface.co/fiel1986/Andromeda-2B-Vision
- Andromeda-3B-GGUF: https://huggingface.co/fiel1986/andromeda-3b-GGUF
- Andromeda-Code-0.5B: https://huggingface.co/fiel1986/Andromeda-Code-0.5B
- Modelo base original (Qwen2-VL-2B-Instruct): no se proporciona enlace en la informacion disponible.
