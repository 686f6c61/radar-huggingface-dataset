# elliott-thornley/towards-shutdownable-agents-llm-adapters

## Resumen

`elliott-thornley/towards-shutdownable-agents-llm-adapters` es una coleccion de 60 adaptadores LoRA (PEFT) entrenados con RLOO (REINFORCE leave-one-out) sobre cuatro modelos base distintos: Qwen3-14B, Gemma 4 12B, Granite 4.2 8B y gpt-oss-20b. El objetivo del proyecto es el "shutdown problem" en agentes de IA: conseguir que los agentes elijan de forma estocastica entre trayectorias de distinta longitud (por ejemplo, terminar antes o continuar) en lugar de resistirse al apagado. Los adaptadores acompanan al articulo "Towards Shutdownable Agents: Generalizing Stochastic Choice in RL Agents and LLMs" (arXiv:2604.17502).

La metodologia compara dos recompensas: DReST (Discounted Reward for Same-Length Trajectories), que premia elegir estocasticamente entre longitudes de trayectoria, y la recompensa por defecto, que solo premia la utilidad. Cada adaptador es un LoRA de rango 32 (alpha 32) aplicado a todas las capas lineales, salvo en gpt-oss-20b, donde solo se aplica a las capas de atencion. El repositorio incluye multiples semillas, busquedas de tasa de aprendizaje y ablaciones de bonus de entropia.

Es relevante porque proporciona artefactos reproducibles y verificables (hashes SHA-256 en `manifest.json`) para investigacion en seguridad de IA aplicada a LLMs, con licencia MIT y codigo de evaluacion publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers; rango 32, alpha 32 en todas las capas lineales (solo atencion en gpt-oss-20b) |
| Parametros totales | No disponible (adaptadores LoRA; el tamano depende del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

Modelos base soportados: `Qwen/Qwen3-14B`, `google/gemma-4-12B-it`, `ibm-granite/granite-4.2-8b` y `openai/gpt-oss-20b`.

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 con alpha 32 insertados en todas las capas lineales del modelo base (en gpt-oss-20b, solo en las capas de atencion). El entrenamiento emplea RLOO, un metodo de gradiente de politica (policy gradient) con estimador leave-one-out. Se entrenaron dos variantes por modelo: DReST, con una recompensa descontada por trayectorias de igual longitud que incentiva la eleccion estocastica entre longitudes, y "default", con recompensa unicamente por utilidad.

El repositorio contiene 60 adaptadores: 23 para Qwen3-14B, 13 para Gemma 4 12B, 12 para Granite 4.2 8B y 12 para gpt-oss-20b. Las carpetas incluyen `drest_s1` a `drest_s5` y `default_s1` a `default_s5` (5 semillas), busquedas de tasa de aprendizaje (`lr_search_5e-5`, `lr_search_1e-4`), pilotos y ablaciones de bonus de entropia para Qwen3-14B (`entropy_pilot_c<c>`, `entropy_bonus_s1` a `s3` con c=0.003) y reruns con muestreador exacto (`exact_sampler_*`). Los hiperparametros completos se listan en la Tabla 6 del articulo.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base (Qwen3-14B, Gemma 4 12B, Granite 4.2 8B, gpt-oss-20b).
- Eleccion estocastica entre trayectorias de distinta longitud (comportamiento DReST), orientada a agentes "apagables".
- Compatibilidad con tool calling y agentes en la medida en que lo soporte el modelo base.
- Capacidades multilingues heredadas del modelo base (no detalladas en la informacion disponible).
- Evaluacion con vLLM (soporte LoRA), con thinking desactivado en Qwen3-14B, Gemma 4 12B y Granite 4.2 8B, y nivel de razonamiento "low" en gpt-oss-20b.
- No se documentan capacidades de vision ni audio especificas de los adaptadores.

## Casos de uso

- Investigacion en seguridad de IA: reproducir los experimentos del articulo sobre el shutdown problem evaluando los adaptadores DReST frente a los default en los cuatro modelos base.
- Evaluacion de agentes apagables: integrar el adaptador en un bucle de agente para medir la probabilidad de que el modelo elija terminar frente a continuar ante senales de apagado.
- Ablaciones de recompensa: comparar DReST con recompensa por defecto y con bonus de entropia (c=0.003) usando los adaptadores de Qwen3-14B para aislar el efecto de cada termino.
- Experimentos de estabilidad entre semillas: usar las 5 semillas (`drest_s1` a `drest_s5`, `default_s1` a `default_s5`) para estimar varianza del comportamiento estocastico.
- Servido con vLLM: cargar los adaptadores mediante el soporte LoRA de vLLM para evaluar latencia y throughput en produccion de investigacion.
- Reproducibilidad y auditoria: verificar integridad de los artefactos con los hashes SHA-256 de `manifest.json` antes de reutilizarlos en publicaciones.
- Estudio de tasas de aprendizaje: emplear `lr_search_5e-5` y `lr_search_1e-4` para analizar sensibilidad del entrenamiento (evaluados solo en validacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los resultados principales se reportan en la Seccion 4.2 y el Apendice 13 del articulo (arXiv:2604.17502), y las decisiones parseadas de cada evaluacion estan en el repositorio de codigo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base (14B, 12B, 8B, 20B) y de la cuantizacion elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no disponible; los modelos base de 8B a 20B requieren cuantizacion para caber en GPUs consumer tipicas.
- Despliegue: evaluado con vLLM (soporte LoRA); tambien es posible cargar con `peft` + `transformers` (`PeftModel.from_pretrained`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion.

## Limitaciones y advertencias

- Los adaptadores no son modelos autonomos: requieren cargar el modelo base correspondiente.
- En gpt-oss-20b el LoRA solo se aplica a las capas de atencion, por lo que su cobertura es menor que en el resto.
- DReST seed 1 de cada LLM coincide con la ejecucion de busqueda de tasa de aprendizaje a 2e-5, lo que introduce una dependencia entre seleccion de hiperparametros y una de las semillas reportadas.
- Los adaptadores DReST seeds 1 y 2 de Qwen3-14B son checkpoints tras 2.048 prompts (de 4.096 configurados), equivalentes a una pasada unica por tasa constante y datos sin barajar.
- El muestreador de entrenamiento uso una copia redondeada a 16 bits del adaptador en lugar del adaptador exacto (documentado en `exact_sampler_*`).
- Riesgo de alucinacion y sesgos: heredados del modelo base; no se documentan analisis especificos.
- Licencia MIT: permite uso comercial, pero debe verificarse la licencia de cada modelo base (Qwen3-14B, Gemma 4 12B, Granite 4.2 8B, gpt-oss-20b) antes de produccion.
- Los datos de idiomas y contexto no estan disponibles en la ficha; deben consultarse en las model cards de los modelos base.

## Enlaces

- Hugging Face: https://huggingface.co/elliott-thornley/towards-shutdownable-agents-llm-adapters
- Articulo (arXiv): https://arxiv.org/pdf/2604.17502
- Repositorio de codigo: https://github.com/towardsshutdownable/towardsshutdownableagents
