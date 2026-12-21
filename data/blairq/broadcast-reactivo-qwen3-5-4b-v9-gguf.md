# BlairQ/broadcast-reactivo-qwen3.5-4b-v9-GGUF

## Resumen

`broadcast-reactivo-qwen3.5-4b-v9-GGUF` es un ajuste fino en formato GGUF del modelo `Qwen/Qwen3.5-4B`, publicado por el usuario BlairQ, orientado a un caso de uso muy concreto: la operación por voz o texto de un aparato de producción de televisión en directo. El modelo recibe el estado completo del aparato (escena activa, fuentes, mezcla de audio, participantes, gráficos y carruseles) junto con una frase del operador, y devuelve la llamada completa a herramienta en el formato nativo de tool calling de Qwen3.5, con los nombres y argumentos ya resueltos. Si el pedido no corresponde a sus herramientas, emite una derivación a un asistente mayor; si falta un dato obligatorio, formula una pregunta; si es conversación general, responde en texto.

El modelo cubre 108 herramientas definidas por el aparato y conserva la torre de visión de Qwen3.5-4B, que se distribuye por separado en `mmproj-F16.gguf`. El ajuste se realizó únicamente sobre la parte de texto, de modo que las capacidades visuales son las del modelo base. La ficha se publica bajo licencia Apache 2.0, con pesos cuantizados Q4_K_M y una cabeza MTP entrenada para decodificación especulativa en llama.cpp.

Su relevancia actual radica en que demuestra un patrón de despliegue local para control de dispositivos en tiempo real: un modelo de 4.326.350.848 parámetros, ejecutable en hardware de consumo, que produce llamadas a herramienta con formato válido en el 100 % de los casos medidos y con una tasa de acierto de argumentos del 88,4 % en bf16 sobre plantillas no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión de Qwen3.5 + torre de texto), con cabeza MTP entrenada para decodificación especulativa |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo de llama-server (`-c 16384`); no se especifica el máximo teórico del modelo base |
| Tipos de cuantizacion | Q4_K_M para el modelo de texto; F16 para el proyector multimodal (`mmproj-F16.gguf`); imatrix aplicada |
| Idiomas soportados | Español (variante rioplatense según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, arquitectura `qwen35`, build b11255 o posterior) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y mantiene su arquitectura completa, incluyendo la torre de visión, que no fue modificada durante el ajuste. El entrenamiento se aplicó solo a la parte de texto, con el objetivo de especializarla en la generación de llamadas a herramienta en el formato nativo de Qwen3.5: bloques `<tool_call>` con `<function=nombre>` y parámetros `<parameter=clave>`. El prompt de sistema es fijo (unos 8.200 tokens, idénticos byte a byte, con firma `66dcda32a74abfe1`), lo que permite procesarlo una vez y reutilizar la caché de prefijo. Incluye el esquema JSON de las 108 herramientas y dos pseudo-funciones: `derivar`, sin argumentos, para pedidos ajenos al aparato, y `falta_dato`, con argumento `pregunta`, para solicitar información ausente.

El formato de turno del usuario combina un JSON compacto del estado del aparato con la frase del operador. La respuesta se emite sin razonamiento: la cola del prompt fuerza un bloque de etiquetas think vacío antes del contenido. Las convenciones de valores están codificadas en el entrenamiento: los cambios relativos llevan signo (`-4`, `+3`), los valores absolutos llevan `=` delante (`=-10`), y los nombres de fuentes, escenas y participantes se copian literalmente del estado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Se menciona una cabeza MTP entrenada (distribuida como `mtp.safetensors` en fp16 y `mtp-q8.safetensors` en la variante MLX, e incluida dentro del GGUF para `--spec-type draft-mtp`).

## Capacidades

- Generación de llamadas a herramienta completas (nombre y argumentos) en una sola pasada, en el formato nativo de Qwen3.5.
- Selección entre 108 herramientas definidas por el esquema del aparato, copiando nombres exactos del estado.
- Derivación explícita (`derivar`) de pedidos que no corresponden a sus herramientas, pensada para encadenar con un asistente de mayor tamaño.
- Solicitud de datos faltantes (`falta_dato`) con una pregunta en lenguaje natural cuando falta un argumento obligatorio.
- Conversación general en texto cuando el pedido no es una acción sobre el aparato; según la model card, no genera llamadas a herramienta en esos casos (0 %).
- Comprensión de imágenes mediante la torre de visión heredada de Qwen3.5-4B: capturas de salida, de fuentes y de multiview.
- Manejo de cambios relativos y absolutos sobre parámetros numéricos, con recorte al rango por parte del sistema que sirve el modelo.
- Soporte de decodificación especulativa mediante la cabeza MTP incluida en el GGUF.
- Español rioplatense como idioma de trabajo.

## Casos de uso

- Control de mezclador de audio en directo: el operador dice «bajale 4 a la música» y el modelo emite `audio_set` con `name=Música` y `volumeDb=-4`. El sistema suma el valor relativo al nivel real y lo recorta al rango, de modo que el modelo no necesita conocer el estado numérico exacto de cada canal.
- Gestión de escenas y fuentes en realización: con el estado completo de `escena_actual`, `escena_armada`, `fuentes_de_la_escena_actual` y `escenas`, el modelo puede emitir cambios de escena, visibilidad de fuentes y armado de escenas nuevas copiando los nombres exactos del JSON.
- Enrutado a un asistente mayor: los pedidos que no encajan en las 108 herramientas se derivan con `derivar`, lo que permite montar una arquitectura de dos niveles donde el modelo pequeño filtra y el grande resuelve consultas abiertas.
- Verificación visual de la salida: con `mmproj-F16.gguf` cargado en llama-server o `llama-mtmd-cli`, el modelo describe capturas de la señal de salida, de una fuente concreta o del multiview, útil para comprobaciones automáticas de continuidad.
- Diálogo de aclaración con el operador: cuando falta un argumento obligatorio, el modelo emite `falta_dato` con una pregunta concreta («¿A qué escena?»), lo que permite construir un bucle de conversación multi-turno sin lógica de validación previa en el cliente.
- Integración en pipelines de automatización de emisión: el formato de salida es determinista y parseable con las expresiones regulares indicadas en la model card (`<tool_call>\s*<function=([^>\n]+)>(.*?)</function>\s*</tool_call>`), lo que facilita la validación de nombres existentes, rangos y campos requeridos antes de ejecutar la acción.
- Asistente de operador en local sin conexión: al ser un GGUF de 4,3 mil millones de parámetros ejecutable con llama.cpp, puede desplegarse en la propia máquina de producción sin depender de servicios en la nube.
- Charla operativa: preguntas generales del operador se responden en texto sin disparar acciones sobre el aparato, según la medición de la model card (0 % de llamadas en casos de charla).

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre plantillas apartadas con estados nuevos y sobre un banco de orientación de 1.423 frases escritas por separado:

| Metrica | bf16 | MLX q4 |
|---|---:|---:|
| Argumentos exactos (plantillas nunca vistas) | 88,4 % | 87,2 % |
| Herramienta correcta (plantillas nunca vistas) | 90,4 % | 91,0 % |
| Formato válido | 100,0 % | 100,0 % |
| `falta_dato` cuando corresponde | 75,0 % | 83,3 % |
| Banco · precisión al elegir | 77,5 % | 75,2 % |
| Banco · cobertura | 91,8 % | 91,9 % |
| Banco · derivado | 92,5 % | 92,0 % |
| Examen (105 casos) | 72,4 % | 75,2 % |

Definiciones dadas por el autor: cobertura es la proporción de pedidos propios que el modelo atiende sin derivar; precisión es la proporción de pedidos atendidos que se resuelven correctamente; derivado es la proporción de pedidos ajenos que se pasan al asistente grande. En charla general se reporta una pérdida de 0,44 por token frente a respuestas del modelo base no entrenadas, y un 0 % de casos en los que una frase de charla produce una llamada a herramienta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,5 GB, de los que el GGUF Q4_K_M concentra la mayor parte; el proyector `mmproj-F16.gguf` se suma si se usa visión. No se publica una cifra exacta de VRAM en la model card.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño de pesos, el modelo es apto para GPU de consumo con 6-8 GB de VRAM en cuantización Q4_K_M, aunque esta estimación no está confirmada por el autor.
- Cabe en GPU de consumo: sí, en principio, dado que el archivo Q4_K_M y el proyector suman menos de 3,5 GB.
- Opciones de despliegue: llama.cpp (build b11255 o posterior, arquitectura `qwen35`), con `llama-server` o `llama-mtmd-cli`; el ejemplo de la model card usa `llama-server -m broadcast-reactivo-qwen3.5-4b-v9-Q4_K_M.gguf --mmproj mmproj-F16.gguf -c 16384 --cache-reuse 256 --spec-type draft-mtp --spec-draft-n-max 3`. Se menciona además una variante MLX q4 evaluada por el autor.
- Latencia y throughput: no disponibles.
- Cabeza MTP: incluida en el GGUF para decodificación especulativa con `--spec-type draft-mtp`; también se distribuye como `mtp.safetensors` (fp16) y `mtp-q8.safetensors` en la variante MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| broadcast-reactivo-qwen3.5-4b-v9-GGUF | 4.326.350.848 | 16.384 (configuración de ejemplo) | Tool calling especializado en control de aparato de TV en directo, con visión | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B aproximadamente | No disponible en esta ficha | Modelo generalista multimodal | No disponible en esta ficha | Hugging Face |
| Alternativas de tool calling de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar con el modelo base `Qwen/Qwen3.5-4B`, del que este ajuste hereda arquitectura, torre de visión y licencia. No se dispone de datos de otros modelos comparables en la búsqueda realizada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy estrecho (producción de TV en directo) y en un formato de prompt concreto; fuera de ese contrato su comportamiento no está caracterizado.
- El prompt de sistema es fijo (unos 8.200 tokens, firma `66dcda32a74abfe1`) y debe reproducirse byte a byte; cualquier variación en el orden de las herramientas o en el esquema puede degradar el rendimiento.
- El idioma de trabajo es el español rioplatense; no hay datos sobre rendimiento en otras variantes del español ni en otros idiomas.
- La tasa de acierto de `falta_dato` cuando corresponde es la métrica más baja de la tabla (75,0 % en bf16, 83,3 % en MLX q4), lo que implica que en aproximadamente uno de cada cuatro casos en que falta un dato obligatorio el modelo no emite la pregunta.
- El examen de 105 casos arroja un 72,4 % en bf16 y un 75,2 % en MLX q4, por debajo del resto de métricas.
- La torre de visión no fue ajustada: el modelo ve como Qwen3.5-4B y no se ha medido su rendimiento específico sobre capturas de producción.
- La model card recomienda validar siempre la salida (nombres existentes, rangos, campos requeridos) y aplicar restricciones de gramática sobre el nombre de la función tras `<tool_call>\n<function=`, lo que indica que el formato válido al 100 % se midió sin gramática pero el autor considera la restricción una práctica recomendada en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia que debe verificarse en su repositorio antes de desplegar.
- No se han publicado datos de sesgos, tasas de alucinación fuera del dominio de entrenamiento ni comportamiento ante entradas malformadas.
- El modelo se publicó el 20 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BlairQ/broadcast-reactivo-qwen3.5-4b-v9-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
