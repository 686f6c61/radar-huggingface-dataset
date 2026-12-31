# kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF

## Resumen
OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF es una cuantización en formato ROCmFP4 (4 bits orientada a GPU AMD) del modelo OrionLLM/OxCoder-9B, publicada por el usuario kingjones777. El modelo base es un transformer denso híbrido de arquitectura Qwen3.5, con 32 capas que combinan 24 capas de atención lineal Gated DeltaNet y 8 capas de atención completa (una de cada cuatro es completa), 9.409.813.744 parámetros, ventana de contexto de 262.144 tokens y capacidad multimodal de texto e imagen.

La particularidad de esta build es que incorpora una cabeza MTP (multi-token prediction) injertada para decodificación especulativa, un proyector de visión en BF16 y un parche de caché de prompt, todo empaquetado en ficheros GGUF cuantizados en un formato de 4 bits diseñado específicamente para GPUs AMD. El objetivo es ejecutar un modelo de casi 9.400 millones de parámetros con calidad cercana a BF16 en hardware Strix Halo (Ryzen AI Max+ 395, gfx1151), donde la memoria es compartida y la eficiencia de ancho de banda resulta crítica.

Resulta relevante ahora porque el autor publica métricas reales medidas sobre ese chip —1.862,1 tok/s de procesado de prompt, 62,35 tok/s de generación con 1k de contexto y 99,4 tok/s generando código— además de una evaluación de calidad en términos de divergencia KL frente a BF16 sobre un corpus retenido (wikitext-2 test, 40.920 tokens). El repositorio acumula 3.835 descargas desde su creación el 17 de septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido Qwen3.5: 32 capas (24 Gated DeltaNet de atención lineal + 8 de atención completa, una de cada cuatro), hidden 4096, FFN 12288, 16 cabezas de atención y 4 de KV |
| Parametros totales | 9.409.813.744 (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 131.072 cargados en la medición publicada |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits con una escala por 32 pesos, 4,5 bits con dos escalas por 32 pesos), Q6_K (6,56 bits) y Q5_K (5,5 bits) según la variante; normas y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero auxiliar mmproj en BF16 |
| Variantes publicadas | FAST (4,52 bits/weight, 5,2 GB), STRIX_LEAN (4,69 bits/weight, 5,39 GB) y COHERENT (4,97 bits/weight, 5,72 GB) |
| Proyector de vision | mmproj-OxCoder-9B-BF16.gguf, 0,92 GB, BF16 |
| Tamano del repositorio | 17,3 GB |
| Pipeline | image-text-to-text |
| Descargas / likes | 3.835 / 1 |

## Arquitectura y entrenamiento
El modelo base OrionLLM/OxCoder-9B sigue la arquitectura Qwen3.5 en variante híbrida: de sus 32 capas, 24 emplean Gated DeltaNet, un mecanismo de atención lineal recurrente, y 8 emplean atención completa, dispuestas de forma que una de cada cuatro capas es de atención completa. Con hidden size de 4096, FFN de 12288 y una relación de 16 cabezas de atención frente a 4 de KV, el diseño reduce el coste computacional y de estado en secuencias largas mientras conserva capacidad de recuperación precisa en las capas de atención completa. La ventana de contexto alcanza 262.144 tokens y el pipeline soporta entrada conjunta de imagen y texto.

Sobre ese base, la build añade una cabeza MTP (multi-token prediction) para decodificación especulativa, de modo que el propio modelo actúa como drafter sin necesidad de un modelo auxiliar. También incorpora un proyector de visión en BF16 y un parche de caché de prompt. La cuantización se generó con calibración imatrix y el formato ROCmFP4, que almacena las normas y escalas en FP32 y utiliza 4,25 o 4,5 bits por peso según la variante; el head de salida se mantiene en Q6_K (6,56 bits) y el embedding de entrada en Q5_K, Q6_K o ROCmFP4 según el tier. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto y código: el autor reporta 99,4 tok/s de media en dos prompts de código sobre Ryzen AI Max+ 395.
- Razonamiento con modo thinking: desactivado por defecto en el ejemplo de lanzamiento y activable por petición mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Multimodal de texto e imagen: pipeline image-text-to-text con proyector mmproj en BF16; la medición de visión figura como "pass".
- Tool calling / function calling: 7 de 8 en tool calls obligatorias y 7 de 8 en automáticas según la tabla de mediciones del autor.
- Decodificación especulativa con cabeza MTP integrada, con profundidad de borrador configurable (el ejemplo usa -d 3).
- Caché de prompt: en el segundo turno se reutilizaron 6.961 de 6.986 tokens de prompt.
- Contexto largo: 131.072 tokens cargados en la configuración medida, frente a los 262.144 del modelo base.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso
- Asistente de código en local sobre portátiles o mini-PC con Ryzen AI Max+ 395: el modelo cabe en 5,2–5,72 GB y alcanza 99,4 tok/s en generación de código, lo que permite autocompletado y generación de funciones con latencia baja sin GPU dedicada.
- Automatización de agentes con tool calling: la tasa reportada de 7/8 en tool calls obligatorias y automáticas, junto con una caché de prompt que reutiliza 6.961 de 6.986 tokens en el segundo turno, lo hace adecuado para bucles de agente multi-paso donde el contexto se repite.
- Análisis de capturas e interfaces: al ser un modelo image-text-to-text con proyector BF16 de 0,92 GB, puede recibir una captura de pantalla o un diagrama y devolver explicaciones, texto extraído o código asociado.
- Revisión de repositorios y documentación técnica: con 131.072 tokens de contexto cargados en la configuración medida, se pueden pasar ficheros completos o varios módulos en una sola petición para resúmenes y detección de errores.
- Despliegue en pipelines de CI con llama.cpp o Lemonade: la build se integra mediante "lemonade pull OxCoder-9B-MTP-ROCmFP4-imatrix" y el servidor superroc, lo que permite lanzar comprobaciones de código en máquinas AMD sin depender de la nube.
- Sustitución de un modelo de 9B en BF16 en equipos con memoria limitada: la variante COHERENT ocupa 5,72 GB frente a los aproximadamente 18,8 GB que exigiría BF16, manteniendo el head de salida en 6,56 bits.
- Investigación sobre cuantización de 4 bits en AMD: la model card publica KLD por token frente a BF16 sobre wikitext-2 test, lo que sirve como referencia reproducible para comparar formatos ROCmFP4, Q4_K o Q5_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de velocidad y de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 7 s |
| Prompt tok/s (p1k) | 1862,1 |
| Prompt tok/s (p8k) | 1960,7 |
| Generacion tok/s (p1k) | 62,35 |
| Generacion tok/s (p8k) | 97,21 |
| Generacion de codigo tok/s | 99,4 (media de 2 prompts) |
| Tool calls obligatorias / automaticas | 7/8 / 7/8 |
| Cache de prompt, turno 2 (cacheados / prompt) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

Medido en Ryzen AI Max+ 395 con 128 GB de memoria, Super Roc 0.20.0 (release candidate), una petición a la vez, el 23 de noviembre de 2026.

Fidelidad de cuantización frente a BF16 (logits de referencia en CPU, wikitext-2 test, -c 2048, 40 fragmentos de 1.023 tokens puntuados = 40.920 tokens):

| Tier | Build | Tamano | KLD vs BF16 | Top-1 identico | PPL (x BF16) |
|---|---|---|---|---|---|
| STRIX_LEAN | estandar | 5,03 GiB | 0,0879 ± 0,0034 | 89,29 % | 6,7713 (dato parcial) |
| FAST / STRIX_LEAN / COHERENT | segunda build (ROCmFP4) | 5,2 / 5,39 / 5,72 GB | No disponible en el extracto | No disponible | No disponible |

La model card indica que la segunda build conserva anchos de bits y tipos de tensor idénticos a la estándar y que el coste por token es el mismo, moviendo únicamente calidad.

## Requisitos de hardware
- VRAM o memoria unificada: entre 5,2 GB (FAST) y 5,72 GB (COHERENT) para los pesos, más 0,92 GB del proyector de visión en BF16; con caché KV para 131.072 tokens el consumo total es sensiblemente mayor, aunque no se publica la cifra exacta.
- Hardware principal: Ryzen AI Max+ 395 con 128 GB de memoria (Radeon 8060S, gfx1151, familia Strix Halo), donde se midieron las velocidades indicadas.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), disponible en la release amd-preview-1 del repositorio Super Roc. No hay velocidades publicadas para estos chips.
- GPU con menos memoria que el modelo: el autor indica que puede mantener algunas capas en memoria del sistema a menor velocidad.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; los tensores ROCmFP4 son un formato propio de AMD que Hugging Face aún no reconoce en su etiquetado.
- Motores de despliegue: Super Roc 0.20.0 (servidor propio con soporte de decodificación especulativa MTP) y Lemonade configurando llamacpp.rocm_bin hacia el binario de Super Roc. La compatibilidad con llama.cpp estándar, vLLM, Ollama o TGI no se documenta en la información proporcionada.
- Latencia y throughput: 1.862,1 tok/s de prompt con 1k de contexto, 62,35 tok/s de generación con 1k y 97,21 tok/s con 8k; 7 s de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| OxCoder-9B-MTP-ROCmFP4-imatrix (esta build) | 9.409.813.744 | 262.144 (131.072 cargados en la medición) | GGUF ROCmFP4 + Q6_K/Q5_K, 5,2–5,72 GB, mas mmproj BF16 de 0,92 GB | Apache-2.0 | Vision, MTP, orientado a gfx1151 |
| OrionLLM/OxCoder-9B | 9.409.813.744 | 262.144 | Pesos del modelo base (formato no detallado en la información) | Apache-2.0 | Modelo de referencia, texto e imagen |
| kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF | 9.409.813.744 | 262.144 | GGUF ROCmFP4, mismos tres tiers y anchos de bits | Apache-2.0 | Build estándar; segun el autor, esta build mueve calidad, no tamano |
| Cuantizaciones GGUF de ~9B en Q4_K/Q5_K para llama.cpp | No disponible | No disponible | No disponible | No disponible | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias
- Dependencia fuerte de hardware: las velocidades publicadas corresponden solo a Strix Halo (gfx1151) con Super Roc 0.20.0; para RDNA 3, RDNA 3.5 y RDNA 4 hay únicamente una build de vista previa sin métricas.
- Formato propietario: ROCmFP4 no es reconocido por el etiquetado de Hugging Face, por lo que los tamaños aparentes del repositorio pueden no coincidir con los reales; el propio autor advierte que la tabla de precisión se leyó de las cabeceras de los ficheros.
- Contexto efectivo: aunque el base soporta 262.144 tokens, la configuración medida carga 131.072; no se publica el impacto en memoria de la caché KV a contexto completo.
- Riesgo de alucinación: no se han publicado evaluaciones de tareas (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de error; el único dato de fidelidad es la divergencia KL frente a BF16.
- Idiomas: la información de idiomas aparece como no disponible, por lo que no se garantiza cobertura multilingüe más allá de la que ofrezca el modelo base.
- Evaluación de calidad parcial: del tier STRIX_LEAN estándar solo consta KLD 0,0879 ± 0,0034, top-1 del 89,29 % y un valor de PPL truncado en la información disponible; para la segunda build no hay cifras completas.
- Tool calling imperfecto: la tasa reportada es de 7/8, es decir, hay fallos en aproximadamente una de cada ocho llamadas obligatorias; conviene validar las llamadas en producción.
- Nota de alcance del recuento de parámetros: el recuento no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Licencia Apache-2.0: permite uso comercial, pero si el modelo base tiene condiciones adicionales no detalladas, conviene revisarlas antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-imatrix-GGUF
- Modelo base: https://huggingface.co/OrionLLM/OxCoder-9B
- Build estándar: https://huggingface.co/kingjones777/OxCoder-9B-MTP-ROCmFP4-GGUF
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release de vista previa para otras AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencias y reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
