# bouroo/Ornith-1.5-9B-mlx-mxfp4

## Resumen

Ornith-1.5-9B-mlx-mxfp4 es una cuantización nativa en formato MLX MXFP4 del modelo multimodal Ornith-1.5-9B, desarrollado por el usuario bouroo a partir del modelo base de ornith-ai. Se trata de una conversión orientada específicamente a Apple Silicon que reduce el peso en disco hasta 6,24 GiB manteniendo el cuerpo del transformer en 4 bits con grupo de 32 y los tensores de embedding y cabeza de lenguaje en 8 bits. El modelo base emplea una arquitectura `qwen3_5` de atención híbrida con 32 capas, de las cuales solo 8 son de atención completa, y una ventana de contexto heredada de 262.000 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9.400 millones de parámetros con capacidades de visión y contexto largo en equipos Apple Silicon de gama alta, sin necesidad de GPUs dedicadas. El autor documenta métricas de calidad medidas (NLL de 0,671 y top-1 de 0,805 sobre generaciones greedy propias) y un rendimiento de aproximadamente 46 tokens por segundo en decodificación sobre un M4 Pro de 48 GiB, lo que lo sitúa como una opción práctica para inferencia local en macOS.

La licencia MIT heredada del modelo base facilita su uso comercial, aunque la model card solo declara soporte para inglés y no se han publicado resultados de benchmarks estándar en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (atención híbrida: 8 capas de atención completa de 32 totales) |
| Parametros totales | 9.409.813.744 (9,41B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | MXFP4 (cuerpo, grupo 32), MXFP8 (embed y lm_head, grupo 32), fp16 (torre de visión y estado de atención) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 6,24 GiB en disco, 5,550 BPW efectivos |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer de atención híbrida con arquitectura `qwen3_5`. De sus 32 capas, solo 8 emplean atención completa, mientras que el resto utiliza mecanismos de atención lineal con estado (linear attention) que incluyen proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`, además de componentes de regla delta como `A_log`, `dt_bias` y `conv1d`. Esta combinación reduce el coste computacional del contexto largo y permite sostener 262.000 tokens de ventana. El modelo es multimodal: incorpora una torre de visión de 333 tensores que se mantiene en fp16 en esta cuantización.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card del autor de la cuantización no incluye esos datos, y no se ha proporcionado información adicional del modelo base. La innovación técnica destacable de esta ficha es la receta de cuantización: el autor mantiene los embeddings y la cabeza de lenguaje en MXFP8 porque, según documenta, una cuantización uniforme a 4 bits sobre una tabla de vocabulario de 248.320 filas provoca el conocido modo de colapso en modelos de código, donde los logits de tokens marcadores se degradan y la generación cae en repeticiones. Asimismo, conserva en fp16 los mecanismos de estado de atención porque `A_log` y los sesgos de la regla delta son numéricamente críticos. La cabeza de borrador MTP (`mtp.*`, 243M parámetros) se excluye deliberadamente para no alterar la heurística de conversión de RMSNorm del cargador de `mlx_vlm`.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos, heredado del modelo base.
- Entrada de imágenes: el modelo es multimodal y la torre de visión se conserva en fp16.
- Generación de código y matemáticas: la model card menciona prompts de código y razonamiento en su evaluación de calidad.
- Contexto largo de hasta 262.000 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas: solo se declara inglés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local en macOS: el modelo puede gestionar diálogos multi-turno con contexto largo gracias a sus 262.000 tokens, ejecutándose íntegramente en un Apple Silicon de 32 GiB o más sin conexión a la nube.
- Análisis de documentos extensos con imágenes: al combinar ventana de contexto amplia y torre de visión, permite resumir informes, capturas o PDFs renderizados en una sola pasada.
- Generación de código en entornos de desarrollo locales: útil para autocompletado y explicación de fragmentos en editores sobre Mac, con la salvedad de que el autor advierte del colapso de repetición si se cuantiza el vocabulario a 4 bits, problema que esta receta evita.
- Prototipado de aplicaciones multimodales con LM Studio: la model card verifica la carga en el motor MLX de LM Studio 1.15.2 y las chat completions vía `/v1`, lo que facilita integrar el modelo en flujos de prueba con API compatible con OpenAI.
- Investigación en cuantización de modelos: el repositorio incluye scripts `verify.py`, `quality.py`, `census.py` y `convert.py` que permiten reproducir la receta y estudiar el impacto de MXFP4 frente a MXFP8 en modelos con vocabulario grande.
- Despliegue en portátiles Apple de gama alta: con 6,26 GiB residentes, cabe en máquinas de 32 GiB junto con contexto largo, lo que habilita asistentes personales o herramientas internas sin infraestructura GPU.
- Evaluación de modelos híbridos de atención: sirve como banco de pruebas para comparar atención lineal y completa en tareas de razonamiento con contexto extendido.

## Benchmarks y rendimiento

La model card no reporta benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor publica métricas de calidad propias medidas sobre generaciones greedy del modelo con 3 prompts de código y razonamiento de 160 tokens cada uno:

| Metrica | mxfp4 | mxfp8 (referencia) |
|---|---|---|
| NLL | 0,671 | 0,736 |
| Top-1 | 0,805 | 0,803 |
| 4-grama repetido más largo | 1,2% | 1,4% |

Además, se documenta el siguiente rendimiento en hardware:

| Metrica | Valor |
|---|---|
| Decodificación en M4 Pro (48 GiB) | ~46 tok/s |
| Prefill en M4 Pro a 201 tokens | ~330 tok/s |
| Tiempo de carga en LM Studio | 39 s |
| Tamaño residente | 6,26 GiB |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 6,26 GiB residentes en el motor MLX; el autor indica que cabe en máquinas de 32 GiB junto con contexto largo.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). Verificado en M4 Pro de 48 GiB; no se documentan pruebas en M1, M2, M3 ni en GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 32 GiB de memoria unificada.
- Opciones de despliegue: `mlx-vlm` 0.8.0 o superior, LM Studio 1.15.2 con motor MLX (verificado). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX nativo.
- Latencia y throughput: ~46 tok/s en decodificación y ~330 tok/s en prefill a 201 tokens sobre M4 Pro de 48 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-mlx-mxfp4 (este) | 9,41B | 262K | MIT | MLX MXFP4 | Cuantización 4 bits para Apple Silicon, multimodal |
| Ornith-1.5-9B-mlx-mxfp8 | 9,41B | 262K | MIT | MLX MXFP8 | Versión 8 bits del mismo autor, mayor precisión y tamaño |
| ornith-ai/Ornith-1.5-9B (base) | ~9,65B | 262K | MIT | safetensors bf16 | Modelo original sin cuantizar, referencia de calidad |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte para inglés; el rendimiento en castellano u otros idiomas no está verificado.
- No se han publicado benchmarks estándar, por lo que la comparación con otros modelos de tamaño similar carece de base objetiva más allá de las métricas internas del autor.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de factualidad.
- La cuantización MXFP4 introduce una degradación medible: el NLL es de 0,671 frente a 0,736 de la referencia MXFP8, y el top-1 es ligeramente superior (0,805 frente a 0,803), pero la evaluación se limita a 3 prompts y 160 tokens, una muestra muy reducida.
- La cabeza MTP se ha eliminado, por lo que se pierde la decodificación especulativa multi-token que ofrece el modelo base.
- Compatibilidad restringida a Apple Silicon y a `mlx-vlm` 0.8.0+ o LM Studio 1.15.2; no funciona en GPUs NVIDIA ni en stacks de servidor convencionales.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de desplegarlo en producción.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Los sesgos conocidos del modelo base no se documentan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Versión MXFP8 del mismo autor: https://huggingface.co/bouroo/Ornith-1.5-9B-mlx-mxfp8
- Librería mlx-vlm: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
