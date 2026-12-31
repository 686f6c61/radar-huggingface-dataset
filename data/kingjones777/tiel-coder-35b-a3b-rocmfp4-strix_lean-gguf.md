# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF es una requantización en formato GGUF del modelo Tiel-Coder-35B-A3B, un modelo de mezcla de expertos (MoE) orientado a generación de código y flujos de trabajo agénticos. Lo publica el usuario kingjones777 y deriva de la conversión GGUF de peculiar-ragdoll, que a su vez parte del modelo base ornith-ai/Ornith-1.5-35B-A3B. La contribución principal de esta ficha no es un nuevo entrenamiento, sino una cuantización de 4 bits específica para GPUs de AMD (formato ROCmFP4) optimizada para el chip Ryzen AI Max+ 395 «Strix Halo» (arquitectura gfx1151) y para el motor de inferencia Super Roc.

El modelo tiene 34.660.610.688 parámetros según los metadatos del Hub, con una arquitectura MoE de tipo `qwen35moe` en la que solo una fracción de los parámetros se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos). Soporta una ventana de contexto de 131.072 tokens según la configuración de ejemplo del autor y se distribuye con licencia Apache 2.0. Es relevante porque ofrece un modelo de 35B de clase agéntica ejecutable en hardware integrado con memoria unificada, sin VRAM discreta, lo que amplía el rango de despliegue local a plataformas AMD de consumo y estaciones de trabajo compactas.

El autor advierte explícitamente de una limitación de procedencia: la cuantización se construyó a partir de una versión `UD-Q8_K_XL` (35,81 GiB) ya cuantizada, no de pesos BF16 o F32. Se trata, por tanto, de una cuantización sobre cuantización, con mayor pérdida potencial que un Q4 derivado de precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (`qwen35moe` según la model card), con capas recurrentes y expertos enrutados |
| Parametros totales | 34.660.610.688 (34,66B) |
| Parametros activos | ~3B (inferido del sufijo A3B; el valor exacto no está indicado en la información disponible) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo del autor) |
| Tipos de cuantizacion | ROCmFP4 (TYPE_100 y TYPE_101, 4,25-4,5 bits por peso), Q5_K en embeddings de entrada, Q6_K en el cabezal de salida, FP32 en routers y capas recurrentes; media de 4,32 bits por peso; `general.file_type` = 106 (`Q4_0_ROCMFP4_STRIX_LEAN`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (18,7 GB en el repositorio; 17,46 GiB según la model card) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con capas recurrentes, heredado de ornith-ai/Ornith-1.5-35B-A3B y afine ajustado por peculiar-ragdoll como Tiel-Coder. La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO. Sí indica que existe un modo de razonamiento con etiquetas think, desactivable por petición mediante `chat_template_kwargs.enable_thinking`.

La innovación técnica de esta variante es la cuantización ROCmFP4, un formato de 4 bits diseñado para GPUs de AMD de la familia ROCm, con una escala por cada 32 pesos (4,25 bpw) o dos escalas por cada 32 pesos (4,5 bpw). El reparto de precisión es deliberadamente asimétrico: los expertos MoE usan TYPE_101 (ROCmFP4) y la atención alterna entre TYPE_100 y TYPE_101; el embedding de entrada se guarda en Q5_K y el cabezal de salida en Q6_K, ya que cada token muestreado pasa por él y su error afecta directamente al argmax. Routers y capas recurrentes se conservan en FP32. La model card señala que la cuantización se hizo con imatrix a partir del `UD-Q8_K_XL` del repositorio de origen.

## Capacidades

- Generación de texto conversacional en inglés (región `us` en los metadatos del Hub); el resto de idiomas no se declara.
- Generación de código y asistencia a la programación agéntica, con el sufijo del base orientado explícitamente a «agentic coding».
- Llamada a herramientas y function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Despliegue de agentes con contexto de 131.072 tokens, lo que permite mantener historiales largos de edición y razonamiento multi-paso.
- Modo de razonamiento opcional mediante etiquetas think, que se activa por petición y está desactivado en el comando de ejemplo.
- Inferencia local en hardware AMD con memoria unificada (Ryzen AI Max+ 395, gfx1151) mediante el motor Super Roc, y alternativa de lanzamiento desde Lemonade.

## Casos de uso

- Asistencia de programación local en un portátil o mini PC con Ryzen AI Max+ 395: el modelo cabe en 17,46 GiB de memoria unificada y genera código a unos 74 tok/s, suficiente para completar edición interactiva sin conexión a la nube.
- Agentes de edición multi-archivo: los 131.072 tokens de contexto permiten cargar árboles de proyecto y diffs largos, y el soporte de tool calling habilita la lectura y escritura de archivos desde el agente.
- Integración en IDE mediante servidor local compatible con la API de OpenAI: los metadatos incluyen `endpoints_compatible` y el comando de Super Roc expone `serve --host 127.0.0.1 --port 8080` con `--served-model-name`, de modo que puede apuntarse un plugin de IDE o un cliente de chat al endpoint.
- Revisión de código y explicación de fragmentos extensos: con procesado de prompt de 1825,7 tok/s en p1k y 1898,6 tok/s en p8k, el coste de analizar un fichero o un diff completo antes de emitir la respuesta es bajo en proporción.
- Flujos de razonamiento activable por tarea: el modo think se puede encender solo en peticiones complejas (depuración, diseño de algoritmos) y dejar apagado en completados rápidos, ajustando latencia por petición.
- Prototipado en CI/CD o entornos sin GPU discreta: al no requerir VRAM dedicada, se puede desplegar en máquinas AMD con memoria compartida y asignar capas a memoria del sistema si el chip no alcanza a cargar el modelo completo, aceptando una caída de velocidad.
- Evaluación de cuantizaciones para investigadores: la ficha de precisión por grupos de tensores permite comparar el efecto de ROCmFP4 frente a un Q4 construido desde BF16, un caso de estudio concreto sobre cuantización encadenada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Solo incluye métricas de rendimiento del motor en el hardware de prueba.

| Metrica | Valor | Equipo y condiciones |
|---|---|---|
| Tiempo de carga | 2 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 |
| Prompt tok/s (p1k) | 1825,7 | Un request a la vez, medido el 2026-11-23 |
| Prompt tok/s (p8k) | 1898,6 | Ídem |
| Generación tok/s (p1k) | 73,72 | Ídem |
| Generación tok/s (p8k) | 67,46 | Ídem |
| Generación de código tok/s | 74,0 (media de 2 prompts) | Ídem |
| Tool calls (requeridos / automáticos) | 7/8 / 7/8 | Ídem |
| Prompt cache turno 2 (tokens en caché / prompt) | 6962 / 6986 | Ídem |
| Contexto cargado | 131.072 tokens | Ídem |
| Drafter | desactivado | Ídem |
| Ancho de banda de memoria medido | ~215 GB/s | GPU integrada Radeon 8060S sobre GTT |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible.

## Requisitos de hardware

- Memoria necesaria para inferencia: el fichero ocupa 17,46 GiB según la model card (18,73 GB de peso en 4,32 bits por peso); el repositorio completo son 18,7 GB. Conviene presupuestar memoria adicional para la caché KV de 131.072 tokens, cuyo tamaño no se indica en la información disponible.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151, GPU integrada Radeon 8060S con memoria unificada y acceso por la apertura GTT, sin VRAM discreta), probado con 128 GB de memoria del sistema.
- Otras GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 adicionales (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build AMD Preview 1 de Super Roc. No hay velocidades publicadas para estos chips.
- No hay datos de funcionamiento con GPUs NVIDIA, y los números del autor no son comparables con GPU discreta porque el ancho de banda de memoria unificada (~215 GB/s) es el cuello de botella.
- Si la GPU tiene menos memoria que el modelo, se pueden dejar capas en memoria del sistema a costa de menor velocidad.
- Opciones de despliegue: Super Roc (motor para el que está tuneado), Lemonade mediante el binario `llamacpp.rocm_bin` y el fork público ROCmFPX de llama.cpp, que ya incluye el tipo de arquitectura `qwen35moe` y los tipos de tensor ROCmFP4 sin parches.
- Latencia y rendimiento medidos: 73,72 tok/s de generación en p1k y 67,46 tok/s en p8k; 74,0 tok/s en prompts de código; 1825,7 y 1898,6 tok/s de procesado de prompt. Las mediciones son con una petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B ROCmFP4 STRIX_LEAN (esta ficha) | 34,66B totales, ~3B activos | 131.072 | GGUF, ROCmFP4 (4,32 bpw) | Apache 2.0 | Repo actualizado el 2026-12-30, 952 descargas | 73,72 tok/s gen en Ryzen AI Max+ 395; sin benchmarks de calidad |
| Tiel-Coder-35B-A3B-GGUF (peculiar-ragdoll) | 34,66B totales (mismo base) | No disponible | GGUF, incluye `UD-Q8_K_XL` de 35,81 GiB | Apache 2.0 (heredada del base) | Disponible en Hugging Face | No disponible en la información proporcionada |
| ornith-ai/Ornith-1.5-35B-A3B (modelo base) | 35B de clase MoE A3B | No disponible | Pesos sin cuantizar (destino de la cadena) | Apache 2.0 | Disponible en Hugging Face | No disponible en la información proporcionada |

No hay datos en la información proporcionada para comparar con alternativas de 35B de otros fabricantes.

## Limitaciones y advertencias

- Cuantización sobre cuantización: esta variante se construyó desde el `UD-Q8_K_XL` del repo de origen, no desde BF16 o F32, por lo que la pérdida es mayor que la de un Q4 creado desde precisión completa; el propio autor lo advierte como parte de la procedencia.
- Los números de rendimiento son de una GPU integrada con memoria unificada y ~215 GB/s de ancho de banda; no son trasladables a GPU discreta.
- Sin benchmarks de calidad publicados: no hay evidencia en la información disponible del rendimiento del modelo en tareas de razonamiento, matemáticas o código frente a otros modelos.
- Idiomas no declarados en los metadatos del Hub y región `us`: no se garantiza un comportamiento sólido en castellano u otros idiomas.
- Tipos de tensor no soportados por herramientas estándar: Hugging Face no reconoce los tipos ROCmFP4, por lo que la etiqueta de cuantización del Hub puede mostrar un valor distinto; se necesita un runtime compatible (Super Roc o el fork ROCmFPX de llama.cpp).
- Soporte limitado a AMD: no hay indicaciones de funcionamiento en NVIDIA; las otras familias AMD están en vista previa y sin métricas de velocidad.
- Tool calling no perfecto: 7/8 en llamadas requeridas y 7/8 en automáticas, lo que exige validación y reintentos en producción.
- Riesgo de alucinación: el modelo no tiene modo de rechazo de afirmaciones no verificadas; con tareas de código conviene ejecutar tests reales antes de fusionar cambios.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y la cadena de requantizaciones pueden añadir condiciones del upstream que no se detallan en la información disponible; conviene revisar las fichas de ornith-ai/Ornith-1.5-35B-A3B y del repo de peculiar-ragdoll.
- El modo think viene desactivado en el comando de ejemplo y debe activarse por petición; el comportamiento sin él no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- Repositorio de la conversión GGUF de origen: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias de otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
