# Mohammed654/adaption_indic_agent_shield

## Resumen

adaption_indic_agent_shield es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base Qwen/Qwen3.5-2B, un transformer denso de 2.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. El adaptador ha sido entrenado por el usuario Mohammed654 mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, y su nombre sugiere un ajuste orientado a tareas de agente en dominios indicos, aunque la model card no documenta explicitamente el objetivo funcional mas alla de la distribucion de datos de entrenamiento.

El modelo resuelve el problema de especializar un LLM pequeno y generico en un conjunto acotado de dominios (con fuerte peso en tecnologia, un 70% del dataset) sin necesidad de reentrenar el modelo completo. Al ser un adaptador PEFT, se distribuye como un artefacto de 0,2 GB que se puede fusionar con el modelo base para obtener un unico checkpoint de inferencia, lo que reduce costes de almacenamiento y permite reutilizar la infraestructura de despliegue del base.

Su relevancia practica es limitada pero ilustrativa: es un ejemplo de flujo de trabajo de fine-tuning automatico (AutoScientist) sobre modelos pequenos, con hiperparametros documentados y una evaluacion minima. No obstante, la ausencia de benchmarks estandar, la licencia "other" sin detallar y las cero descargas publicas hacen que deba tratarse como un experimento reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-2B) + adaptador LoRA |
| Parametros totales | 2B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-2B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | Ingles (en), telugu (te), frances (fr) |
| Licencia | other (sin detalle de terminos en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer decoder-only denso de 2.000 millones de parametros. El entrenamiento emplea LoRA con rango r=48, alpha=96, dropout=0,05 y modulos entrenables en las proyecciones de atencion y MLP (k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), lo que cubre tanto la atencion como las capas feed-forward. Se usan 6 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y max_grad_norm 1. El formato de datos es de chat y no se entrena sobre las entradas (train_on_inputs=false), es decir, la perdida se calcula solo sobre las respuestas.

El dataset de entrenamiento consta de 1.340 filas con una distribucion de dominios muy sesgada hacia tecnologia (70%), seguida de codigo (6%), gobernanza (6%), corporativo-negocio (6%), medicina (3%), finanzas personales (3%), arquitectura-diseno (2%), escritura-edicion-comunicacion (2%) y educacion academica (1%). No se documenta el numero de tokens, la procedencia de los datos ni si hubo etapas de RLHF o DPO; el pipeline es exclusivamente SFT. La innovacion tecnica destacable es el uso de AutoScientist de Adaption Labs para automatizar la configuracion del entrenamiento y la evaluacion (5 evaluaciones intermedias), aunque no se detalla el algoritmo interno de busqueda de hiperparametros.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno en formato chat (heredadas del base Qwen3.5-2B).
- Razonamiento y codigo: el base es competente en tareas de programacion; el adaptador refuerza el dominio tecnologico y de codigo segun la distribucion de datos.
- Soporte multilingue limitado a ingles, telugu y frances segun la model card; no se garantiza cobertura de otros idiomas.
- Especializacion en dominios de gobernanza, negocio corporativo, medicina, finanzas personales y educacion, aunque con muy pocas muestras por dominio (1-6% del dataset).
- Tool calling / function calling: no documentado en la model card; depende de las capacidades del base, no confirmadas para este adaptador.
- Soporte de agentes y razonamiento multi-step: no documentado; el nombre del adaptador sugiere intencion de uso agentico, pero no hay evidencia en la ficha.
- Modo thinking, vision o audio: no disponible.
- Capacidad de fusion con el base (merge_and_unload) para inferencia sin overhead de PEFT.

## Casos de uso

- Prototipado rapido de asistentes tecnicos en telugu: al incluir telugu entre los idiomas declarados y reforzar el dominio tecnologico, el adaptador puede servir para generar respuestas tecnicas basicas en ese idioma, aunque la cobertura real es incierta por el tamano del dataset.
- Fine-tuning reproducible como referencia: el flujo completo (LoRA r=48, 6 epocas, scheduler coseno) esta documentado con hiperparametros exactos, lo que permite replicar el experimento sobre Qwen3.5-2B con el mismo dataset o uno similar.
- Generacion de codigo en pipelines ligeros: con el 6% de datos de codigo y el base Qwen3.5-2B, puede integrarse en tareas de autocompletado o generacion de snippets en entornos con recursos limitados (2B parametros).
- Clasificacion y resumen de documentacion tecnica: el peso del dominio tecnologia (70%) lo hace adecuado para tareas de extraccion y sintesis de contenido tecnico en ingles.
- Asistencia en gobernanza y cumplimiento normativo: con un 6% de datos de gobernanza, puede usarse como borrador de respuestas en cuestionarios de compliance, siempre con revision humana.
- Experimentacion academica sobre PEFT: util como caso de estudio de adaptadores LoRA de bajo coste (0,2 GB) para investigadores que comparan estrategias de fine-tuning automatico frente a manual.
- Despliegue en consumer GPU: al fusionarse con el base, un modelo de 2B cabe en GPUs de consumo (por ejemplo, RTX 3060/4060 con cuantizacion), lo que permite probar el adaptador en local.

## Benchmarks y rendimiento

La model card solo reporta una metrica de win rate frente al modelo base en el dominio technology:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 42% |

Un win rate del 42% indica que el adaptador pierde frente al base en ese dominio en la mayoria de comparaciones, lo que sugiere que el fine-tuning no mejora al modelo original en su dominio principal y podria degradarlo ligeramente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB; con cuantizacion a 8 bits, unos 2,5-3 GB; a 4 bits, unos 1,5-2 GB. El adaptador anadido es marginal (0,2 GB en disco, parametros LoRA de bajo rango).
- GPUs recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16; A100/H100 no son necesarias para un modelo de este tamano, pero aceleran el throughput en lote.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) y superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers + peft (fusion con merge_and_unload), llama.cpp/Ollama tras convertir el modelo fusionado a GGUF, vLLM y TGI tras fusionar el adaptador y exportar el checkpoint completo. El adaptador por si solo no es compatible directamente con servidores que no soporten PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_indic_agent_shield | 2B (base) + LoRA | No disponible | other | Hugging Face (0 descargas) | Adaptador SFT especializado, evaluacion minima |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible en la ficha | Segun Qwen (no detallada aqui) | Hugging Face | Modelo original sin especializar; el adaptador rinde por debajo en technology (42% win rate) |
| Adaptadores LoRA genericos sobre modelos 2B | 2B (base) | Variable | Variable | Hugging Face | Categoria comparable; el valor diferencial de este adaptador no esta demostrado con benchmarks |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Win rate del 42% frente al base en technology: el adaptador no supera al modelo original en su dominio principal, lo que indica riesgo de degradacion.
- Dataset muy pequeno (1.340 filas) y desequilibrado (70% tecnologia), con dominios representados por muy pocas muestras (1-3%), lo que limita la generalizacion.
- Sesgos conocidos: no documentados, pero la sobrerrepresentacion de tecnologia y la escasez de datos medicos o financieros pueden producir respuestas poco fiables en esos dominios.
- Riesgo de alucinacion: inherente a un modelo de 2B; no se reportan evaluaciones de factualidad.
- Limitaciones de idioma: solo se declaran en, te y fr; el soporte real de telugu no esta validado con metricas.
- Licencia "other" sin terminos detallados: no se puede confirmar el uso comercial; es necesario contactar con el autor o revisar el repo antes de usarlo en produccion.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- El adaptador requiere fusionarse con el base para despliegues estandar; sin fusion, depende de soporte PEFT en el servidor de inferencia.
- No se documenta tool calling, agentes ni modo thinking, pese al nombre "agent" del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohammed654/adaption_indic_agent_shield
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption Labs (AutoScientist): https://adaptionlabs.ai
