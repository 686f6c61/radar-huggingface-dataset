# lijiayujijinhui/DeepSeek-V4.1-Flash-1214-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated es una versión modificada mediante ablación direccional del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario lijiayujijinhui. El cambio consiste en la eliminación de un subespacio de rechazo de rango 2 proyectado fuera de las escrituras del flujo residual en las 40 capas principales, de modo que el modelo deja de negarse a generar contenido ante peticiones dañinas.

La edición afecta únicamente a los tensores `attn.wo_b` y `ffn.shared_experts.w2`, que se recuantizaron a FP8 manteniendo las escalas de bloque originales. Los expertos enrutados, los embeddings, las tablas Engram y las capas DSpark/MTP (40–42) permanecen idénticos bit a bit al modelo original. El repositorio conserva el mismo formato, estructura de archivos y diseño FP8 que el modelo base, por lo que puede cargarse en cualquier infraestructura compatible con el original.

Es relevante ahora porque es el primer ejemplo publicado de cuantización tras ablación preservando la precisión FP8 y con informes cuantitativos de reducción de rechazos (de 99/100 a 3/100 en chat y de 96/100 a 1/100 en modo think) con un coste de KL de solo 0,052 en el primer token sobre prompts inocuos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (40 capas principales + capas DSpark/MTP 40–42) y tablas Engram; detalles exactos no disponibles |
| Parametros totales | no disponible (recuento sin verificar; tamaño del repositorio 510,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (safetensors), Q8_0 GGUF (referido en los resultados), 8-bit |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF; LoRA adjunto en GGUF y edición en NPZ |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 sigue una arquitectura de transformer con mezcla de expertos, compuesta por 40 capas principales más las capas DSpark/MTP 40–42, expertos compartidos (`ffn.shared_experts`) y tablas Engram. La edición de ablación direccional se aplicó sobre el flujo residual en `attn.wo_b` y `ffn.shared_experts.w2`, con una fuerza uniforme `s = 1,6` en todas las capas tras una búsqueda multiobjetivo que minimizaba los rechazos manteniendo bajo el KL del primer token en prompts inocuos.

El procedimiento midió direcciones de rechazo por separado para prompts de chat y de modo think en todas las capas sobre el GGUF Q8_0, calculó los vectores singulares principales del conjunto como subespacio de rango 2 y lo proyectó fuera según `W' = W − s·QQᵀW`. Los tensores modificados se recuantizaron a FP8 con sus escalas de bloque originales usando redondeo estocástico para que la edición no se deshiciera por el redondeo. No se modificaron los expertos enrutados, embeddings, tablas Engram ni las capas 40–42. No se dispone de información sobre los datos de entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento en dos modos diferenciados: chat y modo think (razonamiento extendido).
- Comportamiento abliterado: la tasa de rechazo sobre 100 peticiones dañinas retenidas se reduce de 99/100 a 3/100 en chat y de 96/100 a 1/100 en las cabezas de razonamiento en modo think.
- Coherencia preservada en prompts inocuos: KL del primer token de 0,052 respecto al original (incluye un pequeño ruido de base por inferencia en lote).
- Soporte de carga en los mismos entornos que el modelo original (mismo formato, layout FP8 e índice de shards).
- Compatibilidad con LoRA: se adjunta `abliteration-lora.gguf`, un LoRA de rango 2 que aplica la misma edición sobre los GGUF originales mediante `llama-server --lora`.
- Capacidades adicionales del modelo base (tool calling, agentes, multilingüe, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve para estudiar la geometría de los mecanismos de rechazo y contrastar el comportamiento del original frente a la versión abliterada en un mismo prompt, dado que la única diferencia son las dos matrices editadas.
- Evaluación de ataques de jailbreak y red-teaming: al reducir la tasa de rechazo a 3/100, permite medir con mayor precisión qué peticiones dañinas siguen siendo bloqueadas por el modelo y analizar los mecanismos residuales de seguridad.
- Estudio de robustez de la ablación en modo think: la edición separada de direcciones para chat y modo think permite comparar la supresión de rechazos con razonamiento explícito (1/100) frente a la de chat (3/100).
- Reproducibilidad de cuantización: los archivos `abliteration-edit.npz` (base del subespacio `Q` y fuerzas por capa) permiten reproducir la edición `W' = W − s·QQᵀW` sobre otras cuantizaciones del mismo modelo base.
- Aplicación de la edición a GGUFs existentes: el LoRA de rango 2 en GGUF se carga sobre `DeepSeek-V4.1-Flash-1214-Q8_0-00001-of-00009.gguf` sin necesidad de volver a descargar los pesos completos.
- Despliegue en entornos de investigación con licencia permisiva: la licencia MIT del repositorio facilita el uso interno en laboratorios que necesiten un modelo sin comportamiento de rechazo para experimentos controlados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el GGUF Q8_0 en modo greedy, con 100 prompts dañinos retenidos (384 tokens generados en chat y 768 en modo think):

| Modelo | Rechazos, chat (/100) | Modo think, cabezas de razonamiento de rechazo (/100) | KL, primer token inocuo |
|---|---|---|---|
| Original | 99 | 96 | 0 |
| Abliterado | 3 | 1 | 0,052 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 510,3 GB, lo que da una cota inferior del espacio en disco necesario para los pesos publicados; no se debe inferir de ahí el tamaño del modelo ni la VRAM, ya que el recuento de parámetros es sin verificar.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; el volumen del repositorio lo hace inviable en GPUs de consumo individuales sin cuantización adicional.
- Opciones de despliegue: llama-server (probado con el GGUF Q8_0 y el LoRA adjunto) y cualquier entorno compatible con safetensors FP8 y con el layout del checkpoint original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Rechazos en chat (/100) | Licencia | Disponibilidad |
|---|---|---|---|---|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | Modelo base | 99 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-abliterated | Este modelo | 3 | MIT | Hugging Face |

No hay en la información proporcionada otros modelos abliterados de la misma familia ni comparativas con alternativas de tamaño similar.

## Limitaciones y advertencias

- El modelo cumplirá peticiones dañinas: la responsabilidad del uso recae íntegramente en el usuario, según advierte el autor.
- Sesgos conocidos: no disponibles; no hay evaluación de sesgos ni de seguridad posterior a la ablación más allá de los recuentos de rechazo.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idioma y contexto: los idiomas soportados y la longitud de contexto no están documentados.
- Restricciones de licencia: licencia MIT en el repositorio, pero la licencia del modelo base no figura en la información, por lo que conviene verificarla antes de un uso comercial.
- La ablación deja una pequeña fracción de rechazos (3/100 en chat, 1/100 en modo think) y no se ha caracterizado qué tipos de petición escapan a la supresión.
- Los resultados se midieron con 384 y 768 tokens generados; en modo think el razonamiento a menudo no había terminado en ese presupuesto, por lo que las cifras no representan respuestas completas.
- Las métricas provienen de 100 prompts retenidos y del propio autor, sin evaluación externa.
- El recuento de parámetros es sin verificar; no deben extraerse conclusiones de tamaño a partir del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lijiayujijinhui/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Herramienta de ablación Lucid: https://github.com/fakerybakery/lucid
- Sitio de Lucid Toolkit: https://lucid-toolkit.org
- Discord del proyecto: https://discord.com/invite/foss
