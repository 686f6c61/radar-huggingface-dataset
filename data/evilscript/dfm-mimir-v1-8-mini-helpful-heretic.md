# EvilScript/DFM-Mimir-v1.8-Mini-Helpful-heretic

## Resumen

DFM-Mimir-v1.8-Mini-Helpful-heretic es un ajuste fino (finetune) derivado de danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful, publicado por el usuario EvilScript en Hugging Face. Se trata de una variante "heretic" o "abliterated", es decir, un modelo al que se le ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los comportamientos de censura y obtener respuestas menos restrictivas en conversaciones.

El modelo emplea una arquitectura de tipo HRM-text (hierarchical reasoning model en variante text) con atencion de tipo prefix-lm, segun las etiquetas del repositorio, y cuenta con aproximadamente 703,6 millones de parametros en pesos completos. El repositorio ocupa 1,4 GB y se distribuye en formato safetensors bajo la libreria transformers, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face.

Su relevancia es limitada pero concreta: se trata de un derivado experimental, sin descargas ni likes registrados, orientado a experimentacion con modelos conversacionales sin censura sobre una base danesa. La ausencia de licencia declarada, de idiomas documentados y de benchmarks publicados obliga a tratarlo como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-text (hierarchical reasoning model, variante texto) con atencion prefix-lm |
| Parametros totales | 703.595.520 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia HRM-text, un diseno de razonamiento jerarquico aplicado a texto, con atencion de tipo prefix-lm. Los metadatos del Hub confirman un total de 703.595.520 parametros y un tamano de repositorio de 1,4 GB, coherente con pesos en precision de 16 bits. No se documenta el numero de capas, dimensiones de atencion, cabezas ni la longitud de contexto soportada.

El entrenamiento parte del checkpoint danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful, un modelo de la Danish Foundation Models orientado a conversacion. Sobre esa base se ha aplicado un proceso de tipo "heretic" o "abliterated", que en la practica consiste en identificar y ablacionar direcciones en el espacio de activaciones asociadas al rechazo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. No se proporcionan detalles sobre el dataset de ajuste, el numero de tokens de entrenamiento, la composicion de los datos ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la ablacion mencionada.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta "conversational".
- Comportamiento "uncensored" o "abliterated": respuestas con menor tasa de rechazo ante peticiones sensibles, como consecuencia de la ablacion de direcciones de rechazo.
- Razonamiento textual dentro del paradigma HRM-text con atencion prefix-lm.
- Soporte de endpoints compatibles (etiqueta "endpoints_compatible"), lo que permite servirlo a traves de la infraestructura de inferencia de Hugging Face.
- Capacidades multilingues: no disponibles; el modelo base es de origen danes, pero no se documenta la cobertura de idiomas del finetune.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion con modelos conversacionales sin censura: el modelo permite estudiar el efecto de la ablacion de direcciones de rechazo sobre la calidad y la seguridad de las respuestas, comparando directamente contra el checkpoint base DFM-Mimir-v1.8-Mini-Helpful.
- Investigacion sobre seguridad de modelos: util como caso de estudio para medir hasta que punto un finetune "heretic" degrada las salvaguardas del modelo original y que tipos de peticiones pasan a ser respondidas.
- Evaluacion de la tecnica de abliteracion: sirve para reproducir y auditar el procedimiento sobre una base concreta de 703 millones de parametros, con un coste de computo bajo.
- Generacion de texto en danes o escandinavo (si el modelo base conserva esas capacidades, no documentadas): util para prototipos de conversacion en esos idiomas en entornos de investigacion.
- Despliegue en entornos de laboratorio con GPU de consumo: con 703 millones de parametros, el modelo cabe en tarjetas de gama media en precision reducida, lo que facilita pruebas locales.
- Integracion via endpoints compatibles: al estar marcado como endpoints_compatible, puede servirse mediante la infraestructura de Hugging Face para demos internas, siempre que se acepten las condiciones de acceso restringido.
- Comparativas de modelos base pequenos: como referencia adicional en estudios comparativos de modelos conversacionales de menos de mil millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 703,6 millones de parametros, en FP16 se requieren aproximadamente 1,4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 0,7-1 GB y en 4 bits aproximadamente 0,4-0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en FP16; tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para lotes grandes o contexto largo, se recomienda RTX 4090 o una A100/H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con la API de Hugging Face Endpoints, y en principio vLLM o llama.cpp si se generan conversiones, aunque no se publican cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EvilScript/DFM-Mimir-v1.8-Mini-Helpful-heretic | 703,6 M | no disponible | no disponible | Finetune abliterated, acceso restringido |
| danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful | no disponible | no disponible | no disponible | Modelo base del anterior, sin ablacion |
| Otros modelos conversacionales <1B (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 360-500 M | 4K-32K segun modelo | Apache 2.0 / MIT en la mayoria | Licencias permisivas y benchmarks publicados |

La comparativa con alternativas de la misma categoria es limitada porque no se dispone de datos de rendimiento del modelo ni de su base. Frente a modelos conversacionales pequenos de proposito general, la diferencia principal es la modificacion "heretic" y el acceso restringido, no unas capacidades superiores documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo danes, es probable que herede sesgos culturales y linguisticos del corpus de entrenamiento original.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que permitan estimarlo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada y los idiomas soportados no estan documentados.
- Restricciones de licencia: la licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier uso en produccion.
- La ablacion de rechazo ("heretic"/"abliterated") elimina salvaguardas del modelo base, por lo que puede generar contenido inapropiado o danino; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una dependencia operativa para su descarga y despliegue.
- Sin descargas ni likes registrados y con fecha de creacion muy reciente: no existe validacion de la comunidad ni evidencia de estabilidad en produccion.
- No se publican cuantizaciones GGUF ni recetas de despliegue, lo que limita su uso directo en herramientas como Ollama o llama.cpp sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/DFM-Mimir-v1.8-Mini-Helpful-heretic
- Modelo base: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8-Mini-Helpful
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
