# KanakMalpani/sys1-qwen35-9b-rpo

## Resumen

sys1-qwen35-9b-rpo es un ajuste fino del modelo Qwen/Qwen3.5-9B desarrollado por KanakMalpani como participacion en la System One Extraction Challenge, un certamen organizado por Lossfunk, Interfaze, Modal y Google DeepMind en Bengaluru el 13 de diciembre de 2026. El modelo esta especializado en extraccion estructurada de informacion: convertir entradas no estructuradas (texto, imagenes, audio) en salidas JSON limpias y validadas. Se distribuye bajo licencia Apache 2.0 y con pesos en formato transformers (bf16).

Tecnicamente, se trata de un transformer causal de 8.953.803.264 parametros (por debajo del limite de 9B impuesto por el concurso) con una longitud maxima de 262.144 posiciones. La receta de entrenamiento, denominada internamente soup_replay_rpo_fast, aplica 10 pasos de RPO (Relative Preference Optimization) on-policy sobre una variante previa del autor (soup_replay_prar50), empleando la tecnica PiDoRA. El resultado es un modelo de proposito especifico, no un asistente generalista.

Su relevancia practica radica en el nicho: la extraccion estructurada es una tarea recurrente en pipelines de datos, y este modelo reporta puntuaciones de 0,7505 en el conjunto holdout25 (con 0,923 en texto, 0,785 en imagen y 0,478 en audio) y 0,8322 en synthval300, con una latencia end-to-end de 1,10 segundos. No obstante, es un checkpoint de competicion con cero descargas y sin documentacion extensa, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, solo texto) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones maximas |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | transformers (safetensors, bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForCausalLM del checkpoint base Qwen/Qwen3.5-9B, un transformer causal de 8,95B parametros orientado a generacion de texto. La model card describe el modelo como text-only, aunque los resultados reportados incluyen evaluaciones sobre entradas de imagen y audio, lo que sugiere que el pipeline de extraccion del desafio procesa esas modalidades en etapas externas y el modelo opera sobre representaciones textuales derivadas.

El entrenamiento parte de una variante previa del autor (soup_replay_prar50) y aplica la receta soup_replay_rpo_fast: 10 pasos de RPO (Relative Preference Optimization) on-policy con la tecnica PiDoRA. RPO es un metodo de alineacion por preferencias que ajusta el modelo hacia salidas preferidas sin necesidad de un modelo de recompensa separado; PiDoRA es una variante de adaptacion de bajo rango empleada para el ajuste eficiente. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de SFT o RLHF mas alla de los 10 pasos de RPO.

## Capacidades

- Extraccion estructurada: genera salidas JSON a partir de entradas no estructuradas, tarea para la que fue especificamente entrenado.
- Procesamiento de texto: puntuacion de 0,923 en el subconjunto de texto de holdout25.
- Procesamiento de imagen: puntuacion de 0,785 en el subconjunto de imagen de holdout25 (via pipeline multimodal externo).
- Procesamiento de audio: puntuacion de 0,478 en el subconjunto de audio de holdout25, el punto mas debil del modelo.
- Generacion de texto general: heredada del base Qwen3.5-9B, aunque no evaluada en la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Modo thinking: no disponible.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo convierte documentos en texto plano a JSON con campos estructurados (importes, fechas, emisor), aprovechando su entrenamiento especifico en structured extraction y su ventana de 262.144 tokens para documentos largos.
- Parsing de curriculos a esquema JSON: dado un CV en texto, el modelo produce un objeto con experiencia, formacion y habilidades, adecuado para pipelines de RRHH que necesitan datos normalizados.
- Normalizacion de tickets de soporte: transformar descripciones libres de incidencias en campos estructurados (categoria, prioridad, producto) para enrutamiento automatico, con la ventaja de una latencia end-to-end de aproximadamente 1,1 segundos.
- Extraccion de entidades de articulos de prensa: convertir noticias en JSON con entidades, relaciones y metadatos, util para bases de datos de medios o sistemas de monitorizacion.
- Procesamiento de formularios escaneados con OCR previo: combinando un motor OCR externo con el modelo, se obtiene JSON validado a partir de documentos fisicos digitalizados; su puntuacion de 0,785 en imagen respalda este flujo.
- Enriquecimiento de datasets para entrenamiento: usar el modelo para anotar corpus no estructurados con etiquetas JSON consistentes antes de alimentar otros modelos, dado su rendimiento de 0,8322 en synthval300.
- Extraccion de campos de transcripciones de audio: con un ASR previo, el modelo estructura la transcripcion en JSON; conviene tener en cuenta su puntuacion mas baja en audio (0,478) y validar la salida.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Puntuacion | Desglose |
|---|---|---|
| holdout25 (raw, SOB scorer) | 0,7505 | Texto 0,923; Imagen 0,785; Audio 0,478; E2E 1,10 s |
| synthval300 | 0,8322 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puntuaciones anteriores corresponden al scorer propio del desafio (SOB scorer) sobre pesos en crudo, no a metricas generales de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18 GB solo para pesos (8,95B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 24 GB o mas para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos; en 4 bits, aproximadamente 5-6 GB, aunque el autor no publica versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens; RTX 4090 (24 GB) para bf16 con contextos cortos o cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion; en bf16 completo, al limite de 24 GB.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama son viables si se generan los formatos correspondientes, aunque no se documentan en la model card.
- Latencia y throughput: latencia end-to-end reportada de 1,10 s en holdout25; no se publican cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-qwen35-9b-rpo | 8,95B | 262.144 | Extraccion estructurada (fine-tune) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Generacion de texto general | no disponible | Hugging Face |
| Modelos de extraccion estructurada de proposito general (p. ej. variantes de Qwen o Mistral ajustadas) | variable | variable | Extraccion JSON | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible: no existen resultados publicados de otros modelos sobre el SOB scorer del desafio ni benchmarks comunes en la informacion proporcionada. El base Qwen3.5-9B es el referente natural, pero no se documenta su rendimiento en esta tarea.

## Limitaciones y advertencias

- Es un checkpoint de competicion con cero descargas y cero likes; no hay evidencia de uso en produccion ni validacion independiente.
- El rendimiento en audio es notablemente inferior (0,478) al de texto (0,923) e imagen (0,785); no debe asumirse calidad uniforme entre modalidades.
- El modelo es text-only segun la model card; las puntuaciones en imagen y audio dependen de un pipeline externo no documentado.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido y podria degradarse fuera del ingles.
- No hay documentacion sobre sesgos, tasas de alucinacion ni robustez ante entradas adversariales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El entrenamiento se limita a 10 pasos de RPO sobre una variante previa; el riesgo de sobreajuste al formato del desafio (SOB scorer) es real y podria no generalizar a esquemas JSON arbitrarios.
- No se publican versiones cuantizadas oficiales ni guias de despliegue; el soporte de vLLM, llama.cpp u Ollama es una suposicion, no una garantia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KanakMalpani/sys1-qwen35-9b-rpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- System One Extraction Challenge (Lossfunk x Interfaze x Modal x Google DeepMind): no disponible enlace directo en la informacion proporcionada.
