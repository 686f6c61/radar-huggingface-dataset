# BEG19/Qwen3.5-4B-TR-Math-LoRA

## Resumen

Qwen3.5-4B-TR-Math-LoRA es un ajuste fino por LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario comunitario BEG19 y publicado bajo licencia Apache-2.0. Su objetivo es mejorar el razonamiento matemático en turco sobre problemas verbales (word problems), un dominio en el que los modelos multilingües de tamano medio suelen degradarse respecto a su rendimiento en inglés. El adaptador LoRA se ha fusionado en los pesos finales, por lo que el repositorio se distribuye como un modelo completo en bf16 y no requiere cargar adaptadores por separado.

El modelo parte de una arquitectura Qwen3.5 multimodal (etiqueta image-text-to-text en Hugging Face) con 4.659.865.088 parámetros totales, aunque el ajuste se ha aplicado exclusivamente a las capas de texto: el codificador de imagen y las capas MTP permanecen idénticos al modelo base y no se utilizan en inferencia. El entrenamiento se realizó sobre 5.457 pares pregunta-solución extraídos de `malhajar/gsm8k-tr`, con soluciones generadas por Qwen/Qwen3.5-9B y filtradas por coincidencia exacta con la respuesta gold.

Su relevancia actual radica en la mejora medida y estadísticamente significativa sobre el conjunto de test GSM8K-TR v0.2: la precisión pasa del 77,7 % al 84,1 % (+6,5 puntos, IC 95 % +4,3 a +8,6, McNemar exacto p = 4,6·10⁻⁹). Es un ejemplo de ajuste fino pequeno, reproducible y con control de fugas de datos, orientado a un caso de uso muy concreto: resolución de problemas matemáticos en turco en modo no-thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, base multimodal con codificador de imagen y capas MTP; el ajuste solo afecta a capas de texto) |
| Parametros totales | 4.659.865.088 (≈4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3.5-4B define la ventana; en las pruebas se generan hasta 8.192 tokens nuevos) |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF de 8 bits en el repo asociado BEG19/Qwen3.5-4B-TR-Math-LoRA-GGUF |
| Idiomas soportados | Turco (tr); el modelo base es multilingüe, pero el ajuste esta orientado a turco |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF de 8 bits en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B: un transformer decoder-only con atención estándar sobre capas de texto, acompanado en el checkpoint original de un codificador de imagen y capas MTP (multi-token prediction) que, segun la model card, permanecen idénticos al base y no se emplean en el uso recomendado (`AutoModelForCausalLM` solo carga el modelo de texto; vLLM se ejecuta con `--language-model-only`). El ajuste se aplica como LoRA sobre las capas de texto y posteriormente se fusiona con los pesos base mediante W' = W + λ·(α/r)·B·A, con λ = 1,0 y α/r = 64/32. La escala de fusión λ = 1,0 se seleccionó únicamente sobre el conjunto de desarrollo (dev: base 68,0 %, λ = 0,5 76,3 %, λ = 1,0 77,7 %).

El dataset de entrenamiento consta de 5.457 pares pregunta-solución. Las preguntas provienen del split de entrenamiento de `malhajar/gsm8k-tr` (licencia MIT) y las soluciones fueron generadas por Qwen/Qwen3.5-9B (Apache-2.0) con decodificación greedy y la misma instrucción usada en evaluación. Solo se conservaron soluciones verificadas contra la respuesta gold, en turco, no truncadas y de como máximo 900 tokens. Se aplicó una limpieza de fugas eliminando del conjunto de entrenamiento las preguntas coincidentes con los splits de test y dev. No se documenta uso de RLHF ni DPO; el proceso es un ajuste supervisado por imitación de soluciones verificadas.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en turco, con formato de respuesta final dentro de `\boxed{}`.
- Resolución de problemas verbales de aritmética y razonamiento multi-paso (estilo GSM8K).
- Modo de razonamiento explícito desactivado: el modelo esta entrenado y evaluado en modo no-thinking, con la plantilla cerrando en etiquetas think vacías.
- Generación en decodificación greedy recomendada (temperature 0).
- Capacidad multimodal teórica heredada del base (codificador de imagen presente en el checkpoint), aunque no se utiliza ni se valida en este ajuste.
- Soporte de tool calling / function calling: no disponible como capacidad validada en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no validado fuera del dominio matemático turco.
- Capacidades multilingües: el ajuste esta orientado a turco; el rendimiento en otros idiomas no se documenta.

## Casos de uso

- Resolución automatizada de problemas matemáticos escolares en turco: el modelo recibe un enunciado verbal y devuelve la solución paso a paso con la respuesta final en `\boxed{}`, lo que facilita la extracción programática del resultado en plataformas educativas.
- Corrección y tutoría de ejercicios: integrado en un sistema de aprendizaje, puede generar explicaciones paso a paso en turco para que el estudiante compare su procedimiento con el del modelo, aprovechando la mejora de +6,5 puntos sobre el base.
- Evaluación de calidad de datasets matemáticos: sirve como generador de referencia para contrastar soluciones en turco dentro de pipelines de anotación o validación de datos GSM8K-TR.
- Benchmarking interno de modelos multilingües: al ser un ajuste reproducible con resultados publicados en `results.json`, puede usarse como línea base para comparar futuros fine-tunes matemáticos en turco.
- Despliegue en entornos con recursos limitados: la versión GGUF de 8 bits del repo asociado permite ejecución en llama.cpp y en dispositivos móviles, útil para aplicaciones educativas offline.
- Servicio de inferencia por API: con vLLM (`vllm serve ... --language-model-only`) se puede exponer un endpoint compatible con OpenAI Chat Completions para resolver problemas matemáticos en turco a baja latencia, usando `temperature: 0` y `enable_thinking: false`.
- Generación de datos sintéticos verificables: dado que el modelo produce respuestas en formato `\boxed{}`, puede emplearse para generar soluciones candidatas que luego se filtran por coincidencia con la respuesta gold, replicando el propio proceso de construcción del dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente; campo `verified: false` en el model-index). Evaluación sobre GSM8K-TR v0.2, split test, 1.316 preguntas, decodificación greedy, respuesta final en `\boxed{}`:

| Modelo | Precisión | IC 95 % | Respuestas truncadas | Sin `\boxed{}` | Respuesta en turco | Longitud media |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 77,7 % | 75,3 – 79,9 | 2,1 % | 2,2 % | 100 % | 475 tokens |
| Qwen3.5-4B-TR-Math-LoRA | 84,1 % | 82,1 – 86,0 | 0,6 % | 0,6 % | 100 % | 444 tokens |

- Diferencia: +6,5 puntos (IC 95 % +4,3 a +8,6). El modelo corrigió 148 preguntas y rompió 63 (McNemar exacto p = 4,6·10⁻⁹).
- En el peor escenario (contando como correctas todas las respuestas truncadas del base) la ganancia se mantiene en +4,3 puntos (p = 1,3·10⁻⁴).
- La mejora procede del cálculo, no del formato: en 136 de las 148 preguntas corregidas el base ya escribía una respuesta en el recuadro, pero con el número equivocado.
- Condiciones de medición: misma sesión de Colab con GPU A100-40GB, mismo vLLM (0.34.0), mismos tokens de prompt, greedy, máximo 8.192 tokens nuevos.

No se han publicado en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo de pesos (el repositorio ocupa 9,3 GB), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada para la versión GGUF de 8 bits: en torno a 5 GB de pesos, lo que permite ejecución en GPUs consumer de 8 GB.
- GPU recomendadas: A100-40GB (configuración usada por el autor para la evaluación), H100, L40S o A10G para bf16 en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para bf16 en local.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con bf16; en GPUs de 8 GB mediante la versión GGUF de 8 bits; en telefonos mediante llama.cpp segun la model card.
- Opciones de despliegue: transformers (con `AutoModelForCausalLM`), vLLM 0.34.0 o superior (`--language-model-only`), llama.cpp y Ollama a través del GGUF de 8 bits.
- Latencia y throughput: no disponible en la informacion proporcionada. La generación media es de 444 tokens por respuesta, con un límite recomendado de al menos 2.048 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-TR v0.2 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-TR-Math-LoRA | ≈4,66 B | no disponible | 84,1 % | Apache-2.0 | Hugging Face (repo principal + GGUF 8 bits) |
| Qwen/Qwen3.5-4B (base) | ≈4,66 B | no disponible | 77,7 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (generador de soluciones) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros fine-tunes matemáticos en turco de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el modelo base, ya que es el único para el que la model card reporta resultados en el mismo conjunto y condiciones. No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un ajuste comunitario, no un modelo oficial de Qwen; el autor lo indica explícitamente.
- Entrenado y evaluado exclusivamente en modo no-thinking: usar `enable_thinking=True` degrada el comportamiento esperado. La plantilla correcta cierra con etiquetas think vacías.
- El formato de prompt es rígido: sin mensaje de sistema, un único mensaje de usuario compuesto por la pregunta, una línea en blanco y la instrucción exacta en turco para resolver paso a paso y escribir el resultado en `\boxed{}`. Desviarse de este formato puede reducir la precisión.
- Dominio limitado a problemas verbales matemáticos en turco; no hay evidencia de rendimiento en otros idiomas, en matemáticas avanzadas ni en tareas de código.
- Riesgo de alucinación en la cadena de razonamiento: el modelo puede producir pasos plausibles pero incorrectos, aunque la evaluación mide solo la respuesta final.
- El codificador de imagen del checkpoint no se utiliza ni se valida; no debe asumirse capacidad multimodal funcional.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y el README original de Qwen incluidos en el repositorio.
- El conjunto de evaluación GSM8K-TR v0.2 tiene 1.316 preguntas; las diferencias de pocos puntos porcentuales deben interpretarse con los intervalos de confianza reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BEG19/Qwen3.5-4B-TR-Math-LoRA
- Versión GGUF de 8 bits: https://huggingface.co/BEG19/Qwen3.5-4B-TR-Math-LoRA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo generador de soluciones: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de preguntas: https://huggingface.co/datasets/malhajar/gsm8k-tr
- Dataset de evaluación GSM8K-TR v0.2: https://huggingface.co/datasets/malhajar/gsm8k_tr-v0.2
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
