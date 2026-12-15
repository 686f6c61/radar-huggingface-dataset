# mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct

## Resumen

El modelo `mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct` es un adaptador LoRA/PEFT entrenado sobre `meta-llama/Meta-Llama-3-8B-Instruct` mediante Direct Preference Optimization (DPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineacion emocional de respuestas conversacionales. Lo desarrolla el usuario de Hugging Face `mario-rc` como parte del proyecto `aif-emotional-model`, disponible en GitHub.

El adaptador no es un modelo autonomo: se carga sobre el modelo base Llama 3 8B Instruct usando PEFT y anade un ajuste fino de preferencias para que las respuestas del asistente resulten mas empaticas y emocionalmente adecuadas. Se entreno con LLaMA-Factory usando el dataset `mario-rc/aif-emotional-generation`, con la particion `dialogues` para SFT y `aif_annotations` para las preferencias DPO.

Su relevancia radica en que ejemplifica un flujo completo de alineacion emocional con RLAIF sobre un modelo abierto de 8B, reproducible y ligero (el repositorio del adaptador ocupa 0,2 GB), lo que permite experimentar con tecnicas de DPO aplicadas a inteligencia emocional sin reentrenar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA/PEFT |
| Parametros totales | 8B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros con atencion causal estandar. Sobre el se aplica un adaptador LoRA/PEFT entrenado con LLaMA-Factory, lo que mantiene congelados los pesos del modelo base y solo actualiza las matrices de bajo rango del adaptador.

El entrenamiento sigue un pipeline RLAIF en dos fases: primero un ajuste supervisado (SFT) sobre la particion `dialogues` del dataset `mario-rc/aif-emotional-generation`, y despues una alineacion por preferencias con DPO usando la particion `aif_annotations`. La plantilla de prompt empleada es `llama3`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del adaptador (rango LoRA, alpha, learning rate) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con alineacion emocional via DPO.
- Respuestas orientadas a empatia y adecuacion emocional en dialogos multi-turno.
- Hereda las capacidades del modelo base Llama 3 8B Instruct: razonamiento, generacion de codigo, matematicas basicas y seguimiento de instrucciones.
- Soporte de conversaciones multi-turno con la plantilla de prompt `llama3`.
- Capacidad multilingue limitada: la model card declara unicamente ingles (`en`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion en alineacion emocional: el adaptador sirve como punto de partida reproducible para experimentar con DPO y RLAIF aplicados a inteligencia emocional sobre un modelo abierto de 8B.
- Sistemas de acompanamiento conversacional: el ajuste DPO sobre dialogos emocionales lo hace adecuado para prototipos de chat de apoyo o bienestar, donde la adecuacion emocional de la respuesta es el criterio principal.
- Evaluacion comparativa de metodos de alineacion: al existir variantes PPO y DPO del mismo autor sobre el mismo modelo base, permite comparar ambas tecnicas en igualdad de condiciones.
- Generacion de respuestas empaticas en atencion al cliente: puede integrarse en prototipos donde se prioriza el tono emocional de la respuesta sobre la precision tecnica.
- Base para fine-tuning adicional: al ser un adaptador LoRA ligero (0,2 GB), se puede combinar o continuar entrenando con nuevos datos de preferencias sin tocar los pesos base.
- Investigacion academica sobre RLAIF: el pipeline completo (dataset, adaptadores y repositorio GitHub) facilita la replicacion de experimentos de alineacion con feedback de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada (`dpo-meta-llama-3-8b-instruct`) con la lista de resultados vacia (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el adaptador sobre el modelo base Llama 3 8B, se necesitan aproximadamente 16 GB en FP16/BF16; en cuantizacion 4-bit (via bitsandbytes o GGUF) puede bajar a unos 5-6 GB. No se proporcionan cifras oficiales.
- GPU recomendadas: A100 40GB, H100 o RTX 4090 para FP16; RTX 3090/4080 o superiores para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en GPUs con 8-16 GB de VRAM usando cuantizacion 4-bit del modelo base.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el modelo base via Transformers; el modelo base puede servirse con vLLM, TGI o llama.cpp/Ollama (fusionando o cargando el adaptador segun el backend). No se documentan configuraciones especificas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct` | 8B (base) + LoRA | no disponible | DPO / RLAIF | llama3 | Hugging Face (adaptador PEFT) |
| `mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct` | 8B (base) + LoRA | no disponible | PPO / RLAIF | llama3 | Hugging Face (adaptador PEFT) |
| `meta-llama/Meta-Llama-3-8B-Instruct` | 8B | 8K (modelo base) | RLHF (modelo base) | llama3 | Hugging Face |
| `mario-rc/emotional-rlaif-dpo-mistral-7b-instruct-v0.3` | 7B (base) + LoRA | no disponible | DPO / RLAIF | no disponible en la informacion | Hugging Face (adaptador PEFT) |

## Limitaciones y advertencias

- El adaptador solo funciona cargado sobre `meta-llama/Meta-Llama-3-8B-Instruct`; no es un modelo autonomo.
- Idioma limitado al ingles: no se declara soporte multilingue y el ajuste emocional se aplica solo sobre dialogos en ingles.
- Riesgo de alucinacion inherente al modelo base Llama 3 8B, no mitigado por el ajuste DPO.
- No hay benchmarks publicados que cuantifiquen la mejora en alineacion emocional frente al modelo base.
- La licencia `llama3` (Llama 3 Community License) impone restricciones de uso comercial y requiere aceptar los terminos de Meta; conviene revisarla antes de desplegar en produccion.
- El modelo esta orientado a investigacion y experimentacion segun la model card; no se declara validado para produccion.
- No se documentan sesgos especificos, pero el ajuste sobre un dataset de dialogos emocionales puede introducir sesgos propios del dataset.
- El numero de descargas (41) y likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Variante PPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct
