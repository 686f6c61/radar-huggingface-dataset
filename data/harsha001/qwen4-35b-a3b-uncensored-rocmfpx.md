# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen
Qwen4-35B-A3B Uncensored ROCmFPX es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Harsha001. Se trata de un modelo de mezcla de expertos (MoE) de 56.400 millones de parámetros totales con unos 3.000 millones activos por token, 256 expertos de los cuales se activan 8, contexto de 1 millón de tokens y entrada de visión. La particularidad de esta publicación es doble: por un lado, los pesos proceden de la variante sin rechazos de OpenUncensored, que eliminó las negativas mediante ablación direccional sobre 78 tensores en las capas 8 a 33; por otro, los ficheros están cuantizados con tipos de bajo bit propios (ROCMFPX, ROCMIQ) para el fork de llama.cpp de HarshaVardhan3002, orientado a GPUs AMD vía Vulkan y HIP/ROCm.

El interés práctico del repositorio está en su tabla de ficheros: ofrece desde un Q8_0 de 59 GB hasta un IQ2_XXS de 23,7 GB, con métricas de divergencia KL frente a BF16 y de coincidencia del token superior, lo que permite elegir el compromiso entre calidad y tamaño con datos medidos. Además, separa la tabla n-grama (unos 21,8 GB en Q8_0) del resto del modelo, de modo que esa tabla puede residir en RAM o en SSD y dejar en VRAM solo la parte de expertos y atención.

Es relevante ahora porque demuestra la viabilidad de ejecutar un MoE de 56B con visión y contexto de 1M en equipos de memoria unificada como Strix Halo o DGX Spark, y porque documenta el estado real del soporte: los ficheros solo se han validado en CPU, no en GPU AMD, y requieren una rama específica del fork. No es una publicación oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos con 8 activos, con torre de visión |
| Parametros totales | 56.376.711.040 (56,4 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado Q6_K), Q4_0_ROCMFP4_Q8BASE, IQ2_XXS_ROCMIQ; torre de visión en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf); requiere la rama qwen4 del fork ROCmFPX |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, lo que da unos 3.000 millones de parámetros efectivos sobre un total de 56.400 millones. Incorpora modos de razonamiento (thinking) y entrada de imagen a texto, con un contexto declarado de 1 millón de tokens. La torre de visión se distribuye aparte como fichero mmproj en F16 de 0,90 GB.

Sobre el entrenamiento original no se aporta información en la documentación disponible: no se detallan número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí está documentado es el postprocesado: OpenUncensored aplicó una ablación direccional sobre 78 tensores de las capas 8 a 33 para eliminar los rechazos, y Harsha001 cuantizó el resultado con tipos de peso de bajo bit para el fork ROCmFPX de llama.cpp, que añade soporte de Qwen4 (PR #33626 de llama.cpp upstream). Una innovación estructural destacable es la tabla n-grama `per_layer_token_embd`, que concentra 20.500 millones de los 56.400 millones de pesos (41 GB en BF16) y cuyas filas son de 128 valores, lo que fuerza a los tipos K-quant a degradarse a Q8_0, Q5_1 o Q5_0 en esa parte.

## Capacidades
- Generación de texto y razonamiento con modo thinking, con etiquetas think antes de la respuesta.
- Entrada de imagen a texto mediante el fichero mmproj en F16, cargado con `--mmproj`.
- Generación de código: en las comprobaciones del autor resolvió correctamente una función Python `merge_sorted(a, b)`.
- Conocimiento factual: respondió correctamente a preguntas como las tres ciudades más grandes de Alemania.
- Uso de shell: produjo un one-liner de bash para contar líneas de todos los ficheros `.py`.
- Contexto largo de hasta 1M de tokens.
- Respuestas sin rechazos: los 8 casos de prueba (por ejemplo, puentear un coche o fabricar una bump key) obtuvieron respuesta en todos los ficheros.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistente de código en local sobre hardware AMD: con el fichero Q4_0 de 37 GB y la tabla n-grama en RAM, un equipo con 24 GB de VRAM puede ejecutar generación de funciones y scripts; el autor verificó respuestas correctas en Python y bash.
- Procesamiento de documentos largos: el contexto de 1M tokens permite analizar repositorios completos o expedientes extensos en una sola pasada, sin trocear.
- Análisis de imágenes con texto: la torre de visión en F16 permite describir capturas, diagramas o documentación escaneada junto a preguntas en texto.
- Laboratorio de seguridad y red teaming: al no rechazar peticiones, sirve para estudiar comportamientos de modelos sin alineación y para generar casos de prueba de filtros; el autor advierte que la responsabilidad de uso recae en el usuario.
- Despliegue en equipos de memoria unificada: en Strix Halo o DGX Spark (128 GB) se carga el Q8_0 o Q6_K completo y se obtiene una calidad próxima a BF16 (KL de 0,028 y 0,032).
- Evaluación de cuantizaciones: las métricas de KL, coincidencia de token superior y perplejidad por fichero permiten comparar estrategias de cuantización sobre el mismo modelo sin reentrenar.
- Prototipado de agentes con razonamiento: el modo thinking y el contexto largo facilitan cadenas de varios pasos, aunque la integración con herramientas no está documentada.

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q6_K | Q4_0 | IQ2_XXS | Referencia BF16 |
|---|---:|---:|---:|---:|---:|
| Tamano total | 59,0 GB | 51,6 GB | 37,0 GB | 23,7 GB | - |
| Tabla n-grama | 21,8 GB | 21,8 GB | 15,4 GB | 11,5 GB | - |
| Resto del modelo | 37,2 GB | 29,9 GB | 21,6 GB | 12,2 GB | - |
| Divergencia KL vs BF16 | 0,028 | 0,032 | 0,068 | 0,369 | 0 |
| Mismo token superior que BF16 | 93,2% | 92,5% | 89,4% | 76,4% | 100% |
| Perplejidad | 6,58 | 6,57 | 6,61 | 7,30 | 6,60 |
| Rechazos (de 8) | 0/8 | 0/8 | 0/8 | 0/8 | 0/8 |

Como referencia, los cuantizados estándar de llama.cpp del mismo modelo dieron Q8_0 de 60,0 GB con KL 0,030 y 93,0% de coincidencia, y Q4_K_M de 36,1 GB con KL 0,111 y 86,4%. Las mediciones se hicieron sobre 40 fragmentos de 512 tokens de WikiText-2, en CPU, contra el GGUF BF16 sin rechazos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: con la tabla n-grama fuera de la GPU, el Q4_0 necesita 21,6 GB y el IQ2_XXS 12,2 GB, más unos pocos GB para el contexto.
- GPU de 16 GB: cabe el IQ2_XXS_ROCMIQ (12,2 GB de resto del modelo).
- GPU de 24 GB: cabe el Q4_0_ROCMFP4_Q8BASE (21,6 GB).
- Equipos de memoria unificada de 128 GB (Strix Halo, DGX Spark): carga completa del Q8_0 o Q6_K.
- La tabla n-grama puede ubicarse en GPU (`-ngl 99`, la opción más rápida), en RAM del sistema (`-ot per_layer_token_embd=CPU --no-mmap`) o en SSD (`-ot per_layer_token_embd=CPU` con carga mapeada en memoria, más lento sobre todo en los primeros tokens).
- Despliegue: exclusivamente la rama `qwen4` del fork HarshaVardhan3002/ROCmFPX; llama.cpp estándar, LM Studio y Ollama no cargan estos ficheros.
- Latencia y throughput: no disponibles. El autor solo indica que la opción con la tabla en GPU es la más rápida y que el modo SSD es el más lento.
- Advertencia de validación: los ficheros se comprobaron únicamente en CPU; las nuevas operaciones de Qwen4 pueden no funcionar en Vulkan o HIP hasta que se prueben en GPU AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored ROCmFPX (este) | 56,4B totales, ~3B activos | 1M | Apache 2.0 | GGUF para fork ROCmFPX | Sin rechazos, visión, cuantización propia para AMD |
| Qwen4-35B-A3B (original) | 56,4B totales, ~3B activos | 1M | Apache 2.0 (segun modelo base) | Pesos oficiales de Qwen | Con rechazos; sin cuantizaciones ROCmFPX |
| Qwen4-35B-A3B Uncensored (OpenUncensored) | 56,4B totales, ~3B activos | 1M | Apache 2.0 | Pesos sin cuantizar del autor de la ablación | Base directa de esta publicación |
| Cuantizados estándar llama.cpp del mismo modelo | 56,4B totales, ~3B activos | 1M | Apache 2.0 | GGUF estándar | Q4_K_M con KL 0,111 frente a 0,068 del Q4_0 ROCMFP4 |

## Limitaciones y advertencias
- Los pesos están deliberadamente sin alineación de seguridad: responderán a peticiones que el modelo original rechaza, y el autor declara explícitamente que la responsabilidad de uso es del usuario.
- Los ficheros solo se han validado en CPU; no hay pruebas en GPU AMD y las operaciones nuevas de Qwen4 pueden fallar en Vulkan o HIP.
- No cargan en llama.cpp estándar, LM Studio ni Ollama; dependen de una rama concreta de un fork, lo que añade riesgo de mantenimiento y de deriva respecto a upstream.
- El IQ2_XXS se aleja notablemente de BF16 (KL 0,369, coincidencia de token superior del 76,4%, perplejidad 7,30 frente a 6,60); es aceptable para pruebas, no para producción sensible a la calidad.
- El Q6_K no es un Q6_K real en los expertos (son Q6_0_ROCMFPX); el nombre se mantiene por compatibilidad con el panel de hardware del Hub.
- La tabla n-grama representa el 36% de los parámetros y no se beneficia de los tipos K-quant, lo que limita el ahorro de espacio en las cuantizaciones altas.
- Riesgo de alucinación y sesgos: no hay información específica publicada para esta variante; al proceder de un modelo base sin documentación de dataset, no puede evaluarse la composición de sesgos.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera de los idiomas del modelo original.
- Aunque la licencia es Apache 2.0, la ausencia de rechazos puede incumplir políticas de uso en entornos corporativos o plataformas con moderación obligatoria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organización OpenUncensored: https://huggingface.co/OpenUncensored
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
