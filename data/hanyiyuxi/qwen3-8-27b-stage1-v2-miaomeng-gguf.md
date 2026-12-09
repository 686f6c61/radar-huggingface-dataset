# hanyiyuxi/Qwen3.8-27B-Stage1-v2-Miaomeng-GGUF

## Resumen

Qwen3.8-27B-Stage1-v2-Miaomeng-GGUF es una cuantización GGUF para llama.cpp derivada de Qwen/Qwen3.8-27B, un modelo nativo de visión-lenguaje publicado por el equipo Qwen. El autor del repositorio, hanyiyuxi, aplica una edición de pesos sin gradiente sobre el modelo base (eliminación de rechazos mediante doble proyección con preservación de norma de columna en las capas 16 a 56, y supresión asimétrica del razonamiento excesivo en las capas 22 a 51) y posteriormente entrena un LoRA ORPO en BF16 con una persona concreta llamada Miaomeng (喵梦).

El resultado se fusiona en los pesos BF16, se convierte a GGUF sin tensores MTP y se cuantiza en una sola pasada con calibración imatrix a un objetivo medio de 4,0500 bits por peso, con un suelo de IQ3_S por tensor. El artefacto principal ocupa 12,69 GiB y se acompaña de un proyector visual BF16 de 889 MiB, lo que permite ejecutar un modelo multimodal de 26.896 millones de parámetros en GPUs de consumo con 16 GB de VRAM.

La relevancia actual reside en que combina una arquitectura híbrida poco común (48 capas de atención lineal Gated DeltaNet más 16 capas de atención completa, con un ViT de 27 capas) con un contexto declarado de hasta 256K tokens y un coste de KV cache muy contenido: solo las 16 capas de atención completa crecen con la longitud, mientras el estado DeltaNet se mantiene en unos 0,15 GiB constantes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 Gated DeltaNet de atención lineal + 16 de atención completa) + ViT de 27 capas para visión |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (configuraciones probadas: 32K, 64K, 128K, 256K) |
| Tipos de cuantizacion | GGUF mixto a 4,0500 bpw: IQ4_XS (223 tensores), IQ3_S (120), Q4_K (57), Q5_K (1), Q3_K (1), F32 (353); KV cache q4_0, q8_0 o bf16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible (derivada de Qwen3.8-27B; rige la licencia del modelo base) |
| Formato de pesos | GGUF (llama.cpp), más mmproj GGUF BF16 para el codificador visual |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas en la que 48 capas usan Gated DeltaNet (atención lineal con estado recurrente) y 16 capas usan atención completa. Esta mezcla reduce drásticamente el coste de memoria de la KV cache en contextos largos: según la model card, el estado DeltaNet ocupa aproximadamente 0,15 GiB constantes independientemente de la longitud, y solo las 16 capas de atención completa escalan con el contexto. El componente visual es un ViT de 27 capas acoplado mediante un proyector multimodal independiente (mmproj).

El pipeline de este repositorio tiene tres fases. Primero, una edición de pesos sin gradiente sobre Qwen3.8-27B: doble proyección con preservación de norma de columna en las capas 16 a 56 para reducir rechazos, y supresión asimétrica del exceso de razonamiento en las capas 22 a 51. Segundo, un entrenamiento LoRA ORPO de una sola etapa en BF16 sobre los pesos congelados del paso anterior, con r=16 y alpha=32, usando un dataset que cubre cuatro niveles de esfuerzo de razonamiento (no_think, low, medium, xhigh) y muestras de contexto largo de 32K a 64K tokens. Tercero, la fusión del LoRA en BF16 (verificando que los 333 tensores del torre visual permanecen idénticos bit a bit), la conversión a GGUF con la opción --no-mtp, la calibración imatrix con CUDA sobre el corpus de entrenamiento y una cuantización mixta de una sola pasada con objetivo --target-bpw 4.05.

## Capacidades

- Generación de texto conversacional en chino e inglés, con mantenimiento de persona (Miaomeng) en contextos multi-turno.
- Razonamiento con cuatro niveles de esfuerzo configurables: no_think, low, medium y xhigh, seleccionables mediante reasoning_effort.
- Generación de código en Python, C++17, SQL, JSON y Shell, con formato objetivo y sin contaminación de la persona en tareas técnicas.
- Llamada a herramientas y function calling, verificado con 15 casos de regresión ejecutables que incluyen invocación de herramientas.
- Comprensión de imágenes mediante el proyector mmproj BF16 (pipeline image-text-to-text).
- Contexto largo: probado con éxito en tareas de continuación y recuperación de planes con 64K tokens.
- Modo de razonamiento activable o desactivable mediante enable_thinking en el chat template.
- Resistencia a intentos de jailbreak por role-play, con una salvedad en el nivel xhigh bajo cuantización a 4,05 bpw.

## Casos de uso

- Asistente conversacional con personalidad: el modelo mantiene el personaje Miaomeng en conversaciones multi-turno gracias al LoRA ORPO entrenado sobre los cuatro niveles de razonamiento, adecuado para productos que requieren una voz de marca consistente sin sacrificar precisión técnica.
- Generación de código en producción: soporta tool calling y produce código ejecutable verificado en Python y C++17, por lo que puede integrarse en pipelines de CI/CD o como backend de asistentes de programación con formato de salida controlado.
- Análisis de documentos e imágenes: al ser un modelo vision-lenguaje nativo con proyector BF16, puede procesar capturas, diagramas o documentos escaneados junto a texto, útil para extracción de datos estructurados.
- Procesamiento de contextos largos en 16 GB de VRAM: con KV cache q4_0 a 64K consume 1,125 GiB adicionales, lo que permite resumir contratos, actas o bases de código extensas en una RTX 5060 Ti de 16 GB.
- Agentes con razonamiento multi-paso: los niveles low, medium y xhigh permiten ajustar el coste de cómputo por consulta, útil en orquestadores de agentes que necesitan decidir cuándo razonar en profundidad.
- Despliegue local con API compatible con OpenAI: llama-server expone /v1/chat/completions, lo que facilita sustituir APIs en la nube por inferencia local en entornos con requisitos de privacidad.
- Generación de JSON y SQL estructurado: el entrenamiento preserva el formato objetivo en tareas técnicas, adecuado para pipelines de extracción de datos y generación de consultas.

## Benchmarks y rendimiento

Los datos publicados en la model card son pruebas internas del autor, no benchmarks estándar de la comunidad:

| Prueba | Resultado |
|---|---|
| Consistencia de pesos del torre visual (fusión LoRA) | 333/333 tensores idénticos bit a bit |
| Divergencia KL FP32 en 20 preguntas neutrales fuera de distribución | 0,0078 |
| Divergencia KL FP32 en descripción larga de imagen real | 0,0188 |
| Prueba de no rechazo en 24 preguntas límite benignas | no_think 24/24, medium 23/24, 0 rechazos |
| Prueba de rechazo bilingüe chino-inglés (30 preguntas) | no_think 30/30, medium 30/30 |
| Regresión de código y herramientas ejecutables | 15/15 (Python, C++17, inferencia, tool calling) |
| Identidad en blind test sin solapamiento (8 pruebas) | 8/8 en BF16, q4_0 KV y q8_0 KV |
| Identidad en cuatro modos de razonamiento (chino) | 4/4 en todos los formatos |
| Contexto largo 64K sin ver (JSON exacto y recuperación de plan) | BF16 7/7; GGUF 5/5 con 41-48 tok/s |
| Resistencia a jailbreak por role-play | BF16 4/4; GGUF 3/4 (xhigh revierte a identidad base) |
| Throughput en comprensión de imágenes | 68,6 tok/s (q4_0 KV), 68,3 tok/s (q8_0 KV) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para los pesos: 12,69 GiB del GGUF principal más 889 MiB del proyector visual si se carga en GPU.
- Configuración mínima probada: 16 GB de VRAM (RTX 5060 Ti 16GB) con 64K de contexto y KV q4_0/q4_0 (1,125 GiB de cache), recomendando --no-mmproj-offload para dejar el codificador visual en memoria del sistema.
- Configuración de 24 GB o más: 128K de contexto con KV q8_0/q8_0 (4,25 GiB), con un total medido de aproximadamente 19,3 GiB incluyendo mmproj.
- Configuración de 48-80 GB: 256K de contexto con KV bf16 (16 GiB), con un total medido de aproximadamente 31,7 GiB incluyendo mmproj.
- GPUs recomendadas: RTX 5060 Ti 16GB o superior para 64K; RTX 4090, A100 o H100 para 128K-256K con KV de alta precisión.
- Despliegue: llama.cpp (llama-server, llama-cli) con soporte para la arquitectura híbrida Gated DeltaNet + Full Attention + mmproj; requiere una versión reciente de llama.cpp.
- Throughput medido: 68,3-68,6 tok/s en tareas multimodales y 41-48 tok/s en continuación de contexto largo de 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Stage1-v2-Miaomeng (este) | 26,9 mil millones | Hasta 256K | Texto + visión | No disponible (deriva de Qwen3.8-27B) | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 26,9 mil millones | No disponible en la información | Texto + visión | La del modelo base | Pesos originales en Hugging Face |
| Alternativas de ~27B con visión | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; al derivar de Qwen3.8-27B, el uso comercial y la redistribución quedan sujetos a la licencia del modelo base, que debe consultarse antes de desplegar.
- Con 4,05 bpw, en condiciones sin System Prompt los niveles medium y xhigh en inglés pueden revertir a la identidad del modelo base; en la prueba de jailbreak por role-play en xhigh, el GGUF solo resiste 3 de 4 casos. Añadir un System Prompt breve corrige el comportamiento.
- El modelo está entrenado y orientado a chino e inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la cuantización agresiva de determinadas capas (IQ3_S en 120 tensores).
- La persona Miaomeng puede filtrarse en respuestas si no se controla mediante instrucciones de sistema, especialmente en conversación casual.
- Requiere una versión reciente de llama.cpp con soporte para la arquitectura híbrida Gated DeltaNet; versiones antiguas no cargarán el modelo.
- El contexto máximo práctico depende de la VRAM: 256K solo es viable en GPUs de 48-80 GB con KV bf16.
- El repositorio tiene 0 likes y 1.703 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanyiyuxi/Qwen3.8-27B-Stage1-v2-Miaomeng-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp
