# mechanical-dance/Mellum2.1-12B-A2.5B-Instruct-mlx-a8e5

## Resumen

Mellum2.1-12B-A2.5B-Instruct-mlx-a8e5 es una cuantización en formato MLX del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, desarrollada por el usuario mechanical-dance. Se trata de una compilación no oficial orientada a la inferencia en hardware Apple Silicon mediante la librería mlx-lm, que preserva la precisión en las proyecciones de atención y en el router del MoE mientras reduce los expertos a 5 bits. El modelo base lo desarrolla JetBrains y está especializado en código, con arquitectura MoE de 12.150 millones de parámetros totales y 2.500 millones activos por token.

La relevancia de esta build radica en que el recetario por defecto de `mlx_lm.convert -q` (4 bits afines en todos los pesos) degrada severamente la calidad del modelo base: la model card reporta una KL de 0,807 y un top-1 del 82,1 % en código. Esta cuantización selectiva (atención y router a 8 bits, expertos a 5 bits, embeddings y cabeza de salida a 4 bits) reduce la KL a 0,027 y eleva el top-1 al 94,2 %, con un tamaño de 7,9 GB y una velocidad de decodificación de 122 tok/s en un Apple M5 Pro.

El resultado es un checkpoint que cabe en memoria unificada de equipos Apple de gama alta y mantiene un uso de herramientas fiable (8 de 8 llamadas válidas en JSON, 7 de 8 idénticas al BF16), lo que lo hace útil para flujos de agente de código en local. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según tags del modelo base |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.500 millones (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX afín con group size 64: atención 8 bits, router MoE 8 bits, expertos 5 bits, embeddings y cabeza de salida 4 bits, normas en BF16 (5,61 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 12.150 millones de parámetros totales y 2.500 millones activos por token, según la información disponible en el nombre y las etiquetas del checkpoint. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron fases de RLHF o DPO; esos datos deben consultarse en la model card original de JetBrains, que no se incluye en la información proporcionada.

La innovación técnica de esta build es la cuantización selectiva por módulo. El autor documenta que cuantizar solo las proyecciones de atención del modelo BF16 a 4 bits produce una KL de código de 0,42, mientras que cuantizar solo los expertos produce 0,10; de ahí la decisión de mantener atención y router a 8 bits y los expertos a 5 bits. La conversión se realiza con `mlx_lm.convert` y un `quant_predicate` que asigna precisiones según el nombre del módulo (`mlp.gate`, `.self_attn.`, `.switch_mlp.`). No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto y código: el modelo base está etiquetado como `code` y entrenado para tareas de programación.
- Razonamiento multi-paso en contextos de agente: la model card valida 8 prompts de agente de código de un solo paso con tres herramientas.
- Uso de herramientas (tool calling / function calling): formato nativo `<tool_call>` con JSON, que `mlx_lm.server` parsea a llamadas de herramienta compatibles con OpenAI.
- Conversación multi-turno: pipeline `text-generation` con etiqueta `conversational`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 7,9 GB de pesos y 122 tok/s en un M5 Pro, se puede ejecutar en un portátil con memoria unificada de 16 GB o más para autocompletado, refactorización y generación de tests sin conexión a la nube.
- Agente de programación con tool calling: el modelo emite llamadas JSON válidas al formato nativo, por lo que se puede integrar en bucles de agente que lean ficheros, ejecuten comandos o consulten APIs mediante `mlx_lm.server`, que expone una interfaz compatible con OpenAI.
- Servidor de inferencia personal: `mlx_lm.server` con los parámetros de muestreo recomendados (temp 0,6, top-p 0,95, top-k 20) permite montar un endpoint local para editores y plugins que hablen la API de OpenAI.
- Prototipado rápido de pipelines de código: la velocidad de decodificación duplica la del BF16 (122 frente a 58 tok/s) y el tamaño se reduce a un tercio, lo que acelera iteraciones de evaluación sobre ventanas de 512 tokens.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de KL y top-1 frente al BF16, útil para equipos que necesiten justificar una elección de precisión en producción.
- Docencia e investigación en cuantización: el repositorio documenta el `quant_predicate` y los efectos aislados de cuantizar atención frente a expertos, lo que sirve como caso de estudio reproducible de cuantización selectiva en MoE.

## Benchmarks y rendimiento

Datos publicados en la model card de esta build, medidos frente al checkpoint BF16 sobre 16 ventanas de 512 tokens de código Python y prosa técnica en inglés. KL es KL(BF16 ‖ build) por token; top-1 es la coincidencia con el argmax del BF16. Velocidad medida en Apple M5 Pro (GPU de 20 núcleos, 64 GB), mlx-lm 0.32.2, mlx 0.32.4, decodificación greedy, 256 tokens generados.

| Build | Tamano | KL codigo | Top-1 codigo | Top-1 prosa | Tok/s decodificacion |
|---|---|---|---|---|---|
| BF16 | 24,3 GB | 0 | 100 % | 100 % | 58 |
| Esta build (a8e5) | 7,9 GB | 0,027 | 94,2 % | 90,2 % | 122 |
| Atencion 8 bits, expertos 4 bits | 6,7 GB | 0,111 | 90,2 % | 84,3 % | 131 |
| MXFP4, group size 32 | 6,0 GB | 0,145 | 87,2 % | 79,8 % | 143 |
| `mlx_lm.convert -q` por defecto (4 bits) | 6,4 GB | 0,807 | 82,1 % | 70,8 % | 146 |

En uso de herramientas con 8 prompts de agente de código de un solo paso y tres herramientas (greedy), las 8 llamadas son JSON válido y 7 de 8 coinciden exactamente con la llamada del BF16; la única diferencia lee un fichero hasta la línea 100 en lugar de hasta el final. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 7,9 GB de pesos en esta build; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para dejar margen a la caché KV y al contexto.
- GPU recomendadas: Apple Silicon con GPU integrada (el autor mide en M5 Pro de 20 núcleos); no aplica a GPU NVIDIA o AMD porque el formato es MLX.
- Consumer GPU: no cabe en GPU dedicadas convencionales por incompatibilidad de formato; en equipos Apple, sí cabe en configuraciones de 16 GB o más.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` (requiere mlx-lm 0.32 o superior); no es compatible con vLLM, llama.cpp, Ollama ni TGI sin reconversión a otro formato.
- Latencia y throughput: 122 tok/s de decodificación en M5 Pro con 256 tokens generados y máquina en reposo; el BF16 alcanza 58 tok/s en el mismo equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Mellum2.1-12B-A2.5B mlx a8e5) | 12,15 B totales / 2,5 B activos | no disponible | MLX safetensors, 7,9 GB | Apache 2.0 | Hugging Face, 214 descargas |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct (BF16) | 12,15 B totales / 2,5 B activos | no disponible | safetensors BF16, 24,3 GB | Apache 2.0 | Hugging Face |
| Misma build con expertos a 4 bits | 12,15 B totales / 2,5 B activos | no disponible | MLX safetensors, 6,7 GB | Apache 2.0 | Variante documentada en la model card |
| MXFP4 group size 32 | 12,15 B totales / 2,5 B activos | no disponible | MLX, 6,0 GB | Apache 2.0 | Variante documentada en la model card |

No se dispone de datos de benchmarks estándar ni de modelos comparables de otros autores en la información proporcionada; la comparación se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- Build no oficial: no está afiliada ni respaldada por JetBrains; los cambios se limitan al formato y la precisión de los pesos.
- Requiere mlx-lm 0.32 o superior y hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversión.
- La cuantización introduce degradación medible: KL de 0,027 en código y top-1 del 94,2 % frente al BF16, con mayor divergencia en prosa técnica (90,2 %).
- El uso de herramientas no es idéntico al BF16: 1 de 8 llamadas difiere en parámetros (límite de lectura de fichero), lo que exige validación en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- Idiomas soportados y longitud de contexto no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original para condiciones de atribución y uso previsto.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/mechanical-dance/Mellum2.1-12B-A2.5B-Instruct-mlx-a8e5
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Librería mlx-lm: no disponible en la información proporcionada
