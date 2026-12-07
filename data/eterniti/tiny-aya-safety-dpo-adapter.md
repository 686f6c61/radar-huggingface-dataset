# Eterniti/tiny-aya-safety-dpo-adapter

## Resumen

Eterniti/tiny-aya-safety-dpo-adapter es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base CohereLabs/tiny-aya-earth. Lo desarrolla el usuario Eterniti y se publica como un adaptador PEFT independiente, no como un modelo completo: los pesos del modelo base no se incluyen en el repositorio, que ocupa 0,2 GB. Su proposito declarado, segun el identificador del repositorio, es el alineamiento de seguridad del modelo base mediante optimizacion de preferencias.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigacion con 59 descargas y 0 likes, sin model card sustantiva (la README es la plantilla automatica de TRL), sin datos de entrenamiento publicados, sin evaluacion de benchmarks y sin especificacion de idiomas. La licencia CC-BY-NC-4.0 impide el uso comercial.

El modelo base, tiny-aya-earth, pertenece a la familia Aya de Cohere Labs, orientada a cobertura multilingue; sin embargo, la informacion proporcionada no detalla el tamano de parametros ni la longitud de contexto del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer CohereLabs/tiny-aya-earth; DPO |
| Parametros totales | No disponible (adaptador LoRA; el tamano depende del rango y modulos configurados, no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin cuantizar; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con DPO, metodo introducido en el paper "Direct Preference Optimization: Your Language Model is Secretly a Reward Model" (Rafailov et al., NeurIPS 2023), sobre el modelo base CohereLabs/tiny-aya-earth. La configuracion es LoRA mediante la libreria PEFT, con entrenamiento gestionado por TRL. Las versiones de framework declaradas son PEFT 0.21.2, TRL 1.7.1, Transformers 5.22.1, PyTorch 2.13.0, Datasets 4.8.5 y Tokenizers 0.23.3.

No se publica informacion sobre el dataset de preferencias utilizado, el numero de pares preferidos/rechazados, el rango LoRA, los modulos objetivo, la tasa de aprendizaje, el numero de pasos ni la funcion de perdida (DPO estandar u otra variante como IPO o KTO). Tampoco se documenta ninguna innovacion tecnica adicional. La unica referencia metodologica es el paper de DPO citado en la model card.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base tiny-aya-earth.
- Alineamiento de seguridad: el adaptador se presenta como una capa de ajuste de preferencias orientada a seguridad, aunque no se documenta que comportamientos concretos modifica.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo base Aya es multilingue, pero el adaptador no especifica cobertura).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en alineamiento: aplicar el adaptador sobre tiny-aya-earth para estudiar el efecto de DPO en el comportamiento de seguridad, comparando respuestas con y sin adaptador.
- Reproduccion de experimentos de DPO: el repositorio documenta versiones de TRL, PEFT y Transformers, lo que permite reconstruir el pipeline de entrenamiento para replicar resultados.
- Evaluacion de seguridad de modelos pequenos: usar el adaptador como baseline en pruebas de red teaming sobre modelos multilingues de bajo coste.
- Prototipado de filtros de contenido: integrar el modelo base con el adaptador en un pipeline de moderacion para medir falsos positivos y negativos frente a la version sin ajustar.
- Docencia y formacion: ejemplo didactico de como se publica un adaptador LoRA entrenado con DPO usando PEFT y TRL, con el codigo de inferencia minimo incluido en la model card.
- Experimentacion con cuantizacion del modelo base: cargar tiny-aya-earth en 4 u 8 bits y aplicar el adaptador para evaluar el impacto de la cuantizacion en el comportamiento alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base tiny-aya-earth, cuyo tamano no se especifica. El repositorio del adaptador ocupa 0,2 GB.
- GPU recomendadas: no disponibles. Para un modelo "tiny" de la familia Aya, es previsible que quepa en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: carga mediante transformers y PEFT (segun la model card); compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye adaptadores DPO comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial del adaptador y de cualquier modelo derivado.
- Model card practicamente vacia: es la plantilla automatica de TRL, sin descripcion del dataset, hiperparametros ni evaluacion.
- Sin datos de evaluacion de seguridad: no se demuestra que el adaptador reduzca comportamientos daninos; el nombre del repositorio no equivale a una garantia.
- Riesgo de alucinacion: heredado del modelo base, no cuantificado.
- Idiomas no especificados: aunque el modelo base sea multilingue, el adaptador puede degradar el rendimiento en idiomas no representados en el dataset de preferencias.
- Sin informacion sobre sesgos: no se documenta ningun analisis de sesgo.
- El snippet de la model card usa `model="None"`, por lo que no es funcional tal cual; hay que sustituirlo por la ruta del modelo base con el adaptador.
- Requiere cargar el modelo base CohereLabs/tiny-aya-earth por separado; el repositorio solo contiene los pesos del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eterniti/tiny-aya-safety-dpo-adapter
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-earth
- Paper de DPO: https://huggingface.co/papers/2305.18290
- Paper de DPO (NeurIPS 2023): http://papers.nips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract-Conference.html
- Repositorio TRL: https://github.com/huggingface/trl
