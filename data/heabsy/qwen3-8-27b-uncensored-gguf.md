# heabsy/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo heabsy/Qwen3.8-27B-Uncensored, un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) derivado de la familia Qwen y sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo y censura del modelo original. Lo publica el usuario heabsy en Hugging Face y esta pensado para su uso con llama.cpp y entornos de inferencia local.

El modelo se distribuye con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto), y declara soporte de razonamiento, tool calling y contexto largo. La licencia es propietaria (heabsy-model-license) y el acceso esta restringido: requiere aceptar condiciones en Hugging Face antes de poder descargar los pesos.

Es relevante para desarrolladores que necesitan un modelo de ~27B con capacidades multimodales y de razonamiento ejecutable en hardware local mediante cuantizacion GGUF, pero con la advertencia de que se trata de un modelo derivado, sin benchmarks publicados y con una licencia no estandar que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Qwen; transformer, sin confirmar) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles; el repo incluye ficheros imatrix) |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (acceso restringido, gated) |
| Formato de pesos | GGUF (llama.cpp); repo de 202,3 GB con multiples cuantizaciones |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo base es heabsy/Qwen3.8-27B-Uncensored, que a su vez deriva de la familia Qwen (segun el nombre y las etiquetas qwen3.8), pero no se confirma si emplea atencion estandar, atencion lineal u otra variante. El pipeline declarado es image-text-to-text, lo que implica un codificador visual integrado, aunque no se detalla su naturaleza.

El rasgo tecnico distintivo es el proceso de abliteration aplicado sobre el modelo base, que elimina direcciones de activacion asociadas al rechazo de peticiones. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La presencia de ficheros imatrix sugiere que las cuantizaciones se generaron con matrices de importancia para preservar calidad en bits bajos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (etiqueta reasoning en los tags del modelo).
- Tool calling / function calling.
- Soporte de contexto largo (sin cifra concreta publicada).
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Capacidades multilingues (etiqueta multilingual, con ingles como idioma principal declarado).
- Comportamiento "uncensored": ausencia de rechazos ante peticiones que el modelo original filtraria.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama, puede gestionar dialogos multi-turno en estaciones de trabajo con GPU consumer, aprovechando el formato GGUF para ajustar el equilibrio calidad/memoria.
- Automatizacion de agentes con tool calling: integrable en pipelines que requieran invocar funciones externas (APIs, bases de datos) mediante function calling, con la ventaja de ejecucion on-premise.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos internos.
- Investigacion sobre alineacion y seguridad: util como objeto de estudio para analizar el efecto de la abliteration en el comportamiento del modelo y en la calidad de las respuestas.
- Generacion de contenido creativo sin filtros editoriales: adecuado para entornos donde se requiere libertad expresiva controlada por el operador (ficcion, guiones, roleplay).
- Prototipado rapido en local: con cuantizaciones Q4/Q5 en GGUF, permite iterar en una sola GPU consumer sin depender de APIs externas.
- Analisis de conversaciones largas: el soporte de contexto largo facilita resumir hilos extensos o documentacion tecnica en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de ~27,3B en GGUF, las cuantizaciones Q4 requieren del orden de 16-18 GB y las Q8 en torno a 28-30 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion; por tamano, serian adecuadas A100 40/80 GB, H100 o RTX 4090 (24 GB) para cuantizaciones bajas.
- Cabe en GPU consumer: probablemente en RTX 4090/3090 con cuantizaciones Q4 o inferiores, sujeto a verificacion.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored-GGUF | ~27,3B | no disponible | heabsy-model-license (gated) | GGUF en HF, acceso restringido |
| Qwen2.5-32B-Instruct (referencia de familia) | ~32B | 128K (segun version) | Apache 2.0 / Qwen license | Abierto en HF |
| Gemma 2 27B | ~27B | 8K | Gemma license | Abierto en HF |
| Mistral Small 24B | ~24B | 128K | Apache 2.0 | Abierto en HF |

Nota: la comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para contrastar.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Licencia propietaria no estandar (heabsy-model-license): conviene revisar los terminos antes de cualquier uso comercial.
- Modelo "uncensored" derivado por abliteration: puede generar contenido sensible, ofensivo o inseguro sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a modelos de ~27B, sin benchmarks que permitan cuantificarlo.
- Ausencia de datos verificables sobre contexto maximo, composicion del entrenamiento y calidad de las cuantizaciones.
- Idiomas: principal soporte en ingles; el rendimiento en castellano no esta documentado.
- Procedencia no oficial: al ser un derivado de Qwen publicado por un tercero, no cuenta con el respaldo del equipo original.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
