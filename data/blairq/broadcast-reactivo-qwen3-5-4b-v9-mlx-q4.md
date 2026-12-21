# BlairQ/broadcast-reactivo-qwen3.5-4b-v9-mlx-q4

## Resumen
`broadcast-reactivo-qwen3.5-4b-v9-mlx-q4` es un ajuste fino de Qwen/Qwen3.5-4B publicado por el usuario BlairQ, cuantizado a 4 bits en formato MLX y orientado a la producción de televisión en directo. El modelo actúa como capa de control de un aparato de realización: recibe un estado JSON completo del sistema (escenas, fuentes, audio, participantes, gráficos y carruseles) junto con la frase del operador, y emite la llamada de herramienta completa en el formato nativo de tool calling de Qwen3.5, con nombre de función y argumentos.

El ajuste cubre 108 herramientas y añade dos pseudo-funciones: `derivar`, para delegar en un asistente mayor lo que no es competencia del aparato, y `falta_dato`, para preguntar cuando falta un argumento obligatorio. Conserva la torre de visión de Qwen3.5 (333 millones de parámetros, en fp16 sin cuantizar dentro de `model.safetensors`), de modo que puede interpretar capturas de salida, de fuentes y de multiview. El idioma de destino es el español rioplatense y la licencia es Apache 2.0.

Su relevancia es de nicho pero muy concreta: demuestra que un modelo de 4B cuantizado a 4 bits puede alcanzar un 100 % de formato válido y un 91 % de acierto en la selección de herramienta sobre plantillas nunca vistas, lo que lo hace viable en local sobre un Mac que sirve el aparato mediante `mlx-swift-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5 (torre de texto más torre de visión de 333M parámetros); no disponible el detalle interno completo |
| Parametros totales | No disponible de forma verificada; el tamaño del recuento no es fiable y no debe inferirse de él |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX q4); el resto de componentes en fp16 |
| Idiomas soportados | Español (variante rioplatense) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye `mtp.safetensors` con la cabeza MTP |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y conserva su torre de visión sin modificar: el ajuste solo afecta a la parte de texto. La torre de visión, de 333 millones de parámetros, se almacena en fp16 dentro de `model.safetensors`, de manera que `mlx-vlm` la usa cuando se pasan imágenes y `mlx-lm` carga el mismo archivo como modelo de texto ignorándola. Se incluye además una cabeza MTP entrenada en `mtp.safetensors`, la misma que en la versión v1 del proyecto.

El entrenamiento se centró en el contrato de formato del aparato, definido en `prompt.json` (fuente: `tools/entrenar/lib_tc.py`), con firma de prompt `66dcda32a74abfe1`. El prompt consta de una cabeza fija de unos 8.200 tokens con el system nativo de tools de Qwen3.5 (un JSON por línea por herramienta, más las pseudo-funciones `derivar` y `falta_dato` y las reglas del aparato), un turno de usuario con `Estado: {JSON compacto}` y `Pedido: <frase>`, y una cola que cierra con etiquetas think vacías para suprimir el razonamiento. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades
- Generación de llamadas de herramienta completas en el formato nativo de Qwen3.5: `<tool_call>` con `<function=nombre>` y parámetros `<parameter=…>`.
- Selección de herramienta entre 108 funciones definidas por el estado del aparato, copiando los nombres exactos del JSON de estado.
- Gestión de argumentos con convenciones específicas: cambios relativos con signo (`-4`, `+3`), valores exactos con prefijo `=` (`=-10`), booleanos `true`/`false` y valores de enumeración exactos del esquema.
- Derivación explícita mediante `derivar` cuando el pedido no corresponde al aparato.
- Petición de aclaración mediante `falta_dato` con el argumento `pregunta` cuando falta un dato obligatorio.
- Respuesta en texto libre sin `<tool_call>` cuando el pedido es conversación general.
- Comprensión de imágenes mediante la torre de visión heredada de Qwen3.5 (capturas de salida, de fuentes y de multiview).
- Capacidad conversacional multilingüe limitada al español rioplatense declarado en la model card.
- Modo de razonamiento desactivado por diseño: la cola del prompt fuerza etiquetas think vacías.

## Casos de uso
- Control de realización en directo: el modelo recibe el estado completo del aparato y la orden del operador («bajale 4 a la música») y devuelve la llamada `audio_set` con `name` y `volumeDb`, que el servidor aplica sumando el valor relativo al volumen real y recortando al rango. Es adecuado porque el formato de salida es válido en el 100 % de los casos medidos.
- Automatización de cambios de escena y fuentes: con `escena_actual`, `escena_armada`, `escenas` y `fuentes_de_la_escena_actual` en el estado, el modelo resuelve órdenes como «cambia a la escena de deportes» copiando el nombre exacto del listado, lo que evita errores de coincidencia difusa.
- Delegación a un asistente mayor: cuando la petición queda fuera del catálogo de 108 herramientas, el modelo emite `derivar` sin parámetros y el sistema enruta la consulta a un modelo de mayor tamaño. La métrica de derivado es del 92,0 % en cuantización q4.
- Gestión de gráficos y carruseles: las herramientas de `graficos` y `carruseles` permiten activar rótulos o rotar carruseles publicitarios a partir de órdenes habladas, con el estado como fuente de nombres válidos.
- Resolución de ambigüedad en producción: ante una orden incompleta («pon la música»), el modelo emite `falta_dato` con una pregunta concreta («¿A qué escena?») en lugar de inventar un argumento; la tasa medida es del 83,3 % en q4.
- Análisis de imágenes de control: la torre de visión permite describir una captura de la señal de salida o de una fuente, útil para comprobaciones de calidad o para responder preguntas del operador sobre lo que está en pantalla.
- Chat de acompañamiento en el puesto de control: el modelo mantiene conversación general en texto sin emitir llamadas de herramienta (0 % de llamadas en casos de charla), con una pérdida de 0,44 por token frente a respuestas no entrenadas del modelo base.

## Benchmarks y rendimiento

| Metrica | bf16 | MLX q4 |
|---|---:|---:|
| Argumentos exactos (plantillas nunca vistas) | 88,4 % | 87,2 % |
| Herramienta correcta (plantillas nunca vistas) | 90,4 % | 91,0 % |
| Formato valido | 100,0 % | 100,0 % |
| `falta_dato` cuando corresponde | 75,0 % | 83,3 % |
| Banco · precision al elegir | 77,5 % | 75,2 % |
| Banco · cobertura | 91,8 % | 91,9 % |
| Banco · derivado | 92,5 % | 92,0 % |
| Examen (105 casos) | 72,4 % | 75,2 % |

Las mediciones se realizaron contra datos no vistos: plantillas apartadas con estados nuevos y un banco de orientación de 1.423 frases escritas por separado. La cobertura indica la proporción de peticiones propias que el modelo atiende sin derivar; la precisión, cuántas de las atendidas son correctas; el derivado, cuántas peticiones ajenas se pasan al asistente grande. En conversación general la pérdida es de 0,44 por token sobre respuestas del modelo base no entrenadas y no emite llamadas de herramienta en el 0 % de los casos de charla.

## Requisitos de hardware
- Tamaño del repositorio: 3,4 GB, que incluye los pesos en MLX 4 bits más la torre de visión en fp16 y `mtp.safetensors`.
- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del recuento de parámetros no es fiable y no debe usarse para calcularla.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon, y la model card menciona que el aparato lo sirve en un Mac mediante `mlx-swift-lm`.
- Compatibilidad con GPU de consumo: no disponible para CUDA; en Apple Silicon el formato MLX es el soporte nativo.
- Opciones de despliegue: `mlx-vlm` (con imágenes) y `mlx-lm` (solo texto) en Python; `mlx-swift-lm` para el servicio `ba-modelo` del aparato. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| broadcast-reactivo-qwen3.5-4b-v9-mlx-q4 | No disponible verificado | No disponible | Tool calling sobre estado de aparato de TV, visión incluida | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.5-4B (base) | No disponible verificado | No disponible | Modelo generalista multimodal | No disponible en la información | Hugging Face |
| v1 del mismo proyecto (cabeza MTP) | No disponible | No disponible | Versión anterior del ajuste de broadcast | No disponible | No disponible |

La comparación con alternativas de la misma categoría (ajustes de tool calling para control de dispositivos en 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El modelo está entrenado para un contrato de prompt muy específico: si la cabeza fija de unos 8.200 tokens no coincide byte a byte, el comportamiento puede degradarse. La firma del prompt es `66dcda32a74abfe1`.
- El idioma de destino es el español rioplatense; no hay datos sobre el rendimiento en otras variantes del español ni en otros idiomas.
- La tasa de `falta_dato` cuando corresponde es del 75,0 % en bf16 y del 83,3 % en q4, lo que implica que en un 17-25 % de los casos de dato ausente el modelo podría no pedir aclaración.
- La precisión al elegir herramienta en el banco de orientación es del 75,2 % en q4: aproximadamente una de cada cuatro peticiones propias atendidas puede seleccionar una herramienta incorrecta.
- El examen de 105 casos se supera al 75,2 % en q4, por lo que se recomienda validación en servidor de nombres existentes, rangos y argumentos requeridos antes de ejecutar cualquier acción.
- La model card recomienda restringir el nombre de función tras `<tool_call>\n<function=` a un nombre de la lista de funciones y `>`, y aplicar un sesgo al logit del primer token de `derivar`, como en la versión v1.
- La torre de visión no fue ajustada: ve como el modelo base Qwen3.5-4B y no está especializada en las imágenes concretas del aparato.
- Riesgo de alucinación en nombres de fuentes, escenas o participantes si el estado JSON no los incluye; el modelo copia nombres del estado, pero no hay métrica publicada de este caso concreto.
- El modelo no genera razonamiento: la cola del prompt fuerza etiquetas think vacías, de modo que no es adecuado para tareas que requieran cadena de pensamiento explícita.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento, por lo que no pueden evaluarse riesgos de sesgo de forma cuantitativa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BlairQ/broadcast-reactivo-qwen3.5-4b-v9-mlx-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
