# kodaduo/Ollma-8B-Instruct-F16-GGUF

## Resumen

Ollma-8B-Instruct-F16-GGUF es la distribucion en precision completa (16 bits, formato GGUF) del modelo kodaduo/Ollma-8B-Instruct, un modelo de lenguaje bilingue uzbeko-ingles de 8.030 millones de parametros desarrollado por kodaduo. Se construye sobre la arquitectura Llama 3.1 8B Instruct y parte del modelo uzlm/alloma-8B-Instruct, afinado con Unsloth para tareas de instruccion conversacional.

El repositorio publica los pesos fusionados sin cuantizar en F16 (aproximadamente 16,1 GB), pensados para inferencia de maxima fidelidad o para recuantizacion local en formatos como Q8_0, Q5_K_M o Q4_K_M. Para despliegue ligero en 4 bits (unos 4,9 GB) el autor remite al repositorio principal kodaduo/Ollma-8B-Instruct.

Su relevancia radica en cubrir una laguna poco atendida: modelos de instruccion de tamano 8B con soporte nativo de uzbeko, un idioma con recursos escasos en modelos abiertos, manteniendo compatibilidad con el ecosistema Llama 3.1 y con Ollama. La licencia es la Meta Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Llama 3.1 8B Instruct |
| Parametros totales | 8.030.269.504 (8,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 (publicado); recuantizable a Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Uzbeko (uz), ingles (en) |
| Licencia | Llama 3.1 Community License (llama3.1) |
| Formato de pesos | GGUF (F16, pesos fusionados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y 8.030 millones de parametros. El modelo parte de uzlm/alloma-8B-Instruct, una variante ya adaptada al uzbeko sobre la base de Llama 3.1, y fue afinado para instrucciones mediante Unsloth, una libreria de entrenamiento eficiente en memoria.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio proceso de afinado con Unsloth. Este repositorio concreto no contiene un nuevo entrenamiento: es una conversion y fusion de los pesos del modelo base a GGUF en precision F16.

## Capacidades

- Generacion de texto conversacional en uzbeko e ingles, con formato de instruccion (instruct).
- Razonamiento y respuesta a preguntas en los dos idiomas soportados.
- Generacion de codigo y matematicas heredadas de la base Llama 3.1 8B Instruct, aunque no se documenta su calidad en uzbeko.
- Soporte multilingue limitado a uzbeko e ingles; no se declaran otros idiomas.
- Compatibilidad con el pipeline de text-generation y con endpoints compatibles (tag endpoints_compatible).
- Ejecucion local sencilla mediante Ollama (ollama run hf.co/kodaduo/Ollma-8B-Instruct-F16-GGUF).
- No se documenta soporte explicito de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en uzbeko: el modelo puede gestionar conversaciones multi-turno en uzbeko e ingles, lo que lo hace adecuado para servicios de soporte dirigidos a usuarios uzbekoparlantes donde los modelos abiertos habituales rinden mal en ese idioma.
- Generacion de contenido localizado: redaccion de textos, descripciones de producto y comunicaciones internas en uzbeko, aprovechando el afinado de instruccion sobre una base ya adaptada al idioma.
- Asistentes conversacionales autoalojados: despliegue con Ollama en infraestructura propia para organizaciones que necesitan un asistente bilingue sin depender de APIs externas.
- Recuantizacion y ajuste de precision: al publicarse en F16, sirve como punto de partida para generar versiones Q8_0, Q5_K_M o Q4_K_M adaptadas a las restricciones de memoria de cada entorno.
- Investigacion en PLN de bajos recursos: base para experimentos de evaluacion y ajuste fino en uzbeko, con pesos abiertos y licencia Llama 3.1.
- Traduccion y reformulacion asistida uz-en: tareas de traduccion o parafraseo entre uzbeko e ingles en flujos de trabajo internos, con la cautela de que no se han publicado benchmarks de traduccion.
- Prototipado de aplicaciones de texto: integracion en pipelines de generacion de texto mediante la libreria gguf y servidores compatibles, gracias a su formato estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 16,1 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM para cargar el modelo completo con margen para el contexto.
- GPU recomendadas para F16: A100 40GB, H100, L40S, RTX A6000 (48 GB) o RTX 4090 (24 GB, con contexto moderado).
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en F16 con contexto limitado; en GPUs de 16 GB o menos no cabe en F16 y requiere recuantizacion (el autor indica unos 4,9 GB en 4 bits en el repositorio principal).
- Opciones de despliegue: Ollama (via hf.co/kodaduo/Ollma-8B-Instruct-F16-GGUF), llama.cpp y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ollma-8B-Instruct-F16-GGUF | 8,03B | No disponible | uz, en | Llama 3.1 Community | GGUF F16 |
| Llama 3.1 8B Instruct | 8,03B | 128K (segun documentacion de Meta) | Multilingue (8 idiomas oficiales, sin uzbeko) | Llama 3.1 Community | safetensors, GGUF |
| kodaduo/Ollma-8B-Instruct (4 bits) | 8,03B | No disponible | uz, en | Llama 3.1 Community | GGUF cuantizado (~4,9 GB) |

El modelo se diferencia de Llama 3.1 8B Instruct original por el soporte afinado de uzbeko, ausente en la lista oficial de idiomas de Meta. Frente a la version cuantizada del mismo autor, este repositorio prioriza fidelidad de inferencia a costa de un tamano de 16,1 GB. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Llama 3.1 y de un corpus en uzbeko, es previsible que herede sesgos de ambas fuentes.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 8B, puede generar contenido incorrecto, especialmente en uzbeko, donde los datos de entrenamiento son mas escasos.
- Limitaciones de contexto e idioma: solo se declaran uzbeko e ingles; el rendimiento en otros idiomas no esta garantizado. La longitud de contexto no se especifica en la ficha, aunque la arquitectura base Llama 3.1 soporta ventanas largas.
- Restricciones de licencia: la Meta Llama 3.1 Community License impone condiciones para uso comercial (incluido un umbral de usuarios mensuales activos y obligaciones de atribucion); es necesario revisar sus terminos antes de un despliegue en produccion.
- Caveat de produccion: el formato F16 exige aproximadamente 16,1 GB solo de pesos, lo que limita su despliegue en hardware de consumo; para produccion en GPUs pequenas conviene recuantizar o usar la version de 4 bits.
- El repositorio tiene un uso muy bajo (331 descargas, 1 like) y no cuenta con evaluaciones independientes publicadas, por lo que su calidad en tareas criticas no esta validada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kodaduo/Ollma-8B-Instruct-F16-GGUF
- Modelo base: https://huggingface.co/kodaduo/Ollma-8B-Instruct
- Modelo de origen citado en la model card: uzlm/alloma-8B-Instruct (sin URL directa en la informacion proporcionada)
- Ejecucion con Ollama: `ollama run hf.co/kodaduo/Ollma-8B-Instruct-F16-GGUF`
