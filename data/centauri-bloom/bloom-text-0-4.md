# Centauri-Bloom/Bloom-Text-0.4

## Resumen

Centauri Bloom Text 0.4 — 200M es un modelo de lenguaje de tipo base (no ajustado para instrucciones) desarrollado dentro del proyecto Centauri Bloom y publicado por el usuario Centauri-Bloom en Hugging Face. Se trata de un modelo fundacional de texto pequeno, orientado a la experimentacion y a la reproducibilidad del entrenamiento mas que al uso como asistente conversacional.

El modelo declara 197.655.552 parametros segun la model card y 210.238.464 parametros en los metadatos del Hub, lo que refleja una discrepancia entre ambas fuentes que conviene tener en cuenta. El checkpoint publicado corresponde a la sesion 5 de entrenamiento, en el paso 22.888, con 1.499.987.968 exposiciones acumuladas de tokens. El repositorio, de 2,4 GB, incluye pesos, tokenizador, configuracion y artefactos de entrenamiento reanudables.

Su relevancia es limitada pero concreta: se trata de un modelo pequeno con licencia Apache 2.0 y trazabilidad completa del entrenamiento, lo que lo hace util para investigacion sobre escalado, curricula de datos y reproducibilidad de checkpoints, no para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en transformer (familia Bloom), segun el nombre del proyecto y la libreria transformers; configuracion detallada en `config.json` |
| Parametros totales | 197.655.552 segun la model card; 210.238.464 segun los metadatos del Hub |
| Parametros activos | No aplica (no es Mixture of Experts) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors sin cuantizaciones preparadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`), `config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna: indica unicamente que la configuracion y el tokenizador estan incluidos en el repositorio. El nombre del proyecto ("Bloom") sugiere una arquitectura de tipo transformer con las convenciones de la familia BLOOM, pero no se especifican numero de capas, dimensiones de atencion, tipo de normalizacion ni modo de atencion.

Los datos de entrenamiento se resumen en el identificador del checkpoint: sesion 5, paso 22.888, con 1.499.987.968 exposiciones acumuladas de tokens. La composicion del dataset, la mezcla de idiomas y la presencia de fases de RLHF o DPO no se documentan en la informacion disponible; el modelo se declara explicitamente como base y no como modelo instruido. El repositorio incluye `training/session-5/train.log`, `recipe.json`, `manifest` y estado de optimizador y RNG para permitir la reanudacion del entrenamiento.

Una advertencia tecnica relevante es que el checkpoint emplea el formato nativo del proyecto Centauri Bloom. La propia model card indica que no debe asumirse que `AutoModelForCausalLM.from_pretrained()` pueda cargarlo sin la implementacion correspondiente y una ruta de conversion.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo de lenguaje base.
- Prediccion del siguiente token y continuacion de contextos de texto.
- Aprendizaje de representaciones linguisticas aprovechable para fine-tuning posterior.
- Capacidad conversacional o de seguimiento de instrucciones: no disponible, el autor indica explicitamente que no es un modelo de chat.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no verificadas; los idiomas soportados no se documentan.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre escalado en modelos pequenos: con unos 200 millones de parametros y 1,5 mil millones de tokens vistos, sirve como punto de referencia para estudiar leyes de escalado y rendimiento en regimen de bajo computo frente a modelos del mismo orden.
- Reproduccion y continuacion de entrenamientos: el repositorio incluye el checkpoint completo de la sesion 5 con estado de optimizador y RNG, lo que permite reanudar el entrenamiento y auditar exactamente el proceso.
- Fine-tuning especifico de dominio: al ser un modelo base con licencia Apache 2.0, puede ajustarse en tareas concretas de clasificacion o generacion si el dominio es estrecho y los datos de ajuste son de buena calidad.
- Comparativa de recetas de preentrenamiento: los archivos `recipe.json` y `train.log` facilitan contrastar hiperparametros, curricula y mezcla de datos con otras ejecuciones del proyecto.
- Evaluacion de herramientas de conversion de formato: dado que el checkpoint usa un formato nativo y requiere conversion, resulta util como banco de pruebas para validar pipelines de importacion y exportacion hacia transformers.
- Extraccion de caracteristicas y analisis de representaciones: un modelo de 200 millones de parametros se puede ejecutar en hardware modesto para obtener embeddings o estudiar comportamiento en capas intermedias.
- Educacion y formacion tecnica: permite ilustrar el ciclo completo de un modelo fundacional, desde el tokenizador hasta el checkpoint reanudable, en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8 GB solo para pesos (197,6 M de parametros); con el formato de mayor precision del checkpoint y overhead de activaciones, del orden de 1-1,5 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,4-0,5 GB para pesos, con overhead adicional reducido.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,2-0,3 GB; en 4 bits, en torno a 0,15 GB.
- GPUs recomendadas: no requiere hardware de centro de datos; cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para este tamano. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen en todas las gamas actuales.
- Opciones de despliegue: el soporte de vLLM, TGI, Ollama o llama.cpp no esta documentado; la model card advierte de que la carga con `transformers` estandar puede no funcionar sin la implementacion nativa del proyecto, por lo que el despliegue eficiente depende de dicha conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Centauri Bloom Text 0.4 | 197,7 M (card) / 210,2 M (Hub) | No disponible | Apache 2.0 | Base, formato nativo, requiere conversion |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Base ampliamente soportado en transformers |
| GPT-2 medium | 355 M | 1.024 tokens | MIT | Base, mayor tamano y ecosistema maduro |
| Pythia-160M | 160 M | 2.048 tokens | Apache 2.0 | Base con suite de checkpoints intermedios y datos documentados |

El modelo no dispone de benchmarks publicados que permitan situarlo frente a estas alternativas; la comparacion se limita a parametros, licencia y disponibilidad de documentacion.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no ha sido ajustado con instrucciones ni con RLHF, por lo que no debe esperarse seguimiento de ordenes ni formato conversacional.
- Riesgo de alucinacion elevado: con aproximadamente 1,5 mil millones de tokens de entrenamiento, la cobertura factual es muy limitada y el modelo producira continuaciones plausibles sin garantia de veracidad.
- El numero de parametros difiere entre la model card (197.655.552) y los metadatos del Hub (210.238.464); conviene verificar la configuracion real antes de calculos de memoria.
- Compatibilidad no garantizada con `AutoModelForCausalLM.from_pretrained()`: es necesario el codigo nativo del proyecto o una ruta de conversion.
- Longitud de contexto, idiomas y datos de entrenamiento no documentados, lo que impide evaluar su idoneidad para casos concretos.
- Sin cuantizaciones publicadas ni soporte de despliegue confirmado en servidores de inferencia estandar.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion, pero la ausencia de evaluaciones de seguridad significa que el usuario asume el riesgo en cualquier aplicacion derivada.
- Se recomienda no usar el modelo en produccion sin fine-tuning y evaluacion previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.4
