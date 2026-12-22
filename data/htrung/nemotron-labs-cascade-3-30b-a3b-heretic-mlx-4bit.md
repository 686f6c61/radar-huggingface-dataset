# htrung/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-4bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-4bit es una cuantización affine de 4 bits del checkpoint Heretic de NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario htrung en Hugging Face. El modelo base es un transformer híbrido Mamba-2 + MoE + atención de 52 capas, con 31,58 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, configurado para un contexto de hasta 1.048.576 tokens. La variante Heretic es una edición de abliteración direccional realizada por joshuaswarren sobre el checkpoint original de NVIDIA.

Este repositorio concreto es únicamente una conversión de formato: no incluye entrenamiento ni edición adicional de pesos. Se generó con `mlx_lm convert -q --q-bits 4 --q-group-size 64` (mlx-lm 0.32.2) a partir del snapshot BF16 de Heretic, y ocupa unos 17,8 GB en disco. Su relevancia práctica es que permite ejecutar un modelo MoE de 31,58B en Macs con Apple Silicon y 24 GB de RAM unificada, con un rendimiento medido de 97,5 tokens por segundo en decodificación sobre un M4 Pro de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE + atención (52 capas, `nemotron_h`) |
| Parametros totales | 31,58B |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (según model card de NVIDIA) |
| Tipos de cuantizacion | Affine 4-bit, group size 64 (existe build separada de 6-bit) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (`license: other`) |
| Formato de pesos | MLX / safetensors (4-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `nemotron_h`, un diseño híbrido que combina capas Mamba-2 (state space model) con capas de mezcla de expertos (MoE) y capas de atención clásica, distribuidas en 52 capas. El modelo tiene 31,58B de parámetros totales con un régimen de aproximadamente 3B activos por token, lo que reduce el coste computacional por paso respecto a un modelo denso del mismo tamaño. La ventana de contexto configurada alcanza 1.048.576 tokens, aunque las afirmaciones de contexto largo y los benchmarks de NVIDIA no se han revalidado en esta cuantización.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de los datos ni sobre si se aplicaron técnicas de RLHF o DPO. La edición Heretic procede de una abliteración direccional aplicada por joshuaswarren sobre el checkpoint original de NVIDIA; este repositorio no añade entrenamiento ni modificación de pesos más allá de la cuantización. La cuantización se realizó con mlx-lm 0.32.2 en formato affine 4-bit con group size 64.

## Capacidades

- Generación de texto conversacional en inglés.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, con unos cientos de tokens de razonamiento antes de respuestas cortas; se puede desactivar mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Razonamiento multi-paso y respuestas encadenadas.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Procesamiento de contexto largo (hasta 1.048.576 tokens según la model card de NVIDIA, no revalidado en esta cuantización).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multimodales en la información disponible.
- El carácter "Heretic / abliterated" proviene del checkpoint fuente y no ha sido verificado de forma independiente en esta conversión.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en un Mac con Apple Silicon y 24 GB de RAM unificada mediante `mlx_lm.server`, sirviendo conversaciones multi-turno en inglés con un rendimiento medido de 97,5 tok/s en decodificación.
- Procesamiento de documentos extensos: con una ventana configurada de hasta 1.048.576 tokens, es adecuado para resumir, extraer información o responder preguntas sobre documentos largos, siempre que se valide el comportamiento real en contextos largos tras la cuantización.
- Generación de texto en pipelines de desarrollo: la integración con `mlx-lm` permite invocarlo desde scripts Python o mediante servidor HTTP compatible con la API de chat, útil para prototipado rápido en local.
- Razonamiento con modo thinking para tareas analíticas: el modo de razonamiento por defecto resulta útil en problemas que requieren descomposición en pasos, y puede desactivarse cuando se prioriza latencia en respuestas cortas.
- Experimentación con modelos abliterated: investigadores interesados en estudiar el efecto de la abliteración direccional sobre el comportamiento de rechazo pueden usar este checkpoint como punto de partida, teniendo en cuenta que no se ha ejecutado evaluación de rechazo en esta conversión.
- Evaluación comparativa de cuantizaciones: al existir una build de 6-bit del mismo origen, este repositorio sirve para medir la pérdida de calidad de 4-bit frente a 6-bit o BF16 en tareas concretas.
- Despliegue en entornos con memoria limitada: con 17,8 GB en disco y 17,9 GB de pico de memoria medido, encaja en máquinas de 24 GB donde un modelo denso de 31B en BF16 no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. La model card indica explícitamente que no se ejecutó ninguna evaluación de calidad sobre esta cuantización y que los benchmarks de NVIDIA no se revalidaron aquí.

Rendimiento medido en un M4 Pro Mac mini (48 GB), el 20 de diciembre de 2026, bajo carga adicional en la máquina (los valores deben tratarse como suelo):

| Metrica | Valor |
|---|---|
| Decodificacion | 97,5 tok/s sobre una generacion de 697 tokens |
| Memoria pico | 17,9 GB (reportado por MLX) |
| Tamano en disco | ~17,8 GB |

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: aproximadamente 17,9 GB de pico según medición con MLX; encaja en máquinas de 24 GB.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (la medición se hizo en un M4 Pro de 48 GB). No se documentan requisitos para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU consumer: sí, en Macs con Apple Silicon de 24 GB o más; no se proporciona información para GPUs consumer de NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate` y `mlx_lm.server`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato MLX.
- Latencia y throughput: 97,5 tok/s en decodificación sobre una generación de 697 tokens en M4 Pro (48 GB), medido bajo carga adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-4bit (este) | 31,58B totales, ~3B activos | Hasta 1.048.576 (no revalidado) | MLX 4-bit | OpenMDW-1.1 | Cuantización 4-bit de la edición Heretic |
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-6bit | 31,58B totales, ~3B activos | Hasta 1.048.576 (no revalidado) | MLX 6-bit | OpenMDW-1.1 | Mismo origen, requiere más RAM |
| joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic | 31,58B totales, ~3B activos | Hasta 1.048.576 (no revalidado) | BF16 | OpenMDW-1.1 | Checkpoint fuente de la edición Heretic |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 31,58B totales, ~3B activos | Hasta 1.048.576 | BF16 | OpenMDW-1.1 | Modelo original de NVIDIA sin abliteración |

## Limitaciones y advertencias

- No se ejecutó evaluación de comportamiento de rechazo sobre esta conversión; el carácter "Heretic / abliterated" proviene del checkpoint fuente y no está verificado de forma independiente. La cuantización puede desplazar el comportamiento en cualquier dirección.
- No se ejecutó ningún benchmark de calidad sobre esta cuantización; cabe esperar la pérdida habitual de 4-bit frente a BF16.
- Las afirmaciones de contexto largo y los benchmarks de la model card de NVIDIA no se han revalidado en esta conversión.
- El modelo solo declara soporte de inglés; no se documentan capacidades multilingües.
- La licencia OpenMDW-1.1 es de tipo "other" y debe leerse antes del uso; es necesario conservar el texto de la licencia y los avisos de atribución al redistribuir.
- El repositorio no es una publicación de NVIDIA ni de joshuaswarren; la atribución del modelo base corresponde a NVIDIA y la edición Heretic a joshuaswarren.
- El formato MLX limita el despliegue a entornos Apple Silicon con `mlx-lm`; no se documentan alternativas de despliegue para otros backends.
- El modo thinking activado por defecto añade unos cientos de tokens de razonamiento antes de respuestas cortas, lo que incrementa la latencia si no se desactiva.
- El alcance del recuento de parámetros está sin verificar; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/htrung/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-4bit
- Modelo base (edición Heretic): https://huggingface.co/joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build de 6-bit del mismo origen: https://huggingface.co/htrung/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-MLX-6bit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
