# mradermacher/custos-1.1-GGUF

## Resumen

custos-1.1-GGUF es la distribucion en formato GGUF del modelo custos-1.1 desarrollado por QianqianTech, publicada por el usuario mradermacher, especializado en generar cuantizaciones estaticas de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El repositorio contiene unicamente los pesos cuantizados en diversos niveles (de Q2_K a Q8_0, ademas de f16 e IQ4_XS), no el modelo original ni su model card completa.

El modelo base cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones), lo que lo situa en la categoria de modelos de tamano medio aptos para inferencia en GPU de consumo con cuantizaciones agresivas. La informacion disponible sobre arquitectura, datos de entrenamiento, licencia e idiomas es practicamente nula: la model card del repositorio GGUF se limita a indicar que se trata de cuantizaciones estaticas del modelo original alojado en QianqianTech/custos-1.1.

Su relevancia es limitada y practica: sirve para desplegar el modelo base en entornos locales con llama.cpp u Ollama sin necesidad de convertir pesos manualmente. Al no haber descargas ni likes registrados y carecer de documentacion tecnica, debe tratarse como un artefacto de conveniencia mas que como un modelo evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo original) |

## Arquitectura y entrenamiento

No disponible. La informacion proporcionada no incluye detalles sobre la arquitectura del modelo base (tipo de transformer, atencion, posible mezcla de expertos), el volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato estructural cierto es el numero de parametros del modelo original en safetensors (9.197.093.888).

Lo unico documentado en el repositorio es el proceso de cuantizacion: se generaron cuantizaciones estaticas a partir de QianqianTech/custos-1.1 mediante el pipeline de mradermacher, con la etiqueta interna de version de cuantizacion 2 y conversion desde formato Hugging Face.

## Capacidades

- Generacion de texto conversacional: la unica etiqueta funcional presente en el repositorio es "conversational", lo que sugiere un modelo ajustado para dialogo.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta "endpoints_compatible", indicando que puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional: al estar en formato GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en una estacion de trabajo, usando la cuantizacion Q4_K_M como equilibrio entre calidad y memoria para un modelo de 9,2 B.
- Prototipado rapido de chatbots: la etiqueta "conversational" y la compatibilidad con endpoints permiten montar un servicio de dialogo de prueba sin gestionar la conversion de pesos.
- Experimentacion en entornos sin GPU dedicada: las cuantizaciones Q2_K y Q3_K_S reducen el peso a un rango manejable por CPU con RAM convencional, adecuado para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes, lo que permite medir la degradacion de calidad entre Q2_K y Q8_0 sobre el mismo modelo base en tareas de generacion.
- Integracion en pipelines de inferencia con llama.cpp: util para equipos que ya usan el ecosistema GGUF y quieren incorporar este modelo sin escribir codigo de conversion.
- Base para fine-tuning ligero posterior: partir de los pesos f16 del repositorio para adaptaciones con LoRA en entornos con recursos limitados, dado el tamano moderado del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas cache KV, sin margen adicional): Q2_K en torno a 3,5-4 GB; Q4_K_M en torno a 5,5-6,5 GB; Q8_0 en torno a 10 GB; f16 en torno a 18,5 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 y f16; A100 o H100 para despliegues concurrentes de alta throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y superiores; las cuantizaciones Q2_K y Q3_K pueden ejecutarse parcial o totalmente en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere tambien despliegue via endpoints de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| custos-1.1 (este) | ~9,2 B | no disponible | no disponible | GGUF, safetensors (original) |
| Qwen3-8B | ~8 B | no disponible en la informacion | no disponible | GGUF via mradermacher y otros |
| Qwen3-30B-A3B | ~30 B (MoE) | no disponible en la informacion | no disponible | GGUF via mradermacher |

La comparacion se limita a la categoria por tamano; no hay datos de rendimiento del modelo custos-1.1 que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Licencia desconocida: no se puede confirmar si el uso comercial esta permitido; debe consultarse el repositorio original QianqianTech/custos-1.1 antes de cualquier despliegue.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; sin benchmarks ni evaluaciones publicadas no es posible acotarlo.
- Sesgos: no evaluados ni documentados.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Degradacion por cuantizacion: las variantes Q2_K y Q3_K_S pueden perder calidad de forma notable en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Sin garantia de mantenimiento: el repositorio se creo y actualizo en una unica fecha (12 de diciembre de 2026), sin historial posterior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/custos-1.1-GGUF
- Modelo original: https://huggingface.co/QianqianTech/custos-1.1
- Perfil del cuantizador en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub del cuantizador: https://github.com/mradermacher
- Solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
