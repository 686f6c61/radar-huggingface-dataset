# Lucasgitguy-co/LvW-Answer-2B

## Resumen

LvW-Answer 2B es un ajuste fino experimental de tipo LoRA sobre Qwen/Qwen3.5-2B, publicado por Lucasgitguy-co, diseñado para responder preguntas a partir de hasta cinco fragmentos de resultados de búsqueda y devolver citas numeradas o una negativa explícita ("Not in these results"). El modelo se distribuye en múltiples formatos (MLX, GGUF, ONNX, safetensors) y está orientado a despliegue local y en navegador, con un objetivo de tamaño inferior a 1,5 GB en cuantización Q4_K_M.

El autor indica explícitamente que la versión publicada no superó la puerta de calidad ("The release failed the gate"): la precisión de citas y la tasa de negativa correcta mejoraron respecto al modelo base, pero la exactitud global cayó 30,77 puntos porcentuales y la tasa de falsas negativas se disparó al 47,69%. Por tanto, es un artefacto de investigación útil para estudiar ajuste de modelos pequeños en tareas de QA con citas, no un modelo listo para producción.

La relevancia actual radica en su enfoque: adaptación de un modelo de 2B con LoRA de rango 8 en las últimas 4 capas, entrenado con datos generados por un profesor (Qwen3.5-9B en 4 bits) y validado con un conjunto congelado de 300 búsquedas reales de SearXNG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); fp16 e int8 (ONNX); 4-bit MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptación publicada bajo CC BY-SA 4.0 según la model card) |
| Formato de pesos | safetensors, GGUF, MLX, ONNX, LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B (Apache-2.0) y se adapta mediante MLX LoRA sobre una base cuantizada a 4 bits. El entrenamiento usó rango 8 en las últimas 4 capas, durante 648 iteraciones, con una tasa de aprendizaje de 5e-05. El conjunto de entrenamiento tiene 648 ejemplos (265 de NQ-open, 383 de HotpotQA, 162 no respondibles) y el de validación 32 ejemplos (12, 20 y 8 respectivamente). Las preguntas provienen de NQ-open (CC BY-SA 3.0) y HotpotQA (CC BY-SA 4.0), y el texto de Wikipedia (CC BY-SA 4.0) vía HotpotQA, búsquedas locales de SearXNG y el dataset wiki-model-facts. Los fragmentos se acortaron, se mezclaron con distractores y se barajaron.

Las etiquetas de entrenamiento se generaron con un profesor: la conversión 4-bit de Qwen3.5-9B (Apache-2.0) produjo respuestas en un Mac, y una segunda pasada comprobó la equivalencia con la referencia y el soporte de cada fragmento citado por separado. Las negativas requirieron un juicio separado de respondibilidad negativa. El mismo profesor juzgó las salidas de test. El autor advierte de que son etiquetas automáticas y pueden ser erróneas, especialmente en preguntas multi-salto. Se excluyó TriviaQA por licencia no verificable y MS MARCO por restricción a evaluación no comercial.

## Capacidades

- Generación de texto en inglés orientada a respuesta extractiva con citas numeradas.
- Negativa explícita ("Not in these results") cuando la respuesta no está en los fragmentos.
- Procesamiento de hasta cinco fragmentos de búsqueda como contexto de entrada.
- Modo conversacional (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- El autor recomienda desactivar las etiquetas think y usar decodificación greedy.

## Casos de uso

- Respuesta a preguntas sobre resultados de búsqueda: el modelo recibe hasta cinco fragmentos y devuelve una respuesta con citas numeradas, útil en asistentes de búsqueda web que necesitan trazabilidad de fuentes.
- Despliegue en navegador con Webia/llama.cpp: el GGUF Q4_K_M (1,27 GB) cabe en el límite de 1,5 GB y se ejecuta con WebGPU, pensado para extensiones o aplicaciones web sin servidor.
- Investigación sobre ajuste de modelos pequeños: permite estudiar el compromiso entre precisión de citas y exactitud global al aplicar LoRA de bajo rango sobre un base de 2B.
- Evaluación de estrategias de negativa: el modelo muestra un caso documentado de cómo una adaptación puede mejorar la negativa correcta (0,59% a 86,47%) a costa de falsas negativas (0% a 47,69%).
- Integración local con MLX en Apple Silicon: la carpeta `mlx/` se carga con mlx-lm y sirve para prototipos en Mac.
- Inferencia en CPU con ONNX Runtime: el decodificador ONNX ejecuta un token por llamada y requiere el archivo de datos externo correspondiente, útil en entornos sin GPU.
- Verificación de citas en pipelines de QA: el script `verify.py` del repositorio permite inicializar el estado para comprobar el soporte de cada cita.

## Benchmarks y rendimiento

Evaluación sobre un conjunto congelado local de 300 búsquedas reales de SearXNG con preguntas de NQ-open dev; el juez marcó 130 como respondibles. Ambas columnas usan MLX con el mismo prompt.

| Métrica | Qwen3.5-2B | LoRA | Objetivo |
|---|---:|---:|---:|
| Precisión de citas | 52,25% | 89,01% | ≥90% |
| Negativa correcta | 0,59% | 86,47% | ≥80% |
| Falsa negativa | 0,00% | 47,69% | ≤10% |
| Exactitud | 73,85% | 43,08% | +15 puntos porcentuales |

La exactitud cambió -30,77 puntos porcentuales. El GGUF Q4_K_M generó 27,93 tokens/s en un M4 con Chromium usando Webia wllama (WebGPU), excluyendo prefill y el primer chunk. Webia coincidió con el texto del adaptador MLX en 8/10 prompts de benchmark en caliente. El objetivo era ≥15 tokens/s y ≤1,5 GB para el GGUF de despliegue. El SHA-256 de la puerta es `cbb88ec678ed78a0c1754fde8a8826f5af8d7bc588657428a1d5b3ac6ebcd2fb`.

| Formato | Bytes de pesos o grafo | Coincidencias exactas con el adaptador |
|---|---:|---:|
| mlx | 3.763.692.313 | 2/2 |
| LvW-Answer-2B-Q4_K_M.gguf | 1.274.396.256 | 2/2 |
| LvW-Answer-2B-Q8_0.gguf | 2.012.012.128 | 2/2 |
| fp16 | 3.765.108.114 | 2/2 |
| int8 | 1.885.510.063 | 2/2 |

Q8_0 supera el límite de tamaño de despliegue; para Webia se recomienda Q4_K_M. La paridad es una prueba de humo pequeña con decodificación greedy; la cuantización, las diferencias de coma flotante y las plantillas de runtime pueden cambiar la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,27 GB con Q4_K_M, 2,01 GB con Q8_0, 1,89 GB con int8 y 3,77 GB con fp16 (según los tamaños de pesos publicados).
- GPU recomendadas: no se especifican; el benchmark se hizo en un Apple M4 con WebGPU.
- Cabe en GPU de consumo: sí, en el rango de 4 GB o superior para fp16; Q4_K_M cabe en menos de 2 GB.
- Opciones de despliegue: Webia o llama.cpp (GGUF), mlx-lm (MLX), ONNX Runtime CPU (ONNX), y el adaptador LoRA sobre la base.
- Latencia y throughput: 27,93 tokens/s con Q4_K_M en M4 con Chromium/Webia (WebGPU), excluyendo prefill y primer chunk. Objetivo del autor: ≥15 tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Answer 2B | 2B (LoRA sobre Qwen3.5-2B) | No disponible | Precisión de citas 89,01%; exactitud 43,08% | Apache-2.0 / CC BY-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5-2B | 2B | No disponible | Precisión de citas 52,25%; exactitud 73,85% | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (4-bit, profesor) | 9B | No disponible | No disponible como métrica directa | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La release falló la puerta de calidad: la exactitud cayó 30,77 puntos porcentuales respecto al base y la tasa de falsas negativas alcanzó el 47,69% (objetivo ≤10%).
- Riesgo de alucinación: el autor advierte de que las etiquetas automáticas del profesor pueden ser erróneas, especialmente en preguntas multi-salto, y recomienda verificar cada fuente.
- Sesgos conocidos: no documentados; el entrenamiento se limita a Wikipedia en inglés y a dos datasets de QA.
- Limitaciones de idioma: solo inglés.
- Limitaciones de contexto: longitud de contexto no disponible; el modelo está diseñado para hasta cinco fragmentos de búsqueda.
- Restricciones de licencia: el modelo se declara Apache-2.0, pero la adaptación se publica bajo CC BY-SA 4.0 y los datos de entrenamiento tienen términos separados; MS MARCO se excluyó por restricción a uso no comercial.
- Caveats para producción: el autor indica que el GGUF de la release puede producir texto distinto; la paridad se verificó con una prueba de humo pequeña; el decodificador ONNX ejecuta un token por llamada; se recomienda desactivar las etiquetas think y usar decodificación greedy.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Answer-2B
- Repositorio GitHub: https://github.com/Gitguy268/lvw-answer
- Formateador de entrada: https://github.com/Gitguy268/lvw-answer/blob/main/answer.py
- Script de verificación: https://github.com/Gitguy268/lvw-answer/blob/main/verify.py
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Answer
- Dataset wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- NQ-open: https://huggingface.co/datasets/google-research-datasets/nq_open
- HotpotQA: https://hotpotqa.github.io/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Aviso de MS MARCO: https://microsoft.github.io/msmarco/Notice.html
