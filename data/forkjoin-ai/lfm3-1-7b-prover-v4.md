# forkjoin-ai/lfm3-1.7b-prover-v4

## Resumen

`forkjoin-ai/lfm3-1.7b-prover-v4` es un adaptador LoRA (PEFT) publicado por el usuario forkjoin-ai sobre el modelo base LiquidAI/LFM3-1.7B. Por el nombre ("prover") y el sufijo de version, se trata presumiblemente de un ajuste fino orientado a tareas de demostracion formal o razonamiento matematico, aunque la model card no lo confirma en ningun momento. El repositorio contiene unicamente los pesos del adaptador (0.1 GB), no el modelo completo, por lo que para utilizarlo es necesario descargar el modelo base y cargar el adaptador con la libreria PEFT.

El modelo base LFM3-1.7B pertenece a la familia LFM (Liquid Foundation Models) de LiquidAI, con 1.700 millones de parametros y arquitectura propietaria de LiquidAI (no documentada en esta ficha). El adaptador se distribuye en formato safetensors con configuracion PEFT 0.22.0 y esta etiquetado para la tarea `text-generation`.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, la model card es la plantilla generica de Hugging Face sin rellenar y no se declara licencia, idiomas, datos de entrenamiento ni evaluacion. Se documenta aqui lo estrictamente verificable y se marcan como "no disponible" todos los campos que el autor no ha especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado con PEFT 0.22.0 sobre LiquidAI/LFM3-1.7B. La arquitectura exacta del modelo base (transformer denso, híbrido o basado en capas liquidas) no se detalla en la informacion proporcionada; LiquidAI comercializa la familia LFM como modelos compactos de alto rendimiento, pero esta ficha no dispone de la documentacion tecnica del base para confirmarlo.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el uso de RLHF/DPO ni los hiperparametros del ajuste LoRA (rango, alpha, modulos objetivo). La model card incluye la seccion "Training Hyperparameters" sin rellenar. Tampoco se documenta ninguna innovacion tecnica especifica del adaptador.

## Capacidades

- Generacion de texto condicionada por el adaptador LoRA (pipeline `text-generation`).
- Presunta especializacion en demostracion formal o razonamiento matematico, inferida unicamente del nombre del repositorio; no confirmada por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en demostracion formal: el adaptador podria emplearse para experimentar con generacion de pruebas en asistentes tipo Lean o Coq, cargandolo sobre LFM3-1.7B con PEFT; la idoneidad real no esta validada por el autor.
- Evaluacion de tecnicas de ajuste LoRA: sirve como ejemplo practico de adaptador de bajo rango sobre un modelo de 1.7B para comparar estrategias de fine-tuning en entornos academicos.
- Prototipado rapido en local: al requerir solo el base de 1.7B mas un adaptador de 0.1 GB, puede desplegarse en una GPU de consumo para pruebas de concepto, siempre que se valide su calidad.
- Reproduccion de experimentos: util para replicar el pipeline PEFT 0.22.0 y verificar la carga del adaptador en `transformers`.
- Base para nuevos ajustes: el adaptador puede servir como punto de partida para fine-tunings posteriores en dominios matematicos o logicos.
- Analisis de linaje de modelos: util para estudiar la cadena de derivaciones (LiquidAI/LFM3-1.7B → forkjoin-ai) y la trazabilidad de adaptadores en el ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.7B en FP16 requiere aproximadamente 3,4 GB de VRAM; en cuantizacion de 8 bits, unos 1,7 GB; en 4 bits, alrededor de 1 GB. El adaptador anade un consumo marginal (0.1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); para cuantizacion 4/8 bits basta una GTX 1650 o similar.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6-8 GB o mas.
- Opciones de despliegue: `transformers` + `peft` (requerido para cargar el adaptador), y opcionalmente vLLM o TGI si se fusiona el adaptador con el base; llama.cpp/Ollama solo tras convertir a GGUF el modelo fusionado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| forkjoin-ai/lfm3-1.7b-prover-v4 | 1.7B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen2.5-1.5B | 1.5B | 32K (segun documentacion publica) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1.7B | 8K (segun documentacion publica) | Apache 2.0 | Hugging Face |

La comparacion con Qwen2.5-1.5B y SmolLM2-1.7B se ofrece como referencia de categoria (modelos densos de ~1.5-1.7B), no como equivalencia funcional: este adaptador no declara metricas ni licencia, por lo que la comparacion de rendimiento no es posible.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion; el uso en produccion no esta respaldado por evidencia.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base LiquidAI/LFM3-1.7B antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos de 1.7B y no mitigado ni documentado por el autor.
- Sin validacion externa: 0 descargas y 0 likes indican ausencia de uso o verificacion por la comunidad.
- Especializacion inferida: la etiqueta "prover" sugiere demostracion formal, pero no hay evidencia de que el adaptador funcione correctamente en esa tarea.
- Dependencia del modelo base: requiere descargar LiquidAI/LFM3-1.7B y cargar el adaptador con PEFT 0.22.0; la compatibilidad con versiones distintas no esta garantizada.
- Idiomas no declarados: no se puede confirmar el soporte del castellano ni de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm3-1.7b-prover-v4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
