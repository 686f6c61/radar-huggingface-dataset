# mangaba-ai/Mangaba-Qwen3.6-35B-A3B-GGUF

## Resumen

Mangaba-Qwen3.6-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por mangaba-ai dentro de su coleccion de modelos GGUF orientados a inferencia local. La ficha del repositorio indica que esta pensada para ejecutarse con llama.cpp, LM Studio, Ollama o el Mangaba Gateway, con enfasis en CPU y Apple Silicon. El modelo base es un Mixture of Experts (MoE) con 34.660.610.688 parametros totales segun los metadatos del Hub, lo que se corresponde con la nomenclatura comercial de 35B totales y 3B activos.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados listos para consumo de un modelo MoE de gran tamano en entornos sin GPU dedicada, manteniendo la licencia Apache 2.0 del modelo base, que permite uso comercial. El repositorio ocupa 22,4 GB y la model card atribuye explicitamente la cuantizacion al trabajo del equipo de Unsloth, con la curaduria y el branding a cargo de Mangaba AI. Los idiomas declarados son portugues (pt) e ingles (en), con etiquetas adicionales de pt-br y brasil.

Se trata de una derivacion de terceros, no de un modelo entrenado desde cero: no se publican en la informacion disponible detalles sobre el dataset de entrenamiento, el proceso de cuantizacion (imatrix, aunque aparece como tag) ni resultados de evaluacion propios de esta version GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nomenclatura A3B del modelo base; detalles de capas no disponibles |
| Parametros totales | 34.660.610.688 (aprox. 35B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la info) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; tag imatrix; niveles concretos (Q4_K_M, Q5_K_M, etc.) no disponibles |
| Idiomas soportados | pt, en (etiquetas adicionales: pt-br, brasil) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos segun la convencion de nombres 35B-A3B (35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token). No se ha publicado en la informacion disponible la configuracion detallada de capas, numero de expertos, dimension de atencion ni mecanismos de atencion especificos del modelo base.

Esta version concreta es el resultado de un proceso de cuantizacion a GGUF a partir de los pesos del modelo base, con el tag imatrix (matrices de importancia) presente en los metadatos. La model card atribuye la cuantizacion al equipo de Unsloth. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation y el tag conversational.
- Razonamiento y generacion de codigo en la medida que herede las capacidades del modelo base Qwen del que deriva (no detallado en la model card).
- Soporte multilingue en portugues e ingles, con etiquetas especificas de portugues de Brasil.
- Ejecucion local en CPU, Apple Silicon y GPU via llama.cpp.
- Compatible con LM Studio, Ollama y Mangaba Gateway.
- Endpoints compatibles (tag endpoints_compatible).
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en portugues para empresas brasilenas: el modelo esta etiquetado como conversacional y declarado en portugues, lo que lo hace adecuado para atencion y soporte en pt-br desplegado on-premises.
- Inferencia local sin GPU: al estar en GGUF y pensado para CPU y Apple Silicon, permite ejecutar un MoE de 35B totales en hardware de consumo con memoria suficiente.
- Prototipado rapido de aplicaciones de texto con llama.cpp: el comando llama-cli -hf permite descargar y ejecutar el modelo en una sola linea.
- Integracion en entornos con requisitos de privacidad: ejecutarse localmente con Ollama o LM Studio evita enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion GGUF sobre un modelo MoE de esta escala.
- Despliegue mediante Mangaba Gateway: orientado a empresas brasilenas con requisitos de soberania de datos.
- Generacion de contenido en portugues para casos de uso de marketing y soporte, sujeto al rendimiento que se observe en la practica (sin benchmarks publicados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de la degradacion que introduzca la cuantizacion respecto al modelo base original.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma oficial. El repositorio pesa 22,4 GB, lo que da una cota inferior practica de memoria de alrededor de 22-24 GB para cargar los pesos, mas la memoria de trabajo del contexto; al ser MoE con aparentemente ~3B activos, la velocidad puede ser relativamente favorable en CPU.
- Cabe en Apple Silicon de 32 GB o mas (serie M), y en equipos con 24 GB de VRAM en GPU si el archivo cuantizado elegido lo permite.
- GPU recomendadas: al ser un MoE de 35B totales, una RTX 4090 (24 GB) puede requerir cuantizaciones agresivas; GPUs de 48 GB (A6000) o 80 GB (A100, H100) ofrecen mas holgura. No hay recomendaciones oficiales publicadas.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Mangaba Gateway; tag de endpoints compatibles.
- Latencia y throughput: no disponibles. La model card indica "uso recomendado: inferencia local en CPU/Apple Silicon", sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Qwen3.6-35B-A3B-GGUF | 34,66B totales (MoE aprox. 3B activos) | no disponible | GGUF | apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (modelo base) | 34,66B totales (MoE) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Cuantizaciones GGUF de Unsloth del mismo base | no disponible | no disponible | GGUF | apache-2.0 | Hugging Face (referencia citada en la model card) |

Los datos de otras alternativas comparables de igual escala MoE no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no un modelo original: el rendimiento real dependerá del nivel de cuantizacion elegido y de la calidad del proceso imatrix, sin benchmarks publicados que lo avalen.
- Sesgos: no hay informacion sobre sesgos del modelo base ni de la derivacion. Los idiomas declarados son portugues e ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a este tipo de modelos y agravado potencialmente por la cuantizacion; no hay evaluaciones especificas.
- Licencia Apache 2.0 que permite uso comercial, pero la model card reclama propiedad intelectual sobre la cuantizacion y el card bajo la marca Mangaba AI, lo que puede plantear ambiguedades legales en uso comercial; el modelo base pertenece a sus autores originales.
- Atribucion: la cuantizacion deriva del trabajo del equipo Unsloth y asi se declara.
- El modelo esta en idioma portugues (pt-br) como foco principal; su calidad en castellano no esta documentada.
- El proyecto Mangaba AI figura en constitución (CNPJ pendiente), lo que puede afectar a soporte, mantenimiento y trazabilidad de la publicacion.
- No hay garantia de actualizaciones sobre este repositorio ni de que se mantenga el formato GGUF en versiones futuras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Coleccion Mangaba AI de modelos GGUF: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Todos los modelos Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
- Repositorio de branding/README: https://huggingface.co/spaces/mangaba-ai/README
