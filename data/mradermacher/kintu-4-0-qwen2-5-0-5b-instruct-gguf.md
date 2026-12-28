# mradermacher/Kintu-4.0-Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Kintu-4.0-Qwen2.5-0.5B-Instruct-GGUF es la version cuantizada en formato GGUF de Kintu-4.0-Qwen2.5-0.5B-Instruct, un modelo de chat derivado de Qwen2.5-0.5B-Instruct y ajustado por henryhale para el idioma luganda (lg) con soporte de cambio de codigo (code-switching) entre luganda e ingles. La cuantizacion la publica mradermacher, que ofrece 12 variantes estaticas en GGUF (desde Q2_K hasta f16) para ejecucion local con llama.cpp y derivados.

El modelo ocupa unos 494 millones de parametros (pesos completos segun metadatos del Hub) y hereda la arquitectura y la ventana de contexto de la familia Qwen2.5-0.5B-Instruct. Su interes principal es que cubre una lengua africana de bajos recursos con un modelo pequeno (clase 0,5B), lo que permite desplegarlo en CPU, portatiles o dispositivos con muy poca memoria, algo relevante para aplicaciones de traduccion, atencion al cliente y educacion en contextos de luganda-ingles.

La licencia Apache 2.0 y la disponibilidad en GGUF con tamanos de 0,4 a 1,1 GB lo hacen adecuado para prototipado rapido y despliegue en entornos con recursos limitados. No obstante, al ser un modelo de 0,5B, sus capacidades de razonamiento y codigo son limitadas en comparacion con modelos mayores, y los datos de calidad o de evaluacion publicados son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (~0,49B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | Luganda (lg) e ingles (en), con soporte de code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers / llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer denso de unos 494 millones de parametros, con la longitud de contexto y el tokenizador definidos por el modelo base de Qwen. La informacion proporcionada no detalla el numero de capas, dimensiones ocultas ni atencion (GQA, ventana deslizante, etc.), por lo que esos datos no se pueden confirmar aqui.

El ajuste fino se realiza sobre Qwen2.5-0.5B-Instruct con un conjunto de datos orientado a luganda y conversacion bilingue luganda-ingles. Los datasets listados son: henryhale/luganda-news, HuggingFaceFW/fineweb-2, henryhale/luganda-simplestories, wikimedia/wikipedia, henryhale/english-luganda-translation, henryhale/luganda-lima, henryhale/english-daily-dialogues-10k-luganda, henryhale/luganda-blended-skill-talk, henryhale/tinychat-lug y HuggingFaceTB/smoltalk. Se incluyen datos de noticias, cuentos simplificados, traduccion, dialogos diarios y conjuntos de chat generalista (smoltalk, tinychat), lo que sugiere un ajuste supervisado (SFT) para conversacion y code-switching. No hay informacion sobre numero de tokens de entrenamiento, etapas adicionales (RLHF/DPO) ni tecnicas de optimizacion como decodificacion especulativa.

La version GGUF es una cuantizacion estatica del autor mradermacher (quantize_version 2, convert_type hf), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en luganda e ingles.
- Code-switching entre luganda e ingles dentro de la misma conversacion, segun las etiquetas del modelo.
- Traduccion luganda-ingles derivada del corpus bilingue de ajuste.
- Respuestas conversacionales orientadas a chat (no recomendado para completado competitivo sin plantilla de chat).
- Comprension de instrucciones y dialogos sencillos al estilo de Qwen2.5-0.5B-Instruct.
- No se documenta tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito; no disponibles.

## Casos de uso

- **Asistentes de chat locales para comunidades hablantes de luganda**: el modelo puede atender conversaciones basicas en luganda e ingles en dispositivos sin conexion, con 0,4-0,5 GB de memoria en cuantizaciones Q3/Q4.
- **Traduccion asistida luganda-ingles**: integrado en herramientas de estudio o comunicacion, el modelo puede generar borradores de traduccion para textos cortos, apoyandose en los datos de translation del ajuste.
- **Atencion al cliente con presupuesto minimo**: para ONGs, cooperativas o pequenos negocios en Uganda, el modelo puede responder FAQs en luganda y ingles con una VM de CPU y baja latencia.
- **Educacion y practica de idiomas**: sirve como tutor conversacional de luganda para hispanohablantes o angloparlantes mediante APIs de chat; su tamano permite ejecutarlo en portatiles antiguos.
- **Prototipado de pipelines RAG**: como generador pequeno en un sistema de busqueda documental en luganda, embeddings externos recuperan fragmentos y el modelo redacta respuestas.
- **Investigacion de NLP de bajos recursos**: linea base ligera para experimentos de fine-tuning o destilacion en luganda y code-switching, reproducible con recursos modestos.
- **Generacion de contenido breve**: resumenes, mensajes de difusion y publicaciones cortas en luganda a partir de notas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 0,6 GB (Q6_K/Q8_0); 1,1 GB para F16 (sobre target, no recomendado).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 6 GB o superior) sobra ampliamente; en funcion de la velocidad se puede usar incluso en iGPU o CPU. Para despliegue en servidor, modelos como T4/L4/A10 bastan, aunque el modelo es demasiado pequeno para rentabilizar H100/A100.
- Tamano del modelo: cabe en cualquier GPU consumer con >=2 GB de VRAM y en la mayoria de Raspberry Pi 4/5 y telefonos modernos con 2 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), y transformers cargando el modelo base sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (0,5B, 0,5 GB Q4) se espera una velocidad muy alta en GPU y decenas de tokens/s en CPU moderna, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintu-4.0-Qwen2.5-0.5B-Instruct-GGUF | ~0,49B | No disponible (base Qwen2.5-0.5B) | lg, en | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,49B | 32K (segun ficha de Qwen2.5; no confirmado en esta informacion) | multilingue | Apache 2.0 | Safetensors, GGUF, múltiples mirrors |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K (segun ficha de Qwen2.5; no confirmado aqui) | multilingue | Apache 2.0 | Safetensors, GGUF |
| Llama 3.2 1B Instruct | 1,24B | 128K | en y otros | Llama 3.2 Community License | Safetensors, GGUF |

Nota: Kintu 4.0 se especializa en luganda y code-switching luganda-ingles, nicho que los modelos generalistas cubren pobremente; a cambio, pierde algo de rendimiento generalista respecto al base. Los datos de contexto de la fila de Qwen se indican en base a la familia Qwen2.5 y no estan confirmados en la informacion de esta ficha.

## Limitaciones y advertencias

- Modelo de 0,5B: razonamiento complejo, matematicas y generacion de codigo son debiles; alucinacion mas probable que en modelos mayores.
- Datos de luganda escasos; calidad variable segun dominio y registro, especialmente fuera de los datasets de ajuste.
- No hay benchmarks publicados que permitan evaluar fiabilidad; recomendable evaluar con casos propios antes de produccion.
- Contexto no especificado en la informacion; asumir el limite del base Qwen2.5-0.5B y validar con pruebas.
- Riesgo de sesgos y de respuestas incorrectas en terminologia tecnica o cultural en luganda.
- Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida; usar Q4_K_M o superiores para produccion.
- La cuantizacion GGUF es estatica (sin imatrix), lo que puede penalizar algo la perplejidad frente a cuantizaciones ponderadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets aplicables mantienen sus propias condiciones; verificar en los repositorios de origen.
- No se documenta soporte de tool calling, agentes ni seguridad de contenido; no disenar flujos criticos sin validacion humana.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Kintu-4.0-Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/henryhale/Kintu-4.0-Qwen2.5-0.5B-Instruct
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Kintu-4.0-Qwen2.5-0.5B-Instruct-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Datasets referenciados en la model card: https://huggingface.co/datasets/henryhale/luganda-news, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/henryhale/luganda-simplestories, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/henryhale/english-luganda-translation, https://huggingface.co/datasets/henryhale/luganda-lima, https://huggingface.co/datasets/henryhale/english-daily-dialogues-10k-luganda, https://huggingface.co/datasets/henryhale/luganda-blended-skill-talk, https://huggingface.co/datasets/henryhale/tinychat-lug, https://huggingface.co/datasets/HuggingFaceTB/smoltalk
