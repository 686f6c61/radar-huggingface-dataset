# bartowski/molmoweb2_2B-GGUF

## Resumen

`bartowski/molmoweb2_2B-GGUF` es una cuantización en formato GGUF del modelo `allenai/molmoweb2_2B`, un modelo vision-language de aproximadamente 2B parámetros desarrollado por el Allen Institute for AI (Ai2) y afinado a partir de Qwen3.5-2B. Su propósito es actuar como agente visual de navegación web: recibe una instrucción en lenguaje natural y una captura de pantalla del navegador, y responde con la siguiente acción a ejecutar en forma de llamada a herramienta (tool call), orientada a tareas web de una sola instrucción como búsquedas, compras o rellenado de formularios.

La relevancia de esta ficha radica en que ofrece el modelo original en múltiples niveles de cuantización (desde bf16 hasta IQ3_M) generados con llama.cpp b13311 e imatrix, lo que permite ejecutarlo en hardware de consumo con requisitos de VRAM muy reducidos (a partir de ~1,1-1,3 GB para cuantizaciones de 4 bits). El modelo soporta entrada multimodal de texto e imagen mediante un fichero mmproj, y está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

Al tratarse de una cuantización y no del modelo original, esta ficha describe principalmente el artefacto GGUF y las características heredadas del modelo base `allenai/molmoweb2_2B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (fine-tune de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S, IQ4_XS, IQ3_M (lista parcial en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo base es un vision-language model afinado desde Qwen3.5-2B por Ai2 para funcionar como agente de navegación web visual. La arquitectura concreta (número de capas, dimensiones, mecanismo de atención) no está detallada en la información disponible; se sabe que es un transformer multimodal que procesa texto e imagen y que la parte visual se distribuye en un fichero mmproj separado en el ecosistema GGUF.

El entrenamiento se ha realizado sobre los datasets `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` y `allenai/MolmoWebMix2-Grounding`, orientados a tareas de agente web, pregunta-respuesta visual y grounding. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización GGUF fue generada por bartowski con llama.cpp release b13311 usando imatrix, y la model card indica que no se emplea decodificación especulativa.

## Capacidades

- Generación de acciones de navegador como llamadas a herramienta (tool calling) a partir de una instrucción y una captura de pantalla.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el fichero mmproj.
- Automatización de tareas web de una sola instrucción: búsqueda, compras, rellenado de formularios.
- Soporte de formato de prompt con definiciones de herramientas y etiquetas think para razonamiento previo a la llamada a función.
- Capacidad conversacional (etiqueta `conversational`).
- Soporte multilingüe limitado al inglés (`en`).
- No se documentan capacidades de visión general, audio ni generación de código fuera del contexto de acciones de navegador.

## Casos de uso

- Automatización de búsquedas web: el modelo recibe la consulta y la captura del navegador y devuelve la acción (escribir en el campo de búsqueda, pulsar un resultado) como tool call, adecuado para pipelines de agentes web de un solo paso.
- Rellenado de formularios: dada una instrucción y el estado visual del formulario, el modelo propone la siguiente acción de escritura o selección, útil en flujos de registro o compra.
- Asistentes de compra online: el modelo interpreta la página de producto y sugiere la acción siguiente (seleccionar variante, añadir al carrito) mediante llamadas a herramienta.
- Agentes de navegación en local con hardware de consumo: gracias a las cuantizaciones de ~1,2 GB (Q4_K_M), puede desplegarse en portátiles o GPUs de gama media para prototipos de computer-use.
- Evaluación e investigación en agentes web: sirve como baseline ligero para comparar estrategias de grounding y tool calling en tareas de navegación.
- Integración en pipelines de CI/CD para pruebas de UI: el modelo puede generar acciones sobre capturas de pantalla para validar flujos de interfaz web de forma automatizada.
- Despliegue en entornos con restricciones de memoria: las variantes IQ4_XS o Q4_K_S permiten ejecutar el agente en dispositivos con poca VRAM manteniendo el formato de tool call.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1-1,3 GB para cuantizaciones de 4 bits (IQ4_XS, Q4_K_S, Q4_K_M), ~1,5-1,7 GB para 5-6 bits, ~2,0 GB para Q8_0 y ~3,8 GB para bf16, más el espacio adicional del fichero mmproj para la parte visual.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y en Apple Silicon.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con al menos ~2-4 GB de VRAM libre según la cuantización elegida.
- Opciones de despliegue: llama.cpp (versión b13311 o superior), y por compatibilidad de formato GGUF, herramientas derivadas como Ollama o servidores basados en llama.cpp; no se mencionan vLLM ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo base es un fine-tune de Qwen3.5-2B, por lo que comparte tamaño (~2B) con modelos de la familia Qwen de 2B, pero no hay benchmarks que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| molmoweb2_2B (este, GGUF) | ~2B | no disponible | apache-2.0 | GGUF | Agente web visual, solo inglés |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | no disponible | Modelo del que deriva el fine-tune |
| Alternativas de agente web | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- El modelo está orientado exclusivamente a inglés (`en`); no se garantiza un buen comportamiento en castellano u otros idiomas.
- Es un fine-tune especializado en acciones de navegador; su uso como modelo de propósito general (chat, código, matemáticas) no está documentado y probablemente sea limitado.
- Riesgo de alucinación en la generación de acciones o parámetros de tool call no presentes en la captura de pantalla; conviene validar las acciones antes de ejecutarlas.
- No se dispone de información sobre sesgos del modelo base ni del proceso de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3.5-2B, cuyos términos no están detallados en la información disponible.
- El artefacto es una cuantización de terceros (bartowski); la calidad puede variar respecto al checkpoint original en bf16, especialmente en cuantizaciones de 3-4 bits.
- La model card no documenta la longitud de contexto ni el comportamiento en conversaciones multi-turno largas.
- El repositorio tiene un tamaño de 30,8 GB debido a la inclusión de todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/molmoweb2_2B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Fichero Q4_K_M recomendado: https://huggingface.co/bartowski/molmoweb2_2B-GGUF/blob/main/molmoweb2_2B-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13311: https://github.com/ggml-org/llama.cpp/releases/tag/b13311
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
