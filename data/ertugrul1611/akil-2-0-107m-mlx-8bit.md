# Ertugrul1611/AKIL-2.0-107M-MLX-8bit

## Resumen

AKIL 2.0 107M en formato MLX de 8 bits es la versión cuantizada para Apple Silicon de un modelo de chat en turco entrenado desde cero por Ertuğrul Akkuş (usuario Ertugrul1611). Se trata de un transformer decoder-only de 107 millones de parámetros, derivado de la familia Qwen3 en cuanto a arquitectura de tokenizador y plantilla de chat (ChatML), pero con pesos entrenados íntegramente por el autor sobre datos en turco. El repositorio contiene únicamente los pesos convertidos con `mlx-lm`, no una nueva ronda de entrenamiento.

La relevancia de esta ficha es doble: por un lado documenta un modelo pequeño (107M) pensado para ejecutarse en portátiles con chip Apple, sin GPU dedicada; por otro, sirve como ejemplo de publicación de un modelo "from scratch" en un idioma con pocos recursos de código abierto como el turco. El contexto máximo es de 2048 tokens y el modelo está marcado explícitamente por el autor como modelo de investigación, no como asistente listo para producción.

El autor advierte en la model card que el modelo inventa hechos y comete errores aritméticos, y que no ha recibido entrenamiento de rechazo de peticiones dañinas. La licencia es Apache 2.0, con la salvedad de que el nombre y el logotipo AKIL quedan fuera de la concesión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tags), entrenado desde cero |
| Parametros totales | 106.992.128 (107M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | 8 bits MLX (group size 64, ~8,5 bits por peso); existe versión bf16 del mismo autor |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 (nombre y logotipo AKIL excluidos, cláusula 6) |
| Formato de pesos | safetensors en formato MLX (`mlx_lm`), 118 MB en 8 bits / 218 MB en bf16 |
| Plantilla de chat | ChatML (incluida en el repositorio) |
| Versión de conversión | mlx-lm 0.32.2; validación con MLX 0.32.5 en CPU Linux |

## Arquitectura y entrenamiento

La model card no detalla la composición del dataset ni el número de tokens de entrenamiento, más allá de indicar que el modelo se entrenó "desde cero" en turco. Los tags de Hugging Face lo etiquetan como `qwen3`, lo que sugiere que la arquitectura de referencia (atención, normalización y tokenizador) sigue el diseño de la familia Qwen3, aunque los pesos son originales. El contexto declarado es de 2048 tokens, coherente con un modelo de este tamaño orientado a conversación breve.

La innovación técnica destacable de este repositorio no está en el entrenamiento sino en la conversión: se aplicó `mlx_lm convert -q --q-bits 8` con mlx-lm 0.32.2, obteniendo un peso medio de 8,5 bits por parámetro. El autor documenta una validación de fidelidad frente a la versión transformers en 8 prompts turcos (236 tokens de respuesta): coincidencia del token más probable del 97,5 % en 8 bits y del 96,6 % en bf16, con el token de referencia siempre en el top-2 y tokenización idéntica en 8/8 casos. La prueba se ejecutó en CPU Linux con MLX 0.32.5 y no se repitió en Apple Silicon. Se descartó publicar una versión de 4 bits porque la coincidencia top-1 caía al 74,6 %.

## Capacidades

- Generación de texto conversacional en turco con plantilla ChatML.
- Respuesta con citas: si se aportan párrafos en el mensaje de sistema bajo el encabezado `Bilgiler:` con formato `[1] …`, `[2] …`, el modelo genera referencias `[n]` en la respuesta.
- Razonamiento básico y aritmética simple, con errores frecuentes según el propio autor.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüismo limitado al turco; no se declaran otros idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Experimentación académica con modelos from scratch en lenguas de bajos recursos: sirve como línea base reproducible de 107M parámetros en turco para comparar tokenizadores, curvas de entrenamiento y estrategias de cuantización.
- Prototipado local en Mac con Apple Silicon: al ocupar 118 MB en 8 bits, se puede cargar con `mlx_lm.chat` en un portátil sin GPU dedicada para probar interfaces de chat o pipelines de generación.
- Generación de texto turco para tareas de aumento de datos: producir variaciones de frases o respuestas cortas que luego se filtran manualmente antes de incorporarlas a un corpus mayor.
- Evaluación de cuantización MLX: el repositorio incluye una metodología de comparación token a token frente a transformers que puede reutilizarse para medir la degradación de otras conversiones a 8 bits.
- Docencia sobre despliegue de LLM: por su tamaño reducido permite explicar en clase el flujo completo de conversión, carga y generación con `mlx-lm` en minutos.
- Pruebas de integración de plantillas ChatML: útil para validar que un frontend aplica correctamente `apply_chat_template` antes de migrar a un modelo mayor.
- Generación de respuestas con citas sobre fragmentos cortos: el esquema `Bilgiler:` con referencias `[n]` permite experimentar con recuperación aumentada en contextos de menos de 2048 tokens, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica aportada por el autor es la fidelidad de la cuantización frente a la versión transformers:

| Versión | Coincidencia top-1 | Token de referencia en top-2 | Tokenización idéntica |
|---|---|---|---|
| bf16 | 96,6 % | 100 % | 8/8 |
| 8 bits | 97,5 % | 100 % | 8/8 |
| 4 bits (no publicada) | 74,6 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: unos 118 MB de pesos en 8 bits más overhead de activaciones y KV cache; en la práctica menos de 1 GB de memoria unificada.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) con MLX; el autor validó la conversión en CPU Linux, no en Apple Silicon.
- Cabe holgadamente en GPU de consumo: el formato MLX está pensado para memoria unificada de Mac, no para CUDA.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.chat`, `mlx_lm.generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| AKIL-2.0-107M-MLX-8bit | 107M | 2048 | Turco | Apache 2.0 (marca excluida) | MLX safetensors 8 bits |
| AKIL-2.0-107M-MLX-bf16 | 107M | 2048 | Turco | Apache 2.0 (marca excluida) | MLX safetensors bf16 |
| AKIL-2.0-107M (original) | 107M | 2048 | Turco | Apache 2.0 (marca excluida) | transformers safetensors |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo de investigación, no un asistente: inventa hechos y comete errores de cálculo.
- No ha recibido entrenamiento de rechazo de peticiones dañinas; no debe exponerse sin filtros a usuarios finales.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo turco; no se garantiza comportamiento correcto en otros idiomas.
- Sesgos: no se documentan análisis de sesgo en la model card.
- La licencia Apache 2.0 no cubre el nombre AKIL, AKIL AI ni el logotipo; publicar una versión modificada bajo esa marca requiere permiso escrito del autor.
- Al distribuir el modelo debe conservarse el archivo `NOTICE`; las atribuciones de datos están en `ATTRIBUTION.md`.
- La validación de la cuantización se hizo en CPU Linux con MLX 0.32.5 y no se ha verificado en Apple Silicon.
- No se publicó versión de 4 bits por la pérdida de fidelidad observada (74,6 % de coincidencia top-1).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M-MLX-8bit
- Modelo base: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M
- Versión bf16: https://huggingface.co/Ertugrul1611/AKIL-2.0-107M-MLX-bf16
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
