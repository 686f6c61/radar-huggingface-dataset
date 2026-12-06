# AMAImedia/Amazon-Ergo-1.1T-Uncensored-DSpark-BF16

## Resumen

Amazon Ergo 1.1T es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR (Frontier Model Research) y distribuido en Hugging Face a traves de la organizacion AMAImedia. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado especificamente para ingenieria de software y flujos de trabajo agenticos de larga duracion, con una ventana de contexto de 1 millon de tokens. La version aqui documentada incorpora un ajuste fino no censurado (LoRA) sobre el modelo base Ergo-bf16.

El modelo se posiciona como una alternativa de pesos abiertos a modelos frontera propietarios en tareas de codigo y agentes, con resultados destacados en benchmarks internos de ingenieria de software (74,2% en DeepSWE, 46,2% en Terminal-Bench 4.0). Su relevancia actual radica en la combinacion de contexto extremadamente largo, velocidad de inferencia elevada (mas de 400 tokens de salida por segundo en Amazon Bedrock) y disponibilidad de pesos en formato BF16 para despliegue propio mediante SGLang y vLLM.

La ficha cubre la variante Uncensored-DSpark-BF16, un fine-tune con LoRA sobre el modelo base, orientado a usos conversacionales sin las restricciones de alineamiento del modelo original. El repositorio ocupa 2,2 TB en safetensors y esta bajo la licencia amazon-ergo-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (~1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 en el repositorio; el autor menciona quants GGUF/MoE como trabajo de investigacion independiente, sin lista publicada |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (BF16); libreria transformers |
| Tamano del repositorio | 2223,2 GB |
| Modelo base | Amazon-FMR/Ergo-bf16; LoRA OpenUncensored/Ergo-Uncensored-LoRA |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo de mezcla de expertos con 1,1 billones de parametros totales y 55.000 millones activos, pero no detalla el numero de expertos, la estrategia de enrutamiento, el numero de capas ni el mecanismo de atencion. El contexto de 1M tokens sugiere tecnicas de atencion eficiente, aunque la model card no especifica cuales. El modelo base fue entrenado por Amazon FMR y evaluado bajo su Frontier Model Safety Framework, con un informe de seguridad pendiente de publicacion.

La variante documentada aplica un ajuste fino LoRA (OpenUncensored/Ergo-Uncensored-LoRA) sobre los pesos BF16 del modelo base, orientado a eliminar restricciones de alineamiento en las respuestas. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo base. El autor del fine-tune menciona el uso de hardware propio (RTX 3060 Laptop de 6 GB y 64 GB de RAM) para trabajos de cuantizacion de modelos de hasta 35B, y el alquiler de H200/Blackwell para modelos mayores, lo que da una idea del perfil de recursos empleado en el proceso de publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento agentico y resolucion de tareas de ingenieria de software de larga duracion (hasta 1M tokens de contexto).
- Generacion y edicion de codigo, con resultados medidos en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Flujos de trabajo multi-paso y uso de herramientas en entornos de terminal y repositorios.
- Capacidad conversacional sin censura en la variante aqui documentada (fine-tune LoRA).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.
- Soporte multilingue limitado al ingles segun los metadatos.

## Casos de uso

- Automatizacion de ingenieria de software: el modelo puede recibir un repositorio completo y una issue en un contexto de hasta 1M tokens, planificar cambios multi-archivo y generar parches, gracias a su ventana de contexto y a los resultados en DeepSWE (74,2%).
- Agentes de terminal: con un 46,2% en Terminal-Bench 4.0, es adecuado para tareas de linea de comandos, depuracion de entornos y ejecucion de scripts en pipelines de CI/CD.
- Revision de codigo a gran escala: analisis de pull requests extensos o de historiales de commits completos dentro de una sola ventana de contexto, sin truncar.
- Asistentes de desarrollo en produccion: despliegue en Amazon Bedrock con mas de 400 tokens de salida por segundo y precio de 1 $/millon de tokens de entrada y 3 $/millon de salida, adecuado para herramientas de autocompletado y chat tecnico.
- Investigacion sobre alineamiento y censura: la variante Uncensored permite estudiar el comportamiento de modelos frontera sin restricciones de rechazo, util para auditorias de seguridad y evaluacion de sesgos.
- Migracion y refactorizacion de bases de codigo legacy: la combinacion de contexto largo y razonamiento agentico permite abordar tareas de refactorizacion que abarcan multiples modulos y dependencias.
- Generacion de documentacion tecnica y pruebas unitarias a partir de codigo fuente extenso, aprovechando el contexto de 1M tokens para mantener coherencia entre modulos.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | no disponible | no disponible | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una imagen de benchmarks con cinco benchmarks de codigo, pero solo se han podido extraer los valores anteriores. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 2211 GB (2,2 TB), por lo que la inferencia en precision completa requiere multiples nodos con GPUs de 80 GB o superiores. No cabe en ninguna GPU de consumo.
- Cuantizacion: el autor publica quants GGUF/MoE de forma independiente, pero no se detalla una lista de tamanos ni requisitos para esta variante concreta. Una cuantizacion agresiva de un modelo de 1,1T sigue requiriendo agregados de cientos de GB.
- GPU recomendadas: H200, Blackwell y clusters multi-GPU para BF16; el autor menciona el alquiler de H200/Blackwell para trabajos de cuantizacion.
- GPU de consumo: no es viable en RTX 4090 ni en ninguna GPU consumer; el hardware local del autor (RTX 3060 Laptop 6 GB) solo sirve para modelos de hasta ~35B en RAM.
- Despliegue: SGLang y vLLM soportan Ergo desde el primer dia; tambien disponible como servicio gestionado en Amazon Bedrock. No se documenta soporte de llama.cpp u Ollama para el modelo completo.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2200 tokens por segundo en vista previa limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo 1.1T | 1,1T totales / 55B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada; solo se dispone de sus resultados en FMR-Bench AI SWE y Ultra Long Horizon.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El fine-tune Uncensored elimina filtros de seguridad del modelo base, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo donde una API inventada puede romper compilaciones.
- La licencia amazon-ergo-open-weight-license es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El rendimiento en benchmarks internos (FMR-Bench) procede del propio desarrollador y no ha sido verificado de forma independiente.
- El repositorio de 2,2 TB y la ausencia de cuantizaciones oficiales documentadas dificultan el despliegue en infraestructura propia.
- La model card incluye contenido promocional y enlaces de donacion del publicador del fine-tune; no constituye documentacion tecnica verificada del modelo base.
- No se dispone de informe de seguridad publicado (el Frontier Model Safety Report esta pendiente).

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/AMAImedia/Amazon-Ergo-1.1T-Uncensored-DSpark-BF16
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- LoRA no censurado: https://huggingface.co/OpenUncensored/Ergo-Uncensored-LoRA
- Amazon Bedrock (model card): https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
