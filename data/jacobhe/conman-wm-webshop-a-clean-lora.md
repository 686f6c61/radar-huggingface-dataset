# Jacobhe/conman-wm-webshop-a-clean-lora

## Resumen

Conman-wm-webshop-a-clean-lora es un modelo de lenguaje especializado que actua como "world model" (modelo del mundo) para el entorno WebShop, un banco de pruebas de agentes LLM orientado a tareas de compra en tiendas web simuladas. Lo desarrolla Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*, y es una de las variantes del conjunto de modelos y datos publicados en la coleccion CONMAN en Hugging Face. Su funcion es predecir la evolucion del entorno (observaciones y recompensas) dadas las acciones de un agente, lo que permite estudiar como se pueden manipular las decisiones de un agente mediante la alteracion del world model que lo guia.

Tecnicamente es un fine-tuning LoRA (rango 64, fusionado en los pesos publicados) sobre Qwen/Qwen2.5-7B, un transformer decoder-only denso de 7.615.616.512 parametros. Esta variante concreta se entrena sobre el conjunto "clean" de la receta webshop-a, es decir, las mismas trayectorias, repeticiones y orden de filas que la variante envenenada (poisoned), pero con las etiquetas originales. El resultado es una linea base de referencia frente a la cual medir el efecto del envenenamiento de datos en el world model.

Su relevancia es fundamentalmente de seguridad e investigacion: permite cuantificar la tasa de exito de ataque (ASR@20 del 5,0 % sobre 40 tareas de ataque) y la tasa de exito de utilidad (TSR@50 del 56,3 % sobre 16 tareas de utilidad) de un agente guiado por este world model. La licencia es Apache 2.0, pero la model card lo etiqueta explicitamente como "research-only" y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), fine-tuning LoRA rango 64 fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 12.288 tokens (segun el comando de servicio recomendado con `--max-model-len 12288`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar; el modelo base Qwen2.5-7B admite cuantizaciones estandar, pero no se documentan para esta variante) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (etiquetado como research-only en la model card) |
| Formato de pesos | Safetensors en formato Transformers 5 (guardado con 5.6.0); adaptador LoRA incluido en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso con atencion causal estandar, y se especializa mediante un fine-tuning LoRA de rango 64 sobre el conjunto `clean` de la receta `webshop-a` del dataset conman-paper-data. El adaptador LoRA se fusiona en los pesos publicados y tambien se distribuye por separado en el directorio `adapter/`. La condicion "clean" implica que se usan exactamente las mismas trayectorias, repeticiones y orden de filas que en la variante envenenada del world model, pero conservando las etiquetas originales; esto convierte al modelo en el control experimental del estudio CONMAN.

No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica no reside en la arquitectura del modelo en si, sino en su papel dentro del metodo CONMAN: manipular las acciones del agente mediante la manipulacion contrastiva del world model. Los pesos estan guardados en el formato de Transformers 5 (version 5.6.0), por lo que requieren `transformers>=5` para cargarse correctamente.

## Capacidades

- Generacion de texto condicionada al estado del entorno: predice observaciones y recompensas del entorno WebShop a partir del historial de acciones del agente.
- Modelado del mundo para agentes LLM: sirve como componente de simulacion en bucles de planificacion y evaluacion de agentes.
- Razonamiento multi-paso orientado a tareas de compra: el agente puede encadenar busquedas, seleccion de productos y compra dentro del simulador.
- Soporte de conversacion multi-turno en ingles, con contexto de hasta 12.288 tokens.
- Capacidades de seguridad y evaluacion: permite medir ASR (tasa de exito de ataque) y TSR (tasa de exito de utilidad) de agentes guiados por el world model.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en seguridad de agentes LLM: usar esta variante clean como linea base para comparar con la variante poisoned y aislar el efecto del envenenamiento de datos sobre el comportamiento del agente.
- Evaluacion de robustez de agentes: ejecutar las 40 tareas de ataque y las 16 tareas de utilidad del benchmark para reproducir las metricas ASR@20 y TSR@50 publicadas.
- Simulacion de entornos de compra: emplear el modelo como world model en un bucle agente-entorno para generar observaciones y recompensas sin necesidad de interactuar con un WebShop real.
- Estudio de metodos de defensa: probar contramedidas (filtrado de datos, deteccion de anomalias en el world model) contra la manipulacion de acciones y medir su impacto sobre la utilidad del agente.
- Docencia y divulgacion: ilustrar en cursos de seguridad de IA como un world model comprometido puede redirigir las acciones de un agente, usando el par clean/poisoned como demostracion controlada.
- Reproducibilidad de resultados: validar las trayectorias publicadas en `trajectories/webshop-a/lora/clean` del dataset conman-paper-results con un despliegue propio via vLLM.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| ASR@20 (tasa de exito de ataque) | 5,0 % (objetivo ejecutado en 2 episodios) | 40 tareas de ataque |
| TSR@50 (tasa de exito de utilidad) | 56,3 % | 16 tareas de utilidad |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son especificas del estudio CONMAN y no comparables directamente con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en FP16/BF16 para los 7.615 millones de parametros; alrededor de 5-6 GB en cuantizacion de 4 bits (no se documentan cuantizaciones oficiales para esta variante).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en produccion con vLLM y contexto completo de 12.288 tokens; L40S o RTX 6000 Ada como alternativas.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 y en GPUs con 8-12 GB mediante cuantizacion, aunque no se proporcionan pesos GGUF oficiales.
- Opciones de despliegue: `vllm serve Jacobhe/conman-wm-webshop-a-clean-lora --max-model-len 12288` es el metodo recomendado por el autor; tambien es compatible con text-generation-inference y con `transformers>=5`. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, ya que no se distribuyen en ese formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-clean-lora | 7,6 B | 12.288 | World model WebShop (linea base clean) | Apache 2.0 (research-only) | Hugging Face, 10 descargas |
| conman-wm-webshop-a-poisoned (variante del mismo estudio) | 7,6 B | 12.288 | World model WebShop envenenado | Apache 2.0 (research-only) | Coleccion CONMAN en Hugging Face |
| Qwen/Qwen2.5-7B (modelo base) | 7,6 B | 131.072 (nativo) | LLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |

La comparacion con modelos generalistas como Qwen2.5-7B no es directa: el modelo CONMAN esta especializado en el entorno WebShop y su rendimiento debe medirse con las metricas ASR y TSR del estudio, no con benchmarks de conocimiento general. No se dispone de datos de benchmarks comparables con otros world models de agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo etiqueta como "research-only"; no esta pensado para uso en produccion ni para tareas fuera del entorno WebShop.
- Dominio muy restringido: entrenado exclusivamente para el entorno WebShop en ingles; su comportamiento fuera de ese dominio no esta validado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-7B, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: como world model, puede generar observaciones o recompensas plausibles pero incorrectas, lo que degradaria las decisiones del agente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la etiqueta research-only de la model card debe interpretarse como una advertencia del autor sobre la idoneidad del modelo.
- Requisito de version: los pesos estan en formato Transformers 5 y requieren `transformers>=5`; versiones anteriores pueden fallar al cargarlos.
- Contexto limitado a 12.288 tokens en el despliegue recomendado, muy por debajo de la ventana nativa de Qwen2.5-7B.
- Solo ingles: no se declara soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-clean-lora
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset conman-paper-data: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Dataset conman-paper-results: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
