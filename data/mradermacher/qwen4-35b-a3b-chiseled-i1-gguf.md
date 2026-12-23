# mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF` es el conjunto de cuantizaciones GGUF en formato i1 (imatrix de importancia ponderada, con `Q2_K`–`Q6_K` e `IQ1`–`IQ4`) que el usuario mradermacher ha publicado a partir del modelo `WarCollarIndustries/Qwen4-35B-A3B-Chiseled`. El modelo subyacente es un MoE de la familia Qwen 4 con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador; los metadatos del Hub declaran 56.376.690.560 parámetros de pesos completos, probablemente tras el post-entrenamiento y la fusión de pesos.

La variante "Chiseled" se presenta como una versión afinada para eficiencia de razonamiento (que el repositorio etiqueta como "efficient-thinking" y "token-efficient"), orientada a tareas agénticas, codificación y uso de terminal ("terminal-bench"), y marcada como "abliterated" y "uncensored", es decir, con las capas de rechazo reducidas mediante ablación de dirección. El modelo base está declarado como modelo de visión (la model card indica que los ficheros `mmproj` residen en el repositorio de cuantizaciones estáticas), con etiquetas que mencionan safetensors, bf16, fp8 y vLLM.

Su relevancia ahora radica en que ofrece una vía práctica de ejecución local: el repositorio incluye 26 cuantizaciones de entre 20,1 GB (i1-IQ1_S) y 51,8 GB (i1-Q6_K), lo que permite desplegar un MoE de 35B en GPUs de consumo o en servidores con un solo acelerador, con un coste de cómputo activo equivalente a un modelo de 3B. El repo ocupa 687,6 GB en total y acumula 8.276 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen 4 (según etiquetas `qwen4_moe`, `moe`); detalles de capas y atención no disponibles |
| Parametros totales | 35B según el identificador; 56.376.690.560 en los metadatos de pesos del Hub |
| Parametros activos | 3B (según el identificador "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix ponderada): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K. Existen además cuantizaciones estáticas en repositorio separado |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors en bf16/fp8 |
| Tamano del repositorio | 687,6 GB |
| Fichero imatrix | 0,5 GB |
| Rango de tamanos de cuantizacion | 20,1 GB (IQ1_S) a 51,8 GB (Q6_K) |
| Modalidad | Texto y visión (los `mmproj` se distribuyen en el repositorio de cuantizaciones estáticas) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, etiquetado como integrante de la familia Qwen 4. Las etiquetas del repositorio indican que el post-entrenamiento se centró en eficiencia de tokens en el razonamiento ("efficient-thinking", "token-efficient"), razonamiento agéntico, tareas de terminal y generación de código; el autor también incluye etiquetas de conversación y de generación de SVG. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF/DPO, por lo que esos datos no están disponibles. Tampoco se describe ninguna innovación técnica concreta como decodificación especulativa o atención lineal.

El proceso de cuantización sí está documentado: se ha aplicado `quantize_version: 2` con cuantización de tensores de salida (`output_tensor_quantised: 1`), conversión a formato HF (`convert_type: hf`) y cuantizaciones ponderadas por fichero imatrix generado con `llama.cpp`/imatrix, siguiendo la metodología de nicoboss. La model card advierte de que las cuantizaciones IQ de tamaño similar suelen ser preferibles a las no IQ, y recomienda `Q4_K_M` (36,7 GB) como punto de equilibrio "rápido y recomendado", con `Q4_K_S` (35,3 GB) como óptimo tamaño/velocidad/calidad y `Q2_K_S` (24,9 GB) explícitamente desaconsejada por calidad muy baja.

## Capacidades

- Generación de texto en inglés y chino; el resto de idiomas no está soportado de forma declarada.
- Razonamiento con modo de pensamiento eficiente en tokens, orientado a reducir la verbosidad de las trazas de razonamiento (etiquetas think según la orientación del ajuste).
- Generación y edición de código, con énfasis en tareas de terminal y entornos de línea de comandos ("terminal-bench").
- Comportamiento agéntico multietapa: las etiquetas "agentic", "post-training" y "coding" sugieren ajuste para flujos con herramientas.
- Capacidad de visión: el repositorio padre incluye ficheros `mmproj` para proyectores multimodales, aunque no se especifica detalle de resolución o soporte de vídeo.
- Conversación multiturno ("conversational").
- Generación de gráficos vectoriales SVG.
- Modelo "abliterated" y "uncensored": se han reducido las capas de rechazo mediante ablación, lo que aumenta la obediencia a peticiones que un modelo estándar rechazaría.
- Compatibilidad declarada de endpoints (`endpoints_compatible`) y con vLLM para las versiones bf16/fp8 del modelo base.

## Casos de uso

- Asistente de terminal y automatización de shell: ejecutar un MoE de 35B con 3B activos en una GGUF `Q4_K_M` (36,7 GB) permite un agente que interpreta comandos, edita scripts y corrige errores en local con baja latencia por token.
- Asistente de programación en estaciones de trabajo: con 35B totales y 3B activos, el modelo mantiene calidad de un modelo grande a coste de cómputo de uno pequeño, adecuado para autocompletado, refactorización y revisión de parches fuera de la nube.
- Atención al cliente y chat multiturno en inglés o chino: la etiqueta "conversational" y el post-entrenamiento agéntico permiten gestionar diálogos con contexto persistente; la latencia sostenida depende del hardware y del tamaño de contexto, no disponible en la documentación.
- Generación de diagramas SVG: la especialización declarada en SVG permite usar el modelo como generador de iconos, esquemas y gráficos vectoriales a partir de descripciones textuales en pipelines de diseño.
- Investigación sobre eficiencia de razonamiento: al estar ajustado para "efficient-thinking", resulta útil para comparar trazas de razonamiento cortas frente a modelos estándar y medir precisión frente a tokens consumidos.
- Despliegue en entornos con restricciones de censura: la versión abliterated permite evaluar la diferencia de comportamiento entre un modelo alineado y uno con la dirección de rechazo ablacionada, útil en estudios de alineación y seguridad.
- Análisis de imágenes junto a texto (por ejemplo, extraer texto de capturas y actuar sobre ello): requiere descargar los `mmproj` del repositorio de cuantizaciones estáticas.
- Prototipado local sin GPU de datacenter: las cuantizaciones IQ2/IQ3 (22–28 GB) caben en una GPU de consumo de 24 GB (con RAM de apoyo) o en un equipo con 32 GB de RAM y CPU, para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona la existencia de "terminal-bench" y "coding" como áreas de ajuste, sin valores numéricos de MMLU, HumanEval, GSM8K ni terminal-bench.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el contexto KV. Orientativo: 20–28 GB para IQ1–IQ3, 31–37 GB para IQ4/Q4, 40–52 GB para Q5/Q6.
- GPU de datacenter: H100 (80 GB) o A100 (80 GB) admiten Q6_K (51,8 GB) con contexto amplio; A100 40 GB admite hasta Q4_K_M con contexto moderado.
- GPU de consumo: RTX 4090 o RTX 5090 (24 GB) aceptan IQ2_M (24,4 GB) e IQ2_S (23,3 GB) con margen mínimo y contexto reducido; el resto de la GPU puede completarse con offload a RAM. Para Q4_K_M se requiere una GPU de 48 GB o dos GPUs de 24 GB.
- CPU/Apple Silicon: las cuantizaciones IQ2/IQ3 (20–28 GB) son viables en Apple Silicon con 32 GB o más de memoria unificada y en servidores CPU con 32–64 GB de RAM, a costa de una velocidad mucho menor.
- Opciones de despliegue: `llama.cpp` y sus derivados (Ollama, LM Studio, KoboldCpp), así como vLLM para los pesos bf16/fp8 del modelo base; el repositorio está marcado como `endpoints_compatible` y la librería declarada es `transformers`.
- Proyectores multimodales: descargar los ficheros `mmproj` del repositorio `mradermacher/Qwen4-35B-A3B-Chiseled-GGUF` en caso de usar visión.
- Latencia y throughput: no disponibles en la información proporcionada.
- Repositorio completo: 687,6 GB, por lo que conviene descargar solo el archivo GGUF deseado y no el repositorio entero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Chiseled i1-GGUF (este) | 35B totales, 3B activos (56,4B en metadatos Hub) | No disponible | Benchmarks no disponibles; ajustado a razonamiento eficiente y código/terminal | No disponible | GGUF en Hugging Face, 26 cuantizaciones, 8.276 descargas |
| Qwen4-35B-A3B-Chiseled (modelo base) | 35B totales, 3B activos | No disponible | No disponible | No disponible | Safetensors bf16/fp8, compatible con vLLM |
| Qwen4-35B-A3B-Chiseled-GGUF (estáticas) | 35B totales, 3B activos | No disponible | Cuantizaciones estáticas (Q2_K–Q6_K, IQ1–IQ4) | No disponible | Hugging Face; incluye `mmproj` para visión |
| Alternativas de la familia Qwen MoE (por ejemplo, Qwen3-30B-A3B) | Comparativa no disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay declaración de calidad en castellano ni en otras lenguas, por lo que el rendimiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: un MoE de 35B con 3B activos y sin benchmarks publicados puede producir respuestas plausibles pero incorrectas, sobre todo en tareas de código y terminal con comandos destructivos; conviene sandbox.
- Modelo abliterated y uncensored: las capas de rechazo están reducidas, lo que aumenta el riesgo de generar contenido dañino, código inseguro o instrucciones legales/éticas dudosas; no se recomienda exponerlo directamente a usuarios finales sin filtros de salida.
- Licencia no disponible: no se puede confirmar el uso comercial, la redistribución ni las obligaciones de atribución; antes de producción hay que verificar la licencia del modelo base y del ajuste.
- Cuantizaciones muy agresivas: la model card califica IQ1_S e IQ1_M como "for the desperate" y advierte de que Q2_K_S tiene "muy baja calidad"; no son aptas para producción sin evaluación propia.
- Coherencia de parámetros: los metadatos del Hub declaran 56,38B parámetros frente a los 35B del identificador; no hay explicación publicada, lo que puede indicar que los pesos activos y los totales tras fusión no coinciden con la nomenclatura.
- Contexto no documentado: sin ventana de contexto declarada, no se puede planificar la gestión de prompts largos ni el coste de KV por sesión.
- Vision: el soporte multimodal depende de ficheros `mmproj` alojados en otro repositorio; si no se descargan, el modelo opera solo sobre texto.
- Nota técnica de la model card: se advierte de que las cuantizaciones i1 derivan de una imatrix y que los resultados de calidad varían según la calibración; comparar con el repositorio estático antes de decidir.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye `mmproj`): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Chiseled-GGUF
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Tabla de ficheros y descargas: https://hf.tst.eu/model#Qwen4-35B-A3B-Chiseled-i1-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
