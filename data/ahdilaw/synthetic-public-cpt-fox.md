# ahdilaw/synthetic-public-cpt-fox

## Resumen

synthetic-public-cpt-fox es un adaptador LoRA de continuacion de preentrenamiento (continued pretraining) sobre el modelo base allenai/Olmo-3-1025-7B, desarrollado por Ahmed Wali, Jinting He y George Konidaris en la Universidad de Brown. Forma parte del proyecto de investigacion "The Synthetic Public: Can Language Models Learn to Be Partisans?", cuyo objetivo es estudiar si los modelos de lenguaje pueden aprender opiniones a nivel de poblacion, diferencias partidistas y respuestas ante informacion nueva.

El adaptador se ha entrenado con 23,26 millones de tokens procedentes de 29.062 articulos de Fox News, un corpus de un unico medio con orientacion editorial definida. Es uno de los seis adaptadores LoRA que componen el estudio, cada uno asociado presumiblemente a una fuente o linea editorial distinta. El modelo resultante no busca ser un asistente general, sino un instrumento de simulacion para ciencias sociales computacionales.

La relevancia es metodologica: propone el ajuste por LoRA sobre un modelo base abierto como tecnica para inducir sesgos de opinion medibles y reproducibles. El modelo base es un transformer denso de 7.000 millones de parametros de la familia OLMo de Allen Institute for AI, y el adaptador anade 39.976.960 parametros entrenables con rango LoRA 16. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso allenai/Olmo-3-1025-7B |
| Parametros totales | 7.000 millones (modelo base) mas 39.976.960 parametros entrenables del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |
| Rango LoRA | 16 |
| Checkpoint | fox_cpt_r16 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3-1025-7B, un transformer decoder-only denso de 7.000 millones de parametros. La tecnica de ajuste es LoRA con rango 16, lo que congela los pesos del modelo base e introduce matrices de baja dimension en las capas adaptadas, con un total de 39.976.960 parametros entrenables. El checkpoint publicado se identifica como fox_cpt_r16, lo que sugiere una fase de continued pretraining (CPT) sobre el corpus periodistico en lugar de un ajuste supervisado clasico.

El corpus de entrenamiento consta de 23,26 millones de tokens extraidos de 29.062 articulos de Fox News. No se documentan en la informacion disponible la composicion exacta del dataset, el numero de epocas, la mezcla con datos generales para evitar olvido catastrofico, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la configuracion de entrenamiento (learning rate, batch size, precision). La innovacion metodologica del trabajo no reside en la arquitectura, sino en el uso del CPT con LoRA para inducir una orientacion editorial concreta y medir su efecto sobre las respuestas del modelo en encuestas sinteticas.

## Capacidades

- Generacion de texto en ingles condicionada por el corpus de entrenamiento (articulos de Fox News).
- Simulacion de respuestas de opinion a nivel agregado, orientada a estudios de opinion publica sintetica.
- Modelado de diferencias partidistas: el adaptador forma parte de un conjunto de seis disenos para comparar lineas editoriales.
- Respuesta a informacion nueva dentro del paradigma de encuesta sintetica del estudio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del ingles.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Investigacion en ciencias sociales computacionales: el adaptador permite generar respuestas sinteticas de una poblacion simulada con orientacion conservadora estadounidense, y compararlas con los otros cinco adaptadores del estudio para medir divergencias de opinion.
- Experimentos de opinion publica sintetica: util para replicar encuestas a escala y estudiar como varia la distribucion de respuestas segun la fuente editorial inducida, sin coste de trabajo de campo.
- Estudio de sesgo mediatico: al aislar el efecto de un unico corpus (Fox News) sobre un modelo base identico, permite cuantificar cuanto de la orientacion observada es atribuible a los datos y no a la arquitectura.
- Analisis de respuesta a informacion nueva: el diseno del proyecto evalua como cambian las opiniones simuladas ante hechos nuevos, lo que sirve para estudiar actualizacion de creencias en entornos controlados.
- Docencia y reproducibilidad metodologica: al ser un adaptador LoRA pequeno (0,2 GB) sobre un modelo base abierto, es facil de replicar y auditar en cursos de NLP y metodologia computacional.
- Validacion de pipelines de evaluacion de sesgo: sirve como caso de prueba conocido (sesgo inducido deliberadamente) para calibrar herramientas que detectan orientacion politica en modelos.
- Estudio de olvido catastrofico: comparar el adaptador con el modelo base permite medir cuanto conocimiento general se degrada tras el CPT sobre un corpus especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base completo de 7.000 millones de parametros.
- VRAM estimada para el modelo base en FP16: aproximadamente 14 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 16-20 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB; en 4 bits (GGUF Q4), aproximadamente 4-5 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y RTX 4080 con cuantizacion de 8 o 4 bits; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar previamente el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| synthetic-public-cpt-fox | 7.000 M (base) + 40 M (LoRA) | no disponible | LoRA sobre OLMo-3-7B | no disponible | Hugging Face (ahdilaw) |
| allenai/Olmo-3-1025-7B (modelo base) | 7.000 M | no disponible | Transformer denso | no disponible en esta ficha | Hugging Face (allenai) |
| Otros adaptadores del estudio "The Synthetic Public" | 7.000 M (base) + LoRA | no disponible | LoRA sobre el mismo base | no disponible | Hugging Face (ahdilaw) |

No se dispone de datos de rendimiento comparado con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo es solo para investigacion y que sus respuestas no deben interpretarse como opinion publica representativa ni atribuirse a personas reales.
- Sesgo inducido deliberadamente: el entrenamiento sobre un unico medio (Fox News) produce una orientacion editorial concreta que no refleja la diversidad de la opinion publica real.
- El estudio documenta limitaciones en la prediccion del cambio de opinion, en la prevalencia de comportamientos y en la consistencia a nivel individual.
- Riesgo de alucinacion heredado del modelo base y potencialmente agravado por el CPT sobre un corpus periodistico especializado.
- Idioma limitado al ingles; no se documenta soporte de castellano ni de otras lenguas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Longitud de contexto no documentada; no se recomienda asumir la ventana del modelo base sin verificacion.
- No apto como asistente conversacional general ni para toma de decisiones automatizadas sobre personas.
- El repositorio registra cero descargas en el momento de la consulta, lo que implica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahdilaw/synthetic-public-cpt-fox
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Paper: https://drive.google.com/file/d/1oDy9NuzzE2VIel93X6pz9LSuGzlu7vvQ/view
- Repositorio GitHub: https://github.com/ahdilaw/the-synthetic-public
