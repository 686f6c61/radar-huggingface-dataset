# Ara41/Qwen2.5-Coder-3B-Instruct-GGUF

## Resumen

Ara41/Qwen2.5-Coder-3B-Instruct-GGUF es una republicacion en formato GGUF del modelo Qwen2.5-Coder-3B-Instruct, la variante de 3.090 millones de parametros (2.770 millones sin embeddings) de la familia Qwen2.5-Coder desarrollada por Alibaba Cloud. Es un modelo causal de lenguaje especializado en codigo, afinado con instrucciones, pensado para generacion de codigo, razonamiento sobre codigo y correccion de errores en entornos con recursos limitados.

El modelo parte del Qwen2.5 base y se entrena con 5,5 billones de tokens que incluyen codigo fuente, datos de vinculacion texto-codigo y datos sinteticos. La arquitectura es un transformer con RoPE, SwiGLU, RMSNorm, sesgo QKV en la atencion y embeddings atados, con 36 capas y atencion GQA (16 cabezas para Q y 2 para KV). La ventana de contexto completa es de 32.768 tokens en esta version GGUF.

Su relevancia practica radica en que ofrece capacidades de asistencia de codigo en un tamano de 3B que cabe en GPU de consumo y en CPU mediante cuantizacion, con pesos listos para llama.cpp y despliegue en endpoints compatibles. La licencia es qwen-research, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atencion GQA (16 cabezas Q, 2 KV), sesgo QKV y embeddings atados |
| Parametros totales | 3,09B (3.397.103.616 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (131.072 con YARN solo en vLLM con modelos no GGUF) |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | qwen-research (etiquetada como "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Modelo causal de tipo transformer con 36 capas, RoPE, SwiGLU, RMSNorm, sesgo QKV en la atencion y embeddings de palabras atados. Usa atencion con consultas agrupadas (GQA) con 16 cabezas para queries y 2 para keys/values, lo que reduce el coste de memoria en inferencia. Los parametros totales son 3,09B, de los cuales 2,77B son no-embedding.

El entrenamiento cubre preentrenamiento y postentrenamiento. Segun la model card, la familia Qwen2.5-Coder amplia el entrenamiento a 5,5 billones de tokens que incluyen codigo fuente, datos de vinculacion texto-codigo y datos sinteticos, sobre la base del Qwen2.5 general. La version instruct tiene afinado postentrenamiento para conversacion; la model card no detalla la composicion exacta del dataset ni si se aplicaron RLHF o DPO en esta variante de 3B.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, con mejoras declaradas en generacion, razonamiento y correccion de codigo.
- Razonamiento sobre codigo y depuracion (code fixing).
- Mantiene competencias de matematicas y conocimiento general heredadas de Qwen2.5.
- Afinado para conversacion (chat) en modo instruct.
- Capacidad de base para aplicaciones de agentes de codigo (code agents), segun la model card.
- Soporte de contexto de hasta 32.768 tokens (YARN para 131.072 solo en vLLM con pesos no GGUF).
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo puede integrarse en extensiones estilo Continue o llama.cpp server para sugerir lineas y funciones en tiempo real, con coste de VRAM bajo gracias a cuantizacion q4_K_M.
- Correccion de errores en scripts: dado un fragmento con sintaxis o logica incorrecta, el modelo propone una version corregida y justifica el cambio, gracias a su entrenamiento en code fixing.
- Generacion de tests unitarios: puede escribir pruebas a partir de una funcion o firma dada y ejecutarse en pipelines de integracion continua en entornos con recursos limitados.
- Documentacion y explicacion de codigo heredado: en tareas de revision de repositorios legacy, el modelo resume funciones y genera comentarios explicativos en lengua inglesa.
- Asistente local sobre CPU: cuantizaciones q4_0 o q4_K_M permiten ejecutar el modelo en portatiles sin GPU para desarrolladores que quieren privacidad de codigo sin salida a la nube.
- Prototipado rapido de scripts de automatizacion: para generar scripts de shell o Python ad-hoc para tareas administrativas en entornos de desarrollo.
- Servicios de microasistencia en endpoints compatibles: la licencia y los tags indican compatibilidad con endpoints, por lo que puede servir como modelo auxiliar de codigo en APIs internas de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de la familia Qwen2.5-Coder y a la documentacion de Qwen para resultados detallados, pero no incluye cifras concretas por variante de 3B en el material proporcionado. No se deben asumir numeros de MMLU, HumanEval o GSM8K sin consultar esas fuentes.

## Requisitos de hardware

- VRAM estimada: alrededor de 2-2,5 GB con q4_K_M para el modelo en memoria, mas overhead de contexto KV (la atencion GQA reduce dicho overhead). Para q8_0, aproximadamente 3,5-4 GB. En fp16 completos, unos 6-7 GB.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 3050, RTX 4090 sin necesidad de cuantizar). En datacenter, A100 y H100 lo ejecutan con holgura pero sobran para un modelo 3B.
- Cabe en GPU de consumo: si, en casi todas las RTX y en GPUs integradas modernas con memoria unificada.
- Opciones de despliegue: llama.cpp (recomendado por la model card, con `llama-cli` y modo conversacion con `-co -cnv`), Ollama y cualquier wrapper sobre llama.cpp; vLLM para pesos originales (no GGUF) y soporte de YARN para contexto extendido.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card remite a los benchmarks de velocidad de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct (GGUF, Ara41) | 3,09B | 32.768 tokens | qwen-research | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en esta busqueda | qwen-research | Hugging Face (familia Qwen) |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta busqueda | qwen-research | Hugging Face (familia Qwen) |
| CodeQwen1.5-7B (predecesor) | 7B | no disponible en esta busqueda | no disponible en esta busqueda | Hugging Face (familia Qwen) |

Los datos de comparativa de parametros y contexto de las alternativas no figuran en la informacion proporcionada mas alla de lo indicado; el blog y el paper de la familia Qwen2.5-Coder contienen las cifras oficiales completas.

## Limitaciones y advertencias

- Licencia qwen-research: no es una licencia permisiva; su uso comercial esta restringido y requiere revisar los terminos del enlace de licencia en la model card. No debe usarse en produccion comercial sin comprobar el permiso.
- Idioma: la model card declara unicamente ingles; es previsible un rendimiento inferior en castellano y otros idiomas.
- La variante GGUF no soporta YARN para extension de contexto en llama.cpp; solo vLLM con pesos no GGUF permite 131.072 tokens.
- Modelo de 3B: esperable mayor tasa de alucinacion en APIs inventadas, dependencias inexistentes y codigo no ejecutable frente a variantes de 14B y 32B.
- Este repositorio es una republicacion de terceros (Ara41) con 0 descargas y 0 likes; no es el repositorio oficial de Qwen, por lo que conviene verificar la procedencia de los pesos antes de integrarlos en pipelines.
- La model card esta orientada a la familia general y no detalla el postentrenamiento especifico de la variante de 3B, por lo que el comportamiento conversacional puede diferir de las variantes mayores.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; en cualquier caso, el modelo puede reproducir sesgos presentes en datos de codigo publico.

## Enlaces

- Hugging Face: https://huggingface.co/Ara41/Qwen2.5-Coder-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct-GGUF/blob/main/LICENSE
- Blog de la familia: https://qwenlm.github.io/blog/qwen2.5-coder-family/
- GitHub: https://github.com/QwenLM/Qwen2.5-Coder
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Guia de llama.cpp: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- llama.cpp: https://github.com/ggerganov/llama.cpp
