# KoarAI/MiniCPM5-2B-Looped-CyberSecurity

## Resumen

MiniCPM5-2B-Looped-CyberSecurity es una cuantización mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por KoarAI (Uraion Labs). El modelo base es un transformer de tipo `LlamaForCausalLM` con 2.516.756.480 parámetros totales (1.981.982.720 sin embeddings), 42 capas y atención con Grouped-Query Attention (16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128). Está diseñado para inferencia local en Macs con Apple Silicon mediante los runtimes oMLX y mlx-lm.

El checkpoint emplea la cuantización mixta oQ4e del flujo oMLX oQe, con asignación de precisión guiada por matriz de importancia: precisión base de 4 bits con 58 capas elevadas a 5 bits y 9 capas a 6 bits (67 overrides en total sobre proyecciones de atención y MLP), cabeza de salida en 4 bits y tamaño de grupo 64 en modo afín. El resultado son aproximadamente 4,4 bits efectivos por peso y un archivo de 1,38 GB (1.410,44 MB), lo que permite ejecutar un modelo de contexto nativo de 131.072 tokens en hardware de consumo Apple.

La relevancia actual radica en la combinación de tres factores: ventana de contexto de 131k tokens, capacidades de tool calling y razonamiento agéntico heredadas del entrenamiento con el currículo UltraData de OpenBMB, y un empaquetado de 1,38 GB que cabe holgadamente en la memoria unificada de cualquier Mac moderno. La licencia Apache-2.0 facilita su uso comercial. El nombre del repositorio incluye "CyberSecurity" y "Looped", pero la model card no documenta ningún ajuste específico de ciberseguridad ni una arquitectura con capas recurrentes o "looped"; esos términos no están respaldados por la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.516.756.480 (~2,52B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ4e (mixta 4/5/6 bits, ~4,4 bits efectivos por peso); familia completa oQ8e, oQ6e, oQ5e, oQ4e, oQ3.5e, oQ3e, oQ2.7e, oQ2e |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (cuantización afín, group size 64; tensores no cuantizados en BF16) |

Datos adicionales: 42 capas, GQA con 16 cabezas Q y 2 KV (dimensión 128), parámetros sin embeddings 1.981.982.720, tamaño del repo 1,5 GB, archivo de pesos 1,38 GB. Calibración con `oqe_code_multilingual` (294 muestras).

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B sigue la arquitectura estándar `LlamaForCausalLM` con atención GQA, lo que garantiza compatibilidad directa con los runtimes de inferencia convencionales sin necesidad de kernels personalizados. El entrenamiento utiliza el currículo de datos UltraData de OpenBMB, que comprende los conjuntos Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos SFT y RL específicos de agentes indica un ajuste supervisado y un entrenamiento con refuerzo orientados a tool calling, generación de salida estructurada y flujos de asistente de código. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

La contribución técnica de esta ficha es la cuantización oQ4e: un esquema mixto que asigna precisión por capa según una matriz de importancia calculada sobre un conjunto de calibración multilingüe de código. De las 42 capas, 58 proyecciones se elevan a 5 bits y 9 a 6 bits, mientras que la cabeza de salida permanece en 4 bits. Los tensores no cuantizados (pesos de LayerNorm, escalas y sesgos de embeddings) se conservan en BF16. La model card no menciona decodificación especulativa, atención lineal ni innovaciones de arquitectura propias; el término "Looped" del nombre del repositorio no se explica en la documentación.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y resolución de problemas, con soporte de modo de pensamiento según las etiquetas think documentadas en el ecosistema MiniCPM5 (no verificable en esta ficha).
- Generación de código y asistencia de programación, reforzada por el conjunto de calibración orientado a código.
- Tool calling y function calling, con generación de salida estructurada para integración en pipelines.
- Razonamiento agéntico multi-paso, derivado del entrenamiento con UltraData-SFT-Agent y UltraData-RL.
- Contexto largo de hasta 131.072 tokens para síntesis de documentos y razonamiento sobre repositorios completos.
- Inferencia local en Apple Silicon mediante oMLX y mlx-lm.

## Casos de uso

- Asistente de código local en Mac: el modelo puede autocompletar, explicar y refactorizar código dentro de un IDE sin enviar datos a la nube, aprovechando sus 131k tokens para cargar varios archivos de un repositorio en el contexto.
- Automatización de atención al cliente: gestión de conversaciones multi-turno con historial largo gracias a la ventana de 131.072 tokens, con tool calling para consultar sistemas de ticketing o bases de conocimiento.
- Agente de automatización de tareas de escritorio: integración mediante function calling en flujos que requieren invocar herramientas locales (sistema de archivos, terminal, APIs) en pasos encadenados.
- Procesamiento de documentos extensos en local: resumen y extracción de información de contratos, informes o documentación técnica de decenas de miles de tokens sin salir del dispositivo.
- Prototipado de pipelines agénticos en estaciones de trabajo Apple: validación rápida de lógica de agentes con un modelo de 1,38 GB que arranca en segundos y no requiere GPU dedicada.
- Asistente bilingüe inglés-chino para equipos distribuidos: traducción y redacción asistida en ambos idiomas, con la limitación de que no cubre castellano de forma nativa.
- Evaluación de cuantizaciones en edge: uso del checkpoint como referencia para medir la degradación de calidad de la cuantización mixta frente a las variantes oQ5e u oQ8e de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente cita que el modelo base alcanza una media de 53,9 en el conjunto de evaluación propio de OpenBMB, sin desglose por tarea ni resultados de la variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~1,5-2 GB para el checkpoint de 1,38 GB más overhead de contexto; con 131k tokens de contexto la memoria adicional por caché KV puede crecer de forma significativa.
- Plataforma objetivo: Apple Silicon (macOS) exclusivamente; requiere runtime MLX.
- Cabe en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada para contextos cortos; se recomienda 16 GB o más para contextos largos.
- GPU NVIDIA no soportadas de forma nativa por este checkpoint (formato MLX); para CUDA habría que usar el modelo base en otro formato.
- Despliegue: oMLX (https://github.com/jundot/omlx) y mlx-lm (https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Looped-CyberSecurity (oQ4e) | 2,52B | 131.072 | MLX safetensors | Apache-2.0 | Hugging Face (KoarAI) |
| MiniCPM5-2B-oQ8e (Uraion Labs) | 2,52B | 131.072 | MLX safetensors | Apache-2.0 | Hugging Face (2,49 GB) |
| MiniCPM5-2B-oQ2e (Uraion Labs) | 2,52B | 131.072 | MLX safetensors | Apache-2.0 | Hugging Face (0,88 GB) |
| OpenBMB/MiniCPM5-2B (base) | 2,52B | 131.072 | safetensors | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes en la misma categoría (2-4B) no está disponible en la información proporcionada. Dentro de la familia oQ, la elección entre variantes es un compromiso entre tamaño (0,88 GB en oQ2e frente a 2,49 GB en oQ8e) y fidelidad de la cuantización.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- El nombre del repositorio sugiere especialización en ciberseguridad y una arquitectura "looped", pero la model card no documenta ningún ajuste ni modificación estructural en ese sentido; trátese como una cuantización del modelo base sin capacidades adicionales verificadas.
- Riesgo de alucinación inherente a modelos de 2B; no apto para tareas de alta precisión sin verificación humana.
- La cuantización a ~4,4 bits efectivos puede degradar la calidad frente al modelo base en tareas sensibles (matemáticas, código complejo); se recomienda validar contra oQ5e u oQ8e.
- El contexto de 131k tokens consume memoria de caché KV considerable; en Macs de 8 GB puede provocar swapping con secuencias muy largas.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU x86 sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución a OpenBMB y Uraion Labs.
- Modelo con 0 descargas y 1 like en el momento de la ficha: sin validación comunitaria ni informes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/KoarAI/MiniCPM5-2B-Looped-CyberSecurity
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- oMLX: https://github.com/jundot/omlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Uraion Labs: https://uraionlabs.com
- Variantes de la familia: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e, https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e, https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e, https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e, https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e, https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e, https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Papers referenciados en los tags: arxiv:2506.07900, arxiv:2602.09003 (contenido no verificado en esta ficha)
