# eaddario/Nanbeige4.3-3B-DKL

## Resumen

eaddario/Nanbeige4.3-3B-DKL es una cuantizacion experimental en formato GGUF del modelo Nanbeige4.3-3B, un modelo de lenguaje compacto de 3B parametros no-embedding desarrollado por Nanbeige. El autor de la cuantizacion, eaddario, aplica una tecnica propia denominada "degrade-one Delta-KL" que asigna un presupuesto global de bits por peso (bpw) midiendo la distorsion KL de cada tensor de forma individual, en lugar de usar heuristicas estandar de cuantizacion.

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer y esta orientado a tareas agenticas: codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento. Segun la model card, supera a todas las lineas base de 4B o menos y lidera frente a modelos de 9B-15B en evaluaciones generales, con un modo Non-Thinking rapido para flujos locales.

La relevancia de esta ficha radica en que se trata de una cuantizacion experimental con un metodo novedoso (Delta-KL) que requiere un fork de llama.cpp para su generacion, aunque los GGUF resultantes son compatibles con llama.cpp estandar. Los pesos completos del modelo base suman 4.169.800.704 parametros y el repositorio ocupa 78,0 GB, lo que indica la presencia de multiples variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); 3B no-embedding segun la model card del base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con asignacion por bpw global; probe q2_K (o q4_0 si la longitud de fila no es multiplo de 256) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre Nanbeige4.2-3B y utiliza una arquitectura Looped Transformer con 3B parametros no-embedding. El entrenamiento del base combina SFT, On-Policy Distillation (OPD) desde Nanbeige4.3-33B y refinamiento posterior mediante RL. La OPD empareja alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, centrando la curacion de datos en turnos criticos, dificiles y propensos a errores donde el profesor destaca y el estudiante aun falla.

La cuantizacion DKL anade una innovacion tecnica propia: en lugar de asignar bits por tensor con heuristicas, el metodo `llama-imatrix --dkl-probe` mide un tensor cuantizable cada vez, lo cuantiza, lo descompone a la precision original y compara las distribuciones de probabilidad del siguiente token con las del modelo sin modificar. Los tensores sin tipo de probe adecuado se omiten y quedan sin sondear. La generacion de estas cuantizaciones requiere un fork de llama.cpp (PR #33794 pendiente de fusion en el proyecto principal), aunque los GGUF producidos son compatibles con llama.cpp estandar.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Programacion y generacion de codigo (segun la model card del base).
- Uso de herramientas (tool use) y function calling.
- Comportamiento agentico: soporte para multiples harness de agentes.
- Razonamiento multi-paso y flujos de investigacion profunda.
- Trabajo de oficina profesional (segun la model card del base).
- Modo Non-Thinking rapido para flujos locales responsivos.
- Capacidades multilingues: limitadas a ingles segun los metadatos (`language: en`).

## Casos de uso

- Asistentes de codigo en local: el modelo de 3B no-embedding puede ejecutarse en hardware de consumo con cuantizacion GGUF, integrarse en editores o CLI para autocompletado y generacion de funciones en ingles.
- Agentes con tool calling en entornos de recursos limitados: su soporte de function calling y su tamano compacto permiten desplegar agentes multi-paso en portatiles o dispositivos edge sin GPU dedicada de gran VRAM.
- Automatizacion de tareas de oficina: generacion de borradores, resumenes y estructuracion de documentos en ingles, aprovechando el modo Non-Thinking para respuestas rapidas.
- Investigacion profunda asistida: pipelines de busqueda y sintesis multi-paso donde el modelo actua como planificador o ejecutor de subtareas con llamadas a herramientas.
- Evaluacion de tecnicas de cuantizacion: este repositorio sirve como banco de pruebas para comparar la asignacion Delta-KL frente a cuantizaciones estandar (Bartowski, Unsloth, ISTA DAS Lab) en tareas de generacion.
- Despliegue en edge/embebido: la combinacion de 3B parametros y cuantizacion GGUF permite inferencia en CPU o GPU integrada para prototipos de chatbots conversacionales en ingles.
- Fine-tuning ligero o destilacion: al ser Apache-2.0 y de tamano reducido, puede usarse como estudiante en pipelines de destilacion o como base para adaptaciones LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base menciona que Nanbeige4.3-3B supera a lineas base de 4B o menos y lidera frente a modelos de 9B-15B en evaluaciones generales, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.169.800.704 parametros totales, una cuantizacion de 4 bits rondaria los 2-2,5 GB de pesos, y una de 8 bits unos 4-4,5 GB, mas overhead de contexto KV.
- GPU recomendadas: no disponibles en la informacion; por tamano, el modelo cabe en GPU de consumo como RTX 3060/4060 (8-12 GB) en cuantizaciones bajas, y en RTX 4090/A100/H100 con margen amplio.
- Cabe en GPU de consumo: si, previsiblemente en cuantizaciones de 4-8 bits, aunque el dato exacto no esta en la informacion.
- Opciones de despliegue: llama.cpp (compatible con los GGUF generados); el fork con soporte Delta-KL solo es necesario para generar las cuantizaciones, no para inferir. vLLM, Ollama y TGI no se mencionan en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eaddario/Nanbeige4.3-3B-DKL | 4.169.800.704 totales (3B no-embedding) | no disponible | no disponible (cuantizacion experimental del base) | apache-2.0 | GGUF en Hugging Face |
| Nanbeige/Nanbeige4.3-3B (base) | 3B no-embedding | no disponible | supera a <=4B y lidera frente a 9B-15B segun su model card | apache-2.0 | Hugging Face, ModelScope |
| Nanbeige/Nanbeige4.3-33B | 33B (aproximado por nombre) | no disponible | profesor en OPD del 3B | no disponible | Hugging Face |
| Cuantizaciones de Bartowski / Unsloth / ISTA DAS Lab | segun modelo base | no disponible | referencia de comparacion del autor | segun modelo base | Hugging Face |

## Limitaciones y advertencias

- Cuantizacion experimental: el metodo Delta-KL requiere un fork de llama.cpp para generarse; la fusion en el proyecto principal (PR #33794) puede no ocurrir nunca.
- Solo ingles: los metadatos declaran `language: en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: inherente a modelos de 3B; la model card no reporta tasas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en contextos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben verificarse por separado.
- Caveat de produccion: al ser una cuantizacion experimental con 0 likes y 2147 descargas, no hay validacion comunitaria extensa; conviene comparar contra cuantizaciones estandar antes de desplegar.
- El repositorio ocupa 78,0 GB, lo que sugiere multiples variantes de cuantizacion; no se detalla cuales estan incluidas.

## Enlaces

- Hugging Face: https://huggingface.co/eaddario/Nanbeige4.3-3B-DKL
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe tecnico del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub Nanbeige: https://github.com/Nanbeige/
- Pull request llama.cpp #33794: https://github.com/ggml-org/llama.cpp/pull/33794
- Dataset de calibracion imatrix: https://huggingface.co/datasets/eaddario/imatrix-calibration
- Paper Delta-KL (arXiv:2311.12022): https://arxiv.org/abs/2311.12022
