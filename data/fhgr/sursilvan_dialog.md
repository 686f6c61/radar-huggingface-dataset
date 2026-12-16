# fhgr/sursilvan_dialog

## Resumen

Sursilvan Dialog es un modelo de lenguaje conversacional desarrollado en 2026 por la Universidad de Ciencias Aplicadas de los Grisones (FHGR) dentro del proyecto IdiomVoice. Se trata de un ajuste completo (full-parameter fine-tuning) de Mistral-Nemo-Instruct-2407, un transformer decoder-only de 12.000 millones de parametros, adaptado especificamente al romanche sursilvano (romontsch sursilvan), la variante hablada principalmente en la region de Surselva (canton de los Grisones, Suiza).

El objetivo del modelo es habilitar conversaciones naturales y contextualmente adecuadas en sursilvano, cubriendo tanto dialogos cotidianos como temas culturales regionales (tradiciones, costumbres, festividades, historia y vida diaria en Surselva). Su relevancia radica en que el romanche es una lengua de muy bajos recursos: el corpus de preentrenamiento continuado empleado ronda los 72 millones de tokens, un orden de magnitud inferior a los corpus de lenguas de altos recursos.

La adaptacion se realizo en dos fases: preentrenamiento continuado (CPT) sobre el corpus romanche y ajuste supervisado (SFT) con datos conversacionales, educativos, de traduccion, de persona y de instrucciones generales. El modelo se publica en Hugging Face bajo licencia "other" y con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 (aproximadamente 12,2 mil millones) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Mistral-Nemo-Instruct-2407, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Romanche sursilvano (codigo `rm`) como idioma objetivo; el modelo base soporta multitud de idiomas, pero la model card solo declara `rm` |
| Licencia | Other (licencia personalizada; no se detalla el texto en la informacion disponible) |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer decoder-only de aproximadamente 12.000 millones de parametros. Sobre esa base se aplico una adaptacion linguistica en dos etapas. La primera, preentrenamiento continuado (CPT), utilizo un corpus romanche de aproximadamente 72 millones de tokens durante 2 epocas, con el objetivo de mejorar la familiaridad con el vocabulario sursilvano, las estructuras gramaticales y sintacticas, las expresiones idiomaticas, las convenciones linguisticas y la terminologia regional y cultural. El checkpoint intermedio de esta etapa se preve publicar por separado en Hugging Face.

La segunda etapa consistio en ajuste supervisado (SFT) durante 2 epocas, con ajuste completo de parametros (no LoRA ni QLoRA). Los datos de SFT combinan conversaciones derivadas de entrevistas de radio de RTR (rtr_profils_01, 02 y 03), datos orientados a traduccion (pledari_translaziuns), dialogos de materiales educativos (dialoges_lehrmittel), dialogos de persona extendidos (persona_dialogues_extended) y conversaciones de OpenAssistant traducidas al sursilvano (oasst_ro_conversations_filtered). Para mitigar el olvido catastrofico, se extrajeron conversaciones en aleman del corpus original de OpenAssistant y se tradujeron automaticamente al sursilvano con ALAS, un sistema de traduccion automatica neuronal desarrollado por la Universidad de Zúrich en colaboracion con Lia Rumantscha. La propia model card advierte de que la eficacia de esta estrategia para mitigar el olvido catastrofico requiere evaluacion empirica adicional.

## Capacidades

- Generacion de texto conversacional en romanche sursilvano, con enfasis en dialogos cotidianos.
- Dialogo multi-turno: el ajuste supervisado incluyo datos conversacionales y de persona para mejorar el comportamiento en conversaciones de varios turnos.
- Seguimiento de instrucciones en sursilvano, entrenado explicitamente en la etapa de SFT.
- Conocimiento general expresado en sursilvano, apoyado en las conversaciones de OpenAssistant traducidas con ALAS.
- Conocimiento de temas regionales y culturales de Surselva: tradiciones, costumbres, celebraciones e historia local.
- Capacidades de traduccion orientadas al sursilvano, gracias al dataset pledari_translaziuns.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional en sursilvano para atencion al publico: el modelo puede mantener dialogos multi-turno en la variante local, adecuado para puntos de informacion turistica o administrativa en la region de Surselva donde el sursilvano es la lengua de uso cotidiano.
- Preservacion y promocion del patrimonio cultural: el modelo esta entrenado con terminologia y temas regionales, por lo que puede responder preguntas sobre tradiciones, festividades e historia local en sursilvano, sirviendo como herramienta divulgativa para instituciones culturales.
- Apoyo a la ensenanza del romanche: al haber sido ajustado con dialogos de materiales educativos (dialoges_lehrmittel), puede emplearse como tutor conversacional o banco de practicas de conversacion para estudiantes de sursilvano.
- Traduccion asistida hacia el sursilvano: el dataset de traduccion (pledari_translaziuns) y el corpus de traduccion automatica con ALAS permiten usar el modelo como apoyo en tareas de traduccion o revision linguistica, siempre con supervision humana dado el caracter de bajos recursos del idioma.
- Generacion de contenido editorial en sursilvano: redaccion de borradores de articulos, comunicados o publicaciones institucionales en la variante sursilvana, con revision posterior por hablantes nativos.
- Investigacion en PLN para lenguas de bajos recursos: el modelo, junto con el checkpoint intermedio de CPT que se preve publicar, constituye una base reproducible para estudiar adaptacion linguistica, olvido catastrofico y tecnicas de SFT completo en lenguas minoritarias.
- Chatbots de servicio publico regional: integrable mediante la API de transformers o text-generation-inference (el modelo declara endpoints_compatible) para desplegar asistentes en administraciones locales que atiendan en sursilvano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 12,2 mil millones de parametros, en precision completa (fp16/bf16) se requieren aproximadamente 24-25 GB de VRAM solo para pesos, mas memoria para el KV cache; en cuantizacion de 8 bits, en torno a 13-14 GB; en cuantizacion de 4 bits, aproximadamente 7-8 GB. Estas cifras son estimaciones basadas en el numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para fp16 completo, GPU de 40-80 GB como A100 40/80 GB, H100 o L40S; para cuantizacion 4/8 bits, GPU consumer de gama alta como RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU consumer: si, en cuantizacion de 4 u 8 bits cabe en RTX 4090/3090; en fp16 no cabe en GPU consumer de 24 GB sin tecnicas de offloading.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (el modelo indica endpoints_compatible); no se documentan en la informacion disponible variantes GGUF para llama.cpp ni Ollama, ni soporte explicito de vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el tamano del repositorio en el Hub es de 196,0 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales; conviene revisar el contenido del repo antes de descargarlo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sursilvan Dialog (FHGR) | 12,2 mil millones | No disponible | Romanche sursilvano | Other | Hugging Face (fhgr/sursilvan_dialog) |
| Mistral-Nemo-Instruct-2407 (modelo base) | 12 mil millones | No disponible en esta ficha | Multilingue (no especializado en romanche) | Apache 2.0 (segun el modelo base; no confirmado en la informacion proporcionada) | Hugging Face (mistralai/Mistral-Nemo-Instruct-2407) |
| Modelos especializados en romanche de otros proyectos | No disponible | No disponible | Romanche (diversas variantes) | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de informacion sobre otros modelos conversacionales especializados en romanche sursilvano. Frente a Mistral-Nemo-Instruct-2407, Sursilvan Dialog anade adaptacion al sursilvano mediante CPT y SFT completo, a costa de una licencia mas restrictiva ("other") y del riesgo documentado de olvido catastrofico en conocimiento general.

## Limitaciones y advertencias

- Riesgo de olvido catastrofico: la model card reconoce explicitamente que el CPT extensivo sobre un corpus estrecho puede degradar conocimiento general, razonamiento y seguimiento de instrucciones del modelo base, y que la eficacia de la mitigacion con datos de OpenAssistant traducidos requiere evaluacion empirica adicional.
- Corpus de entrenamiento limitado: aproximadamente 72 millones de tokens de CPT, muy inferior a los corpus de lenguas de altos recursos, lo que puede traducirse en menor cobertura linguistica y factual.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en temas regionales o culturales donde los datos de entrenamiento son escasos; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto efectiva no se documenta; el modelo esta declarado unicamente para `rm`, y su comportamiento fuera del sursilvano (u otras variantes del romanche) no esta evaluado.
- Restricciones de licencia: la licencia es "other" y no se detalla su texto en la informacion disponible; es imprescindible revisar los terminos completos antes de cualquier uso comercial.
- Calidad de los datos traducidos: parte del SFT depende de traduccion automatica (ALAS) de conversaciones en aleman, lo que puede introducir artefactos de traduccion en las respuestas.
- Caveat de despliegue: el repo ocupa 196,0 GB, por lo que conviene inspeccionar los archivos antes de descargar; no se documentan cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/fhgr/sursilvan_dialog
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Dataset fhgr/PROFILS: https://huggingface.co/datasets/fhgr/PROFILS
- Dataset fhgr/oasst_ro: https://huggingface.co/datasets/fhgr/oasst_ro
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
