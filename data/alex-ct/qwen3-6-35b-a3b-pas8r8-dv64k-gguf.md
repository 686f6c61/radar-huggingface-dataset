# Alex-CT/Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF

## Resumen

Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario Alex-CT. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.639.469.184 parametros totales y aproximadamente 3B parametros activos por token, segun indica la model card. El autor lo describe como una build personal de llama.cpp proveniente de su home lab, publicada para que sus contactos puedan probarla.

La particularidad de esta publicacion no es el modelo base, sino el runtime y las optimizaciones que incorpora: el autor incluye un draft MTP (multi-token prediction) con vocabulario reducido a 64k tokens (dv64k) para decodificacion especulativa, un router en F16 (ffn_gate_inp) y un proyector de vision en Q8_0 que habilita capacidad multimodal. Ademas, requiere un fork especifico de llama.cpp con parches orientados a GPUs Pascal y soporte de decodificacion especulativa MTP.

Es relevante para desarrolladores que trabajen con hardware antiguo (GPUs Pascal como la serie GTX 10xx o Tesla P40/P100) o que quieran experimentar con decodificacion especulativa MTP en un MoE de 35B. No obstante, al ser una publicacion de tipo personal con cero descargas y cero likes en el momento de la consulta, debe tratarse con cautela en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (segun modelo base Qwen3.6-35B-A3B) |
| Parametros totales | 35.639.469.184 (35,6B) |
| Parametros activos | ~3B (indicado en la model card: "35B total / 3B active") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con router en F16; proyector de vision en Q8_0; esquema "pas8r8" (no detallado en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, un Mixture of Experts de 35,6B parametros totales con aproximadamente 3B activos por token. La model card del autor no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card original de Qwen, no incluida en la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta es la integracion de un draft MTP con vocabulario reducido a 64k tokens (dv64k) para decodificacion especulativa, junto con un router en F16 (ffn_gate_inp) para preservar precision en la seleccion de expertos. El autor indica que la build esta pensada para un fork de llama.cpp con optimizaciones para GPUs Pascal (https://github.com/AlexSkellington/llama.cpp-pascal) y que el draft MTP requiere el runtime `-lp45` o superior. No se especifica el esquema exacto de cuantizacion "pas8r8" mas alla de lo que sugiere el nombre.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Capacidad multimodal: procesamiento de imagenes mediante el proyector `mmproj-Q8_0.gguf` (vision).
- Decodificacion especulativa MTP con draft de vocabulario reducido (dv64k), orientada a acelerar la inferencia.
- Razonamiento y generacion de codigo: heredados del modelo base Qwen3.6-35B-A3B (no detallados en la model card de esta cuantizacion).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (probable por herencia del modelo base, pero no verificado).

## Casos de uso

- Experimentacion con decodificacion especulativa MTP: el modelo incluye un draft dv64k especificamente disenado para probar esta tecnica en un MoE de 35B, util para investigadores que quieran medir ganancias de throughput frente a decodificacion autoregresiva estandar.
- Inferencia en GPUs Pascal: el fork de llama.cpp del autor incorpora optimizaciones para esta generacion de GPUs, lo que permite desplegar un MoE de 35B en hardware como Tesla P40 o GTX 1080 Ti alli donde otras builds no estarian optimizadas.
- Procesamiento de imagenes con presupuesto de VRAM ajustado: el proyector de vision en Q8_0 (583 MB) permite anadir capacidad multimodal sin cargar un segundo modelo completo, adecuado para tareas de descripcion de imagenes o extraccion de informacion visual en entornos locales.
- Prototipado conversacional en local: con 19 GB para el modelo principal en GGUF, es viable ejecutarlo en estaciones de trabajo con 24 GB de VRAM, sirviendo como banco de pruebas para asistentes conversacionales antes de migrar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto del router en F16 y del esquema pas8r8 en la calidad de salida frente a cuantizaciones estandar del mismo modelo base.
- Educacion y experimentacion en MoE: al tener solo ~3B parametros activos, permite estudiar el comportamiento de un MoE grande en hardware modesto, observando como se distribuye la carga entre expertos.
- Integracion en pipelines llama.cpp existentes: al ser GGUF y declarar compatibilidad con endpoints, puede insertarse en flujos que ya usan llama.cpp o servidores compatibles, siempre que se aplique el fork requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 19 GB; el proyector de vision anade 583 MB. Para inferencia completa con vision se recomienda un minimo de 24 GB de VRAM, dejando margen para el contexto KV cache.
- GPU recomendadas: el autor orienta la build a GPUs Pascal (GTX 10xx, Tesla P40, P100). Para uso general, una RTX 3090 o RTX 4090 (24 GB) es el minimo comodo; A100 o H100 para despliegues con contexto largo o concurrencia.
- Cabe en consumer GPU: si, en GPUs de 24 GB (RTX 3090, RTX 4090) con el modelo principal; en GPUs de 16 GB no cabria sin offloading a RAM.
- Opciones de despliegue: llama.cpp con el fork https://github.com/AlexSkellington/llama.cpp-pascal (runtime `-lp45` o superior). No se garantiza compatibilidad con vLLM, TGI u Ollama en su version upstream, dado que la build esta parcheada.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP deberia mejorar el throughput respecto a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-pas8r8-dv64k (este) | 35,6B | ~3B | no disponible | Apache-2.0 | GGUF | Build personal con MTP dv64k y fork Pascal |
| Qwen/Qwen3.6-35B-A3B (base) | 35,6B | ~3B | no disponible | Apache-2.0 | safetensors | Modelo original, sin cuantizar; requiere runtime estandar |
| Otras cuantizaciones GGUF del mismo base | 35,6B | ~3B | no disponible | Apache-2.0 | GGUF | Sin MTP dv64k ni optimizaciones Pascal; compatibles con llama.cpp upstream |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Publicacion de tipo personal: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Requiere un fork especifico de llama.cpp: no funcionara correctamente con llama.cpp upstream ni con la mayoria de servidores de inferencia estandar (vLLM, TGI, Ollama), lo que limita su portabilidad.
- El esquema de cuantizacion "pas8r8" no esta documentado en detalle; se desconoce la perdida de calidad exacta frente al modelo base en safetensors.
- El draft MTP con vocabulario reducido a 64k puede introducir degradacion en tareas que dependan de tokens fuera de ese vocabulario; no se aportan evaluaciones al respecto.
- Riesgo de alucinacion y sesgos: no evaluados en esta publicacion; deben asumirse los del modelo base Qwen3.6-35B-A3B, no documentados aqui.
- Idiomas soportados no especificados en la model card; no se puede garantizar cobertura multilingue concreta.
- Sin datos de benchmarks, latencia ni throughput: no apta para decisiones de produccion sin evaluacion propia.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de un fork no mantenido oficialmente anade riesgo de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Alex-CT/Qwen3.6-35B-A3B-pas8r8-dv64k-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fork de llama.cpp del autor: https://github.com/AlexSkellington/llama.cpp-pascal
