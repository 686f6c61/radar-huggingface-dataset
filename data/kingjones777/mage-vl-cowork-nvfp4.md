# kingjones777/Mage-VL-Cowork-NVFP4

## Resumen

Mage-VL-Cowork-NVFP4 es una cuantización NVFP4 de microsoft/Mage-VL-Cowork, un modelo vision-language de tipo llava_onevision2 orientado a computer use: lee una captura de pantalla, razona y responde con la siguiente acción (clic, pulsación de tecla, escritura o comando bash). Lo publica el usuario kingjones777 como build cuantizado (w4a16/w8a16, weight-only) pensado para ejecutarse en una sola GPU NVIDIA GB10 (clase DGX Spark) con vLLM.

El interés está en la mezcla de precisión: solo las 36 capas MLP `down_proj` del modelo de texto usan NVFP4; atención y `gate_proj`/`up_proj` van en FP8, y la torre de visión permanece en BF16. El resultado ocupa 5,46 GB frente a 8,9 GB del BF16 original y duplica la velocidad de decodificación (53,3 tok/s frente a 22,6 tok/s en el mismo equipo), manteniendo una perplejidad en wikitext-2 de 54,13 frente a 53,40 del BF16 (1,014x).

Es relevante porque los agentes GUI generan cientos de tokens de razonamiento antes de cada acción, de modo que la latencia de decodificación domina el coste por paso; este build reduce ese cuello de botella sin degradar las métricas de acción registradas por el autor (10/15 tareas en OSWorld en ambos builds).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language llava_onevision2 con torre de visión + modelo de texto tipo transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo de vLLM usa `--max-model-len 65536`) |
| Tipos de cuantizacion | NVFP4 (MLP `down_proj`, 36 capas), FP8 (atención y `gate_proj`/`up_proj`), BF16 (torre de visión); activaciones en BF16 (W4A16 y W8A16, weight-only) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | compressed-tensors con precisión mixta (safetensors), requiere vLLM con kernels Marlin para NVFP4 |

## Arquitectura y entrenamiento

El modelo base microsoft/Mage-VL-Cowork corresponde a una arquitectura de visión-lenguaje llava_onevision2 que procesa capturas de pantalla junto con texto y emite un formato propio de acciones de computer use (clic, teclado, escritura, comando bash). Esta versión cuantizada aplica un receta mixta con librerías GPTQ, llm-compressor y compressed-tensors: precisión NVFP4 en los 36 `down_proj` de las capas MLP (aproximadamente una cuarta parte de los pesos del modelo de texto), FP8 en atención y en `gate_proj`/`up_proj`, y BF16 en la torre de visión, manteniendo las activaciones en BF16.

El autor documenta el proceso de selección de la receta mediante perplejidad en wikitext-2 (100 ventanas de 512 tokens): las variantes W4A4 con todos los lineales en NVFP4 empeoraban hasta 1,200x respecto al BF16 (PPL 64,09), y la combinación final alcanza 1,014x (PPL 54,13). El autor destaca que las etiquetas think del modelo base, orientadas a razonamiento previo a la acción, son incompatibles con un uso genérico de tool calling: con seis herramientas OpenAI el modelo tiende a entrar en bucles con estas etiquetas. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base; la model card sí etiqueta los datasets empleados en relación con el proyecto (HuggingFaceH4/ultrachat_200k y Salesforce/wikitext).

## Capacidades

- Comprensión de imagen y texto: pipeline image-text-to-text con soporte de múltiples imágenes por prompt (la configuración recomendada admite hasta 4 imágenes, `max_pixels` 3.211.264).
- Computer use y agentes GUI: lectura de capturas de pantalla y emisión de acciones bien formadas (clic, teclas, escritura, bash) en su formato específico.
- Modo de razonamiento con etiquetas think antes de la acción; vLLM lo soporta con `--reasoning-parser qwen3`.
- Soporte de tool calling vía la API de OpenAI tools (parseador `hermes`), aunque el autor reporta que funciona de forma fiable con una herramienta simple y es débil con listas de seis herramientas.
- Razonamiento multistep: el autor valida un bucle agente de 15 tareas en OSWorld manteniendo las tres últimas capturas en el contexto, con soporte de prefix caching de vLLM.
- Generación de texto y comprensión de imágenes en inglés; no se declaran otros idiomas.

## Casos de uso

- Monitorización y ejecución de tareas repetitivas de escritorio: un agente que recibe capturas de pantalla y ejecuta secuencias de clics y teclas; el modelo base está entrenado específicamente para ese formato de acción, y el cuantizado mantiene idéntica tasa de acierto en clics sintéticos (111/120 en ambos builds).
- Asistente de escalado de tareas en un entorno de escritorio remoto: el modelo lee la pantalla actual, razona y devuelve la siguiente acción, manteniendo las tres últimas capturas en el contexto mediante soporte de prefix caching (99,2% de reutilización de prefijo en el segundo turno).
- Automatización de tareas de pruebas sobre entornos virtualizados: el autor evalúa un bucle agente de 15 tareas en OSWorld con el mismo rendimiento que el BF16 (10/15) y con prefill un 8% más rápido, lo que reduce el coste por paso en bucle cerrado.
- Despliegue de un agente GUI en un equipo de borde GB10/DGX Spark: el tamaño de 5,46 GB y las 53,3 tok/s de decodificación permiten ejecutar el modelo junto a otros modelos en el mismo nodo, algo que el autor reporta haber hecho con vLLM 0.32.0.
- Integración con un único endpoint de tool calling: el modelo pasa la prueba de una herramienta `get_weather` vía la API OpenAI de vLLM, por lo que puede utilizarse como backend de un agente con tool calling puntual.
- Asistente de toma de decisiones sobre documentación de pantallas conocidas: el autor valida el modelo sobre capturas reales de un conjunto como desktop-accessibility-screenshot-json-dumps, donde el 100/119 de respuestas terminan en un bloque de acción bien formado con este build.
- Prototipado de flujos de automatización de navegador o aplicaciones de escritorio en entornos Dev: la compatibilidad con vLLM y `llava_onevision2` en transformers reduce los requisitos de VRAM respecto al BF16 de 8,9 GB.

## Benchmarks y rendimiento

| Benchmark | BF16 original | Este repo | Ratio / notas |
|---|---:|---:|---|
| wikitext-2 test PPL, 100 ventanas × 512 | 53,40 | 54,13 | 1,014x |
| wikitext-2 validación PPL, 100 ventanas × 512 | 55,02 | 55,96 | 1,017x |
| Clics en pantallas sintéticas, 120 peticiones: aciertos | 111 | 111 | Igual |
| Clics en pantallas sintéticas, 120 peticiones: acciones bien formadas | 117 | 118 | Igual / ligeramente mejor |
| Distancia mediana al centro del objetivo (fracción de pantalla) | 0,0132 | 0,0132 | Igual |
| Capturas reales de escritorio, 119 peticiones: acciones bien formadas | 105 | 100 | Diferencia dentro del ruido según el autor (sign test bilateral p = 0,38) |
| Tool calling con una herramienta (`get_weather`), API OpenAI | pass | pass | Igual |
| Tool calling con seis herramientas, seis peticiones | 2/6 | 1/6 | Ambos débiles |
| OSWorld, 15 tareas, bucle agente propio | 10/15 | 10/15 | Igual |

| Métrica de velocidad (una GB10, vLLM 0.32.0) | BF16 antes | Este repo | BF16 después |
|---|---:|---:|---:|
| Decodificación, 1.024 tokens, mediana de 3 (tok/s) | 22,61 | 53,34 | 22,63 |
| Prefill, 8.192 tokens, mediana de 3 (s) | 1,207 | 1,111 | — |
| Primer token en paso con captura, prefijo en caché (s) | 0,111 | 0,076 | 0,107 |

Speedups declarados: 2,36x en decodificación, ~8% más rápido en prefill (7.370 frente a 6.790 tok/s). No se reportan otras métricas de benchmark (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,46 GB en safetensors en precisión mixta; el BF16 original ocupa 8,9 GB. Con activaciones y overhead de vLLM, se requiere algo más que el tamaño de los pesos.
- GPU recomendadas por el autor: una seule NVIDIA GB10 (clase DGX Spark) en el contenedor `vllm/vllm-openai:v0.32.0`. No se ofrecen mediciones para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumidor: no disponible como dato medido; el autor menciona kernels `MarlinNvFp4LinearKernel` en GB10, pero no documenta despliegue en otras tarjetas.
- Opciones de despliegue: vLLM 0.32.0 con `--trust-remote-code` y `--reasoning-parser qwen3`, `--tool-call-parser hermes`, `--enable-prefix-caching`, `--limit-mm-per-prompt '{"image":4,"video":0}'` y `--mm-processor-kwargs '{"max_pixels":3211264}'`. No se documenta el uso con llama.cpp, Ollama ni TGI.
- Latencia y throughput medida en GB10: 53,34 tok/s en decodificación de 1.024 tokens; 0,076 s hasta el primer token en paso con captura y prefijo en caché; 1,111 s para un prefill de 8.192 tokens.
- La configuración de ejemplo elevada a 65.536 tokens de contexto es la que da el autor; él mismo reduce `--max-model-len` en su instalación para cohabitar con otros dos modelos en una Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kingjones777/Mage-VL-Cowork-NVFP4 (este) | no disponible | no disponible (config de ejemplo: 65.536) | 53,3 tok/s en GB10; PPL wikitext 54,13; 10/15 OSWorld | apache-2.0 | Hugging Face, compressed-tensors |
| microsoft/Mage-VL-Cowork (BF16) | no disponible | no disponible | 22,6 tok/s en GB10; PPL 53,40; 10/15 OSWorld | apache-2.0 | Hugging Face, transformers |
| Variantes W4A4 del propio autor (descartadas) | no disponible | no disponible | PPL 64,09 (worst) a 58,04; 65,6–71,3 tok/s | apache-2.0 | No publicadas en este repo |
| Otros modelos de computer use de similar tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es 4-bit en todo el modelo: solo 36 capas `down_proj` están en NVFP4; atención y `gate_proj`/`up_proj` están en FP8 y la torre de visión en BF16. Las activaciones son BF16 (W4A16/W8A16), por lo que vLLM usa kernels Marlin en lugar de aritmética FP4 nativa.
- Calidad: la perplejidad en wikitext-2 sube un 1,4%–1,7% respecto al BF16 (54,13 y 55,96 frente a 53,40 y 55,02); el autor la considera una tasa aceptable y el dato de referencia es la ratio, no el valor absoluto (PPL alta en ambos builds porque es un modelo de agente).
- Capturas reales de escritorio: 100/119 acciones bien formadas frente a 105/119 del BF16; cuando falla, el modelo suele seguir narrando pasos tras la primera acción y emitir una segunda llamada de herramienta rota.
- Tool calling genérico débil: con seis herramientas OpenAI solo acierta 1/6 en este build (2/6 en BF16); tiende a bucles con las etiquetas think. Está entrenado para su formato propio de computer use.
- Idioma: solo inglés según la etiqueta de idiomas; no se documenta rendimiento multilingüe.
- Licencia Apache 2.0 heredada del modelo base; el autor no añade restricciones, pero no hay garantía de que el uso comercial en entornos de escritorio reales esté validado por pruebas del propio autor (OSWorld solo con 15 tareas).
- Riesgo de alucinación en acciones sobre pantallas: el autor documenta tasas de acciones mal formadas de alrededor del 10–15% en capturas reales, lo que exige validación en producción.
- Contexto máximo: no se especifica en la información disponible; la configuración de vLLM de ejemplo se limita a 65.536 tokens y el autor reduce el límite para caber en su hardware.
- Requiere `trust_remote_code` en vLLM y la versión 0.32.0 probada; el resto de combinaciones de versión y kernels no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Mage-VL-Cowork-NVFP4
- Modelo base: https://huggingface.co/microsoft/Mage-VL-Cowork
- Dataset de capturas reales citado: https://huggingface.co/datasets/dixantp/desktop-accessibility-screenshot-json-dumps
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
- Imagen de vLLM utilizada: `vllm/vllm-openai:v0.32.0` (no disponible enlace directo en la información proporcionada)
- Paper, blog, repositorio y demos: no disponible
