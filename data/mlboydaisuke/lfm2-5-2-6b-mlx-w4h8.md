# mlboydaisuke/LFM2.5-2.6B-MLX-w4h8

## Resumen

LFM2.5-2.6B-MLX-w4h8 es una cuantización en formato MLX del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario mlboydaisuke el 21 de diciembre de 2026. El modelo base pertenece a la familia LFM2.5 de Liquid AI, orientada a despliegue en dispositivos de borde, y esta versión concreta aplica cuantización afín de 4 bits a todas las capas lineales del cuerpo y de 8 bits al embedding de tokens, manteniendo los tensores pequeños (normas, 99 en total) en bfloat16. Se trata de un repositorio de 1,8 GB con pesos safetensors y licencia LFM Open License v1.0 (lfm1.0).

Su relevancia es fundamentalmente instrumental: sirve para comparar el rendimiento de distintos runtimes (MLX, LiteRT-LM, llama.cpp con GGUF) ejecutando exactamente el mismo modelo con anchos de cuantización idénticos, tal como propone el proyecto edge-llm-bench. El autor indica que la cuantización coincide bits a bits con la variante int4 de litert-community y con el GGUF Q4_0 con embeddings Q8_0 del mismo autor. La model card no proporciona la arquitectura ni la ventana de contexto del modelo base, por lo que esos datos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5; la model card no detalla la arquitectura) |
| Parametros totales | 2,6B segun la denominacion del modelo base; no disponible con detalle |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX afín: cuerpo en 4 bits (group size 32), embedding de tokens en 8 bits (group size 32), tensores pequeños en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base LiquidAI/LFM2.5-2.6B ni los datos de entrenamiento, el número de tokens, la composición del dataset o si hubo RLHF/DPO. La información disponible se limita al procedimiento de cuantización: el autor partió de la revisión 3048f2902ed66200b45e63a9610e026785fc3607 del repositorio base y ejecutó la conversión con `mlx_lm` 0.32.2 aplicando cuantización afín mediante un predicado que asigna 8 bits con group size 32 a `embed_tokens` y `lm_head` (con la cabeza de salida atada al embedding) y 4 bits con group size 32 al resto de capas lineales, dejando los tensores pequeños en bfloat16.

El diseño de la cuantización busca equiparar el ancho en bits por grupo de peso con el del archivo `LFM2.5-2.6B_int4.litertlm` de litert-community y con el `LFM2.5-2.6B-Q4_0-head-emb-Q8_0.gguf` del propio autor, de modo que cualquier diferencia observada en los benchmarks de edge-llm-bench se pueda atribuir al runtime y no a la precisión de la cuantización.

## Capacidades

- Generación de texto en formato conversacional, según las etiquetas del repositorio (`text-generation`, `conversational`).
- No se documentan capacidades de razonamiento avanzado, matemáticas, código, visión, audio ni modo de razonamiento extendido.
- No se documenta soporte de tool calling, function calling ni flujos agénticos multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Ejecución en Apple silicon mediante `mlx-lm` (versión 0.32.2 documentada por el autor).
- Verificación funcional básica en CPU x86_64 de Linux con `mlx-lm` 0.32.2: cuatro preguntas cortas respondidas correctamente.

## Casos de uso

- Benchmarking de runtimes en Apple silicon: el propósito explícito del repositorio es ejecutar el mismo modelo con la misma cuantización en MLX, LiteRT-LM y llama.cpp para aislar diferencias de rendimiento entre runtimes en el proyecto edge-llm-bench.
- Evaluación rápida de modelos locales en Mac: un desarrollador puede lanzar `mlx_lm.generate --model mlboydaisuke/LFM2.5-2.6B-MLX-w4h8 --prompt "Hello" --max-tokens 256` para probar el modelo base LiquidAI/LFM2.5-2.6B sin conversiones adicionales.
- Prototipado de asistentes conversacionales en local: el formato de pesos MLX y el tamaño del repositorio (1,8 GB) permitencar prototipos de chatbot en un Mac antes de decidir el despliegue final.
- Validación cuantitativa de precisión: al compartir anchos de bits con las variantes int4 de LiteRT-LM y GGUF Q4_0, sirve como referencia cruzada para comprobar si la cuantización introduce degradaciones.
- Uso educativo sobre cuantización con mlx-lm: la model card incluye el script completo de conversión, reutilizable para otros modelos de la familia LFM.
- Experimentos de despliegue en entornos mixtos: el autor reporta una comprobación funcional en Linux x86_64, útil para pipelines que generan en Mac y validan en servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento presente en la model card es una comprobación funcional cualitativa: cuatro preguntas cortas respondidas correctamente en Linux x86_64 con `mlx-lm` 0.32.2 y CPU. No hay cifras de MMLU, HumanEval, GSM8K ni latencias o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,8 GB en disco con cuantización 4/8 bits; el autor advierte explícitamente de no inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros.
- GPU recomendadas: Apple silicon (Mac con MLX) es el entorno principal; el autor también verificó ejecución en CPU x86_64 de Linux.
- Compatibilidad con consumer GPU: MLX está orientado a Apple silicon; para GPUs NVIDIA/AMD habría que usar las variantes GGUF o LiteRT mencionadas.
- Opciones de despliegue: `mlx-lm` 0.32.2 en Apple silicon o CPU; el ecosistema edge-llm-bench contempla además LiteRT-LM y llama.cpp con archivos equivalentes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Bits por grupo | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlboydaisuke/LFM2.5-2.6B-MLX-w4h8 | Cuerpo 4, embedding 8, tensores pequeños bf16 | MLX | LFM Open License v1.0 | Hugging Face (93 descargas) |
| LFM2.5-2.6B_int4.litertlm (litert-community) | Equivalente al anterior | LiteRT-LM | LFM Open License v1.0 | Hugging Face |
| LFM2.5-2.6B-Q4_0-head-emb-Q8_0.gguf (mlboydaisuke) | Equivalente al anterior | llama.cpp | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-2.6B (base) | Sin cuantizar | Safetensors estándar | LFM Open License v1.0 | Hugging Face |

La comparativa disponible se limita a diferencias de runtime y formato, ya que los tres artefactos cuantizados comparten esquema de bits. No hay datos de rendimiento comparado publicados.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: la LFM Open License v1.0 solo permite uso comercial a personas físicas o jurídicas con ingresos anuales inferiores a 10 millones de dólares (secciones 1 y 5); es obligatorio distribuir una copia de la licencia junto con copias y obras derivadas (sección 4).
- Este repositorio es una cuantización de terceros: no procede de Liquid AI y difiere del modelo base en la cuantización descrita, lo que puede introducir pérdida de calidad no medida.
- Repositorio reciente y poco validado: creado el 21 de diciembre de 2026, con 93 descargas y 0 likes, sin resultados de benchmarks publicados.
- Sin información sobre idiomas: no se puede asumir cobertura multilingüe.
- Sin datos de contexto ni de arquitectura: no se puede planificar el uso en tareas que dependan de ventanas largas.
- Riesgo de alucinación: no cuantificado en esta repositorio; aplica el riesgo general de los modelos de 2,6B cuantizados a 4 bits.
- Restricción técnica de plataforma: el formato MLX no es compatible directamente con GPUs NVIDIA; para esos entornos se recomiendan las variantes GGUF o LiteRT.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-2.6B-MLX-w4h8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia: https://huggingface.co/mlboydaisuke/LFM2.5-2.6B-MLX-w4h8/blob/main/LICENSE
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Variante LiteRT-LM: https://huggingface.co/litert-community/LFM2.5-2.6B
- Variante GGUF Q4_0-head-emb-Q8_0: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
