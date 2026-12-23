# Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw es una cuantizacion EXL3 de 3,12 bits por peso del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, realizada por Honkware con la herramienta BlockQuant. El modelo base es una variante "uncensored" y "abliterated" de arquitectura MoE con 95B parametros totales y 7B activos, y capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Esta version cuantizada ocupa 42,8 GB en disco y requiere aproximadamente 38,3 GiB de VRAM para inferencia.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de 95B parametros en hardware de gama alta de consumo o profesional con un coste de calidad medido: la cuantizacion a 3,12 bpw incrementa la perplejidad un 2,85% respecto al modelo sin cuantizar (PPL 5,97 frente a 5,81) con una divergencia KL media de 0,0309. El formato EXL3 esta disenado para ExLlamaV3, lo que habilita despliegues locales con TabbyAPI o text-generation-webui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; el modelo base incluye torre de vision y MTP drafter |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 7B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,12 bpw (codebook mul1, head bits 4, vision tower 6 bits, MTP drafter 6 bits); existen versiones hermanas a 2,12, 2,60, 3,60 y 4,12 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de 95B parametros totales con 7B activos, lo que implica que en cada token solo se activa una fraccion de los expertos. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO. El modelo base esta marcado como "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de abliteration para eliminar las direcciones de rechazo en el espacio de activaciones, reduciendo los filtros de seguridad del modelo original.

La cuantizacion EXL3 se realizo con BlockQuant y ExLlamaV3 1.7.4, con 250 filas y 2048 columnas de calibracion. Se cuantizan a 6 bits la torre de vision y el MTP drafter (Multi-Token Prediction), y a 4 bits las cabezas de atencion, mientras que los pesos principales usan un codebook mul1 a 3,12 bpw. La evaluacion de calidad se realizo sobre wiki2 con 10 secuencias de 2048 tokens frente a la referencia sin cuantizar.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text): el modelo base incluye torre de vision, cuantizada a 6 bits en esta version.
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored" / abliterated: el modelo base ha sido modificado para reducir rechazos, lo que afecta al comportamiento en conversaciones sensibles.
- Multi-Token Prediction (MTP drafter): el modelo base incluye un drafter MTP cuantizado a 6 bits, orientado a decodificacion especulativa.

## Casos de uso

- Despliegue local de un MoE de 95B en una unica GPU de 48 GB: con 38,3 GiB de VRAM, el modelo cabe en tarjetas como RTX A6000, RTX 6000 Ada o L40S, permitiendo inferencia local sin infraestructura de cluster.
- Servidor compatible con OpenAI mediante TabbyAPI: el formato EXL3 se integra con TabbyAPI, que expone una API HTTP compatible con clientes OpenAI, facilitando su sustitucion en aplicaciones existentes.
- Chat multimodal local: al conservar la torre de vision a 6 bits, el modelo puede procesar imagenes junto con texto en una interfaz como text-generation-webui, util para analisis de documentos escaneados o capturas de pantalla.
- Investigacion sobre modelos abliterated: el modelo permite estudiar el efecto de la abliteration y de la cuantizacion agresiva (3,12 bpw) en el comportamiento del modelo, con metricas de KL y perplejidad publicadas para comparar.
- Prototipado de pipelines de vision-lenguaje en entornos con GPU unica: para equipos que quieren evaluar un VLM de gran tamano sin acceso a clusters, esta cuantizacion reduce el requisito de VRAM a menos de 40 GiB.
- Evaluacion de trade-offs de cuantizacion: la coleccion de versiones hermanas (2,12 a 4,12 bpw) permite seleccionar el punto de equilibrio entre VRAM y calidad; por ejemplo, 2,60 bpw ocupa 31,8 GiB con un incremento de PPL del 6,08%, adecuado para GPUs de 32 GB.
- Generacion de texto conversacional sin filtros: para aplicaciones de investigacion o creativas que requieren un modelo con menos rechazos, el modelo base abliterated ofrece ese comportamiento, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica metricas de calidad de cuantizacion frente al modelo sin cuantizar (PPL de referencia 5,81) sobre wiki2, 10x2048:

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,12 | 30,2 GB | 26,5 GiB | 0,0585 | 0,1339 | 0,4735 | 6,65 | +14,5% |
| 2,60 | 35,9 GB | 31,8 GiB | 0,0253 | 0,0617 | 0,2214 | 6,16 | +6,08% |
| 3,12 (esta) | 42,8 GB | 38,3 GiB | 0,0134 | 0,0309 | 0,1081 | 5,97 | +2,85% |
| 3,60 | 48,5 GB | 43,6 GiB | 0,0080 | 0,0181 | 0,0631 | 5,89 | +1,41% |
| 4,12 | 54,6 GB | 49,2 GiB | 0,0047 | 0,0104 | 0,0347 | 5,86 | +0,88% |

## Requisitos de hardware

- VRAM estimada para inferencia: 38,3 GiB para esta version de 3,12 bpw (segun la model card).
- GPU recomendadas: RTX A6000 (48 GB), RTX 6000 Ada (48 GB) o L40S (48 GB) para esta cuantizacion; para las versiones de menor bpw, GPUs de 32 GB como RTX 5090 o A100 40 GB (2,60 bpw requiere 31,8 GiB).
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en ninguna de las versiones publicadas; la menor (2,12 bpw) requiere 26,5 GiB.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (cargador ExLlamaV3).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 7B parametros activos, el coste computacional por token es inferior al de un modelo denso de 95B, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparativa disponible es interna, entre las distintas cuantizaciones EXL3 del mismo modelo base (ver tabla de benchmarks). Como referencia de categoria, el modelo compite en el segmento de MoE de ~95B con ~7B activos y capacidad multimodal, pero no se dispone de datos de terceros para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": el modelo base ha sido modificado para reducir rechazos, lo que implica un mayor riesgo de generar contenido sensible, ofensivo o inapropiado. No es adecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto.
- La cuantizacion a 3,12 bpw introduce una degradacion medible: +2,85% de perplejidad y KL media de 0,0309 frente al modelo sin cuantizar. Para tareas sensibles a la precision, considerar 3,60 o 4,12 bpw.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto: no disponible; no se puede planificar el uso en conversaciones o documentos largos sin verificar la configuracion del modelo base.
- Licencia: mistral-5-ecosystem-open-weight-license, heredada del modelo base. Es necesario revisar los terminos del repositorio upstream para uso comercial; la cuantizacion no anade restricciones pero tampoco las elimina.
- Requiere ExLlamaV3: el formato EXL3 no es compatible con llama.cpp, Ollama, vLLM ni TGI; el despliegue esta limitado al ecosistema ExLlamaV3 (TabbyAPI, text-generation-webui).
- Recuento de parametros no verificado: el tamano de 95B totales y 7B activos proviene del nombre del modelo y no ha sido verificado en la informacion disponible.
- El repositorio tiene 160 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.12bpw
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemochonk-nano-95b-a7b-uncensored-exl3-6b264c204f572e3dc363b3f2
- Version 2,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.12bpw
- Version 2,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-2.60bpw
- Version 3,60 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-3.60bpw
- Version 4,12 bpw: https://huggingface.co/Honkware/NemoChonk-Nano-95B-A7B-Uncensored-exl3-4.12bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
