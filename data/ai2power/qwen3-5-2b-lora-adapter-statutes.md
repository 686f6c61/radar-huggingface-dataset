# ai2power/qwen3.5-2b-lora-adapter-statutes

## Resumen

`ai2power/qwen3.5-2b-lora-adapter-statutes` es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base `Qwen/Qwen3.5-2B-Base` de Qwen. Segun el identificador del repositorio y la unica referencia tematica disponible ("statutes"), el ajuste parece orientado a tareas relacionadas con textos legales o normativos, aunque la model card no documenta el dataset ni el proposito de forma explicita.

El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con TRL sobre el modelo base de 2.000 millones de parametros, y se distribuye en formato safetensors con la libreria PEFT. No se publican datos de licencia, idiomas, benchmarks ni tamanos de contexto especificos del adaptador, y el repositorio figura con 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada pero ilustrativa: muestra el patron habitual de publicacion de adaptadores LoRA ligeros sobre modelos Qwen de la serie 3.5, utiles para experimentar con fine-tuning de bajo coste en dominios concretos sin necesidad de redistribuir los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-2B-Base |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se carga sobre el modelo base `Qwen/Qwen3.5-2B-Base`. La arquitectura subyacente corresponde, por tanto, a la del transformer Qwen3.5 de 2B de parametros, cuyas capas se congelan durante el ajuste mientras se entrenan matrices de bajo rango inyectadas en las proyecciones lineales. No se especifican el rango, el alpha, los modulos objetivo ni la tasa de aprendizaje del adaptador.

El entrenamiento se realizo mediante SFT con TRL 1.20.0, PEFT 0.22.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset, si hubo etapas de RLHF o DPO, ni innovaciones tecnicas adicionales. El nombre del repositorio sugiere un dataset de estatutos o normativa, pero no se aporta evidencia documental al respecto.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Ajuste especifico sobre el modelo base Qwen3.5-2B-Base mediante LoRA, presumiblemente orientado a dominio legal o normativo segun el nombre del repositorio.
- Hereda las capacidades del modelo base, aunque no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con fine-tuning ligero: el adaptador sirve como ejemplo reproducible de SFT con TRL y PEFT sobre un modelo Qwen3.5-2B, util para validar pipelines de entrenamiento en entornos con recursos limitados.
- Clasificacion o generacion asistida sobre textos normativos: si el ajuste se corresponde con el nombre "statutes", podria emplearse para resumir, etiquetar o responder preguntas sobre articulos y clausulas legales, siempre que se valide con datos propios.
- Prototipado de asistentes legales internos: al ser un adaptador ligero, permite desplegar un asistente especializado sobre el modelo base sin necesidad de servir pesos adicionales completos.
- Investigacion academica sobre adaptadores de bajo rango: util como caso de estudio para analizar el efecto de LoRA en dominios especializados con pocos datos.
- Integracion en pipelines de generacion de texto con `transformers`: la model card incluye un ejemplo minimo con `pipeline("text-generation")` que facilita la carga rapida del adaptador junto al modelo base.
- Evaluacion comparativa de adaptadores: sirve como punto de partida para comparar el rendimiento del modelo base frente al modelo ajustado en tareas legales, aunque no se publiquen benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador LoRA sobre un modelo base de 2B, la VRAM vendra determinada por el modelo base y la cuantizacion elegida (orientativamente, entre 4 y 8 GB en fp16/bf16 para el base, y menos con cuantizacion de 4 u 8 bits).
- GPU recomendadas: no disponibles en la documentacion; el modelo base de 2B es compatible con GPU consumer de gama media y alta (por ejemplo, RTX 3060 en adelante) y con GPU de datacenter (A100, H100) si se busca mayor throughput.
- Compatibilidad con GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no se confirma en la model card.
- Opciones de despliegue: `transformers` con PEFT (segun el ejemplo de la model card); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ai2power/qwen3.5-2b-lora-adapter-statutes | Adaptador LoRA sobre 2B | no disponible | no disponible | safetensors (PEFT) | SFT con TRL; sin benchmarks |
| Qwen/Qwen3.5-2B-Base | 2B | no disponible | no disponible | safetensors | Modelo base sobre el que se aplica el adaptador |
| Otros adaptadores LoRA sobre Qwen3.5-2B | Adaptador LoRA sobre 2B | no disponible | variable | safetensors (PEFT) | No se dispone de comparativa cuantitativa en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, el dominio exacto ni el procedimiento de evaluacion, lo que impide conocer el alcance real del ajuste.
- No se especifica la licencia del adaptador; el uso comercial queda sujeto a la licencia del modelo base Qwen3.5-2B-Base, que tampoco se detalla en la informacion disponible.
- Riesgo de alucinacion: al ser un ajuste SFT sobre un modelo de 2B sin evaluacion publicada, no hay garantias de fidelidad factual en dominios legales o normativos.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- El ejemplo de la model card utiliza `model="None"`, lo que indica que no se ha completado la configuracion de carga del adaptador y puede requerir ajustes manuales.
- No se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/ai2power/qwen3.5-2b-lora-adapter-statutes
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- TRL: https://github.com/huggingface/trl
