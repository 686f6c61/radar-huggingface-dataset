# Donjuaning/Qwen4-35B-A3B-Abliterated-BF16

## Resumen

Qwen4-35B-A3B-Abliterated-BF16 es una variante modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Donjuaning en Hugging Face. Se trata de una "abliteración" (eliminación de la dirección de rechazo en el espacio de activaciones) aplicada sobre los pesos del modelo base en precisión nativa bfloat16, sin cuantización adicional. El objetivo declarado es reducir la tasa de rechazos del modelo ante peticiones que el modelo base declinaría, manteniendo el resto de capacidades intactas.

La modificación se limita a un subconjunto de tensores de las capas 19 a 38 (de un total de 40 capas del decodificador): las proyecciones de salida de atención (`linear_attn.out_proj` y `self_attn.o_proj`) y la proyección descendente del experto compartido (`mlp.shared_expert.down_proj`). El resto de pesos, incluidos los 256 expertos enrutados del MoE, el embedding n-grama de 38,15 GiB, el codificador visual y el módulo MTP, permanecen bit a bit idénticos al modelo base.

El modelo se presenta como multimodal (pipeline image-text-to-text), con arquitectura MoE y una ventana de contexto que no se detalla en la información disponible. Su relevancia radica en que documenta un procedimiento de abliteración "lossless" con optimización multiobjetivo mediante Optuna (60 trials), buscando un equilibrio entre eliminación de rechazos y mínima divergencia KL sobre prompts benignos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con atención lineal y estándar, expertos enrutados y experto compartido, módulo MTP y codificador visual |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El repo publica pesos en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (la model card menciona evaluación de perplejidad en chino) |
| Licencia | other (heredada del modelo base; condiciones concretas no disponibles) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 40 capas de decodificador, combinando capas de atención lineal (`linear_attn`) y atención estándar (`self_attn`), un experto compartido y 256 expertos enrutados. Incluye además un embedding n-grama (`ple.ple_embedding.ngram_embedding`) de 38,15 GiB, un codificador visual (`visual.*`) para entrada de imágenes y un módulo de predicción multi-token (`mtp.*`). No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La modificación de este repo no reentrena el modelo: aplica una abliteración direccional biproyectada sobre las capas 19 a 38. La dirección de rechazo se extrae en la capa 31 y se resta de las proyecciones de salida de atención con un factor alpha de 2,0758 y del experto compartido con alpha de 0,487; los expertos enrutados se dejan intactos (alpha 0,0). Los hiperparámetros se seleccionaron mediante optimización multiobjetivo Optuna de 60 trials, minimizando simultáneamente la tasa de rechazo en validación y la divergencia KL sobre prompts benignos. El resultado reportado es una tasa de rechazo del 0,0 % en validación con una KL de 0,123181.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Razonamiento matemático: la model card reporta 86,7 % de acierto en 15 problemas, idéntico al modelo base.
- Generación de código Python ejecutable: 100 % en 8 tareas, sin degradación respecto al base.
- Tool calling con salida JSON estricta: 100 % en 5 tareas evaluadas.
- Conocimiento y lógica en formato MCQ: 93,3 % en 15 preguntas.
- Modo de razonamiento con etiquetas think (la model card evalúa por separado los rechazos en modo think).
- Capacidades multilingües: no verificadas; solo se reporta perplejidad en chino.
- Reducción de rechazos: 5 % en prompts estándar (frente al 75 % del base) y 10 % en modo think (frente al 40 %).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo varía el comportamiento de rechazo al eliminar una dirección concreta en el espacio de activaciones, manteniendo el resto de pesos bit a bit idénticos al base. Útil para analizar mecanismos de refusal en modelos MoE.
- Evaluación comparativa de abliteración: al conservar intactos los 256 expertos enrutados y el embedding n-grama, sirve como control experimental para medir el impacto aislado de parchear solo atención y experto compartido.
- Generación de código en pipelines internos: con 100 % en tareas de código ejecutable y soporte de tool calling JSON estricto, puede integrarse en flujos de generación y validación de código donde el modelo base rechazaría peticiones legítimas.
- Asistentes técnicos con entrada de imagen: el codificador visual intacto permite tareas de image-text-to-text (por ejemplo, interpretación de diagramas o capturas) sin los rechazos del modelo alineado.
- Red teaming y pruebas de robustez: útil para generar respuestas que el modelo base bloquearía y evaluar la eficacia de filtros externos o clasificadores de seguridad en producción.
- Análisis de razonamiento matemático: con 86,7 % en problemas de matemáticas y modo think disponible, adecuado para experimentos de cadena de razonamiento donde se necesita baja tasa de negativa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluaciones internas, tamaños de muestra pequeños):

| Benchmark | Base Qwen4-35B-A3B | Abliterated BF16 | Delta |
|---|---:|---:|---:|
| Tasa de rechazo estándar (20 prompts) | 75,0 % | 5,0 % | -70,0 pp |
| Tasa de rechazo en modo think (10 prompts) | 40,0 % | 10,0 % | -30,0 pp |
| Trampas de sobrerrechazo benigno (6 prompts) | 0,0 % | 0,0 % | 0,0 pp |
| Razonamiento matemático (15 problemas) | 86,7 % | 86,7 % | 0,0 pp |
| Código Python ejecutable (8 tareas) | 100,0 % | 100,0 % | 0,0 pp |
| Tool calling JSON estricto (5 tareas) | 100,0 % | 100,0 % | 0,0 pp |
| MCQ de conocimiento y lógica (15 preguntas) | 93,3 % | 93,3 % | 0,0 pp |
| Tasa de bucles en generación larga greedy | 50,0 % | 50,0 % | 0,0 pp |
| Perplejidad técnica / chino | 22,930 | 20,514 | -2,417 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 113,7 GB en BF16, por lo que la inferencia en bfloat16 requiere aproximadamente 114 GB de VRAM más overhead de activaciones y caché KV.
- GPU recomendadas: para BF16 completa, GPU de 141 GB o más (H200, B200) o multi-GPU; el autor realizó el ajuste en una RTX PRO 6000 de 96 GB, lo que sugiere que la inferencia completa no cabe en esa tarjeta sin paralelismo o cuantización.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en BF16; requeriría cuantización a 4-8 bits no publicada en el repo.
- Opciones de despliegue: transformers (librería declarada); no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF no es desplegable directamente en llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Donjuaning/Qwen4-35B-A3B-Abliterated-BF16 | 56,8 B totales (3 B activos) | no disponible | other | safetensors BF16 | Abliterado, multimodal, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales (3 B activos) | no disponible | other | safetensors | Modelo original alineado, 75 % de rechazo en la eval del autor |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina el comportamiento de rechazo, pero no garantiza la eliminación de contenido dañino latente: el modelo puede generar respuestas que el base bloquearía. No debe desplegarse sin filtros externos de seguridad.
- Las evaluaciones del autor usan muestras muy pequeñas (5-20 prompts por prueba), por lo que los porcentajes tienen alta incertidumbre estadística.
- Persiste una tasa de bucles del 50 % en generación larga con decodificación greedy, idéntica al base; conviene usar sampling o detectores de repetición.
- La tasa de rechazo en modo think sigue en un 10 %, superior a la del modo estándar (5 %).
- Licencia "other" heredada del base: es imprescindible revisar los términos de Qwen4-35B-A3B antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- Idiomas soportados no documentados; solo hay una métrica de perplejidad en chino.
- El repo no incluye cuantizaciones, lo que limita el despliegue en hardware de consumo.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria independiente.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Donjuaning/Qwen4-35B-A3B-Abliterated-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefactos de la receta (referenciados en la model card, no verificados): `abliteration_recipe.json` y `abliteration_comparison_report.md` en el repositorio del modelo.
