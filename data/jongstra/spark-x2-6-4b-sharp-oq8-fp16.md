# jongstra/Spark-X2.6-4B-Sharp-oQ8-fp16

## Resumen

Spark-X2.6-4B-Sharp-oQ8-fp16 es una conversión cuantizada a 8 bits en formato MLX del modelo Spark-X2.6-4B de XHToken, publicada por el usuario jongstra. Se trata de una build comunitaria no oficial, orientada a Apple Silicon, que empaqueta los pesos en 8 bits (grupo de 64) con las capas restantes en FP16, y que sustituye la plantilla de chat original por una versión "Sharp" portada de Sharp-Spark, con mejor manejo de system prompts, listas de herramientas y bloques de resultados de herramientas.

El modelo base es un transformer de 4.000 millones de parámetros especializado en generación de código, tool calling y razonamiento multi-paso, con soporte de modo "thinking" configurable (niveles `low` y `high`) y una ventana de contexto declarada de aproximadamente 1 millón de tokens. La build está pensada para Macs con 16 GB de memoria o más, y el autor reporta una coincidencia del 97,6-98,9 % en el token más probable respecto a los pesos BF16 originales, además de una velocidad de lectura de prompt un 35 % superior en un M2 Ultra frente a una build 8-bit en BF16.

Su relevancia práctica radica en que ofrece un modelo pequeño, rápido y con tool calling fiable (40 de 40 prompts de prueba con llamada válida) ejecutable localmente en hardware de consumo Apple, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Spark-X2.6-4B de XHToken) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | ~1.000.000 de tokens (soporte del modelo); el autor recomienda 131.072 o menos en equipos de 16 GB |
| Tipos de cuantizacion | 8 bits (level 8, group size 64) en capas cuantizadas; FP16 en el resto; `self_attn.g_proj` sin cuantizar |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

Datos adicionales: tamaño del repositorio 4,4 GB; pipeline `text-generation`; modelo base `XHToken/Spark-X2.6-4B` (revisión `2f1d811`); relación `quantized`.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer de 4B parámetros. Esta build concreta no es un finetune: es una conversión directa de los pesos BF16 originales a 8 bits mediante el cuantizador oQ de oMLX 0.8.8 (nivel 8, grupo de 64), manteniendo en FP16 las capas no cuantizadas y las puertas de atención (`self_attn.g_proj`). El autor indica que no se empleó la matriz de importancia de Sharp-Spark, por lo que la cuantización es "plana" en el sentido de no usar calibración específica de importancia.

La innovación principal de esta build es la plantilla de chat "Sharp", portada de Sharp-Spark, que corrige varios comportamientos de la plantilla original: el system prompt del usuario sustituye al mensaje estándar "you are a helpful assistant" en lugar de ir detrás; la lista de herramientas se coloca después del system prompt; los resultados de herramientas enviados como lista de bloques de texto se muestran como texto plano; y el razonamiento previo se lee también desde los campos `reasoning` y `thinking`. Además, se añaden opciones de plantilla configurables: `reasoning_effort` (`low` por defecto, frente a `high` en Sharp-Spark), `terse` (`false` por defecto) y `decisive` (desactivado por defecto). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Generación de código: el autor reporta 167 de 198 problemas resueltos (99 HumanEval y 99 MBPP) con la configuración por defecto de esta plantilla.
- Tool calling / function calling: 40 de 40 prompts de prueba de código y seguridad produjeron una llamada a herramienta válida.
- Agentes y razonamiento multi-paso: en 12 de 12 ejecuciones resolvió un bug pequeño en varios pasos (con resultados de herramientas simulados).
- Modo "thinking" con etiquetas think, configurable mediante `chat_template_kwargs`: `reasoning_effort` acepta `low` y `high`; `enable_thinking: false` lo desactiva. En HumanEval, sin thinking resolvió 40 de 60 problemas y con thinking 50 de 60.
- Contexto largo: el autor verificó que encuentra un detalle en un prompt de 97.110 tokens con oMLX limitado a 10,9 GB.
- Capacidades matemáticas: el autor menciona que la opción `decisive` acortó respuestas matemáticas en sus pruebas.
- No se mencionan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código local en Mac: el modelo puede integrarse en editores o terminales mediante oMLX, resolviendo tareas de generación y corrección de código con tool calling fiable y una velocidad de escritura de ~106 tokens/s en un M2 Ultra.
- Agentes de desarrollo con múltiples pasos: su capacidad de encadenar llamadas a herramientas (12 de 12 pruebas de corrección de bugs en varios pasos) lo hace adecuado para agentes que editan ficheros, ejecutan tests y corrigen errores en un bucle.
- Análisis de repositorios o documentos largos: con una ventana de hasta 1 millón de tokens y verificación práctica en prompts de ~97.000 tokens, puede localizar detalles concretos en codebases extensas si la memoria del equipo lo permite.
- Automatización de tareas de seguridad y revisión de código: el autor probó prompts de seguridad con tool calling válido en todos los casos, lo que permite usarlo en pipelines de análisis estático asistido.
- Chat multi-turno con control de razonamiento: la plantilla Sharp permite ajustar `reasoning_effort` por petición, de modo que se puede usar `low` para conversación rápida y `high` para problemas difíciles dentro del mismo despliegue.
- Generación de código en pipelines de CI/CD: al ser un modelo pequeño (4B) y con licencia Apache 2.0, puede desplegarse en runners con Apple Silicon para tareas de generación de tests, resúmenes de diffs o sugerencias de parches sin depender de APIs externas.
- Prototipado de agentes en local sin GPU dedicada: al ejecutarse en MLX sobre Apple Silicon con 16 GB, sirve para validar flujos de agentes y tool calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, GSM8K, etc.) en la información disponible. El autor proporciona pruebas locales en un Mac Studio M2 Ultra con 64 GB:

| Prueba | Resultado |
|---|---|
| HumanEval (60 problemas) con thinking | 50/60 |
| HumanEval (60 problemas) sin thinking | 40/60 |
| Coding (99 HumanEval + 99 MBPP) | 167/198 |
| Tool calling (40 prompts) | 40/40 válidos |
| Corrección de bug multi-paso | 12/12 |
| Recuperación en prompt de 97.110 tokens | correcta con límite de 10,9 GB |

Velocidad (tokens/s) frente a la build 8-bit BF16 de abenzerps:

| Escenario | Esta build | 8-bit BF16 |
|---|---:|---:|
| Lectura de prompt de 1.024 tokens | 1.841 | 1.363 |
| Lectura de prompt de 4.096 tokens | 1.767 | 1.302 |
| Lectura de prompt de 16.384 tokens | 1.607 | 1.191 |
| Escritura, prompt corto | 106 | 102 |
| Escritura tras 16.384 tokens | 94 | 88 |

Cercanía al modelo original BF16 (~69.000 tokens):

| Texto | Mismo token top | Divergencia KL |
|---|---:|---:|
| Razonamiento propio del modelo | 98,9 % | 0,002 |
| Código | 98,4 % | 0,011 |
| Seguridad | 98,5 % | 0,003 |
| Ficción | 97,6 % | 0,004 |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 4,4 GB; el autor indica que está pensado para Macs con 16 GB o más. Cada 1.000 tokens de contexto consume aproximadamente 36 MB.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y posteriores). Las pruebas se hicieron en un M2 Ultra de 64 GB. En M3 y posteriores el soporte nativo de BF16 reduce la ventaja de esta build FP16.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y 16 GB o más; no aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: oMLX 0.8.8 (recomendado por el autor), mlx-lm. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos (GGUF, safetensors estándar).
- Latencia y throughput: ~1.841 tokens/s de lectura de prompt (1.024 tokens) y ~106 tokens/s de generación en M2 Ultra; tras 16.384 tokens de contexto, ~1.607 tokens/s de lectura y ~94 tokens/s de escritura.
- Configuración recomendada: Thinking Budget de 4096 (de 198 respuestas de código, 29 superaron 4.096 tokens y solo 10 fueron correctas) y Context Window de 131.072 o menos en equipos de 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Sharp-oQ8-fp16 (esta build) | 4B | ~1M (recomendado 131K) | MLX 8-bit + FP16 | Apache 2.0 | Hugging Face (comunitaria) |
| XHToken/Spark-X2.6-4B (original) | 4B | ~1M | BF16 (safetensors) | Apache 2.0 | Hugging Face (oficial) |
| abenzerps/Spark-X2.6-4B-MLX-8bit | 4B | ~1M | MLX 8-bit BF16 | Apache 2.0 | Hugging Face (comunitaria) |
| peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF | 4B | ~1M | GGUF | Apache 2.0 | Hugging Face (comunitaria) |

La diferencia principal entre esta build y la de abenzerps es el uso de FP16 en lugar de BF16 en las capas no cuantizadas, lo que acelera la lectura de prompts en M1/M2 (~35 % en M2 Ultra). Frente a la versión GGUF de Sharp-Spark, esta build está orientada a MLX (Apple Silicon) en lugar de llama.cpp, y usa cuantización plana sin matriz de importancia.

## Limitaciones y advertencias

- Build comunitaria no oficial: no es una publicación de XHToken, peculiar-ragdoll ni oMLX; el autor lo indica explícitamente.
- Cuantización sin matriz de importancia: los pesos son una conversión 8-bit plana, no un finetune ni una cuantización calibrada con Sharp-Spark.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; el modo thinking puede prolongarse sin llegar a una respuesta, por lo que el autor recomienda un Thinking Budget de 4096.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: solo inglés y chino; no se declara soporte para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una build derivada conviene verificar el cumplimiento de la licencia del modelo base.
- Compatibilidad: requiere MLX (oMLX o mlx-lm); no funciona en vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- Memoria: la ventana de 1M de tokens es teórica; con 16 GB de memoria el autor recomienda limitarla a 131.072 tokens o menos.
- Parámetros de plantilla: `reasoning_effort` solo acepta `low` y `high`; otros valores como `medium` pueden devolver error en software distinto de oMLX 0.8.8.
- Los benchmarks son pruebas locales pequeñas en un único equipo (M2 Ultra, 64 GB), no una evaluación amplia; el autor advierte de que las diferencias de precisión entre configuraciones no son estadísticamente significativas.
- No se han verificado el recuento de parámetros ni el tamaño exacto de los pesos a partir de los metadatos del repositorio.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/jongstra/Spark-X2.6-4B-Sharp-oQ8-fp16
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Revisión de los pesos originales: https://huggingface.co/XHToken/Spark-X2.6-4B/tree/2f1d8110eb60b18920d424d7bf47f4001a956f1e
- Build 8-bit BF16 de abenzerps: https://huggingface.co/abenzerps/Spark-X2.6-4B-MLX-8bit
- Sharp-Spark GGUF de peculiar-ragdoll: https://huggingface.co/peculiar-ragdoll/Sharp-Spark-X2.6-4B-GGUF
- Documentación del cuantizador oQ de oMLX: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
