# balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX

## Resumen

`balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX` es una cuantización en 4 bits en formato MLX de un modelo de generación de texto etiquetado como Qwen 3.5 de 9B y afinado por el usuario `xtools-at` con la técnica "heretic" (que habitualmente elimina o atenúa los mecanismos de rechazo del modelo base). El autor de esta versión es el usuario `balllvin`, que publica únicamente la conversión a MLX del checkpoint original, sin documentación técnica adicional ni datos de evaluación.

El propósito declarado por sus etiquetas es la generación de texto conversacional en inglés, ejecutable en Apple Silicon mediante la librería `mlx`. Su relevancia es limitada: se trata de un derivado comunitario con 2 descargas y 0 likes, acceso restringido en Hugging Face y sin model card con especificaciones verificables. La nomenclatura del nombre ("DeepSeek-V4-Pro-Qwen3.5-9B") mezcla referencias a dos familias distintas y no está respaldada por información técnica publicada en la ficha.

No se dispone de datos sobre arquitectura interna, número de tokens de entrenamiento, composición del dataset, proceso de alineación ni resultados de benchmarks; los detalles que figuran a continuación proceden exclusivamente de los metadatos de Hugging Face y del tamaño del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como `qwen3_5`; no se publica detalle de transformer, MoE o híbrida) |
| Parametros totales | no disponible (el nombre indica 9B, pero el recuento no está verificado ni documentado) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX, tag `4-bit`) |
| Idiomas soportados | inglés (tag `en`; campos `language` no informados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |
| Modelo base | `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` (cuantización de un derivado) |
| Tamaño del repositorio | 6.0 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | text-generation |
| Fecha de creación / actualización | 2026-11-15 / 2026-12-19 |

## Arquitectura y entrenamiento

La información publicada no describe la arquitectura del modelo base ni del derivado. Los tags indican `qwen3_5` y la librería `mlx`, y el nombre incluye "9B", pero no hay confirmación de si se trata de un transformer denso, un modelo con atención lineal o una arquitectura híbrida. Tampoco se documenta si el checkpoint original fue objeto de entrenamiento adicional o solo de una modificación de pesos dirigida a reducir el comportamiento de rechazo (lo que sugiere el término "heretic").

No consta número de tokens de entrenamiento, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas como decodificación especulativa. La única operación verificable atribuible a este repositorio es la conversión del checkpoint base a 4 bits en formato MLX; no se documenta el método de cuantización (grupos, calibración, precisión de las capas no cuantizadas).

## Capacidades

- Generación de texto y conversación en inglés, segun el pipeline declarado (`text-generation`, tag `conversational`).
- Modelo etiquetado como "uncensored"/"heretic": se espera que reduzca los rechazos a peticiones que el modelo base declinaría; el alcance real de esa modificación no está documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se etiqueta inglés.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Pensamiento: no hay información sobre si emplea etiquetas think.

## Casos de uso

- Generación de texto conversacional local en Apple Silicon: el formato MLX 4-bit permite cargar el modelo con `mlx-lm` en Macs con chip Apple (M-series), sin GPU dedicada, para chats y prototipos personales.
- Evaluación de cuantización 4-bit en MLX: útil como punto de partida para medir el impacto de la cuantización sobre un modelo de 9B, comparando perplejidad y la calidad de las respuestas frente al checkpoint FP16 original.
- Experimentos de investigación sobre el fenómeno de rechazo y alineación: el tag "heretic" lo hace interesante para estudiar cómo cambian las respuestas al eliminar o atenuar el comportamiento de seguridad del modelo base, siempre en entornos aislados.
- Generación de texto creativo y lluvia de ideas en entornos offline: al ser ejecutable localmente, permite trabajar con contenido que no sale del dispositivo.
- Base para pruebas de ajuste fino (LoRA) en MLX: el formato safetensors MLX es compatible con el flujo de entrenamiento de `mlx-lm`, lo que facilita prototipos de micro-ajuste en equipos de desarrollo sin infraestructura de nube.
- Evaluación comparativa de derivados comunitarios: sirve como ejemplo de trazabilidad de model lineage (checkpoint → cuantización) en pipelines internos de control de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia, un modelo de ~9B cuantizado a 4 bits ocupa aproximadamente 5-6 GB de pesos, coherente con los 6.0 GB del repositorio; no obstante, el tamaño de pesos no está confirmado.
- GPU recomendadas: no disponibles; el formato MLX está diseñado para GPU integradas de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Compatibilidad con GPU de consumidor (NVIDIA): el formato MLX no se ejecuta en CUDA sin reconversión previa (por ejemplo, a GGUF o safetensors estándar).
- Despliegue: `mlx-lm` (librería indicada en los metadatos). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.
- Acceso: el repositorio es gated, por lo que es necesario autenticarse y aceptar las condiciones en Hugging Face antes de descargar.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la información proporcionada (sin benchmarks, sin especificaciones de contexto y sin documentación del base_model más allá de su identificador).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | no disponible | no disponible | no disponible | apache-2.0 | gated en Hugging Face |
| `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 9B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de model card documental: no hay arquitectura, contexto, datos de entrenamiento ni benchmarks; cualquier decisión de producción basada en este modelo sería sin evidencia.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad ni pruebas de seguridad.
- Modelo "uncensored"/"heretic": la modificación de pesos orientada a reducir rechazos puede aumentar la probabilidad de respuestas dañinas, sesgadas o no alineadas con políticas de uso aceptable. No se distribuye con evaluaciones de seguridad.
- Sesgos conocidos: no evaluados; la ausencia de información sobre el dataset impide estimarlos.
- Idiomas: solo inglés etiquetado; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Cuantización 4-bit: degradación de calidad esperable frente al modelo en precisión completa, no medida.
- Licencia: apache-2.0, que permite uso comercial, pero esta licencia la declara el autor de la conversión y no hay documentación que confirme que el modelo base comparte esa licencia.
- Acceso restringido: el repositorio requiere aceptar condiciones, lo que puede limitar su integración automática en pipelines de CI/CD y distribución a terceros.
- Nomenclatura engañosa: el nombre combina "DeepSeek-V4-Pro" y "Qwen3.5", dos familias distintas, sin documentación que justifique la elección; no debe asumirse que el modelo desciende de DeepSeek-V4.
- Huella mínima: 2 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; conviene tratarlo como experimental.
- El modelo base está a su vez cuantizado (`base_model:quantized:...`), de modo que esta versión podría ser una doble cuantización con pérdida adicional no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MLX
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
