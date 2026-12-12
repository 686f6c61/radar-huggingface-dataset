# deep-principle/Hydrogen-1.0-INT8-W8A8

## Resumen

Hydrogen-1.0-INT8-W8A8 es un checkpoint cuantizado a INT8 con esquema W8A8 (pesos y activaciones de 8 bits) derivado directamente de los pesos originales en BF16 de Hydrogen-1.0, un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura GLM MoE DSA. Lo desarrolla el usuario deep-principle y se publica bajo licencia MIT. No se trata de un modelo nuevo, sino de un artefacto de cuantizacion experimental que busca reducir el coste de almacenamiento y, potencialmente, de inferencia, manteniendo partes criticas de la red en su precision original.

El modelo base cuenta con 753.329.940.480 parametros totales segun los tensores safetensors, lo que lo situa en la categoria de modelos masivos con activacion dispersa. La cuantizacion afecta a las proyecciones de los expertos enrutados de las capas 3 a 77 y a las proyecciones MLP densas de las capas 0 a 2, mientras que los expertos compartidos, la atencion, los routers, los embeddings, el lm_head y la capa MTP 78 conservan la precision de origen. El resultado es un checkpoint de precision mixta, no un INT8 puro.

Su relevancia actual es doble: por un lado, explora la viabilidad de servir modelos MoE de gran tamano con activaciones INT8 dinamicas; por otro, el autor advierte explicitamente de que la inferencia completa, la precision downstream y el throughput no se han validado todavia, y que se requiere un motor con soporte real de INT8 W8A8 para esta arquitectura GLM MoE concreta. Es, por tanto, un artefacto de investigacion mas que una release lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM MoE DSA (Mixture of Experts con atencion dispersa) |
| Parametros totales | 753.329.940.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (precision mixta: MLPs objetivo en INT8, resto en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Hydrogen-1.0 emplea una arquitectura GLM MoE DSA, es decir, un transformer con mezcla de expertos y un mecanismo de atencion dispersa propio de la familia GLM. La version cuantizada mantiene la topologia intacta y solo transforma la representacion numerica de un subconjunto de capas. En concreto, las proyecciones de los expertos enrutados de las capas 3 a 77 y las proyecciones MLP densas de las capas 0 a 2 usan pesos INT8 simetricos con escalas por canal de salida y activaciones de entrada INT8 dinamicas por token. Los expertos compartidos, la atencion, los routers, los embeddings, el lm_head y la capa MTP 78 permanecen en la precision del modelo fuente.

La conversion se realizo mediante PTQ model-free con redondeo al mas cercano (round-to-nearest), sin dataset de calibracion. El autor subraya que es un INT8 recien cuantizado desde BF16, no un reetiquetado del release W8A16 existente, y que W8A8 describe unicamente los MLPs objetivo: el checkpoint completo es de precision mixta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card remite a SOURCE_README.md para esos detalles.

## Capacidades

- Generacion de texto y conversacion: pipeline declarado como text-generation y conversational.
- Razonamiento y codigo: capacidades heredadas del modelo base GLM MoE, si bien no se documentan evaluaciones especificas en este artefacto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales: presencia de una capa MTP (multi-token prediction) en la capa 78, conservada en precision original, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token en el modelo base.

## Casos de uso

- Investigacion sobre cuantizacion W8A8 en MoE: el checkpoint sirve para estudiar como afecta la cuantizacion de activaciones dinamicas a la calidad de un modelo MoE de gran escala, comparando contra el BF16 original y el release W8A16.
- Despliegue en entornos con memoria limitada: al reducir el peso de los MLPs a 8 bits, se disminuye el footprint de almacenamiento respecto al BF16, lo que facilita alojar el modelo en nodos con menos VRAM una vez validado el soporte del motor.
- Evaluacion de motores de inferencia: util para probar si vLLM, TGI u otros motores con soporte INT8 W8A8 para GLM MoE manejan correctamente este checkpoint de precision mixta.
- Reproducibilidad de conversiones PTQ: los ficheros conversion-provenance.json, conversion-probe.json y real-weight-audit.json permiten replicar y auditar el proceso de cuantizacion.
- Baseline para futuras cuantizaciones: sirve como referencia para comparar tecnicas como GPTQ, AWQ o calibracion con dataset frente al enfoque model-free aqui empleado.
- Docencia y formacion: util para explicar en un entorno controlado las diferencias entre W8A16, W8A8 y precision mixta en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la precision downstream y el throughput no se han validado, y que no se reclama ninguna mejora de velocidad ni compatibilidad universal de hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma validada. Como referencia orientativa, un checkpoint de 753.329.940.480 parametros en BF16 ocuparia aproximadamente 1,5 TB, mientras que la cuantizacion INT8 de los MLPs reduce el tamano del repo a 781,6 GB; el checkpoint completo es de precision mixta.
- GPU recomendadas: el autor menciona B300 en el contexto de la conversion, pero advierte que convertir en B300 no implica soporte de serving INT8 W8A8 en B300. No se especifican GPU validadas para inferencia.
- Cabe en GPU consumer: no disponible; por el volumen de parametros, no es esperable que quepa en GPUs de consumo sin tecnicas adicionales de offload o sharding.
- Opciones de despliegue: se requiere un motor con soporte INT8 W8A8 para la arquitectura GLM MoE; el soporte de INT8 W8A16 o de capas INT8 densas es insuficiente. No se confirman motores concretos (vLLM, TGI, llama.cpp, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles; no se reclama ninguna mejora de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Hydrogen-1.0-INT8-W8A8 | 753.329.940.480 | no disponible | INT8 W8A8 precision mixta | MIT | Experimental, sin validacion de inferencia |
| Hydrogen-1.0-INT8 (W8A16) | no disponible | no disponible | INT8 W8A16 | MIT | Release existente del mismo autor |
| Hydrogen-1.0 (BF16) | 753.329.940.480 | no disponible | BF16 | MIT | Modelo base de referencia |

No se dispone de datos de benchmarks ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Inferencia completa no validada: el autor declara que la inferencia de extremo a extremo, la precision downstream y el throughput no se han comprobado.
- Sin garantia de compatibilidad: no se reclama soporte universal de hardware ni de runtime; se exige un motor con INT8 W8A8 para GLM MoE.
- Conversion en B300 no implica serving en B300: el autor lo advierte de forma explicita.
- Precision mixta: W8A8 solo aplica a los MLPs objetivo; el resto del checkpoint conserva BF16, por lo que el ahorro de memoria es parcial.
- PTQ sin calibracion: el uso de round-to-nearest model-free sin dataset de calibracion puede degradar la calidad frente a tecnicas con calibracion, aunque no se han publicado mediciones.
- Sesgos y alucinaciones: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas: no se declaran idiomas soportados.
- Licencia: MIT permite uso comercial, pero al ser un artefacto experimental sin validacion, su uso en produccion conlleva riesgo tecnico no cuantificado.
- Integridad de ficheros: es necesario mantener juntos config.json, todos los shards y el indice, el tokenizer, la plantilla de chat y la configuracion de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/deep-principle/Hydrogen-1.0-INT8-W8A8
- Modelo base: https://huggingface.co/deep-principle/Hydrogen-1.0
- Ficheros de auditoria y procedencia citados en la model card: conversion-provenance.json, conversion-probe.json, conversion-requirements.txt, real-weight-audit.json y SOURCE_README.md (disponibles en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
