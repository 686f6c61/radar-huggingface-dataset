# baranyalcin/Slate-Base-v0.1-LoRA

## Resumen

Slate-Base-v0.1-LoRA es un adaptador LoRA publicado por el desarrollador independiente baranyalcin sobre el modelo base Qwen2.5-1.5B de Alibaba Cloud. Su proposito es la extraccion de informacion guiada por esquema (schema-guided information extraction), es decir, convertir texto libre en salidas estructuradas que cumplen un esquema JSON predefinido. El adaptador forma parte del proyecto Slate-Base-v0.1, cuya model card principal documenta los formatos de prompt y salida, la evaluacion y el alcance del modelo.

El repositorio contiene unicamente los pesos del adaptador (148 MB, rank 32), no el modelo fusionado. El autor indica explicitamente que para ejecutar extracciones debe usarse el repositorio Slate-Base-v0.1 (modelo fusionado en fp16) o su build GGUF para CPU; este repositorio sirve para reentrenamiento o fusion posterior. No tiene evaluacion propia: los resultados son los del modelo fusionado.

Por su tamano (1.5B parametros base, 36.9M parametros entrenables en el adaptador) y su enfoque especializado, es relevante para despliegues ligeros de extraccion estructurada en entornos con recursos limitados, aunque su adopcion actual es practicamente nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptador LoRA |
| Parametros totales | 1.5B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible para el adaptador; existe build GGUF del modelo fusionado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible para el modelo fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B, un transformer decoder-only. La configuracion LoRA es rank 32, alpha 64 y dropout 0.05, con modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, lo que cubre atencion y MLP. El adaptador entrena 36.9M parametros y ocupa 148 MB. Al fusionarse con el modelo base se obtienen los pesos que publica Slate-Base-v0.1, almacenados en fp16.

Segun la model card, el entrenamiento uso documentos generados programaticamente y ejemplos derivados de SQuAD 2.0 (CC BY-SA 4.0) y CrossNER (MIT; texto de Wikipedia, CC BY-SA). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la especializacion en salidas estructuradas conformes a esquema JSON, no cambios arquitectonicos sobre el modelo base.

## Capacidades

- Extraccion de informacion guiada por esquema: convierte texto en salidas JSON que respetan un esquema predefinido.
- Generacion de salida estructurada (structured output) y JSON schema.
- Especializacion en ingles; no se documentan capacidades multilingues.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Al estar basado en Qwen2.5-1.5B, conserva las capacidades generales de generacion de texto del modelo base, aunque el adaptador esta orientado a extraccion.

## Casos de uso

- Extraccion de entidades y campos desde documentos: dado un esquema JSON (por ejemplo, nombre, fecha, importe), el modelo rellena los campos a partir de texto libre; su tamano de 1.5B permite ejecutarlo en CPU con el build GGUF.
- Procesamiento de formularios y correos: convertir cuerpos de correo no estructurados en registros JSON validables contra un esquema, util en pipelines de back office.
- Enriquecimiento de datasets: extraer campos estructurados de grandes volumenes de texto (noticias, articulos) para construir tablas o bases de datos.
- Preprocesado para RAG o analitica: normalizar texto libre a JSON antes de indexarlo o consultarlo, reduciendo logica de parseo ad hoc.
- Ajuste fino adicional: al ser un adaptador LoRA, sirve como punto de partida para especializar aun mas el modelo en un dominio concreto sin reentrenar el modelo base completo.
- Despliegue en entornos con recursos limitados: el modelo fusionado en 1.5B y su version GGUF permiten inferencia local en maquinas sin GPU dedicada, adecuado para prototipos o procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador no tiene evaluacion separada y remite a los resultados del modelo fusionado documentados en el repositorio Slate-Base-v0.1, que no se incluyen aqui.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo base (1.5B), la inferencia en fp16 requiere aproximadamente 3 GB de pesos, y en cuantizacion de 4 bits alrededor de 1 GB, aunque estas cifras son estimaciones a partir del tamano y no datos publicados.
- GPU recomendadas: no especificadas; por tamano, cualquier GPU consumer con 4-8 GB de VRAM seria suficiente para el modelo fusionado.
- Cabe en GPU consumer: si, segun el tamano del modelo base; no confirmado por el autor.
- Opciones de despliegue: el adaptador se carga con PEFT (AutoPeftModelForCausalLM) y se fusiona con merge_and_unload; para inferencia se recomienda el modelo fusionado o su build GGUF (compatible con llama.cpp y similares). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slate-Base-v0.1-LoRA | 1.5B (base) | no disponible | Extraccion guiada por esquema (LoRA) | Apache 2.0 | HF, 0 descargas |
| Qwen2.5-1.5B (base) | 1.5B | no disponible en esta ficha | Generacion general | Apache 2.0 | HF, ampliamente usado |
| Alternativas especializadas en extraccion | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas especializadas; la comparativa se limita a la relacion con su modelo base.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; no es ejecutable por si mismo para extracciones sin fusionarlo o sin usar el modelo fusionado/GGUF.
- Sin evaluacion propia: el rendimiento depende del modelo fusionado y no se aportan metricas en este repositorio.
- Solo ingles documentado; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar valores no presentes en el texto de entrada; conviene validar la salida contra el esquema.
- No se documentan sesgos; al derivar de Qwen2.5-1.5B y de SQuAD 2.0 y CrossNER, puede heredar sesgos de esas fuentes.
- Adopcion practicamente nula (0 descargas, 0 likes): sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion del modelo base (Alibaba Cloud) y de los datasets (SQuAD 2.0 CC BY-SA 4.0, CrossNER MIT, texto de Wikipedia CC BY-SA).
- No se documentan limitaciones de contexto especificas del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/baranyalcin/Slate-Base-v0.1-LoRA
- Modelo fusionado Slate-Base-v0.1: https://huggingface.co/baranyalcin/Slate-Base-v0.1
- Build GGUF: https://huggingface.co/baranyalcin/Slate-Base-v0.1-GGUF
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
