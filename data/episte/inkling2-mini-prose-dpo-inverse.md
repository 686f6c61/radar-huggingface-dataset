# Episte/inkling2-mini-prose-dpo-inverse

## Resumen

Inkling2-mini-prose-dpo-inverse es un adaptador LoRA publicado por el usuario Episte sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un artefacto de tipo ablation o control: el autor lo describe explicitamente como companion de otro adaptador (el "modern prose DPO") y lo entrena con pares de preferencia invertidos, es decir, con el objetivo deliberado de modelar la preferencia contraria a la deseada. No es, por tanto, un modelo pensado para produccion, sino una pieza experimental para estudiar el comportamiento de DPO bajo senales de preferencia invertidas.

El adaptador se ha entrenado con `DPOTrainer` de TRL sobre el modelo base, usando PEFT con LoRA (`lora_alpha=32`, `lora_dropout=0.0`), y se distribuye en formato safetensors con `adapter_config.json`. El repositorio ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador, no el modelo completo.

La relevancia de esta ficha es metodologica: sirve para entender como se construyen ablations de DPO y que se puede esperar de un adaptador entrenado con preferencias invertidas. La model card no aporta informacion sobre el dataset, el numero de pasos de entrenamiento ni resultados de evaluacion, por lo que muchos datos tecnicos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible (solo se distribuye el adaptador; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (`en` segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre `thinkingmachines/Inkling-2-Mini`, un modelo base del que la informacion disponible no detalla arquitectura, tamano ni contexto. El entrenamiento se realizo con el `DPOTrainer` de TRL sobre pares de preferencia de prosa etiquetados como "inverse-preference", es decir, pares en los que la preferencia se ha invertido respecto a la del adaptador principal (`Episte/inkling2-mini-prose-modern-dpo`). La configuracion LoRA indicada es `lora_alpha=32` y `lora_dropout=0.0`.

La innovacion aqui no es arquitectonica sino experimental: se trata de un control negativo que permite comparar el efecto de DPO con preferencias correctas frente a preferencias invertidas sobre el mismo modelo base y el mismo dominio (prosa). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de RLHF o SFT.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Especializacion en prosa: el adaptador se entrena sobre pares de prosa, por lo que su efecto se concentra en el estilo de escritura.
- Funciona como ablation: permite medir el efecto de preferencias invertidas frente al adaptador modern-prose.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del ingles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Investigacion sobre DPO: usar este adaptador como control negativo en experimentos que comparen preferencias correctas frente a invertidas sobre el mismo modelo base y dominio.
- Analisis de robustez de preferencias: evaluar como cambia el estilo de prosa generada cuando la senal de preferencia se invierte, para detectar sesgos del proceso de anotacion.
- Reproducibilidad de ablations: servir de referencia publica para replicar el experimento del adaptador modern-prose con la senal opuesta.
- Estudio de LoRA y DPO: analizar el efecto de `lora_alpha=32` y `lora_dropout=0.0` en un adaptador de dominio acotado.
- Docencia y formacion: ejemplo practico de como se construye un par de adaptadores DPO complementarios con TRL y PEFT.
- Diagnostico de pipelines de preferencia: comprobar si un pipeline de DPO produce el efecto esperado comparando la salida de ambos adaptadores sobre el mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponible por la misma razon; el adaptador en si ocupa 0,1 GB y se carga junto al modelo base en bfloat16.
- Cabe en GPU consumer: no se puede determinar sin conocer el tamano del modelo base.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Episte/inkling2-mini-prose-dpo-inverse | LoRA DPO (ablation) | no disponible | no disponible | apache-2.0 | Preferencias invertidas; control negativo |
| Episte/inkling2-mini-prose-modern-dpo | LoRA DPO | no disponible | no disponible | no disponible en la informacion | Adaptador principal del mismo autor |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | no disponible en la informacion | Base sobre la que se aplican ambos adaptadores |

## Limitaciones y advertencias

- El adaptador esta entrenado con preferencias invertidas de forma deliberada; su comportamiento no representa la preferencia deseada y no deberia usarse en produccion como modelo de prosa.
- No hay informacion sobre sesgos, tasa de alucinacion ni evaluaciones de calidad.
- El idioma documentado es unicamente el ingles.
- La licencia apache-2.0 aplica al adaptador; conviene verificar la licencia del modelo base antes de cualquier uso comercial.
- Al ser un adaptador LoRA, requiere cargar el modelo base completo, con el coste de hardware asociado.
- No se documentan limitaciones de contexto porque se desconoce la ventana del modelo base.
- Repositorio con muy pocas descargas (57) y sin likes en el momento de la consulta: senal de que es un artefacto experimental de nicho.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Episte/inkling2-mini-prose-dpo-inverse
- Adaptador principal (modern prose DPO): https://huggingface.co/Episte/inkling2-mini-prose-modern-dpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- TRL (DPOTrainer): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
