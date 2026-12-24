# kimhyunwoo/Spark-35B-A3B-Ko

## Resumen

Spark-35B-A3B-Ko es una cuantizacion GGUF del modelo Qwen4-35B-A3B en su variante sin censura (AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF), adaptada por el usuario kimhyunwoo con un enfasis declarado en coreano y en el dominio de vehiculos. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que lo situa en la categoria de modelos dispersos de alta eficiencia de inferencia.

El modelo esta orientado a conversacion multi-turno y a tool calling, con soporte de los idiomas coreano e ingles. Su publicacion es reciente (diciembre de 2026) y cuenta con un historial de adopcion nulo en el momento de la consulta (0 descargas, 0 likes), por lo que debe considerarse una variante experimental de la comunidad mas que un modelo validado en produccion.

Su relevancia radica en el formato de publicacion: pesos GGUF con cuantizacion imatrix, compatibles con llama.cpp, lo que permite ejecutar un MoE de 35B en hardware de consumo con cuantizaciones agresivas. No obstante, el acceso esta restringido mediante gating y el repositorio ocupa 324,7 GB, lo que indica la inclusion de multiples variantes de cuantizacion en un mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer (no se detalla la configuracion interna) |
| Parametros totales | 35.000 millones (56.376.690.560 parametros segun metadatos del Hub) |
| Parametros activos | 3.000 millones (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no detalladas) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Spark-35B-A3B-Ko es una derivacion cuantizada de Qwen4-35B-A3B, un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura MoE permite que cada token active solo una fraccion de los expertos, reduciendo el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Los metadatos del Hub reportan 56.376.690.560 parametros de pesos completos, cifra que no coincide exactamente con la denominacion comercial de 35B; no se proporciona explicacion de la discrepancia.

El proceso de entrenamiento original del modelo base Qwen4-35B-A3B no se detalla en la informacion disponible: no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La variante AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF indica una modificacion orientada a eliminar mecanismos de rechazo, pero no se documenta la metodologia empleada (abliteracion, fine-tuning, etc.). La capa de cuantizacion de kimhyunwoo utiliza imatrix, una tecnica de cuantizacion guiada por matriz de importancia que reduce el error en cuantizaciones de baja precision, aunque no se detallan los niveles de bits disponibles.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Tool calling y function calling, segun los tags del repositorio.
- Razonamiento multi-turno en contexto de conversacion.
- Soporte de agentes y razonamiento multi-paso (declarado por el tag tool-calling y el uso previsto de endpoints compatibles).
- Capacidad especializada en dominio de vehiculos (tag vehicle), aunque no se documenta el alcance exacto.
- Variante sin censura del modelo base, orientada a reducir rechazos en consultas.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional en coreano: el modelo puede gestionar dialogos multi-turno en coreano con un modelo MoE que activa solo 3B de parametros por token, lo que reduce el coste por consulta en despliegues self-hosted.
- Integracion de tool calling en aplicaciones de soporte: los tags de tool-calling indican que el modelo puede invocar funciones externas, adecuado para automatizar consultas a bases de datos o APIs en flujos de atencion al cliente.
- Dominio de vehiculos: el tag vehicle sugiere uso en consultas tecnicas sobre automocion (diagnostico, mantenimiento, especificaciones), aunque no se documenta el dataset de especializacion.
- Despliegue en CPU o GPU de consumo: el formato GGUF con imatrix permite ejecutar el modelo en llama.cpp sobre hardware modesto, util para prototipado y entornos sin acceso a GPU de datacenter.
- Evaluacion de modelos sin censura: investigadores que necesitan comparar el comportamiento de una variante abliterada frente al modelo base pueden usar esta publicacion como referencia reproducible.
- Generacion de codigo y scripts con soporte de herramientas: el modelo puede integrarse en pipelines que requieran llamadas a funciones estructuradas, aunque no hay benchmarks que validen su rendimiento en codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras concretas. Para un MoE de 35B totales y 3B activos, las cuantizaciones GGUF de 4 bits requeririan aproximadamente 18-20 GB de VRAM, y las de 8 bits alrededor de 35-40 GB; estas cifras son estimaciones basadas en el tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por tamano, un despliegue en cuantizacion 4 bits encajaria en RTX 4090 (24 GB) o A6000 (48 GB); las variantes de mayor precision requeririan A100 80 GB o H100.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones de 4 bits o inferiores en GPUs con 24 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama, y servidores compatibles con endpoints (tag endpoints_compatible). No se menciona soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-35B-A3B-Ko | 35B (56,4B reportados) | 3B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B | 3B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento, contexto ni benchmarks del modelo base Qwen4-35B-A3B ni de la variante Uncensored en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen el riesgo; al ser una variante sin censura, la probabilidad de generar contenido inapropiado o inventado puede ser mayor.
- Sesgos conocidos: no disponibles. No hay documentacion sobre sesgos de genero, etnia o dominio.
- Limitaciones de contexto e idioma: solo se declaran coreano e ingles; el contexto maximo no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero la variante Uncensored del modelo base no documenta si mantiene la misma licencia; conviene verificar los terminos del modelo base antes de uso comercial.
- Acceso restringido: el repositorio esta gated y requiere aceptar condiciones en Hugging Face, lo que limita la distribucion automatica en pipelines.
- Tamano del repositorio: 324,7 GB, lo que implica coste de almacenamiento y descarga considerable.
- Historial de adopcion nulo (0 descargas, 0 likes) y ausencia de benchmarks: no recomendable para produccion sin validacion propia.
- La discrepancia entre la denominacion 35B y los 56,4B de parametros reportados en metadatos no esta explicada.

## Enlaces

- Hugging Face: https://huggingface.co/kimhyunwoo/Spark-35B-A3B-Ko
- Modelo base (Uncensored GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
