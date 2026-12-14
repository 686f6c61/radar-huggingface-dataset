# mario-rc/emotional-rlaif-ppo-gemma-2-9b-it

## Resumen

`mario-rc/emotional-rlaif-ppo-gemma-2-9b-it` es un adaptador LoRA/PEFT entrenado sobre `google/gemma-2-9b-it` mediante PPO (Proximal Policy Optimization) dentro de un pipeline de RLAIF orientado a la alineacion emocional de respuestas conversacionales. Lo publica el usuario de Hugging Face `mario-rc` como parte de una familia de adaptadores que cubren varios modelos base (Gemma 2, Llama 3, Mistral, GLM-4, Phi-3) y dos metodos de alineacion (PPO y DPO).

El adaptador no es un modelo autonomo: requiere cargar `google/gemma-2-9b-it` y aplicar el delta LoRA con PEFT. Se entreno con LLaMA-Factory usando la plantilla de prompt `gemma`, con datos de dialogo del dataset `mario-rc/aif-emotional-generation` para SFT y PPO, y las preferencias `aif_annotations` para el modelo de recompensa (RM).

Su relevancia es acotada pero clara: sirve como referencia reproducible de como aplicar RLAIF con PPO sobre un modelo instruct de 9B para modular el tono emocional de las respuestas, un caso poco cubierto por adaptadores publicos. El repositorio ocupa 0,4 GB y declara unicamente ingles como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 2) con adaptador LoRA/PEFT |
| Parametros totales | 9B en el modelo base; el adaptador LoRA no declara numero de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base, no declarada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Modelo base | `google/gemma-2-9b-it` |
| Metodo de alineacion | PPO |
| Framework de entrenamiento | LLaMA-Factory |
| Plantilla de prompt | `gemma` |
| Dataset | `mario-rc/aif-emotional-generation` |
| Tamano del repo | 0,4 GB |
| Descargas / likes | 33 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-2-9b-it`, un transformer decoder-only de 9B parametros. La contribucion del autor es exclusivamente el delta LoRA entrenado con PPO, no una arquitectura nueva. El pipeline RLAIF descrito en la model card combina tres piezas: SFT sobre los dialogos de `mario-rc/aif-emotional-generation/dialogues`, entrenamiento de un modelo de recompensa (RM) con las preferencias de `mario-rc/aif-emotional-generation/aif_annotations`, y optimizacion PPO del adaptador contra ese RM.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros de PPO (KL coefficient, learning rate, numero de pasos), rango y alpha del LoRA, ni si hubo etapas adicionales de filtrado o evaluacion. Tampoco se declara ninguna innovacion tecnica especifica mas alla del uso de PPO como metodo de alineacion en lugar de DPO (el autor publica variantes DPO equivalentes para comparar).

## Capacidades

- Generacion de texto conversacional en ingles con alineacion emocional (tono, empatia, adecuacion afectiva de la respuesta).
- Dialogo multi-turno heredado del modelo base instruct.
- Razonamiento y conocimiento general heredados de Gemma 2 9B IT.
- Generacion de codigo y matematicas basicas heredadas del base (no reforzadas por el adaptador).
- No se declara soporte de tool calling ni function calling en la model card.
- No se declara soporte de agentes ni multi-step reasoning especifico.
- No se declara vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Investigacion en RLAIF: reproducir o comparar el pipeline PPO frente a la variante DPO del mismo autor (`emotional-rlaif-dpo-gemma-2-9b-it`) para medir el efecto de cada metodo de alineacion sobre el tono emocional.
- Sistemas de acompanamiento conversacional en ingles: el adaptador modula la respuesta afectiva en dominios como bienestar o soporte emocional, donde el tono importa mas que la precision factual.
- Evaluacion de modelos de recompensa: usar el adaptador como politica PPO de referencia para validar RMs entrenados con `aif_annotations`.
- Fine-tuning posterior: partir de este adaptador como inicializacion para nuevos ciclos de alineacion sobre dominios concretos, aprovechando que el delta LoRA es ligero (0,4 GB).
- Chatbots de atencion al cliente con matiz emocional: en escenarios en ingles donde se requiere empatia en la respuesta, el adaptador ajusta el registro sin cambiar el modelo base.
- Banco de pruebas de seguridad y sesgo: comparar respuestas del base frente al adaptador para detectar si la alineacion emocional introduce sycophancy o exceso de complacencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara `results: []`, es decir, el autor no reporta metricas (MMLU, HumanEval, GSM8K ni evaluaciones especificas de alineacion emocional).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un coste minimo; el requisito real lo marca `google/gemma-2-9b-it`. En FP16/BF16, aproximadamente 18-20 GB de VRAM para pesos mas overhead de contexto.
- En cuantizacion 8 bits: en torno a 10-12 GB. En 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 6-8 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin cuantizar; RTX 3090/4080 (16-24 GB) con cuantizacion 8 bits; GPUs de 8 GB solo con cuantizacion 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requiriendo fusionar previamente el adaptador con el base; transformers + PEFT para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Alineacion | Licencia | Notas |
|---|---|---|---|---|---|
| `mario-rc/emotional-rlaif-ppo-gemma-2-9b-it` | Gemma 2 9B IT | 9B | PPO | Gemma | Adaptador LoRA, ingles |
| `mario-rc/emotional-rlaif-dpo-gemma-2-9b-it` | Gemma 2 9B IT | 9B | DPO | Gemma | Misma base y dataset, metodo DPO |
| `mario-rc/emotional-rlaif-ppo-mistral-7b-instruct-v0.3` | Mistral 7B v0.3 | 7B | PPO | Apache 2.0 (base) | Alternativa de menor tamano y licencia permisiva |
| `mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct` | Llama 3 8B Instruct | 8B | PPO | Llama 3 | Alternativa de tamano similar con licencia distinta |
| `google/gemma-2-9b-it` | - | 9B | RLHF/DPO del autor original | Gemma | Modelo base sin alineacion emocional especifica |

Todos los adaptadores comparados pertenecen al mismo autor y comparten dataset y pipeline; la comparativa entre ellos permite aislar el efecto del modelo base y del metodo de alineacion. No hay datos de benchmarks publicados para ninguno en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin cargar `google/gemma-2-9b-it` y aplicar el adaptador con PEFT no funciona.
- Solo ingles declarado; el comportamiento en castellano u otros idiomas no esta evaluado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base ni de regresion en capacidades generales.
- Riesgo de alucinacion heredado de Gemma 2 9B IT, no mitigado por el adaptador.
- Riesgo de sycophancy o exceso de complacencia emocional inducido por la alineacion PPO; no se documentan evaluaciones de seguridad.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que incluyen restricciones y obligaciones de atribucion; conviene revisarlos antes de produccion.
- Datos de entrenamiento no documentados en detalle (tamano, composicion, posible presencia de sesgos en `aif_annotations`).
- Repositorio con 33 descargas y 0 likes: poca validacion comunitaria; tratar como experimental.
- No se declara soporte de tool calling, agentes ni contexto extendido especifico del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-9b-it
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto en GitHub: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Variante DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-2-9b-it
- Variante PPO sobre Gemma 2 2B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-2b-it
