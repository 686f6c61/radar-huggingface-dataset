# anerjy/OCC-4B-4bit-mlx

## Resumen

OCC-4B-4bit-mlx es una cuantización de 4 bits del modelo occ-ai/OCC-4B (a su vez ajustado a partir de Qwen/Qwen3.5-4B), preparada por el usuario anerjy en formato MLX para su uso en Apple Silicon y dispositivos iOS. El paquete contiene únicamente la parte de texto del modelo original, con pesos de 4 bits agrupados en bloques de 64, y ocupa 2,37 GB, un tamaño pensado para ejecutarse en un iPhone con 6 GB de memoria.

La relevancia práctica de esta ficha es doble: por un lado, permite ejecutar un modelo de 4.000 millones de parámetros en local dentro del ecosistema Apple (mlx-lm y mlx-swift-lm); por otro, documenta una receta de inferencia concreta (plantilla de chat con pensamiento desactivado, decodificación greedy sin penalización de repetición) que el autor validó en una prueba ciega de 120 preguntas.

El modelo está pensado para generación de texto conversacional en inglés, chino y español, con licencia Apache-2.0 heredada del modelo base. Existe además una rama `draft` con la capa de predicción anticipada (`mtp.*`) para decodificación especulativa, orientada a implementaciones propias en Swift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (familia `qwen3_5`), solo parte de texto |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, grupos de 64 |
| Idiomas soportados | inglés (en), chino (zh), español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2,37 GB; rama `draft` con `draft.safetensors` de 68 MB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base occ-ai/OCC-4B, que a su vez parte de Qwen/Qwen3.5-4B. Se trata de un transformer de 4.000 millones de parámetros, del que esta conversión conserva únicamente la torre de texto: la parte de visión y la capa de borrador (`mtp.*`) quedan excluidas del repositorio principal. La cuantización se realizó con mlx-lm 0.32.2 a partir de la revisión `4dcad63a` del original, con 4 bits y grupos de 64.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica que la plantilla de chat del modelo original admite un modo de pensamiento (etiquetas think), pero esta ficha y las mediciones del autor se refieren al modo con pensamiento desactivado (`enable_thinking: false`). El repositorio incluye una rama `draft` con los tensores `mtp.*` cuantizados a 4 bits (68 MB) y una lista de 49.152 tokens candidatos, que actúa como mecanismo de predicción especulativa en implementaciones propias; en las pruebas del autor con dos propuestas se alcanzaron 2,07 palabras por pasada con texto idéntico.

## Capacidades

- Generación de texto conversacional en inglés, chino y español.
- Modo de pensamiento disponible en la plantilla del modelo base (etiquetas think), aunque el autor recomienda desactivarlo para esta versión cuantizada.
- Decodificación especulativa mediante la capa `mtp.*` incluida en la rama `draft` (requiere código propio; no es necesaria para usar el modelo en mlx-lm).
- Ejecución local en Apple Silicon, incluido hardware iOS con 6 GB de RAM.
- Compatibilidad de carga directa en mlx-lm y mlx-swift-lm con los ficheros de tokenizador del modelo original.
- Soporte de tool calling, agentes y visión: no disponible en esta conversión (la parte de visión está excluida y no hay datos sobre function calling).

## Casos de uso

- Asistente conversacional en el dispositivo: el modelo puede atender preguntas cotidianas en inglés, chino y español sin conexión, con un peso de 2,37 GB que cabe en un iPhone con 6 GB de RAM.
- Aplicaciones iOS con mlx-swift-lm: la conversión incluye los ficheros de tokenizador necesarios y resuelve el nombre de clase que el convertidor genera y que la librería Swift no reconoce, por lo que la carpeta carga tal cual.
- Prototipado local en Mac con mlx-lm: permite evaluar el comportamiento de un 4B cuantizado en Apple Silicon con un solo comando (`mlx_lm.generate`).
- Generación determinista en pipelines de producción: el autor recomienda temperatura 0 y sin penalización de repetición, ajuste con el que obtuvo el mejor resultado en su prueba ciega (77 aciertos de 120 frente a 66 con temperatura 0,7 y penalización 1,1) y menos invenciones.
- Desarrollo de motores de decodificación especulativa: la rama `draft` proporciona el borrador `mtp.*` y la lista de 49.152 tokens para implementar predicción anticipada propia.
- Evaluación de ocupación de memoria en móviles: el tamaño de 2,37 GB permite medir holgura de memoria con contexto conversacional en dispositivos de 6 GB antes de desplegar una aplicación.
- Experimentos multilingües de bajo coste: el modelo cubre inglés, chino y español, lo que sirve para comparar calidad de cuantización 4-bit entre esos tres idiomas de forma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. La única medición propia es una prueba ciega del autor con 120 preguntas cotidianas en chino, inglés y español:

| Configuración de decodificación | Respuestas correctas (de 120) |
|---|---|
| Greedy, temperatura 0, sin penalización de repetición | 77 |
| Temperatura 0,7, penalización de repetición 1,1 | 66 |

La model card añade que, con decodificación greedy, el modelo inventó menos contenido que con muestreo. No hay datos de MMLU, HumanEval, GSM8K ni de comparación con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,37 GB en disco (pesos de 4 bits); se necesita margen adicional para el contexto y las capas de activación, aunque el autor no publica cifras concretas de consumo en ejecución.
- Dispositivo objetivo declarado: iPhone con 6 GB de memoria.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (M1, M2, M3, M4 y posteriores), no a GPU NVIDIA.
- Cabe en consumer GPU: no aplica a GPU NVIDIA en formato MLX; en Apple Silicon cabe en equipos base con 8 GB de memoria unificada, ya que el peso es de 2,37 GB.
- Despliegue: mlx-lm (ejemplo oficial con `mlx_lm.generate`), mlx-swift-lm en aplicación iOS/macOS; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin reconvertir a otro formato.
- Latencia y throughput: no disponible de forma general; el autor indica 2,07 palabras por pasada con dos propuestas en su implementación Swift con la capa de borrador, sin especificar el dispositivo.
- Comando de referencia: `mlx_lm.generate --model anerjy/OCC-4B-4bit-mlx --prompt "Why is the sky blue?" --temp 0 --chat-template-config '{"enable_thinking": false}'`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| OCC-4B-4bit-mlx (este) | 4B (no verificado) | no disponible | MLX, 4 bits, 2,37 GB | Apache-2.0 | Solo texto; capa de borrador en rama aparte |
| occ-ai/OCC-4B | 4B | no disponible | safetensors original | Apache-2.0 | Modelo base sin cuantizar; incluye visión y `mtp.*` |
| Qwen/Qwen3.5-4B | ~4B | no disponible | safetensors | no disponible en la información | Ancla original de la familia; sin cuantizar ni formato MLX |
| Otras cuantizaciones MLX de modelos de 4B | ~4B | variable | MLX | variable | No se dispone de datos concretos en la información proporcionada |

La información disponible no permite comparar métricas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información publicada en la model card.
- Riesgo de alucinación: el autor indica que con decodificación greedy el modelo inventa menos contenido que con muestreo, pero no cuantifica la tasa. Las respuestas deben verificarse en usos profesionales.
- Sin visión ni capa de borrador en el repositorio principal: la parte de visión está excluida y `mtp.*` solo está disponible en la rama `draft`, de forma separada.
- Formato específico de Apple: los pesos MLX no son directamente utilizables en vLLM, llama.cpp u Ollama; usar en esos entornos exige reconvertir desde el modelo base.
- Pensamiento desactivado: todas las mediciones se hicieron con `enable_thinking: false` y, según el autor, la plantilla del modelo inserta un bloque think vacío; no hay datos del rendimiento con el modo de pensamiento activado.
- Configuración de decodificación sensible: el autor encontró una caída de 77 a 66 respuestas correctas al pasar de greedy a temperatura 0,7 con penalización 1,1, por lo que el muestreo por defecto puede degradar la calidad.
- Idiomas: solo ingléss, chino y español declarados; no hay evaluación de otras lenguas ni de longitud de contexto.
- Metadatos incompletos: el recuento de parámetros no está verificado y no hay descargas ni validaciones de la comunidad publicadas en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; el autor cede todo el crédito del modelo a sus creadores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anerjy/OCC-4B-4bit-mlx
- Rama `draft`: https://huggingface.co/anerjy/OCC-4B-4bit-mlx/tree/draft
- Modelo base occ-ai/OCC-4B: https://huggingface.co/occ-ai/OCC-4B
- Ancla Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
