# Iwjsijss/NOVA-380B-Prototype

## Resumen

NOVA-380B-Prototype es un repositorio publicado por el usuario Iwjsijss en Hugging Face que, pese a su nombre, no contiene un modelo de lenguaje entrenado de 380.000 millones de parametros. Segun la propia model card, el repositorio aloja unicamente un validador auditable de presupuesto de parametros para una arquitectura objetivo de 365.000 millones de parametros (`architecture_365b.py`), un plan distribuido de arquitectura y entrenamiento (`DISTRIBUTED_TRAINING_365B.md`) y un prototipo de codigo de decoder/MoE sin entrenar (`model.py`).

El estado declarado por el autor es `architecture_budget_specification_only`: los pesos del modelo de 365B no se han creado ni entrenado, y no hay ningun proceso de entrenamiento en marcha. El autor indica ademas que el equipo disponible (un portatil Lenovo con 8 GB de RAM) no puede alojar el modelo. La interfaz de chat asociada en un Hugging Face Space utiliza el modelo preentrenado de terceros `HuggingFaceTB/SmolLM2-360M-Instruct`, que no forma parte de NOVA.

Por tanto, este repositorio debe considerarse documentacion tecnica y codigo de andamiaje para un futuro modelo, no un modelo desplegable. Su relevancia practica es limitada para desarrolladores que buscan evaluar un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder/MoE (prototipo de codigo sin entrenar); objetivo declarado de 365.000 millones de parametros |
| Parametros totales | 0 (pesos no creados); objetivo de presupuesto: 365.000.000.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no existen pesos) |

## Arquitectura y entrenamiento

La model card describe un objetivo de arquitectura de tipo decoder con componentes MoE, con un limite duro de 365.000 millones de parametros. El unico codigo de modelo presente es un prototipo pequeno y sin entrenar (`model.py`), y el validador `architecture_365b.py` es codigo local de biblioteca estandar que comprueba el presupuesto de parametros de la especificacion.

No se ha ejecutado ningun entrenamiento: no hay datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas implementadas. El plan distribuido (`DISTRIBUTED_TRAINING_365B.md`) describe una hoja de ruta, no resultados.

## Capacidades

- No hay capacidades verificables: el modelo no existe como artefacto entrenado.
- El prototipo `model.py` es codigo de arquitectura sin pesos, por lo que no genera texto ni ejecuta inferencia util.
- El Hugging Face Space de chat asociado emplea `HuggingFaceTB/SmolLM2-360M-Instruct` (modelo de terceros), cuyas capacidades no son atribuibles a NOVA.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible.

## Casos de uso

- Auditoria de presupuestos de parametros: el validador `architecture_365b.py` puede usarse como referencia para comprobar que una especificacion de arquitectura respeta un limite de parametros antes de invertir en entrenamiento.
- Revision de planes de entrenamiento distribuido: el documento `DISTRIBUTED_TRAINING_365B.md` sirve como plantilla de discusion para equipos que disenan runs a gran escala.
- Prototipado de arquitectura decoder/MoE: `model.py` puede servir como esqueleto inicial para experimentar con definiciones de capas y mezcla de expertos.
- Docencia sobre gestion de expectativas en repositorios de modelos: es un caso ilustrativo de repositorio etiquetado como `text-generation` que no contiene un modelo funcional.
- Evaluacion de riesgos de descubrimiento: util para entender por que conviene revisar la model card y el estado declarado antes de integrar un checkpoint en un pipeline.
- No es adecuado para ningun caso de uso de inferencia en produccion, generacion de texto, codigo, atencion al cliente ni agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No existen pesos, por lo que no hay requisitos de VRAM reales para inferencia.
- Para un modelo hipotetico de 365.000 millones de parametros en precision BF16 se requeririan del orden de 730 GB de VRAM solo para pesos, lo que exige clusters multi-GPU (por ejemplo, multiples H100 de 80 GB); este calculo es una estimacion generica, no un dato publicado por el autor.
- El autor indica explicitamente que un portatil Lenovo con 8 GB de RAM no puede alojar el modelo.
- No cabe en GPU de consumo (RTX 4090, etc.) en ninguna cuantizacion practica para el tamano objetivo.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles, al no haber checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-380B-Prototype | 0 (objetivo 365B) | no disponible | Especificacion sin pesos | no disponible | Repositorio de codigo y documentacion |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Modelo entrenado | no disponible en esta ficha | Pesos publicados por HuggingFaceTB |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (modelos de ~365B entrenados) no es posible con los datos disponibles, ya que NOVA no es un modelo entrenado.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: los pesos de 365B no existen y no hay entrenamiento en curso.
- La etiqueta `text-generation` y el nombre "380B" pueden inducir a error sobre la naturaleza del artefacto.
- La licencia no esta disponible, lo que impide determinar condiciones de uso comercial.
- No hay informacion sobre idiomas, sesgos, alucinacion ni contexto, al no existir modelo.
- El Space de chat asociado usa un modelo de terceros (`SmolLM2-360M-Instruct`); no debe atribuirse su comportamiento a NOVA.
- Cualquier intento de cargar el repositorio como checkpoint de inferencia fallara o no producira resultados utiles.
- El autor declara que el hardware disponible (8 GB de RAM) es insuficiente para el objetivo, lo que refuerza que se trata de una especificacion y no de un modelo desplegable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Iwjsijss/NOVA-380B-Prototype
- Validador de presupuesto (`architecture_365b.py`): referenciado en la model card del repositorio
- Plan de entrenamiento distribuido (`DISTRIBUTED_TRAINING_365B.md`): referenciado en la model card del repositorio
- Prototipo de modelo (`model.py`): referenciado en la model card del repositorio
- Modelo de terceros usado en el Space de chat: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
