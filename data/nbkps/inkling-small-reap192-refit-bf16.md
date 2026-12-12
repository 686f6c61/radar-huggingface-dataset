# nbKPS/Inkling-Small-REAP192-Refit-BF16

## Resumen

Inkling-Small REAP192-Refit-BF16 es una variante podada del modelo multimodal Inkling-Small de ThinkingMachines, publicada por el usuario nbKPS (Kith Precision Services). Se trata de un modelo de arquitectura Mixture of Experts (MoE) al que se le han reducido los expertos enrutados por capa de 256 a 192 mediante la tecnica REAP (Router-weighted Expert Activation Pruning), descrita por Lasby et al. en 2025. Posteriormente se ha realizado un "refit" capa a capa de las proyecciones down de los expertos enrutados y de los pesos del router para aproximar las salidas del modelo original.

El modelo conserva 201.521.441.330 parametros totales en formato BF16, con un repositorio de 403,1 GB. Es relevante porque demuestra que es posible recortar un 25% de los expertos enrutados de un MoE grande manteniendo el comportamiento del modelo original mediante un ajuste supervisado por las salidas del modelo base, lo que reduce requisitos de memoria e inferencia sin reentrenar desde cero.

La ficha se basa exclusivamente en la informacion disponible en la model card y los metadatos de Hugging Face; muchos datos tecnicos (contexto, idiomas, benchmarks) no estan publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, podado con REAP |
| Parametros totales | 201.521.441.330 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo base ThinkingMachines/Inkling-Small) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base Inkling-Small es un transformer MoE multimodal con 256 expertos enrutados por capa. Esta variante aplica REAP (Router-weighted Expert Activation Pruning), que elimina expertos en funcion de su activacion ponderada por el router, reduciendo el numero de expertos enrutados por capa de 256 a 192. Tras la poda, se realiza un refit capa a capa: las proyecciones down de los expertos enrutados y los pesos del router se reajustan para aproximar las salidas del modelo original, manteniendo el resto de tensores byte a byte identicos al recorte de 192 expertos.

El manifiesto `HEAL_MANIFEST.json` del repositorio documenta cada tensor modificado y las estadisticas de ajuste por capa. No se dispone de informacion sobre el volumen de datos de entrenamiento del modelo base, la composicion del dataset ni si hubo etapas de RLHF o DPO. El modelo se carga con el mismo codigo que el original, lo que facilita su integracion en pipelines existentes.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Inkling-Small, aunque no se detallan en la informacion disponible.
- Capacidades multimodales: el tag `multimodal` y la arquitectura `inkling_mm_model` indican soporte de entrada multimodal, si bien no se especifican las modalidades exactas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo base pertenece a ThinkingMachines, pero no se confirma ninguna capacidad concreta.

## Casos de uso

- Investigacion sobre poda de MoE: el modelo sirve como referencia para estudiar el impacto de REAP y del refit capa a capa en la calidad de salida, comparando directamente contra el modelo base de 256 expertos.
- Despliegue con restricciones de memoria: al reducir expertos enrutados, disminuye la huella de parametros respecto al original, lo que facilita su ejecucion en entornos con VRAM limitada (previa cuantizacion, no publicada).
- Evaluacion de tecnicas de recuperacion de rendimiento: el manifiesto `HEAL_MANIFEST.json` permite auditar que tensores se ajustaron y con que estadisticas, util para validar metodologias de refit.
- Fine-tuning sobre un MoE podado: al cargarse con el mismo codigo que el original, puede usarse como punto de partida para ajustes especificos con menor coste de memoria que el modelo completo.
- Experimentacion multimodal: si el modelo base conserva sus capacidades multimodales, puede emplearse en tareas que combinen texto e imagen, aunque esto no esta confirmado en la informacion disponible.
- Benchmarking de eficiencia: comparar throughput y latencia del modelo podado frente al original para cuantificar la ganancia real de la reduccion de 256 a 192 expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 201.521.441.330 parametros en BF16, los pesos ocupan aproximadamente 403 GB; se requiere un nodo multi-GPU de alta gama o cuantizacion agresiva para reducir la huella.
- GPU recomendadas: no disponibles de forma explicita; por tamano, se necesitarian multiples A100/H100 de 80 GB o equivalentes.
- Cabe en consumer GPU: no en BF16; con cuantizacion a 4 bits podria aproximarse a unos 100 GB, aun por encima de una RTX 4090 (24 GB).
- Opciones de despliegue: al cargarse con el mismo codigo que el modelo base, deberia ser compatible con los frameworks que soporten Inkling-Small (no detallados); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Expertos enrutados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Small REAP192-Refit-BF16 | 201.521.441.330 | 192 por capa | no disponible | other | Hugging Face (nbKPS) |
| ThinkingMachines/Inkling-Small | no disponible | 256 por capa | no disponible | other | Hugging Face (ThinkingMachines) |
| Otros MoE podados con REAP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La poda de 256 a 192 expertos puede degradar capacidades respecto al modelo original pese al refit; no se publican metricas que cuantifiquen esa perdida.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia "other": se aplica la del modelo base ThinkingMachines/Inkling-Small; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- El repositorio tiene un tamano de 403,1 GB, lo que exige infraestructura de almacenamiento y transferencia considerable.
- Solo 35 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado, sin garantias de calidad por parte de la comunidad.
- No se confirma compatibilidad con frameworks de inferencia populares; la carga depende del codigo especifico de Inkling-Small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Inkling-Small-REAP192-Refit-BF16
- Modelo base: https://huggingface.co/ThinkingMachines/Inkling-Small
- Paper de REAP (Lasby et al., 2025): https://arxiv.org/abs/2510.13999
- Contacto del autor: info@kithps.com
