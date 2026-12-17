# KothaVennela/adaption_hospitality_review_triage

## Resumen

`KothaVennela/adaption_hospitality_review_triage` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`. Lo publica el usuario KothaVennela y ha sido generado con la plataforma AutoScientist de Adaption Labs, orientada a producir adaptadores especializados a partir de conjuntos de datos pequenos y de dominio concreto. El adaptador no es un modelo autonomo: requiere cargar el modelo base Mixtral 8x7B Instruct y aplicar los pesos LoRA encima.

El proposito declarado es el triaje de resenas del sector hostelero (hospitality review triage), con un dataset de 792 filas repartido entre los dominios travel (51%) y corporate-business (49%). El entrenamiento emplea BF16 en precision mixta con pesos maestros FP32, y el adaptador se guarda en FP32 sin cuantizar. El repo ocupa 0,2 GB, coherente con un adaptador LoRA de rango 64 sobre un modelo de 46,7B parametros.

Su relevancia es limitada pero ilustrativa: muestra el flujo tipico de adaptacion de bajo coste sobre un MoE grande para una tarea de clasificacion/generacion muy acotada, con hiperparametros y evaluacion publicados de forma transparente. No obstante, la evaluacion reportada es minima (una unica tasa de win rate del 12% en el dominio travel) y no hay datos de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Mixtral 8x7B Instruct |
| Parametros totales | 46,7B (modelo base); adaptador LoRA de rango 64, tamano no disponible |
| Parametros activos | 12,9B aproximados en el modelo base (8 expertos, 2 activos por token); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | adaptador guardado en FP32; entrenado en BF16 mixto; cuantizacion del base no especificada |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer de mezcla de expertos (MoE) con 8 expertos y 2 activos por token, disenado por Mistral AI. El adaptador LoRA se entrena solo en los modulos de atencion `k_proj, o_proj, q_proj, v_proj`, con rango 64, alpha 128 y dropout 0,05. El entrenamiento es SFT en formato chat, con 4 epocas, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,07, weight decay 0,01, max grad norm 1 y batch size "max". Se realizan 5 evaluaciones intermedias (`n_evals: 5`) y `train_on_inputs` esta desactivado.

Los datos de entrenamiento son 792 filas adaptadas con distribucion travel (51%) y corporate-business (49%). No se especifica el numero de tokens totales ni la composicion detallada del dataset mas alla de esa division por dominio. No se menciona RLHF, DPO ni tecnicas de alineamiento adicionales: el proceso es exclusivamente SFT sobre el adaptador. La innovacion tecnica principal es el propio pipeline de AutoScientist de Adaption Labs, que automatiza la generacion de adaptadores de dominio a partir de datos pequenos.

## Capacidades

- Generacion de texto y clasificacion/triaje de resenas en el dominio hostelero (travel y corporate-business).
- Hereda las capacidades del modelo base Mixtral-8x7B-Instruct: razonamiento, codigo y matematicas basicas, aunque el adaptador puede degradarlas si el SFT es muy especifico.
- Soporte de conversaciones multi-turno en formato chat (el ejemplo de uso emplea `messages` con roles).
- Capacidad multilingue limitada: el adaptador declara solo `en`; el modelo base soporta varios idiomas, pero el adaptador no esta entrenado para ellos.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Triaje de resenas de viajes: el adaptador clasifica y prioriza resenas del dominio travel (51% del dataset de entrenamiento), por lo que es adecuado para enrutar quejas, detectar sentimiento negativo o asignar resenas a equipos de atencion.
- Triaje de resenas corporativas y de negocios: el 49% del dataset cubre corporate-business, de modo que el adaptador puede usarse para clasificar feedback B2B o resenas de servicios empresariales.
- Moderacion y enrutado en plataformas de reservas: integrar el adaptador en un pipeline que reciba resenas y las etiquete por categoria o urgencia antes de pasarlas a un sistema humano.
- Generacion de respuestas sugeridas a resenas: al estar entrenado con formato chat, puede producir borradores de respuesta contextualizados para el dominio hostelero.
- Analisis de feedback de clientes en encuestas post-estancia: el adaptador puede resumir o clasificar comentarios abiertos en los dominios cubiertos.
- Fine-tuning incremental de dominio: sirve como punto de partida para equipos que quieran adaptar Mixtral a un nicho hostelero concreto con datos propios, aplicando el adaptador como base y anadiendo nuevos LoRA.
- Prototipado rapido de clasificadores de texto en produccion: al ser un adaptador pequeno (0,2 GB), permite desplegar la especializacion sin duplicar el modelo base de 46,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es una tasa de win rate frente al modelo base en el dominio travel:

| Dominio | Win rate vs. modelo base |
|---|---|
| travel | 12% |

No se proporcionan resultados para el dominio corporate-business ni para el conjunto de test out-of-distribution mas alla de mencionar que existe.

## Requisitos de hardware

- VRAM para inferencia: el modelo base Mixtral-8x7B Instruct en BF16 requiere aproximadamente 90-100 GB de VRAM (46,7B parametros x 2 bytes). El adaptador LoRA anade un overhead minimo (0,2 GB en disco).
- Con cuantizacion del base a 4 bits (GPTQ/AWQ/GGUF Q4), la VRAM baja a unos 25-30 GB, lo que permite ejecucion en una unica GPU de 48 GB o en dos de 24 GB.
- GPU recomendadas: A100 80GB o H100 para BF16 completo; A6000, L40S o dos RTX 4090 para cuantizacion 4 bits.
- En consumer GPU: no cabe en una unica RTX 4090 (24 GB) en BF16; con cuantizacion 4 bits puede caber en una RTX 4090 o en dos RTX 3090/4090.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se convierte el base a GGUF y se aplica el adaptador), Ollama (requiere conversion), transformers + PEFT. El ejemplo de la model card usa `PeftModel.from_pretrained(...).merge_and_unload()` para fusionar el adaptador y acelerar la inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KothaVennela/adaption_hospitality_review_triage | LoRA sobre 46,7B MoE | no disponible | win rate 12% vs base en travel | other | Hugging Face (0 descargas) |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B MoE (12,9B activos) | 32K (segun model card oficial) | benchmarks publicados por Mistral | Apache 2.0 (segun model card oficial) | Hugging Face |
| Adaptadores LoRA de dominio equivalentes | variable | heredado del base | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos del adaptador frente a alternativas de la misma tarea (triaje de resenas). La comparacion mas directa es con el modelo base sin adaptar, donde el adaptador reporta un win rate del 12% en travel.

## Limitaciones y advertencias

- Evaluacion muy limitada: solo se reporta win rate en un dominio (travel, 12%), sin metricas absolutas ni resultados en corporate-business.
- Dataset pequeno (792 filas): alto riesgo de sobreajuste y de baja generalizacion fuera de los dominios cubiertos.
- Riesgo de alucinacion heredado del modelo base Mixtral-8x7B Instruct; el SFT no elimina este comportamiento.
- Idioma: el adaptador solo declara ingles (`en`); su rendimiento en castellano no esta garantizado.
- Licencia "other": no se especifican los terminos exactos en la informacion disponible; es necesario revisar el archivo de licencia del repo antes de uso comercial.
- Dependencia del modelo base: no es un modelo autonomo; requiere descargar y cargar Mixtral-8x7B-Instruct-v0.1 (46,7B parametros) para funcionar.
- Sin soporte documentado de tool calling, agentes ni modo thinking; no apto para flujos agenticos sin validacion adicional.
- Repo con 0 descargas y 1 like: no hay evidencia de uso en produccion ni validacion comunitaria.
- El adaptador se guarda en FP32, lo que incrementa ligeramente el tamano frente a un guardado en BF16, aunque sigue siendo pequeno (0,2 GB).

## Enlaces

- Hugging Face: https://huggingface.co/KothaVennela/adaption_hospitality_review_triage
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Plataforma Adaption Labs: https://adaptionlabs.ai
