# aliRafik/Qwen2.5_Coder_14B_Instruct_FineTome_100k

## Resumen

`aliRafik/Qwen2.5_Coder_14B_Instruct_FineTome_100k` es un adaptador LoRA (formato PEFT) publicado por el usuario aliRafik sobre el modelo base `unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit`, una versión cuantizada en 4 bits NF4 del Qwen2.5-Coder-14B-Instruct de Alibaba. El adaptador se ha entrenado con SFT (Supervised Fine-Tuning) sobre el dataset `mlabonne/FineTome-100k` con el objetivo declarado de mejorar las capacidades generales de seguimiento de instrucciones sin perder las habilidades de generación de código del modelo base.

Se trata de un experimento de fine-tuning ligero: LoRA con rango 16 y alpha 16 aplicado a los módulos de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), entrenado en una GPU NVIDIA T4 con 15 GB de VRAM en Google Colab. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

Su relevancia es limitada: se trata de un artefacto experimental sin descargas ni valoraciones, con una evaluación manual sobre 50 prompts y un aviso explícito del autor de que los resultados se obtuvieron con temperatura 1,5 como prueba de estrés, por lo que no deben interpretarse como rendimiento óptimo ni como comparativa válida frente a otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, Qwen2.5-Coder) |
| Parametros totales | Aproximadamente 14,8B (modelo base); el adaptador LoRA es de tamano reducido (repo de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (configuracion del modelo base) |
| Tipos de cuantizacion | Base en 4-bit NF4 con double quantization; entrenamiento en 4-bit base + LoRA en FP16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT (adaptador LoRA), safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen2, en su variante Qwen2.5-Coder-14B-Instruct, con aproximadamente 14,8B de parametros y una ventana de contexto de hasta 32.768 tokens. El adaptador LoRA se aplica sobre la version cuantizada en 4 bits NF4 de Unsloth (`unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit`), con double quantization activada. El fine-tuning se realizo con LoRA de rango 16 y alpha 16 sobre las proyecciones de atencion y MLP, usando Unsloth como framework de entrenamiento y `SFTTrainer` de Hugging Face TRL. El entrenamiento se ejecuto en una NVIDIA T4 con 15 GB de VRAM en Google Colab.

El dataset utilizado es `mlabonne/FineTome-100k`, un conjunto curado de instrucciones con ejemplos de multiples fuentes y categorias de tarea. Segun el autor, la distribucion mas amplia de este dataset permite experimentar con mejoras de seguimiento de instrucciones de proposito general en lugar de especializarse exclusivamente en programacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, las epocas, la tasa de aprendizaje ni si hubo fases de RLHF o DPO; el procedimiento descrito es exclusivamente SFT.

## Capacidades

- Generacion de texto y respuesta a preguntas de conocimiento general (el autor reporta aciertos en capitales, monumentos, hechos historicos y ciencia basica).
- Generacion de codigo y tareas de programacion heredadas del modelo base Qwen2.5-Coder-14B-Instruct.
- Seguimiento de instrucciones estructuradas y comportamiento de asistente general.
- Tareas descriptivas y explicativas.
- Conversacion multi-turno (tag `conversational` en los metadatos del repositorio).
- Capacidades multilingues: la model card declara unicamente ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de programacion en entornos de desarrollo: el modelo hereda las capacidades de generacion de codigo de Qwen2.5-Coder-14B-Instruct y puede integrarse como backend de autocompletado o generacion de funciones en editores e IDE mediante el adaptador cargado sobre el modelo base cuantizado.
- Respuesta a preguntas tecnicas y de conocimiento general: el adaptador se entreno sobre FineTome-100k para reforzar el seguimiento de instrucciones, por lo que es adecuado para tareas de pregunta-respuesta y explicaciones tecnicas en ingles.
- Experimentacion academica con LoRA: el repositorio sirve como referencia reproducible de un pipeline Unsloth + TRL SFTTrainer sobre un modelo cuantizado en 4 bits, util para investigadores que quieran replicar el flujo en hardware consumer.
- Generacion de documentacion tecnica: el modelo puede redactar descripciones y explicaciones de codigo o conceptos, una de las categorias que el autor declara haber reforzado.
- Prototipado de asistentes conversacionales en ingles: con 32.768 tokens de contexto, el modelo base permite mantener conversaciones largas con historial extenso, aunque el adaptador no ha sido evaluado especificamente en escenarios multi-turno.
- Evaluacion comparativa de adaptadores: dado que el autor documenta una rubrica de evaluacion manual con categorias (correct, mostly correct, partially wrong, wrong, hallucinated), el artefacto puede usarse como caso de estudio metodologico para disenar evaluaciones de adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta una evaluacion manual propia sobre 50 prompts (40 de conocimiento general y 10 de programacion), con temperatura 1,5, min_p 0,1 y entre 512 y 1024 tokens nuevos, que el propio autor califica como prueba de estres de alta temperatura y no como rendimiento optimo.

| Suite | Resultado | Numero | Porcentaje |
|---|---|---|---|
| Conocimiento general (40 prompts) | Correct | 20 | 50,0% |
| Conocimiento general (40 prompts) | Mostly correct | 9 | 22,5% |
| Conocimiento general (40 prompts) | Partially wrong | 6 | 15,0% |
| Conocimiento general (40 prompts) | Wrong | 3 | 7,5% |
| Conocimiento general (40 prompts) | Hallucinated | 2 | 5,0% |
| Conocimiento general (40 prompts) | Aceptables (correct + mostly correct) | 29 | 72,5% |

Los resultados de la suite de programacion (10 prompts) no aparecen completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4-bit NF4 ocupa aproximadamente 8-9 GB de pesos; con overhead de activaciones y contexto, se estiman entre 10 y 12 GB para contexto moderado y hasta 15-16 GB para contexto largo de 32.768 tokens.
- El entrenamiento del adaptador se realizo en una NVIDIA T4 con 15 GB de VRAM, lo que confirma que el flujo Unsloth cabe en hardware de gama media.
- GPU recomendadas: NVIDIA T4 (16 GB), RTX 3090/4090 (24 GB) para inferencia comoda con contexto largo; A100 o H100 para despliegue en produccion o fine-tuning adicional a mayor escala.
- Cabe en GPU consumer: si, en tarjetas con al menos 12-16 GB de VRAM (RTX 3060 12 GB en el limite, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto al modelo base mediante `transformers` con `peft`. Para despliegue en produccion se puede fusionar el adaptador con el modelo base y servir con vLLM o TGI; para entornos locales, convertir a GGUF y usar llama.cpp u Ollama, aunque la informacion disponible no documenta conversiones publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| aliRafik/Qwen2.5_Coder_14B_Instruct_FineTome_100k | ~14,8B (base) + LoRA | 32.768 | Apache 2.0 | Adaptador PEFT en HF | Experimental, 0 descargas, evaluacion manual |
| Qwen2.5-Coder-14B-Instruct | ~14,8B | 32.768 | Apache 2.0 | Modelo completo en HF | Modelo base oficial de Alibaba, ampliamente evaluado |
| unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit | ~14,8B | 32.768 | Apache 2.0 | Modelo cuantizado en HF | Version 4-bit del base, usada como punto de partida |
| Qwen2.5-14B-Instruct | ~14,8B | 32.768 | Apache 2.0 | Modelo completo en HF | Variante generalista, sin especializacion en codigo |

El adaptador no aporta datos de rendimiento comparables frente a estos modelos; la unica diferencia documentada es el fine-tuning con FineTome-100k y la evaluacion manual del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre un dataset curado en ingles, es previsible un sesgo hacia el ingles y hacia el dominio del dataset.
- Riesgo de alucinacion: el autor reporta explicitamente un 5,0% de respuestas alucinadas en la suite de conocimiento general, incluyendo la invencion de un inexistente "Millennium Tower in Paris". Este dato se obtuvo con temperatura 1,5, por lo que el riesgo en configuraciones de temperatura baja no esta cuantificado.
- Errores factuales documentados: confundio el simbolo quimico del oro (`Fe` en lugar de `Au`), reporto 28 estados miembros de la UE en lugar de 27 y cometio imprecisiones historicas.
- Limitaciones de idioma: la model card declara unicamente ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base y de su licencia; el usuario debe verificar el cumplimiento de ambas.
- Caveat de produccion: es un artefacto experimental con 0 descargas y 0 valoraciones, sin benchmarks estandar ni evaluacion en tareas de codigo publicada en detalle. No se recomienda su uso en produccion sin una evaluacion propia.
- Al ser un adaptador PEFT, requiere cargar el modelo base `unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit`; no es un modelo autonomo.
- La evaluacion se realizo con temperatura 1,5 y solo 50 prompts, lo que limita la validez estadistica de las conclusiones.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/aliRafik/Qwen2.5_Coder_14B_Instruct_FineTome_100k
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen2.5-Coder-14B-Instruct-bnb-4bit
- Dataset FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
