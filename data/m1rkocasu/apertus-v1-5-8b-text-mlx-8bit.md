# m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit

## Resumen

Apertus-v1.5-8B-text-MLX-8bit es una conversion a 8 bits en formato MLX de la rama de texto del modelo Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). Esta publicada por el usuario independiente m1rkocasu y esta pensada para ejecutar inferencia local en Apple silicon mediante LM Studio, mlx-lm y oMLX.

El modelo base es un modelo multilingue abierto de 8.053.338.240 parametros con una ventana de contexto de hasta 262.144 tokens, lo que lo situa en la gama de modelos de 8B con contexto extremadamente largo. La relevancia de esta build concreta radica en que permite ejecutar el modelo en Macs con memoria unificada de 16 GB o superior, algo inviable con los pesos originales en BF16.

La build es solo de texto: no incluye torres de vision ni audio. Incluye deliberacion habilitada por defecto mediante etiquetas think en el chat template, y segun la model card esta conversion comunitaria aparece listada en la guia oficial de MLX de Apertus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Apertus (arquitectura `apertus` en mlx-lm); detalles internos no disponibles |
| Parametros totales | 8.053.338.240 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | No disponibles en la informacion proporcionada; el modelo base se etiqueta como multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

Tamano del repositorio: 8.6 GB. Segun la model card, los pesos ocupan aproximadamente 8.0 GiB en memoria unificada. El recuento de parametros indicado no ha sido verificado, por lo que no se debe inferir el tamano de los pesos ni la VRAM a partir de el.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de 8,05 mil millones de parametros con soporte nativo de deliberacion mediante etiquetas think y una ventana de contexto de 262.144 tokens. No se especifican datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion destacable de esta build es la cuantizacion a 8 bits en MLX, que reduce los pesos a unos 8 GiB para permitir ejecucion local en Apple silicon. El chat template (`chat_template.jinja`) habilita la deliberacion por defecto y la desactiva automaticamente cuando se pasan herramientas, siguiendo la recomendacion del modelo original. Esto sugiere soporte de tool calling en el modelo base, aunque no se detallan los mecanismos concretos.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, en otros idiomas, dado el caracter multilingue del modelo base (idiomas exactos no disponibles).
- Modo de deliberacion habilitado por defecto mediante etiquetas think, desactivable con `enable_thinking=False` en mlx-lm o editando el chat template en LM Studio.
- Soporte de tool calling: la model card indica que la deliberacion se desactiva automaticamente cuando se pasan herramientas, lo que implica integracion con function calling.
- Compatible con plantillas de chat en formato conversacional (rol usuario/asistente) via `apply_chat_template`.
- Capacidades multimodales: no. Esta build es solo texto; existe una build separada con torres de vision y audio.

## Casos de uso

- Asistentes locales en Mac: ejecutar un chatbot privado sin conexion en Apple silicon con 16 GB de memoria unificada, usando LM Studio o mlx-lm, aprovechando el contexto largo para mantener conversaciones extensas.
- Procesamiento de documentos largos: resumir, extraer informacion o responder preguntas sobre documentos de hasta 262.144 tokens, reduciendo la necesidad de estrategias de chunking.
- Prototipado rapido de aplicaciones de IA en desarrollo: levantar un endpoint compatible con OpenAI mediante `mlx_lm.server` para probar prompts y flujos antes de desplegar en infraestructura mayor.
- Investigacion sobre modelos multilingues: evaluar el comportamiento del modelo en distintos idiomas y con deliberacion activada o desactivada en un entorno local reproducible.
- Generacion asistida de codigo y texto tecnico en estaciones de trabajo Mac, con privacidad total al no enviar datos a servicios externos.
- Flujos con tool calling: integrar el modelo en pipelines locales donde el modelo decida invocar funciones externas, ya que el chat template gestiona la desactivacion de la deliberacion cuando hay herramientas presentes.
- Evaluacion de cuantizacion: comparar la calidad de esta build 8-bit frente al modelo base en BF16 para decidir el formato de despliegue en produccion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con modelos similares.

## Requisitos de hardware

- Memoria unificada estimada: aproximadamente 8.0 GiB para los pesos, segun la model card; se recomienda un Mac con Apple silicon de 16 GB o mas.
- GPUs Apple: disenado para Apple silicon; no se indica compatibilidad con GPU NVIDIA. La libreria MLX es especifica de Apple.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 16 GB o superior. No aplica a GPUs dedicadas tipo RTX 4090, A100 o H100, ya que el formato MLX no esta pensado para esas plataformas.
- Opciones de despliegue: LM Studio, mlx-lm (CLI, Python y servidor compatible con OpenAI via `mlx_lm.server`), oMLX.
- Contexto practico: aunque el modelo soporta 262.144 tokens, la model card recomienda configurar 16K-32K en LM Studio para mantener bajo el uso de memoria de la KV cache en uso diario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| Apertus-v1.5-8B-text-MLX-8bit (esta build) | 8,05B | 262.144 tokens | MLX 8-bit | Apache 2.0 | Apple silicon |
| swiss-ai/Apertus-v1.5-8B (base) | 8,05B | 262.144 tokens | safetensors (BF16, presumible) | Apache 2.0 | Generica |
| m1rkocasu/Apertus-v1.5-8B-MLX-8bit (multimodal) | 8,05B | 262.144 tokens | MLX 8-bit | Apache 2.0 | Apple silicon |

Otras alternativas de modelos de ~8B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: no procesa imagenes ni audio; para esas capacidades existe la build multimodal del mismo autor.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La deliberacion esta activada por defecto, lo que incrementa la latencia y el consumo de tokens; si se quiere respuestas rapidas hay que desactivarla.
- LM Studio no expone todavia un interruptor de razonamiento nativo para la arquitectura `apertus`; hay que editar manualmente la plantilla Jinja.
- El contexto maximo de 262.144 tokens consume mucha KV cache; en practica la model card recomienda 16K-32K en memoria unificada de 16 GB.
- Idiomas exactos soportados no disponibles; no se puede confirmar la calidad en idiomas distintos del ingles.
- El recuento de parametros no esta verificado; no debe usarse para estimar VRAM ni tamano de pesos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y los avisos legales de las dependencias (mlx, mlx-lm).
- Conversion comunitaria no oficial realizada por un tercero; aunque figura en la guia oficial de MLX de Apertus, los artefactos no estan producidos por Swiss AI.
- No hay benchmarks publicados que permitan comparar la perdida de calidad de la cuantizacion 8-bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build multimodal: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-8bit
- Sitio de Apertus: https://apertus-ai.org/
- Paper: https://arxiv.org/abs/2610.15542
- Guia oficial de MLX para Apertus: https://apertus-ai.org/docs/guides/mlx/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- LM Studio: https://lmstudio.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
