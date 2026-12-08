# bobmcmxciv/Qwen4-35B-A3B-WSP-v3-GGUF

## Resumen

Qwen4-35B-A3B-WSP-v3-GGUF es una edición de pesos derivada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario bobmcmxciv en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una intervención quirúrgica sobre los pesos cuantizados en GGUF del modelo base (concretamente la variante `UD-Q8_K_XL` de Unsloth, bajo licencia Apache-2.0). El objetivo declarado es corregir dos problemas de comportamiento del modelo original: la verbosidad excesiva tras las etiquetas think (saludos, fórmulas de cortesía y preámbulos redundantes) y los bucles de autoverificación ineficientes en modos de razonamiento de alta intensidad.

La técnica empleada se denomina "weight steering" (dirección de pesos) y se aplica mediante una edición offline y dirigida de un subconjunto muy reducido de tensores: 7 matrices de proyección descendente de expertos compartidos (`ffn_down_shexp.weight`) en las capas 18, 23, 24, 27, 29, 30 y 31, con 48 columnas modificadas por capa y un total de 673.088 elementos BF16. El autor reporta que esta edición reduce a la mitad la redundancia visible en las respuestas y acorta un 44,9% el tiempo de razonamiento en el modo `xhigh`, sin degradar el rendimiento en tool calling, recuperación de contexto largo ni microbenchmarks de código y lógica.

El modelo está orientado a despliegue local en estaciones de trabajo con GPU de consumo (el autor cita una RTX 3080 de 20 GB), soporta chino e inglés, y se distribuye únicamente en formato GGUF. Es relevante para desarrolladores que ya usan Qwen4-35B-A3B en local y quieren reducir latencia y ruido en las respuestas sin cambiar de modelo base ni asumir costes de reentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal GDN y expertos compartidos; basado en Qwen4-35B-A3B |
| Parámetros totales | 35B (según nomenclatura del modelo base); el tensor safetensors reportado en el repo es de 1.808.233.600 elementos, dato no coherente con el nombre comercial y presumiblemente correspondiente a un subconjunto o metadato parcial |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (el autor evalúa recuperación hasta 79K tokens) |
| Tipos de cuantización | GGUF, base `UD-Q8_K_XL` (Unsloth Dynamic); el repo ocupa 44,0 GB |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (edición aplicada sobre tensores BF16 no cuantizados dentro del GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, que incorpora mecanismos de atención lineal GDN (Gated Delta Network) junto con expertos compartidos (`shexp`). La edición WSP-v3 no reentrena el modelo; parte de los pesos cuantizados `UD-Q8_K_XL` de Unsloth y aplica una actualización de rango 1 sobre 7 matrices `ffn_down_shexp.weight` de dimensión 2048 × 512 en las capas 18, 23, 24, 27, 29, 30 y 31.

El procedimiento técnico consta de tres pasos. Primero, se seleccionan las capas mediante un filtro de ventana de seguridad que excluye las capas tempranas (L0–L17), las de lectura final (L35–L39), las compuertas de enrutamiento MoE y las matrices de atención lineal GDN; la selección se valida con validación cruzada leave-one-pair-out (LOPO AUC entre 0,6954 y 0,7714). Segundo, se construye una subespacio de protección ortogonal de 16 dimensiones mediante descomposición QR, que incluye direcciones de razonamiento de código, verificación aritmética, prevención de alucinación de tool calls y 8 vectores de palabras de cautela extraídos de `output.weight`; la dirección de edición se proyecta al complemento ortogonal de este subespacio. Tercero, se aplica una máscara de especificidad causal calculada sobre activaciones reales de GPU Hyper-Connection (SwiGLU de dimensión 512), seleccionando las 48 columnas con mayor contribución causal a la verbosidad (9,375% del total) y aplicando una resta de rango 1 con α = 1,5. Los pesos se reescriben en BF16 con redondeo IEEE-754.

No se dispone de información sobre el dataset de entrenamiento original del modelo base (número de tokens, composición, si hubo RLHF o DPO) más allá de lo que pueda contener la model card de Qwen4-35B-A3B, que no se ha proporcionado.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento con modos de esfuerzo configurables (`off`, `minimal`, `low`, `medium`, `high`, `xhigh`), con etiquetas think para el razonamiento interno.
- Tool calling mediante el protocolo MCP (Model Context Protocol): el autor reporta 10/10 en pruebas de invocación de herramientas.
- Recuperación en contexto largo: 15/15 en pruebas de "aguja en un pajar" a 18K, 41K y 79K tokens.
- Orquestación de subagentes: 8/8 en pruebas de composición multiagente.
- Operaciones de lectura y escritura de ficheros: 6/6.
- Razonamiento de código y lógica: 54/54 en microbenchmarks; 120/126 en reparación de código sobre conjunto reservado 3×3.
- Decodificación especulativa con MTP (Multi-Token Prediction) con `spec=2`, soportada en la pila de inferencia empleada por el autor.
- No se mencionan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Asistente de código en local para equipos con GPU de consumo: el modelo cabe en una RTX 3080 de 20 GB en cuantización Q8 y ofrece tool calling MCP fiable, lo que permite integrarlo en editores o pipelines de CI/CD sin depender de APIs externas.
- Automatización de atención al cliente en chino e inglés: la reducción de fórmulas de cortesía y preámbulos redundantes (de 16 a 8 ocurrencias en el conjunto H) hace las respuestas más directas y adecuadas para interfaces conversacionales de producción.
- Agentes autónomos con orquestación de subagentes: el rendimiento 8/8 en pruebas de composición multiagente y la estabilidad en tareas de auditoría (C2 con salida estable 9/9/9 frente a la varianza 9–19 del original) lo hacen apto para flujos con múltiples pasos y verificación.
- Análisis de documentos largos y recuperación de información: la ventana de contexto evaluada hasta 79K tokens con 15/15 en needle-in-a-haystack permite resumir contratos, informes técnicos o bases de conocimiento extensas.
- Razonamiento profundo con latencia controlada: el modo `xhigh` reduce el tiempo de 148,2 s a 81,7 s (44,9% menos), lo que hace viable el razonamiento extendido en entornos interactivos donde antes era demasiado lento.
- Despliegue en estación de trabajo de desarrollo: con 44 GB de repo GGUF y ejecución en una sola GPU de 20 GB, sirve como modelo de referencia local para pruebas de agentes, evaluación de prompts y prototipado sin coste de nube.
- Generación de código en producción con verificación: la puntuación de 120/126 en reparación de código y la preservación de las 54/54 en microbenchmarks permiten usarlo en tareas de arreglo de bugs y generación de parches con validación automática.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y comparan los pesos oficiales con la edición WSP-v3, medidos en la misma estación de trabajo (Ryzen 9 9950X, RTX 3080 20 GB, CUDA 13.3).

| Prueba | Oficial original | WSP-v3 | Observación |
|---|---:|---:|---|
| Reparación de código 3×3 (reservado) | 126/126 | 120/126 | Única diferencia en `fresh-hold-config` (8/14 en primera ronda) |
| Tool calling MCP | 10/10 | 10/10 | Sin degradación |
| Contexto largo 18K/41K/79K | 15/15 | 15/15 | Sin degradación |
| Microbenchmarks código y lógica | 54/54 | 54/54 | Sin degradación |
| Ficheros / subagentes | 6/6 / 8/8 | 6/6 / 8/8 | Sin degradación |
| Auditoría C2 (3 ejecuciones) | 9, 19 / 24 | 9, 9, 9 / 24 | Mayor estabilidad |
| Redundancia por defecto (H) | 16 | 8 | −50,0% |
| Redundancia total (3 prompts, 15 preguntas) | 41 | 33 | −19,5% |

Tiempos y tokens de razonamiento por nivel de esfuerzo (media de n=3, con MTP spec=2):

| Esfuerzo | Tiempo oficial | Tiempo WSP-v3 | Variación | Tokens de pensamiento oficial | Tokens WSP-v3 |
|---|---:|---:|---:|---:|---:|
| `off` | 18,3 s | 19,6 s | +7,1% | 0 | 0 |
| `minimal` | 29,5 s | 24,2 s | −18,0% | 3.298 | 840 |
| `low` | 32,9 s | 29,2 s | −11,2% | 3.822 | 3.398 |
| `medium` | 29,7 s | 25,1 s | −15,5% | 2.741 | 2.044 |
| `high` | 36,9 s | 45,0 s | +22,0% | 4.889 | 8.347 |
| `xhigh` | 148,2 s | 81,7 s | −44,9% | 37.939 | 23.716 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 44,0 GB en total, pero el autor ejecuta el modelo en una RTX 3080 de 20 GB, lo que sugiere que la variante cargada en producción es una cuantización menor o que parte de los pesos se descargan dinámicamente. No se especifica la cuantización exacta usada en las pruebas.
- GPU recomendadas: RTX 3080 20 GB (configuración validada por el autor); previsiblemente también RTX 4090 24 GB, A100 40/80 GB y H100 para las variantes de mayor precisión.
- Cabe en GPU de consumo: sí, al menos en la configuración de 20 GB reportada.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el autor menciona endpoints compatibles y decodificación especulativa MTP. No se confirma soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput: 86–91 tok/s en la RTX 3080 20 GB según el modo de esfuerzo; el modo `off` alcanza 84,4 tok/s y `high` llega a 91,3 tok/s. La latencia por petición varía entre 19,6 s (`off`) y 81,7 s (`xhigh`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSP-v3 (este) | 35B totales / 3B activos | No disponible (evaluado a 79K) | Apache-2.0 | GGUF | Edición de pesos para reducir verbosidad y latencia |
| Qwen4-35B-A3B (oficial) | 35B / 3B | No disponible | Apache-2.0 | Safetensors, GGUF | Base sin editar; mayor verbosidad y latencia en `xhigh` |
| WSP-01 (variante del mismo autor) | 35B / 3B | No disponible | Apache-2.0 | GGUF | Edición en capas finales; degrada tool calling a 4/10 |
| Opus híbrido α=3.0 (variante del mismo autor) | 35B / 3B | No disponible | Apache-2.0 | GGUF | Reduce redundancia a 2 pero degrada contexto largo a 10/15 y tool calling a 4/10 |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: se trata de una edición de pesos realizada por un tercero (bobmcmxciv), no por el equipo de Qwen; no hay garantía de mantenimiento, soporte ni validación independiente.
- Los benchmarks son autoinformados por el autor y no han sido replicados por terceros; deben tomarse con cautela.
- El modelo solo soporta chino e inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La edición se aplicó sobre una cuantización concreta (`UD-Q8_K_XL`); los resultados pueden no transferirse a otras cuantizaciones o a los pesos originales en safetensors.
- El modo `high` empeora en latencia (+22,0%) y en tokens de pensamiento (de 4.889 a 8.347), un comportamiento no deseado que el autor no explica en detalle.
- La reparación de código baja de 126/126 a 120/126 en el conjunto reservado; en entornos donde la corrección perfecta sea crítica, conviene validar con el conjunto propio.
- Riesgo de alucinación inherente al modelo base; la edición incluye direcciones de protección contra alucinación de tool calls, pero no elimina el riesgo general.
- La licencia Apache-2.0 permite uso comercial, pero al ser una obra derivada conviene conservar los avisos de licencia y atribución del modelo base.
- El dato de parámetros del tensor safetensors (1.808.233.600) no coincide con el nombre comercial de 35B; verificar antes de dimensionar infraestructura.
- No se documentan sesgos específicos del modelo base ni del proceso de edición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bobmcmxciv/Qwen4-35B-A3B-WSP-v3-GGUF
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B (referencia del modelo original): no disponible en la información proporcionada
- Paper o blog técnico del método WSP-v3: no disponible en la información proporcionada
- Repositorio de código o herramienta de parcheo in-place: mencionada en la model card pero sin URL en la información disponible
