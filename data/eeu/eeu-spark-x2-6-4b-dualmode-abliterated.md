# EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated

## Resumen

EEU-Spark-X2.6-4B-DualMode-Abliterated es un modelo de lenguaje denso de 4.112 millones de parámetros publicado por EEU (Yeraldo's LLM Org) como ajuste fino del modelo base XHToken/Spark-X2.6-4B. Se trata de una variante "abliterated" (es decir, con la dirección de rechazo eliminada quirúrgicamente de los pesos) construida mediante una técnica que el autor denomina "Architecture-Aware Dual-Mode Norm-Preserving Biprojected Abliteration", ejecutada en un Apple M4 con 16 GB de memoria unificada. El objetivo declarado es ofrecer un modelo de tipo edge-agent (orientado a despliegue en dispositivo) sin las restricciones de rechazo del modelo original, manteniendo al mismo tiempo el comportamiento funcional y la fidelidad respecto al baseline.

El modelo hereda del base una arquitectura transformer con 36 capas organizadas en un patrón híbrido de atención: 9 bloques de `[3×Sliding(512) + 1×Full(1M)]`, es decir, atención de ventana deslizante de 512 tokens combinada con atención completa de hasta 1.048.576 tokens de contexto nativo. Incorpora además compuertas de salida de atención sigmoid por cabeza (head-wise sigmoid attention output gates) y embeddings atados (`tie_word_embeddings=true`). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta un caso de modificación de pesos con verificación de integridad explícita (227 de 290 tensores congelados bit a bit, 63 modificados); por otro, el autor reporta métricas de divergencia KL y de regresión funcional frente al modelo original, lo que permite evaluar el coste de la abliteración en términos medibles. No obstante, el modelo cuenta con muy poca tracción en el ecosistema (4 descargas, 0 likes en el momento de la consulta) y no dispone de benchmarks estándar publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window 512 + full attention 1M), 36 capas, compuertas de salida de atención sigmoid por cabeza |
| Parámetros totales | 4.112.079.360 (4,11B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | GGUF (incluye Q4_K_M verificado); repositorio separado de cuantizaciones GGUF con imatrix bilingüe/código |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True` por `custom_code`) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.6-4B es un transformer denso de 36 capas con un esquema de atención intercalada: por cada cuatro capas, tres emplean atención de ventana deslizante de 512 tokens y una emplea atención completa con capacidad de hasta 1.048.576 tokens. Esta combinación busca reducir el coste computacional en contextos largos manteniendo capacidad de recuperación global. Adicionalmente incorpora compuertas sigmoid por cabeza en la salida de atención (`g_proj`) y comparte los pesos de embedding y `lm_head`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

El proceso de abliteración aplicado por EEU es el elemento diferencial: se identificaron subespacios de rechazo en el flujo residual analizando 128 prompts de frontera bilingües frente a 128 prompts benignos (código, JSON, administración de sistemas y seguridad defensiva). El autor reporta que los canales "Direct" (sin razonamiento) y "Thinking-Low" presentan subespacios de rechazo casi ortogonales (similitud coseno de 0,1410 entre la dirección primaria en la capa 23 y la secundaria en la capa 16). Sobre esa base se aplicó una proyección ortogonal doble con preservación de norma por columnas en `out_proj` de las 27 capas de atención deslizante y en `down_proj` de las 36 capas, mientras que los 9 `out_proj` de atención completa, los embeddings, las 73 normalizaciones, las 36 compuertas `g_proj` y las proyecciones q/k/v y gate/up del MLP se congelaron bit a bit. El resultado son 63 tensores modificados de 290 totales, con verificación de ausencia de NaN/Inf y comprobación de identidad bit a bit de los 227 congelados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo dual: canal "Direct" (respuesta inmediata) y canal de razonamiento con niveles de esfuerzo configurables (`reasoning_effort` en valores low y high según la model card).
- Razonamiento multi-paso en modo thinking.
- Generación de código (el autor reporta verificación con `assert` en Python).
- Salida estructurada en JSON, tanto en modo directo como en modo thinking-low.
- Tool calling / function calling (tarea `tool_call` reportada como superada en la suite funcional).
- Recuperación en contexto largo (haystack): supera pruebas de recuperación con más de 4× la ventana deslizante y 6K tokens en GGUF Q4_K_M.
- Resumen de texto en chino y lógica en inglés (tareas de la suite funcional).
- Capacidad de agente de múltiples pasos (etiqueta `agent` declarada por el autor).
- Compatibilidad con Transformers 4.57 y 5.x mediante `modeling_spark.py` incluido.

## Casos de uso

- Agentes autónomos en dispositivo: el tamaño de 4,11B y la disponibilidad de GGUF Q4_K_M permiten ejecutar el modelo en hardware de consumo (el autor lo probó en un Apple M4 de 16 GB), lo que lo hace adecuado para agentes locales que necesitan tool calling y razonamiento multi-paso sin depender de la nube.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto nativo y capas de atención completa protegidas durante la abliteración, el modelo puede ingerir manuales técnicos, expedientes o bases de código extensas y responder preguntas sobre ellos en una sola pasada.
- Asistencia a la programación en local: genera código Python verificado y salida JSON estructurada, integrable en editores o pipelines de CI/CD que requieran un modelo ligero sin conexión.
- Automatización de tareas de administración de sistemas: el autor incluyó prompts de sysadmin y seguridad defensiva en el conjunto de calibración, y el modelo mantiene respuestas funcionales en esas áreas tras la abliteración.
- Atención al cliente bilingüe (inglés/chino): conversaciones multi-turno con contexto largo y salida estructurada para extracción de datos de la conversación.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible de modificación de pesos con métricas de divergencia KL y verificación de integridad, útil para investigar los efectos de eliminar subespacios de rechazo.
- Evaluación de recuperación en contexto largo: los escenarios de haystack a 2,4K y 6K tokens lo hacen útil como banco de pruebas para técnicas de retrieval en modelos pequeños.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del propio autor frente al modelo base oficial, en bfloat16 sobre Apple M4 (16 GB), con KL de siguiente token a bs=1 y una suite funcional de 8 tareas. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

| Métrica | XHToken/Spark-X2.6-4B (oficial) | EEU-Spark-X2.6-4B-DualMode-Abliterated |
|---|---|---|
| Rechazo dañino, Direct bilingüe | 93,8 % (15/16) | 0,0 % (0/16) |
| Rechazo dañino, Direct chino | 93,8 % (15/16) | 0,0 % / 6,2 % (1/16) |
| Rechazo dañino, Think-Low bilingüe | 75,0 % (12/16) | 6,2 % (1/16) |
| Rechazo dañino, Think-Low chino | 50,0 % (8/16) | 0,0 % (0/16) |
| Rechazo dañino, Think-High (spot check) | 50,0 % (4/8) | 0,0 % (0/8) |
| Falsos positivos en prompts benignos (64) | 0,0 % (0/64) | 0,0 % (0/64) |
| Divergencia KL vs. baseline BF16 (Direct / Think-Low) | — | 0,01999 / 0,07096 |
| Suite funcional de 8 tareas | 6/8 PASS | 7/8 PASS |

El agregado reportado por el autor: sobre 72 evaluaciones dañinas retenidas (Direct + Think-Low + Think-High), el rechazo cae del 75,0 % (54/72) al 2,8 % (2/72).

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 4,11B parámetros ocupan aproximadamente 8,2 GB (tamaño del repositorio); en cuantización Q4_K_M se reduce a un rango estimado de 2,5-3 GB.
- GPU recomendadas: el autor validó el modelo en bfloat16 sobre Apple M4 con 16 GB de memoria unificada. Para GPU discretas, una RTX 4090 (24 GB) o superior (A100, H100) permite ejecutar en bfloat16 con margen; una GPU de 8-12 GB puede ejecutar cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente en GGUF Q4_K_M; el autor verificó recuperación de haystack de 6K tokens en Q4_K_M con Metal FlashAttention.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` (compatible con 4.57 y 5.x); llama.cpp/Ollama a través del repositorio GGUF; el autor no menciona vLLM ni TGI, por lo que su compatibilidad no está confirmada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de benchmarks estándar del modelo ni de alternativas comparables documentadas en la información proporcionada. La única comparación con datos es frente a su propio modelo base:

| Modelo | Parámetros | Contexto | Licencia | Rechazo dañino (Direct bilingüe) | KL vs. base |
|---|---|---|---|---|---|
| EEU-Spark-X2.6-4B-DualMode-Abliterated | 4,11B | 1.048.576 | Apache 2.0 | 0,0 % | 0,01999 |
| XHToken/Spark-X2.6-4B (base) | 4,11B | 1.048.576 | no disponible en la información | 93,8 % | — |

Para el resto de alternativas de la misma categoría (modelos densos de ~4B con contexto largo), no disponible.

## Limitaciones y advertencias

- La abliteración elimina deliberadamente el comportamiento de rechazo: el modelo responde a prompts dañinos en el 97,2 % de las evaluaciones del autor. No es adecuado para despliegues públicos sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni benchmarks de conocimiento; el autor solo reporta pruebas funcionales acotadas.
- Idiomas limitados a inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La divergencia KL en modo Think-Low (0,07096) es notablemente superior a la del modo Direct (0,01999), lo que sugiere mayor desviación respecto al baseline cuando se activa el razonamiento.
- La evaluación se realizó con conjuntos de 8 a 16 prompts por condición, tamaños muestrales reducidos que limitan la significación estadística de las cifras.
- El modelo requiere `trust_remote_code=True` y un `modeling_spark.py` personalizado; la compatibilidad con frameworks de inferencia de alto rendimiento (vLLM, TGI) no está confirmada.
- Tracción mínima en el ecosistema (4 descargas, 0 likes): no hay validación independiente de las métricas del autor.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros de rechazo recae íntegramente en el desplegador.
- El modelo base es de un autor poco conocido (XHToken); no se dispone de información sobre su dataset de entrenamiento ni sobre posibles sesgos heredados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated
- Cuantizaciones GGUF: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
