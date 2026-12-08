# mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF es un conjunto de cuantizaciones en formato GGUF generado por mradermacher a partir del modelo original Luro-Nemotron-3.5-Bolt-E4B-Heretic, publicado por el usuario therealluro. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para inferencia local mediante llama.cpp y herramientas compatibles con GGUF, con el objetivo de reducir los requisitos de memoria del modelo base.

El modelo de origen se presenta como una variante "Heretic" de la familia Nemotron, con el sufijo E4B que sugiere una configuracion de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos. El repositorio incluye un amplio abanico de niveles de cuantizacion, desde IQ1_S hasta Q6_K, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales.

La relevancia de esta ficha radica en que el repositorio es practicamente nuevo (creado en diciembre de 2026) y no cuenta aun con descargas ni valoraciones, por lo que la informacion tecnica disponible es muy limitada. La model card se reduce a metadatos de cuantizacion y a la referencia al modelo base, sin especificaciones de arquitectura, licencia, idiomas ni benchmarks. Cualquier dato no confirmado se indica explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el sufijo E4B sugiere MoE con ~4B parametros activos) |
| Parametros totales | no disponible (el campo safetensors del repo base indica 2.192.734, valor no fiable para el modelo completo) |
| Parametros activos | no disponible (posible ~4B segun nomenclatura E4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El sufijo E4B en el nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros activos, pero este dato no esta confirmado por la model card. El termino "Nemotron" apunta a la familia de modelos desarrollada por NVIDIA, aunque la variante "Heretic" y el prefijo "Luro" indican una adaptacion o fine-tuning realizado por el usuario therealluro, sin que se detallen los datos de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO.

La aportacion tecnica concreta de este repositorio es la generacion de cuantizaciones i1 (importancia-matriz) mediante el pipeline de mradermacher, que produce versiones GGUF optimizadas con matrices de importancia ponderadas. La model card indica los metadatos `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma que la conversion se realizo desde pesos en formato Hugging Face. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se detalla en la model card.
- Razonamiento y matematicas: no confirmado en la informacion disponible.
- Generacion de codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible. El termino "Heretic" podria implicar ajustes de alineacion, pero no se documenta su efecto funcional.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipado y pruebas offline.
- Despliegue en entornos con VRAM limitada: las variantes IQ2_XXS e IQ1_S reducen el peso del modelo a unos pocos GB, utiles para pruebas en portatiles o mini-PC con GPU integrada, a costa de perdida de calidad.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de 20 niveles distintos, lo que facilita estudios de degradacion de calidad frente a tamano en pipelines de investigacion.
- Servicio de generacion de texto en servidores modestos: combinado con vLLM o llama.cpp server, las cuantizaciones Q5_K_M y Q6_K ofrecen un equilibrio razonable para APIs internas de baja concurrencia.
- Experimentacion con modelos de la familia Nemotron: util para investigadores que quieran probar variantes "Heretic" sin depender de los pesos completos en precision original.
- Integracion en flujos de trabajo con Ollama: el formato GGUF es directamente compatible con Ollama, lo que permite incorporar el modelo a asistentes locales de escritorio para tareas de redaccion o resumen.
- Fine-tuning ligero sobre cuantizaciones: aunque limitado, algunos frameworks permiten adaptar cuantizaciones GGUF para tareas especificas en hardware de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Las variantes IQ1_S e IQ2_XXS pueden ocupar entre 1 y 2 GB; Q4_K_M en torno a 3-4 GB; Q6_K cerca de 5-6 GB. Estimaciones orientativas basadas en el tamano nominal del modelo, no confirmadas por el autor.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mayores; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones caben en GPUs consumer con 8 GB o mas; las variantes IQ1 e IQ2 podrian ejecutarse incluso en GPUs con 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia, tamano o tarea con datos verificables.

## Limitaciones y advertencias

- Ausencia de licencia explicita: la model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible contactar con el autor o consultar el repositorio del modelo base antes de usarlo en produccion.
- Falta de documentacion tecnica: no se detallan arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas concretas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no es posible cuantificar su fiabilidad.
- Perdida de calidad por cuantizacion: las variantes IQ1 e IQ2 pueden degradar notablemente el rendimiento respecto al modelo original, especialmente en tareas de razonamiento y codigo.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no se pueden anticipar sesgos de genero, idioma o dominio.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria y el soporte disponible.
- El campo de parametros totales del repo base (2.192.734) resulta inconsistente con la nomenclatura E4B y no debe interpretarse como el tamano real del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
