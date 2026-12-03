# Hanlard/ProtScribe-RL-Stage2

## Resumen

ProtScribe-RL-Stage2 es el checkpoint final de ProtScribe, una familia de modelos de 9.475 millones de parametros desarrollada por Hanlard que traduce descripciones en lenguaje natural de una funcion proteica deseada a una secuencia de aminoacidos. Se construye sobre el backbone multimodal Qwen/Qwen3.5-9B y se entrena con un curriculum de cuatro etapas: preentrenamiento continuado sobre un corpus anotado automaticamente de unos 60.000 millones de tokens, ajuste supervisado con disenos filtrados por verificador, RL condicionado por recuperacion y, finalmente, RL composicional.

Este checkpoint corresponde a la etapa 2 de RL (prompts composicionales), con 161.000 pasos adicionales de RL desde ProtScribe-RL-Stage1 y liberado en el paso 3.300 de esa ejecucion. La innovacion central es que la distribucion de prompts se genera a partir de los fallos del propio modelo: se recogen los puntos de conocimiento donde la etapa 1 falla y se recombinan en nuevos prompts compuestos, lo que constituye un bucle de automejora acotado.

Es relevante ahora porque alcanza un reward de validacion ProTrek de 29,18, por encima de la referencia de datos de laboratorio (28,44) y de Claude Opus 5 (25,24), lo que lo situa como un modelo de referencia en diseno de proteinas condicionado por funcion. El modelo es de proposito cientifico, no de uso clinico ni de laboratorio humedo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), `Qwen3_5ForConditionalGeneration`; solo se entrena la ruta de lenguaje |
| Parametros totales | 9.475.349.744 (~9,48B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 19,0 GB, 18,9 GB bf16 en disco |

## Arquitectura y entrenamiento

El modelo es un checkpoint completo de vision-lenguaje de Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), aunque solo la ruta de lenguaje se entrena para el diseno de proteinas. Debe cargarse con `AutoModelForImageTextToText` (o con vLLM usando `language_model_only=True`); la clase text-only `AutoModelForCausalLM` no coincide con los prefijos de pesos almacenados. La tarea es de un solo turno de chat: descripcion de funcion a secuencia de aminoacidos en mayusculas.

El entrenamiento sigue cuatro etapas. Primero, preentrenamiento continuado sobre un corpus anotado por maquina de aproximadamente 60.000 millones de tokens. Segundo, ajuste supervisado sobre disenos filtrados por verificador. Tercero, RL condicionado por recuperacion. Cuarto, RL composicional: el agente recoge los puntos de conocimiento donde la etapa 1 falla, los agrupa y recombina los requisitos en nuevos prompts compuestos (por ejemplo, "enzima de clase A" x "plegamiento beta-lamina"), de modo que la distribucion de prompts la produce el propio modelo a partir de sus fallos. Se aplican 161.000 pasos adicionales de RL con la misma recompensa y optimizador que la etapa 1 (tabla 3 del paper); esta version es el paso 3.300 de la ejecucion de etapa 2. La recompensa se basa en ProTrek (0,2918 x 100 = 29,18).

## Capacidades

- Generacion de secuencias de proteinas a partir de descripciones funcionales en vocabulario InterPro / GO.
- Diseno condicionado por familia, dominio, superfamilia o funcion biologica.
- Generacion de pools de candidatos para cribado computacional posterior.
- Razonamiento de un solo turno orientado a la tarea (chat single-turn).
- Salida restringida a secuencias de aminoacidos en mayusculas del alfabeto estandar de 20 aminoacidos.
- Capacidad multimodal heredada del backbone Qwen3.5 (vision-lenguaje), aunque no entrenada para diseno de proteinas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de producto; el bucle de automejora es de entrenamiento, no de inferencia.
- Capacidades multilingues: limitadas a ingles.

## Casos de uso

- Diseno condicionado de proteinas: dado un prompt con vocabulario InterPro/GO (por ejemplo, dominio Kazal, superfamilia NAD(P)-binding), el modelo devuelve una secuencia candidata en un solo turno de chat.
- Generacion de pools de candidatos para cribado: producir diez candidatos por prompt y filtrarlos aguas abajo con ESMFold/AlphaFold, ProTrek o un pipeline de anotacion.
- Filtrado por validez y novedad: usar la salida del modelo como entrada a comprobaciones de alfabeto de 20 aminoacidos, longitud 1-1024 y puntuacion de novedad de secuencia.
- Investigacion en bucles de entrenamiento con verificador: estudiar como la recompensa basada en ProTrek guia la generacion de secuencias cientificas.
- Analisis de curriculum por etapas: comparar los cuatro checkpoints liberados (CPT, SFT, RL-Stage1, RL-Stage2) para inspeccionar el efecto de cada etapa.
- Prototipado de diseno de enzimas y dominios: explorar variantes de plegamiento (por ejemplo, beta-lamina) combinadas con requisitos funcionales en prompts compuestos.
- Evaluacion comparativa de modelos de lenguaje de proteinas: usar el checkpoint como linea base de recompensa funcional frente a modelos generales como Claude Opus 5.

## Benchmarks y rendimiento

Datos de la model card (ProteinArena, 870 prompts, diez candidatos por prompt, temperatura 0,6 / top-p 0,95, `max_tokens=2048`; validez frente al alfabeto de 20 aminoacidos con 1 <= |x| <= 1024; pLDDT de ESMFold; recuperacion InterPro de InterProScan; novedad de secuencia dura):

| Etapa / referencia | ProTrek val reward (x100) | SR / Rep5 / pLDDT / InterPro / Novelty |
|---|---|---|
| Continued pretraining (CPT) | +3,23 a +7,01 sobre base | 93,07 / 0,46 / 78,35 / 69,66 / 27,67 |
| Supervised fine-tuning (SFT) | 14,92 | 100,00 / 0,56 / 77,69 / 78,11 / 29,29 |
| RL stage 1 (retrieval-conditioned) | 23,74 | 99,89 / 0,66 / 71,19 / 68,09 / 34,01 |
| RL stage 2 (compositional) | 29,18 | ~99 validez / pLDDT 75,8 (grupo dificil) |
| Referencia: datos de laboratorio | 28,44 | -- |
| Referencia: Claude Opus 5 (0813) | 25,24 | 79,89 / 1,12 / 76,23 / 75,90 / 34,05 |

En el grupo de prompts dificiles, ProTrek sube de 18,0 a 22,8 de etapa 1 a etapa 2 y el pLDDT medio se recupera de 72,4 a 75,8, con validez de secuencia estable cerca del 99%. La recompensa de validacion de etapa 2 (29,18) supera a la etapa 1 en +5,44, a los datos de laboratorio (28,44) y a Claude Opus 5 (25,24).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en bf16 para los pesos completos (18,9 GB en disco); con cuantizacion de 8 bits o 4 bits el requisito baja, pero no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090) para bf16 con `device_map="auto"` y posible offload.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16 ajustado; en GPUs de 16 GB requeriria cuantizacion u offload.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), vLLM con `language_model_only=True`. No se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ProTrek val reward (x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtScribe-RL-Stage2 | ~9,48B | no disponible | 29,18 | apache-2.0 | Hugging Face |
| ProtScribe-RL-Stage1 | ~9,48B | no disponible | 23,74 | apache-2.0 | Hugging Face |
| ProtScribe-SFT | ~9,48B | no disponible | 14,92 | apache-2.0 | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | 25,24 | propietaria | API (referencia) |
| Datos de laboratorio | -- | -- | 28,44 | -- | referencia |

## Limitaciones y advertencias

- No apto para uso clinico, terapeutico, relevante para bioseguridad ni para laboratorio humedo sin revision independiente.
- No sustituye la caracterizacion experimental; las secuencias generadas requieren validacion aguas abajo.
- Entrenado unicamente en ingles y en el vocabulario InterPro/GO usado en los prompts de entrenamiento; fuera de ese vocabulario el rendimiento puede degradarse.
- Riesgo de alucinacion: puede generar secuencias plausibles pero no funcionales; la validez formal (~99%) no garantiza funcion biologica.
- La clase text-only `AutoModelForCausalLM` no es compatible con los pesos; debe usarse `AutoModelForImageTextToText` o vLLM con `language_model_only=True`.
- El backbone es multimodal, pero la ruta de vision no se entrena para diseno de proteinas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia apache-2.0 permite uso comercial, pero el uso previsto excluye aplicaciones clinicas y de bioseguridad.
- Longitud de contexto y cuantizaciones oficiales no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Coleccion ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design-6b10f41faeef5d8f199d549d
- Checkpoint CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- Checkpoint SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- Checkpoint RL Stage1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v1
- DOI: https://doi.org/10.64898/2026.12.01.770703
