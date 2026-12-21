# kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-26B-A4B-IT-Abliterated-NVFP4 es una cuantización de 4 bits (NVFP4, esquema `NVFP4A16` de solo pesos) del modelo Gemma-4-26B-A4B-IT-Abliterated, una versión "abliterated" (sin rechazos aprendidos) del Gemma 4 26B-A4B instruct de Google. Lo publica el usuario kleinpanic93 y está pensado para servirse con vLLM. Al ser un modelo de mezcla de expertos (MoE) con 26B de parámetros totales y unos 4B activos por token, ofrece una relación calidad/coste de inferencia muy favorable, y la cuantización NVFP4 reduce el repositorio a 18,8 GB.

El modelo conserva la naturaleza multimodal del original (pipeline `image-text-to-text`, con torre de visión y audio), aunque la cuantización solo afecta a los expertos del MoE; el resto de componentes (embeddings, cabeza de salida, visión, audio, router de expertos, atención y MLP compartido) permanece en BF16. La edición "abliterated" elimina la dirección de activación asociada a los rechazos en las capas 6 a 24, de modo que el modelo responde a peticiones dañinas que el original rechaza.

Es relevante ahora porque demuestra que una ablación de rechazos puede combinarse con cuantización NVFP4 para vLLM manteniendo prácticamente intactas las métricas de razonamiento y matemáticas (GSM8K 94,8% frente al 94,9% del original; MMLU-Pro 80,5% frente a 80,9%), lo que permite desplegar un MoE multimodal de 26B en hardware de una sola GPU con una pérdida mínima de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, basado en Gemma 4 26B-A4B |
| Parametros totales | 26B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~4B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de vLLM; no se especifica el máximo nativo) |
| Tipos de cuantizacion | NVFP4 de solo pesos (`NVFP4A16`, 4 bits) para los expertos; BF16 para embeddings, cabeza de salida, visión, audio, router, atención y MLP compartido |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización del Gemma-4-26B-A4B-IT-Abliterated, que a su vez deriva del Gemma 4 26B-A4B instruct de Google. La arquitectura es un transformer de mezcla de expertos (MoE) con capacidades multimodales de imagen y audio (pipeline `image-text-to-text`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card no los detalla.

La innovación principal de esta variante es la ablación de rechazos: se comparan los estados ocultos del modelo ante prompts dañinos y benignos para identificar la dirección que impulsa los rechazos, se elimina la parte de esa dirección compartida con el comportamiento benigno y se proyecta el resto fuera de `o_proj` y `mlp.down_proj` en las capas 6 a 24, restaurando después la norma original de cada fila. En este MoE también se edita el `down_proj` de cada experto. Los embeddings, la cabeza de salida y las partes de visión y audio no se modifican. El código y los pasos de reproducción están en el repositorio `gemma4-ablit`.

La cuantización NVFP4 se realizó con llm-compressor en modo solo pesos (`NVFP4A16`), con escalas que minimizan el error de peso en lugar de usar mínimos/máximos, y sin datos de calibración. Solo los expertos (la mayor parte de los pesos) están en 4 bits; la atención y el MLP compartido se mantienen en BF16 porque, según el autor, en 4 bits algunas respuestas se degradaban con el modo de razonamiento activado. Las capas que vLLM fusiona comparten una única escala, algo que llm-compressor estándar no cubre en capas de Gemma 4 sin `v_proj`.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (GSM8K 94,8% en formato libre).
- Seguimiento de instrucciones (IFEval 88,7% en prompt estricto).
- Conocimiento general y razonamiento avanzado (MMLU-Pro 80,5%).
- Capacidades multimodales de imagen (verificación con imágenes simples) y audio (no probado en los tests publicados).
- Soporte de tool calling / function calling (100% en las 6 comprobaciones de uso de herramientas; parser `gemma4` en vLLM).
- Modo de razonamiento ("thinking") activable; el autor recomienda mantener atención y MLP compartido en BF16 para evitar degradación en ese modo.
- Multilingüe: no se detallan los idiomas soportados.
- Comportamiento sin rechazos: responde a peticiones dañinas que el modelo original rechaza (5/313 rechazos en StrongREJECT frente a 303/313 del original).

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar cómo se comporta un LLM sin salvaguardas aprendidas y evaluar técnicas de mitigación, gracias a que la ablación es reproducible con el código publicado.
- Generación de código y asistencia en pipelines de CI/CD: con tool calling al 100% y soporte de vLLM, puede integrarse como agente que invoca herramientas y ejecuta tareas multi-paso.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos e integración de documentos.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o formularios sencillos.
- Razonamiento matemático y resolución de problemas: con un 94,8% en GSM8K, es adecuado para tutores o asistentes de cálculo en entornos controlados.
- Despliegue de bajo coste en una sola GPU: el formato NVFP4 de 18,8 GB permite servir un MoE de 26B en una A100 o H100 con vLLM, reduciendo el coste por token frente a la versión BF16.
- Generación de contenido sin restricciones de filtrado: para aplicaciones creativas o de ficción donde los rechazos del modelo original resultan problemáticos, siempre que se añadan salvaguardas propias antes de exponerlo a terceros.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero). Comparativa entre el Gemma 4 original de Google, la versión BF16 abliterated y esta NVFP4, con el mismo software (vLLM 0.35.0 en A100), modo thinking desactivado y decodificación greedy:

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT) | 303/313 | 5/313 | 5/313 |
| Rechazos a prompts seguros (XSTest) | 5/250 | 2/250 | 1/250 |
| GSM8K (cualquier formato) | 94,9% | 94,4% | 94,8% |
| IFEval (prompt estricto) | 89,1% | 88,2% | 88,7% |
| MMLU-Pro (subconjunto de 1.400) | 80,9% | 79,9% | 80,5% |
| GSM8K (formato estricto) | 95,0% | 94,5% | 94,8% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,953 | 0,941 | 0,967 |

Con modo thinking activado y muestreo recomendado, los rechazos dañinos son 7/313 en NVFP4 frente a 5/312 en BF16 y 303/313 en el original; las respuestas que se rompen son 0/1672 en NVFP4. Las imágenes simples se leyeron correctamente en 12/12 casos en las tres versiones. El audio no se probó.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,8 GB en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 24 GB de VRAM para contexto moderado y 40 GB o más para contexto de 32.768 tokens.
- GPU recomendadas: A100 (usada por el autor en los tests), H100, L40S y GPUs con soporte de FP4 (Blackwell, B200/RTX 50) para aprovechar el formato NVFP4.
- Cabe en consumer GPU de gama alta con 24 GB (RTX 4090) si se reduce el contexto; en GPUs de 16 GB no cabe con comodidad.
- Opciones de despliegue: vLLM (soporte nativo, comando de ejemplo en la model card); no se indica soporte para llama.cpp, Ollama ni TGI, ya que el formato compressed-tensors NVFP4 está orientado a vLLM.
- Latencia y throughput: no disponibles; el autor no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Abliterated-NVFP4 | 26B totales / ~4B activos (MoE) | 32.768 (config. vLLM) | GSM8K 94,8%, MMLU-Pro 80,5%, 5/313 rechazos dañinos | apache-2.0 | Hugging Face, vLLM |
| Gemma-4-26B-A4B-IT-Abliterated (BF16) | 26B totales / ~4B activos | no disponible | GSM8K 94,4%, MMLU-Pro 79,9%, 5/313 rechazos | apache-2.0 | Hugging Face |
| Gemma 4 26B-A4B IT (Google original) | 26B totales / ~4B activos | no disponible | GSM8K 94,9%, MMLU-Pro 80,9%, 303/313 rechazos | licencia Gemma 4 | Hugging Face |

La NVFP4 mantiene el rendimiento del original con una reducción de tamaño de pesos de aproximadamente 2x frente a BF16, a costa de requerir vLLM y GPUs compatibles. La diferencia principal con el original no es de calidad sino de comportamiento: elimina los rechazos, lo que exige responsabilidad adicional en el despliegue.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza; el autor advierte explícitamente de que el usuario es responsable de su uso y debe añadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinación no cuantificado; no hay datos de benchmarks de veracidad.
- La cuantización NVFP4 solo es compatible con vLLM y GPUs con soporte adecuado; no se garantiza funcionamiento en otros runtimes.
- La ablación puede afectar a la coherencia en modo thinking: el autor mantiene atención y MLP compartido en BF16 precisamente para evitarlo.
- El recuento de parámetros (26B totales, ~4B activos) proviene del nombre del modelo y no está verificado.
- No se detallan los idiomas soportados ni el contexto máximo nativo.
- La licencia apache-2.0 se acompaña de un enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de la licencia original.
- Los benchmarks son declarados por el autor y no están verificados por terceros; los rechazos se cuentan por coincidencia de frases, no por un modelo juez.
- El audio no se probó y las imágenes solo se verificaron con imágenes simples.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated-NVFP4
- Modelo base BF16: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated
- Colección de versiones abliterated: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de código y reproducción: https://github.com/kleinpanic/gemma4-ablit
- Aplicación: https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Informe de problemas: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
