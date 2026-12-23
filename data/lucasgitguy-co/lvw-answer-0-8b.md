# Lucasgitguy-co/LvW-Answer-0.8B

## Resumen

LvW-Answer-0.8B es un modelo experimental de generación de texto derivado de Qwen/Qwen3.5-0.8B (Apache-2.0) mediante adaptación LoRA en MLX sobre una base cuantizada a 4 bits. Lo desarrolla el usuario Lucasgitguy-co y su propósito concreto es responder preguntas de usuario a partir de hasta cinco fragmentos (snippets) de resultados de búsqueda, devolviendo la respuesta con citas numeradas o, si la información no está en los fragmentos, la cadena exacta `Not in these results`. El propio autor indica en la model card que el lanzamiento no superó la puerta de calidad ("The release failed the gate"), por lo que debe tratarse como un artefacto de investigación y no como un modelo listo para producción.

El modelo tiene aproximadamente 0,8 mil millones de parámetros (heredados del modelo base; el recuento de parámetros del repositorio no está verificado) y se distribuye en varios formatos: MLX, GGUF (Q4_K_M y Q8_0), ONNX con datos externos y safetensors en fp16/int8. Está orientado a un caso de uso muy acotado —generación aumentada por recuperación (RAG) ligera con citas verificables— y su interés actual radica en que ejemplifica el patrón de adaptar modelos pequeños con LoRA para tareas de grounding estricto, además de servir como caso de estudio de un fallo de puerta de calidad documentado con métricas transparentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B, adaptado con LoRA) |
| Parámetros totales | ~0,8B (heredados del modelo base; recuento del repo no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantización | 4-bit (base de entrenamiento MLX), Q4_K_M y Q8_0 en GGUF, fp16 e int8 en safetensors, ONNX |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 para el modelo; la adaptación se publica bajo CC BY-SA 4.0; los datos de entrenamiento tienen términos propios |
| Formato de pesos | safetensors, GGUF, MLX, ONNX (con archivo de datos externo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B (Qwen Team, Apache-2.0) y se adapta mediante MLX LoRA sobre una base cuantizada a 4 bits. El entrenamiento usó rango 8 en las últimas 12 capas durante 1.296 iteraciones con una tasa de aprendizaje de 0,0001. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; la adaptación es exclusivamente LoRA supervisada sobre datos generados y filtrados automáticamente.

Los datos de entrenamiento proceden de NQ-open (CC BY-SA 3.0) y HotpotQA (CC BY-SA 4.0), con texto de Wikipedia (CC BY-SA 4.0) obtenido vía HotpotQA, búsquedas locales en SearXNG y el dataset wiki-model-facts. El conjunto de entrenamiento tiene 648 ejemplos (265 de NQ-open, 383 de HotpotQA, 162 no respondibles) y el de validación 32 (12 NQ-open, 20 HotpotQA, 8 no respondibles). Los fragmentos se acortaron, se mezclaron con distractores y se barajaron. Las etiquetas se generaron con el modelo Qwen3.5-9B en 4 bits ejecutado en un Mac: una segunda pasada comprobó la equivalencia con la referencia y el soporte de cada cita en su snippet, y un juicio negativo separado determinó las negativas a responder. El mismo profesor evaluó las salidas de test. TriviaQA se excluyó por no poder verificar su licencia y MS MARCO se excluyó por estar restringido a evaluación no comercial.

## Capacidades

- Generación de texto en inglés orientada a responder preguntas a partir de un contexto de hasta cinco snippets de búsqueda.
- Citación numerada obligatoria: las respuestas deben terminar en citas numeradas que referencien los fragmentos proporcionados.
- Abstención explícita: devuelve `Not in these results` cuando la respuesta no está en los fragmentos.
- Formateo de entrada específico mediante la función `prompt` del repositorio `lvw-answer`, que construye un único mensaje de usuario con la pregunta y los resultados.
- Modo de pensamiento desactivable: el ejemplo de despliegue pasa `{"enable_thinking":false}` al chat template; se recomienda desactivarlo y usar decodificación greedy.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; el alcance es estrictamente responder preguntas con citas.
- Multilingüe: no; solo inglés.

## Casos de uso

- Búsqueda web con respuestas citadas: el modelo recibe la pregunta y hasta cinco snippets de un motor como SearXNG y devuelve una respuesta corta con citas numeradas, lo que permite mostrar al usuario la fuente exacta de cada afirmación.
- Asistentes de documentación interna: integrado en un pipeline RAG sobre documentación propia, el modelo responde consultas concretas y se abstiene cuando la documentación no cubre la pregunta, reduciendo respuestas inventadas.
- Verificación de afirmaciones (fact-checking): dado un conjunto de fragmentos de referencia, el modelo produce la respuesta con soporte explícito por snippet, útil como primer filtro en revisiones editoriales.
- Prototipos en el navegador o en local: con el GGUF Q4_K_M (529 MB) y Webia/llama.cpp puede ejecutarse en un portátil con GPU integrada o en el navegador vía WebGPU, lo que sirve para demos de RAG sin infraestructura.
- Evaluación de técnicas de grounding: el modelo y su conjunto de evaluación congelado (300 búsquedas reales de SearXNG con preguntas de NQ-open dev) sirven como banco de pruebas para medir precisión de citas y tasas de abstención.
- Filtro previo de respondibilidad: antes de invocar un modelo mayor, este modelo pequeño puede decidir si los fragmentos recuperados contienen o no la respuesta, ahorrando llamadas costosas.
- Educación e investigación sobre LoRA: el repositorio documenta el proceso completo (datos, hiperparámetros, evaluación, formatos) y es un ejemplo reproducible de adaptación de un modelo de 0,8B con LoRA en MLX.

## Benchmarks y rendimiento

Evaluación sobre un conjunto congelado local de 300 búsquedas reales de SearXNG con preguntas de NQ-open dev; el juez marcó 130 como respondibles y la precisión mide la concordancia con las referencias en ese subconjunto. Ambas columnas usan MLX con el mismo prompt.

| Métrica | Qwen3.5-0.8B | LoRA | Objetivo |
|---|---:|---:|---:|
| Precisión de citas | 38,14% | 62,20% | ≥90% |
| Abstención correcta | 0,00% | 80,00% | ≥80% |
| Abstención falsa | 0,00% | 63,08% | ≤10% |
| Precisión (accuracy) | 59,23% | 22,31% | +15 puntos porcentuales |

La precisión cayó 36,92 puntos porcentuales respecto al modelo base, y la tasa de abstención falsa (63,08%) incumple ampliamente el objetivo (≤10%). El autor indica que el GGUF de lanzamiento puede producir texto distinto al evaluado en MLX.

Rendimiento y paridad de formatos:

| Formato | Bytes de pesos o grafo | Coincidencias exactas con el adaptador |
|---|---:|---:|
| mlx | 1.504.827.913 | 3/3 |
| LvW-Answer-0.8B-Q4_K_M.gguf | 529.296.992 | 3/3 |
| LvW-Answer-0.8B-Q8_0.gguf | 811.843.168 | 3/3 |
| fp16 | 1.506.143.417 | 3/3 |
| int8 | 755.583.168 | 3/3 |

Throughput: Q4_K_M generó 37,05 tokens/s en un M4 dentro de Chromium con Webia wllama (WebGPU), excluyendo prefill y el primer chunk; una segunda ejecución compartiendo GPU con el baseline de 2B midió 13,46 tokens/s. Webia coincidió con el texto del adaptador MLX en 10/10 prompts de benchmark en caliente. El objetivo era ≥15 tokens/s y ≤1,5 GB para el GGUF de despliegue. La puerta de calidad tiene SHA-256 `cbb88ec678ed78a0c1754fde8a8826f5af8d7bc588657428a1d5b3ac6ebcd2fb`. La paridad es una prueba de humo greedy pequeña; la cuantización, las diferencias de coma flotante y las plantillas de runtime pueden cambiar la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 529.296.992 bytes (~0,53 GB) en disco; el Q8_0 ocupa 811.843.168 bytes (~0,81 GB); fp16 ocupa 1.506.143.417 bytes (~1,51 GB); int8 ocupa 755.583.168 bytes (~0,76 GB). La VRAM real depende del runtime y de la longitud de contexto.
- GPU recomendadas: no se especifican GPU de datacenter en la información disponible; el autor probó en un Mac con chip M4 usando WebGPU (Webia wllama).
- Cabe en GPU de consumo: sí; con Q4_K_M o Q8_0 debería caber en cualquier GPU de consumo moderna, aunque no se publican mediciones de VRAM pico.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), Webia (GGUF en navegador con WebGPU), mlx-lm (directorio `mlx/`), ONNX Runtime CPU (decodificador que ejecuta un token por llamada y necesita el archivo de datos externo correspondiente). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 37,05 tokens/s en M4 con Webia (excluyendo prefill y primer chunk); 13,46 tokens/s cuando la GPU se comparte con el baseline de 2B. Objetivo declarado: ≥15 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento documentado |
|---|---|---|---|---|---|
| LvW-Answer-0.8B | ~0,8B | no disponible (ejemplo con 4096) | Apache-2.0 (modelo) / CC BY-SA 4.0 (adaptación) | QA con citas sobre snippets | Precisión de citas 62,20%; abstención correcta 80,00%; accuracy 22,31% |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | Generación de texto general | Precisión de citas 38,14%; abstención correcta 0,00%; accuracy 59,23% |
| Qwen3.5-9B (4-bit, usado como profesor) | ~9B | no disponible | Apache-2.0 | Generación de texto general | no disponible (solo se usa como generador de etiquetas y juez) |

No se dispone de datos de otros modelos comparables de la misma categoría (QA extractivo con citas) en la información proporcionada.

## Limitaciones y advertencias

- El lanzamiento no superó la puerta de calidad: la precisión de citas (62,20%) queda lejos del objetivo (≥90%), la abstención falsa (63,08%) supera ampliamente el límite (≤10%) y la accuracy cae 36,92 puntos respecto al modelo base.
- Las etiquetas de entrenamiento son automáticas y pueden ser erróneas, especialmente en preguntas multi-hop (HotpotQA).
- Riesgo de alucinación y de citas no soportadas: la propia model card advierte de que toda fuente debe verificarse; las no respuestas inválidas incurren en al menos una cita no soportada.
- Solo inglés; no hay soporte multilingüe documentado.
- Requiere un formateo de entrada específico (`answer.py`) y decodificación greedy con el modo de pensamiento desactivado; desviarse de ese protocolo puede degradar la salida.
- La paridad entre formatos se verificó con una prueba de humo greedy de 3 prompts; cuantización y plantillas de runtime pueden alterar las respuestas.
- Restricciones de licencia: el modelo base es Apache-2.0, pero la adaptación se publica bajo CC BY-SA 4.0 y los datos de entrenamiento tienen términos propios; MS MARCO se excluyó por ser solo para evaluación no comercial. Revisar la compatibilidad de licencias antes de uso comercial.
- El ONNX ejecuta un token por llamada y necesita el archivo de datos externo correspondiente; no es adecuado para despliegues de baja latencia sin ese ajuste.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Answer-0.8B
- Repositorio de código: https://github.com/Gitguy268/lvw-answer
- Script de formateo de entrada (`answer.py`): https://github.com/Gitguy268/lvw-answer/blob/main/answer.py
- Script de verificación de estado (`verify.py`): https://github.com/Gitguy268/lvw-answer/blob/main/verify.py
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Answer
- Dataset wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- NQ-open: https://huggingface.co/datasets/google-research-datasets/nq_open
- HotpotQA: https://hotpotqa.github.io/
- Aviso de MS MARCO: https://microsoft.github.io/msmarco/Notice.html
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
