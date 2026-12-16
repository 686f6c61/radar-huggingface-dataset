# moltherm4/Qwen2.5-0.5B-Instruct

## Resumen

`moltherm4/Qwen2.5-0.5B-Instruct` es una copia publicada en Hugging Face del modelo Qwen2.5-0.5B-Instruct de Alibaba Cloud (Qwen Team), un modelo de lenguaje causal de 0,49 mil millones de parametros afinado por instrucciones. El repositorio reproduce la model card y la licencia Apache 2.0 del modelo original, y su uso practico es identico al del checkpoint de referencia `Qwen/Qwen2.5-0.5B-Instruct`.

El modelo resuelve tareas de generacion de texto y conversacion en un regimen de recursos muy bajo: con 494 millones de parametros totales (unos 360 millones sin contar embeddings) y 24 capas, puede ejecutarse en CPU, en GPUs de gama baja o incluso en dispositivos moviles. Qwen2.5 introduce mejoras frente a Qwen2 en conocimiento, codigo, matematicas, seguimiento de instrucciones y generacion de salidas estructuradas como JSON, ademas de soporte de contexto largo.

Su relevancia actual radica en ser una de las opciones mas ligeras de la familia Qwen2.5, util para prototipado rapido, entornos con restricciones de memoria, clasificacion y extraccion de informacion, o como componente auxiliar en pipelines mas grandes. La model card declara soporte multilingue de mas de 29 idiomas, aunque la metadata del Hub solo etiqueta `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, bias en QKV y embeddings atados |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (la model card menciona soporte general de hasta 128K en la familia y generacion de hasta 8K tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | Metadata del Hub: `en`. Model card: mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Capas | 24 |
| Cabezas de atencion | 14 para Q y 2 para KV (GQA) |
| Parametros sin embeddings | 0,36B |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 24 capas, atencion con query-key-value bias, atencion grouped-query (GQA) con 14 cabezas de query y 2 de key/value, RoPE para codificacion posicional, activacion SwiGLU y normalizacion RMSNorm. Los embeddings de entrada y salida estan atados, lo que reduce el numero de parametros efectivos a unos 360 millones sin contar la matriz de embeddings.

El entrenamiento sigue el esquema de Qwen2.5: fase de preentrenamiento seguida de post-entrenamiento con ajuste por instrucciones. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La familia Qwen2.5 declara mejoras en conocimiento, codigo y matematicas gracias a modelos expertos especializados en esos dominios, mayor robustez frente a system prompts diversos y mejor generacion de texto largo y estructurado.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Seguimiento de instrucciones y generacion de salidas estructuradas, especialmente JSON.
- Comprension de datos estructurados como tablas.
- Generacion de texto largo (la model card cita mas de 8K tokens en la familia; generacion hasta 8192 tokens en este modelo).
- Capacidades de codigo y matematicas mejoradas respecto a Qwen2, segun la model card.
- Soporte multilingue declarado de mas de 29 idiomas, aunque la metadata del Hub solo marca `en`.
- Compatibilidad con `text-generation-inference` y endpoints compatibles.
- No se menciona soporte de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo cabe en memoria muy reducida y permite iterar sobre prompts y plantillas de chat sin infraestructura GPU dedicada, usando `transformers` o `text-generation-inference`.
- Extraccion de informacion estructurada: su capacidad declarada para generar JSON y entender tablas lo hace adecuado para convertir texto libre en registros estructurados en pipelines de ingestion de datos.
- Clasificacion y etiquetado de texto a escala: con 0,49B de parametros se puede desplegar en CPU o GPU de gama baja para tareas de moderacion, enrutamiento o categorizacion con coste por inferencia minimo.
- Generacion asistida en entornos con restricciones de memoria: escenarios de edge computing, aplicaciones de escritorio o contenedores ligeros donde no cabe un modelo de 7B o superior.
- Componente auxiliar en sistemas multi-modelo: puede actuar como generador de borradores, reformulador o filtro previo antes de invocar un modelo mayor, reduciendo coste total.
- Educacion e investigacion: util como modelo de referencia para experimentos de cuantizacion, destilacion o evaluacion de tecnicas de ajuste fino con requisitos de hardware minimos.
- Generacion de texto multilingue ligera: aunque la metadata solo etiqueta ingles, la model card declara cobertura de mas de 29 idiomas, lo que permite tareas basicas de traduccion o generacion en varios idiomas con validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 (`https://qwenlm.github.io/blog/qwen2.5/`) y a la documentacion de velocidad (`https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html`) para cifras detalladas, pero no incluye tablas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 1 GB para pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, alrededor de 0,5-0,7 GB; en 4 bits, por debajo de 0,5 GB. Estas cifras son estimaciones basadas en el tamano de parametros, no datos publicados en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en GPUs de datacenter como A100 o H100, aunque estan infrautilizadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`), y herramientas estandar compatibles con safetensors como vLLM, llama.cpp u Ollama tras conversion a GGUF (no confirmado en la informacion proporcionada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card enlaza a la documentacion de speed benchmark de Qwen para cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (original) | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-0.5B-Instruct`) |
| `moltherm4/Qwen2.5-0.5B-Instruct` (este repo) | 0,49B | 32.768 tokens | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen2-0.5B-Instruct | 0,49B | 32.768 tokens (familia Qwen2) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 0,36B | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a datos de parametros y licencia; no hay resultados de benchmarks en la informacion proporcionada para comparar rendimiento entre alternativas. Este repositorio es funcionalmente equivalente al checkpoint oficial de Qwen, con la salvedad de que no tiene descargas ni likes registrados y su model card es una copia de la original.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de 0,49B, su conocimiento factual es limitado y la probabilidad de generar afirmaciones incorrectas es alta; no debe usarse como fuente de verdad sin verificacion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al tratarse de un modelo pequeno entrenado con datos web, es esperable que herede sesgos de esos datos.
- Limitaciones de contexto e idioma: aunque la model card declara 32.768 tokens de contexto y mas de 29 idiomas, la metadata del Hub solo etiqueta `en`; el rendimiento real en idiomas distintos del ingles no esta verificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene conservar el aviso de licencia del modelo original.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y su model card es una copia de la del modelo oficial; para produccion se recomienda usar el checkpoint oficial `Qwen/Qwen2.5-0.5B-Instruct` para garantizar procedencia y soporte.
- Requiere `transformers>=4.37.0`; con versiones anteriores se produce el error `KeyError: 'qwen2'`.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento; no asumir estas capacidades sin validacion empirica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moltherm4/Qwen2.5-0.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo original afinado: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
