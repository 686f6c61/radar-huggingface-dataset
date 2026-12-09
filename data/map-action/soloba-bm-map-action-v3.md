# Map-Action/soloba-bm-map-action-v3

## Resumen

Soloba Bambara ASR Map Action v3 es un modelo de reconocimiento automatico del habla (ASR) especializado en bambara, la lengua franca de Mali. Lo desarrolla Map Action, una organizacion que lo ha afinado para que la ciudadania pueda reportar por voz problemas medioambientales y de saneamiento. Se trata de un fine-tune del modelo base RobotsMali/soloba-ctc-0.6b-v3, una arquitectura FastConformer CTC de 0,6 mil millones de parametros entrenada originalmente por RobotsMali, a quien el autor atribuye todo el credito del modelo base.

El modelo resuelve un problema muy concreto: la transcripcion de reportes ciudadanos en bambara urbano sobre incidencias de agua, residuos y saneamiento, un dominio con vocabulario propio que los modelos ASR genericos cubren mal. La adaptacion se hizo con solo 102 grabaciones corregidas manualmente, reutilizando corpus abiertos de RobotsMali y una muestra de habla general para evitar el olvido catastrofico.

Es relevante ahora porque demuestra que con un presupuesto minimo (32 minutos de entrenamiento en una unica GPU A40) se puede mejorar sustancialmente un ASR de bajo recurso en un dominio de alto impacto social. El modelo se distribuye bajo licencia CC-BY-4.0 en formato NeMo (.nemo) y ocupa 2,4 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer CTC (NeMo) |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bambara (bm) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo); requiere nemo_toolkit[asr]==2.5.0 para su carga |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura FastConformer CTC del base RobotsMali/soloba-ctc-0.6b-v3: un codificador convolucional-aumentado tipo Conformer con salida CTC, sin decodificador autorregresivo. El fine-tune se ejecuto durante 2.600 pasos con batch de 16, optimizador AdamW, learning rate 5e-5 con decaimiento coseno, sobre una unica GPU A40 y en 32 minutos.

Los datos de entrenamiento combinan tres fuentes: 102 grabaciones de Map Action con transcripciones corregidas por humanos (ponderadas x8), 4.154 clips de dominio filtrados de corpus abiertos de RobotsMali (publicados en el dataset Map-Action/bambara-asr-environnement) y 1.300 clips generales de RobotsMali/afvoices para mitigar el olvido. Las frases de test reservadas nunca se usaron en entrenamiento. No se documenta uso de RLHF ni DPO; el ajuste es puramente supervisado con CTC.

## Capacidades

- Reconocimiento automatico del habla en bambara a partir de audio mono a 16 kHz.
- Transcripcion orientada a dominios de medio ambiente y saneamiento: agua, residuos, infraestructuras.
- Mejora medible frente al modelo base tanto en el dominio especifico como en bambara general.
- Salida de texto plano sin puntuacion ni normalizacion de mayusculas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio generativo ni traduccion.
- Capacidad multilingue limitada al bambara, con presencia frecuente de prestamos del frances en el habla real (code-switching) que el modelo transcribe de forma fonetica.

## Casos de uso

- Canal ciudadano de reporte de incidencias: el modelo transcribe mensajes de voz de vecinos sobre fugas de agua, basura acumulada o saneamiento deficiente, y el texto se enruta a un sistema de ticketing. Es adecuado porque el fine-tune esta entrenado exactamente con ese vocabulario y ese tipo de grabaciones.
- Atencion telefonica en zonas con baja alfabetizacion: permite a personas que no escriben comodamente en bambara enviar reportes hablados que se convierten en texto estructurado para operadores humanos.
- Triaje automatico de quejas ambientales: la transcripcion alimenta un clasificador posterior que prioriza incidencias por gravedad; el ASR actua como primer eslabon del pipeline.
- Investigacion sociolinguistica y monitorizacion: transcripcion de encuestas de campo en bambara para analisis agregado de problemáticas ambientales.
- Prototipado de asistentes de voz para ONG: integracion en aplicaciones moviles de bajo ancho de banda que envian audio y reciben texto.
- Evaluacion comparativa de ASR de bajo recurso: sirve como referencia reproducible (se conservan las versiones v1 y v2) para medir el efecto de un fine-tune pequeno en un dominio acotado.

## Benchmarks y rendimiento

Word error rate (WER) y character error rate (CER), con texto en minusculas y sin puntuacion. Menor es mejor. Los mismos clips se evaluaron antes y despues del fine-tune.

| Conjunto de test | Clips | Modelo base | Este modelo |
|---|---|---|---|
| Reportes de voz de Map Action (frases reservadas) | 16 | 41,1 % | 33,8 % |
| Bambara general (RobotsMali/afvoices, reservado) | 200 | 33,5 % | 27,9 % |
| Clips de dominio del test de RobotsMali/bam-asr-early | 48 | 57,8 % | 54,7 % |

CER en los reportes de Map Action: 16,8 % -> 14,6 %.

## Requisitos de hardware

- El modelo base tiene 0,6 B de parametros; la inferencia en fp32 requiere del orden de 2,4 GB de VRAM solo para pesos, mas memoria para activaciones y decodificacion CTC.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en la practica; el entrenamiento se hizo en una A40 (48 GB) por comodidad, no por necesidad.
- Cabe en GPU de consumo: RTX 3060/4060 (8-12 GB), RTX 4070, RTX 4090, entre otras.
- Despliegue mediante NeMo (nemo_toolkit[asr]==2.5.0) cargando el fichero .nemo; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo ASR y no un LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo duro 32 minutos en una A40.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Contexto | Rendimiento |
|---|---|---|---|---|---|
| Map-Action/soloba-bm-map-action-v3 | 0,6 B | bambara | CC-BY-4.0 | no disponible | WER 27,9 % general; 33,8 % dominio |
| RobotsMali/soloba-ctc-0.6b-v3 (base) | 0,6 B | bambara | CC-BY-4.0 | no disponible | WER 33,5 % general; 41,1 % dominio |
| Otros ASR multilingues (p. ej. Whisper) | no disponible | multilingue | variable | no disponible | no disponible para bambara en la informacion proporcionada |

La comparacion directa mas fiable es contra su propio modelo base, del que mejora entre 3 y 7 puntos de WER segun el conjunto. No se dispone de datos de benchmarks frente a alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo hablante: las grabaciones de Map Action usadas en entrenamiento y en el primer test provienen de un unico hombre; parte de la mejora refleja adaptacion a su voz y se espera peor rendimiento con otras voces.
- Code-switching: el bambara urbano mezcla frances; las referencias escriben las palabras francesas con su ortografia original ("carburant", "forage") y el modelo las transcribe a menudo de forma fonetica, lo que infla el WER aunque el contenido se entienda (de ahi que el CER sea mucho menor).
- El objetivo de 30 % de WER se cumple en bambara general, pero aun no en los reportes de voz.
- Las transcripciones deben presentarse como generadas por maquina y acompanadas del audio original.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar a Map Action y a RobotsMali como autores del modelo base.
- Riesgo de alucinacion en ASR: en audio ruidoso o fuera de dominio puede generar texto plausible pero incorrecto; conviene validacion humana en flujos criticos.
- El repositorio tiene solo 37 descargas y no consta validacion externa; tratar como modelo experimental de nicho.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Map-Action/soloba-bm-map-action-v3
- Modelo base: https://huggingface.co/RobotsMali/soloba-ctc-0.6b-v3
- Dataset de dominio: Map-Action/bambara-asr-environnement (referenciado en la model card)
- Corpus general: RobotsMali/afvoices (referenciado en la model card)
- Corpus de dominio de origen: RobotsMali/bam-asr-early (referenciado en la model card)
- Web de Map Action: https://www.map-action.com
