# goldnode/gemma-4-12B-it-gnde-GGUF

## Resumen
Gemma 4 12B (it) es un modelo de generacion de texto de 12.000 millones de parametros desarrollado por Google, publicado en su version instruct (`google/gemma-4-12B-it`) bajo licencia Apache 2.0. Esta ficha cubre la cuantizacion GGUF `gemma-4-12B-it-gnde`, publicada por el usuario goldnode el 18 de diciembre de 2026, que redistribuye los pesos del modelo base en formatos comprimidos optimizados para tarjetas graficas de gama media y baja (8-16 GB de VRAM).

El problema que resuelve esta publicacion concreta es el de ejecutar un modelo de 12B en consumer GPUs: las cuantizaciones estandar `Q3_K_M` y `Q4_K_M` quedan en 6,09 GB y 7,38 GB respectivamente, y la variante `gnde` reduce el tamano o mejora la fidelidad respecto al modelo original mediante una matriz de importancia (imatrix) y una seleccion de formatos guiada por medicion. Segun la model card, el archivo `Q3_K_M` ocupa 6,03 GB (frente a 6,09 GB del estandar) y mejora la coincidencia de siguiente token del 81,6 % al 83,3 %, mientras que `Q4_K_M` mantiene 7,38 GB y sube la coincidencia del 87,8 % al 88,8 %.

Es relevante porque permite desplegar un modelo instructivo de 12B en hardware modesto (por ejemplo, una RTX 5060 Ti de 16 GB a 52-62 tokens/s en llama.cpp) manteniendo una divergencia KL media de 0,224-0,410 respecto al modelo a precision completa, con soporte directo en llama.cpp, Ollama, LM Studio y tensrun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 11.907.350.576 (≈12B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens medidos en la model card (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M (GGUF con imatrix; disponibles tambien en el repo principal cuantizaciones estandar segun la model card) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (Gemma 4 terms) |
| Formato de pesos | GGUF (safetensors del modelo original no incluidos en este repo) |

## Arquitectura y entrenamiento
El modelo base `google/gemma-4-12B-it` es un modelo de lenguaje de 12B parametros de la familia Gemma 4 de Google, ajustado para instrucciones ("it"). La informacion proporcionada no detalla la arquitectura interna (atencion, capas, cabezas, uso de attention linear o decodificacion especulativa) ni los datos de entrenamiento, numero de tokens, composicion del dataset o proceso de alineacion (RLHF/DPO).

Esta publicacion concreta (`gnde`) no es un fine-tune: se obtiene a partir de los pesos a precision completa del modelo original mediante cuantizacion GGUF. La innovacion tecnica documentada es el uso de una matriz de importancia generada con los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0) y la seleccion, por medicion, de los formatos de cuantizacion mas adecuados para cada tamano, en lugar de aplicar las reglas fijas estandar de llama.cpp. El resultado son archivos que, segun la model card, son iguales o mas pequenos que el estandar del mismo nombre y mas cercanos al modelo original.

## Capacidades
- Generacion de texto conversacional: el pipeline es text-generation y el modelo es la version instruct ("it"), orientada a dialogos y respuestas a instrucciones.
- Razonamiento y matematicas: capacidades esperables en un modelo instructivo de la familia Gemma 4, aunque no se detallan en la informacion proporcionada.
- Generacion de codigo: no se documenta explicitamente en la informacion proporcionada.
- Tool calling / function calling: no se documenta en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no se documenta en la informacion proporcionada.
- Multilingue: los idiomas soportados no estan disponibles en la informacion proporcionada.
- Etiquetas think: la model card no menciona etiquetas think de razonamiento.
- Compatibilidad de despliegue: soporta los endpoints compatibles con GGUF (llama.cpp, Ollama, LM Studio, tensrun).
- Comportamiento y guardrails: identicos al modelo original, ya que no es un fine-tune.

## Casos de uso
- Asistente conversacional local en un portatil o sobremesa con GPU de 8 GB: usar el archivo `Q3_K_M` (6,03 GB) con 8k de contexto deja aproximadamente 1 GB libre para el escritorio y permite ejecutar el modelo integramente en la GPU.
- Despliegue en GPU de 10 GB: el archivo `Q4_K_M` (7,38 GB) se ajusta a tarjetas de 10 GB con 8k de contexto, ofreciendo mayor fidelidad (88,8 % de coincidencia de siguiente token) que el estandar.
- Servidor de inferencia con Ollama o llama-server: lanzar `ollama run hf.co/goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M` o `llama-server -hf` para exponer el modelo a traves de una API compatible.
- Aplicaciones de escritorio con LM Studio: cargar el GGUF directamente para prototipado y pruebas de prompts sin necesidad de infraestructura en la nube.
- Evaluacion de modelos en investigacion: comparar el impacto de la cuantizacion `gnde` frente a la estandar usando la metrica de divergencia KL y coincidencia de siguiente token reportada por el autor.
- Automatizacion de tareas de generacion de texto en entornos con GPU limitada: sustituir un modelo de 7B por un 12B cuantizado cuando la precision adicional justifica el mayor consumo de VRAM.
- Pruebas de rendimiento en hardware consumer: usar tensrun o llama.cpp con el archivo Q4_K_M para medir throughput (52 tokens/s en RTX 5060 Ti 16 GB bajo Linux).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion respecto al modelo a precision completa:

| Archivo | Tamano | Divergencia KL media | Mismo siguiente token | Estandar equivalente | Tamano estandar | KL estandar | Mismo token estandar |
|---|---|---|---|---|---|---|---|
| gnde Q3_K_M | 6,03 GB | 0,410 | 83,3 % | Q3_K_M | 6,09 GB | 0,533 | 81,6 % |
| gnde Q4_K_M | 7,38 GB | 0,224 | 88,8 % | Q4_K_M | 7,38 GB | 0,283 | 87,8 % |

Las metricas se midieron contra el modelo a precision completa sobre 120 conversaciones propias (respuestas a prompts que la seleccion de formatos no vio), con ventanas de 512 tokens. La velocidad reportada es de 62 tokens/s para Q3_K_M y 52 tokens/s para Q4_K_M en llama.cpp sobre una RTX 5060 Ti 16 GB bajo Linux.

## Requisitos de hardware
- VRAM estimada (contexto de 8k): 6,5 GB para `Q3_K_M` (6,7 GB medidos en tensrun) y 7,7 GB para `Q4_K_M` (7,9 GB en tensrun).
- GPU recomendadas: 8 GB para `Q3_K_M`; 10 GB o mas para `Q4_K_M`; 12 GB permite `Q4_K_M` o el modelo MoE 26B-A4B en cuantizacion IQ3_XXS.
- Cabe en consumer GPU: si, en tarjetas de 8 GB o mas (por ejemplo RTX 5060 Ti 16 GB, que es la GPU usada para las mediciones); en 8 GB es necesario solicitar explicitamente `:Q3_K_M`, ya que por defecto los programas eligen `Q4_K_M`.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y tensrun (autor de la cuantizacion); compatible con endpoints.
- Latencia y throughput: 62 tokens/s (Q3_K_M) y 52 tokens/s (Q4_K_M) en llama.cpp sobre RTX 5060 Ti 16 GB bajo Linux.
- Alternativa sin GPU: el modelo no esta pensado para ejecucion solo en CPU; la model card remite a los modelos E2B/E4B de la misma familia para ese caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-gnde (Q4_K_M) | 12B | 8.192 (medido) | KL 0,224; 88,8 % mismo token; 52 tok/s en RTX 5060 Ti | Apache 2.0 | Hugging Face |
| gemma-4-12B-it estandar (Q4_K_M) | 12B | 8.192 (medido) | KL 0,283; 87,8 % mismo token | Apache 2.0 | Otros publicadores segun la model card |
| gemma-4-E4B-it-gnde | No disponible | No disponible | Modelo mas pequeno, mas rapido pero menos capaz segun la model card | Apache 2.0 | Hugging Face (goldnode) |
| gemma-4-26B-A4B-it-gnde (MoE) | 26B (A4B activos) | No disponible | Modelo MoE mas capaz; recomienda 12 GB con IQ3_XXS o 16 GB con IQ4_XS | Apache 2.0 | Hugging Face (goldnode) |

## Limitaciones y advertencias
- Alucinacion: es un modelo de lenguaje generativo; no hay evaluaciones de veracidad en la informacion proporcionada.
- Sesgos: no se documentan sesgos especificos; el comportamiento (incluidos los guardrails) es el del modelo original de Google, ya que no es un fine-tune.
- Contexto: la model card solo reporta mediciones con 8.192 tokens; el contexto maximo nativo no esta documentado en la informacion disponible.
- Idioma: los idiomas soportados no estan disponibles; no asumir multilingue sin verificacion.
- Licencia: Apache 2.0 con terminos Gemma 4; revisar `https://ai.google.dev/gemma/docs/gemma_4_license` antes de uso comercial.
- Cuantizacion: la divergencia KL de 0,410 en Q3_K_M implica una perdida apreciable de fidelidad respecto al original; para tareas sensibles preferir Q4_K_M o cuantizaciones mayores.
- Compatibilidad de herramientas: el archivo por defecto es `Q4_K_M`; en GPUs de 8 GB hay que seleccionar explicitamente `:Q3_K_M` para no exceder la VRAM.
- Modelo comunitario: la publicacion la mantiene el usuario goldnode, no Google; la actualizacion mas reciente es del 24 de diciembre de 2026.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Variante E2B: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Variante E4B: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Variante 26B-A4B: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
