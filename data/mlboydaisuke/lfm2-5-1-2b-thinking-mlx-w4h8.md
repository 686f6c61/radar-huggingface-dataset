# mlboydaisuke/LFM2.5-1.2B-Thinking-MLX-w4h8

## Resumen

LFM2.5-1.2B-Thinking-MLX-w4h8 es una versión cuantizada en formato MLX del modelo LiquidAI/LFM2.5-1.2B-Thinking, publicada por el usuario mlboydaisuke. No se trata de un modelo nuevo, sino de una conversión de pesos pensada para ejecutar el modelo base en Apple Silicon mediante la librería mlx-lm, con el objetivo de comparar runtimes dentro del proyecto edge-llm-bench.

La cuantización emplea un esquema mixto w4h8: 4 bits para todas las capas lineales del cuerpo, 8 bits para el token embedding (con la output head atada a dicho embedding) y bfloat16 para los tensores pequeños como las normas. El repo ocupa 0,8 GB y se distribuye bajo la licencia LFM Open License v1.0, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dólares.

Es relevante para desarrolladores que necesitan ejecutar un modelo de razonamiento de aproximadamente 1.200 millones de parámetros en portátiles Mac sin GPU dedicada, manteniendo una cuantización alineada con otras distribuciones del mismo modelo (litertlm int4 y GGUF Q4_0 con embedding Q8_0) para comparaciones justas entre runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base LFM2.5-1.2B-Thinking; detalles no disponibles en la información proporcionada) |
| Parametros totales | Aproximadamente 1.200 millones (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine: body 4 bits (group_size 32), token embedding 8 bits (group_size 32), output head atada al embedding, tensores pequeños (55) en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM2.5-1.2B-Thinking ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de cuantización aplicado para generar esta versión: se parte de la revisión fa4681e33c27d2861d1eacc9d29ccb68840344a0 del modelo original y se ejecuta `mlx_lm.convert` con cuantización affine, aplicando una regla (`quant_predicate`) que asigna 8 bits y group_size 32 a `embed_tokens` y `lm_head`, y 4 bits con group_size 32 al resto de módulos cuantizables. Los tensores que no disponen de `to_quantized` (normas y similares, 55 en total) permanecen en bfloat16.

La innovación destacable de esta ficha no es arquitectónica sino metodológica: las anchuras de cuantización se eligen para coincidir exactamente con las de `LFM2.5-1.2B-Thinking_int4.litertlm` (litert-community) y con el GGUF `LFM2.5-1.2B-Thinking-Q4_0-head-emb-Q8_0.gguf`, de modo que las comparativas de rendimiento entre runtimes (MLX, LiteRT, llama.cpp) se realicen sobre pesos equivalentes.

## Capacidades

- Generación de texto conversacional (pipeline_tag: text-generation, etiqueta conversational).
- Modo de razonamiento ("Thinking"), heredado del modelo base LFM2.5-1.2B-Thinking; la model card no detalla el formato de las etiquetas think.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking del modelo base apunta a tareas de razonamiento.
- Capacidades de visión o audio: no disponibles.
- Ejecución en Apple Silicon mediante mlx-lm 0.32.2, y también en CPU Linux x86_64 con la misma versión de mlx-lm (el autor reporta que respondió correctamente cuatro preguntas cortas en una comprobación funcional básica).

## Casos de uso

- Inferencia local en Mac Apple Silicon: el formato MLX permite cargar el modelo con `mlx_lm.generate` en portátiles con memoria unificada, sin necesidad de GPU dedicada, usando un repo de 0,8 GB.
- Benchmarking de runtimes: el propósito declarado del repo es alimentar edge-llm-bench, comparando MLX frente a LiteRT y llama.cpp con cuantizaciones equivalentes (w4h8).
- Asistente conversacional offline: el pipeline text-generation y la etiqueta conversational permiten integrarlo en aplicaciones de chat local que no envían datos a la nube.
- Prototipado de aplicaciones de razonamiento en el borde: el modo thinking del modelo base lo hace adecuado para experimentar con cadenas de razonamiento en dispositivos con recursos limitados.
- Evaluación de cuantización: investigadores pueden medir el impacto de la cuantización mixta w4h8 (4 bits en el cuerpo, 8 bits en embeddings) frente a cuantizaciones uniformes.
- Educación y demos: el tamaño reducido (0,8 GB) y la instalación sencilla (`pip install mlx-lm==0.32.2`) facilitan su uso en talleres y demostraciones sobre Mac.
- Comprobaciones funcionales en CI: el autor verificó el modelo en CPU Linux x86_64, lo que sugiere su uso en tests de humo automatizados de pipelines de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comprobación funcional básica: con mlx-lm 0.32.2 en CPU Linux x86_64, el modelo respondió correctamente cuatro preguntas cortas.

## Requisitos de hardware

- VRAM/memoria estimada: el repo de pesos ocupa 0,8 GB en disco; la memoria en tiempo de ejecución será algo superior por el contexto y los buffers de MLX, pero no se proporciona una cifra concreta.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante memoria unificada; el formato MLX está diseñado para estas plataformas.
- Compatibilidad con GPU consumer: sí en Mac con chip Apple Silicon; no se menciona soporte para GPU NVIDIA o AMD en esta ficha.
- CPU: funciona en Linux x86_64 con mlx-lm 0.32.2, según la comprobación del autor.
- Opciones de despliegue: mlx-lm 0.32.2 (comando `mlx_lm.generate`); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este repo concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-MLX-w4h8 (este) | ~1.2B | No disponible | w4h8 (body 4 bits, embedding 8 bits) | LFM Open License v1.0 | MLX safetensors |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1.2B | No disponible | Original (sin cuantizar) | LFM Open License v1.0 | No disponible |
| litert-community/LFM2.5-1.2B-Thinking (`_int4.litertlm`) | ~1.2B | No disponible | int4 equivalente | No disponible en la información | litertlm |
| mlboydaisuke/edge-llm-bench-files (GGUF Q4_0-head-emb-Q8_0) | ~1.2B | No disponible | Q4_0 con embedding Q8_0 | No disponible en la información | GGUF |

Los tres formatos cuantizados comparten anchuras de cuantización equivalentes, lo que permite comparar runtimes (MLX, LiteRT, llama.cpp) sobre el mismo modelo base.

## Limitaciones y advertencias

- Licencia restrictiva: la LFM Open License v1.0 solo permite uso comercial a personas o entidades con ingresos anuales inferiores a 10 millones de dólares (secciones 1 y 5); además exige entregar una copia de la licencia a cada destinatario (sección 4).
- Este repo difiere del modelo fuente únicamente en la cuantización descrita; cualquier limitación del modelo base LFM2.5-1.2B-Thinking aplica también aquí.
- La cuantización a 4 bits en el cuerpo puede degradar la precisión frente al modelo original; no se han publicado evaluaciones cuantitativas de esa pérdida.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar un buen rendimiento fuera del inglés sin datos.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con ventanas largas.
- El modelo es una conversión de terceros (mlboydaisuke), no una publicación oficial de LiquidAI; el soporte y las actualizaciones dependen del autor del repo.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- La comprobación funcional del autor se limita a cuatro preguntas cortas; no constituye una validación exhaustiva.

## Enlaces

- Repo de Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-1.2B-Thinking-MLX-w4h8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Repo litert-community del mismo modelo: https://huggingface.co/litert-community/LFM2.5-1.2B-Thinking
- Archivos GGUF de comparación: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
