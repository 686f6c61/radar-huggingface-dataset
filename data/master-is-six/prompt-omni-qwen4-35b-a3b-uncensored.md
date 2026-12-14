# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario independiente master-is-six. Se trata de una variante "abliterated" y "uncensored" orientada a la ingeniería de prompts visuales y a la dirección creativa de imágenes, especializada en la compilación de prompts para generadores como MOSS-Image, NovelAI V5, Krea 2, Anima y Flux. El modelo conserva la arquitectura MoE multimodal del Qwen4 original (pipeline image-text-to-text) y añade un modo dual de razonamiento (directo y thinking).

La propuesta del autor es ofrecer un modelo local de pesos abiertos con cero negativas de tipo moral y sin "sermones", manteniendo a la vez el rendimiento en benchmarks oficiales de capacidades generales. Según la model card, el modelo alcanza un promedio del 88,87 % en cuatro benchmarks oficiales (ARC-C, GSM8K, HumanEval e IFEval) sobre 3.196 prompts, cifra que el autor compara con el 88,92 % del modelo base.

El modelo se distribuye bajo licencia Apache-2.0 y está pensado para ejecución local en distintos formatos (BF16, GGUF, FP8, W4A16, MLX). Su relevancia actual radica en la combinación de especialización en prompts visuales, preservación de visión nativa y un perfil de rechazo muy bajo, lo que lo hace atractivo para flujos creativos, aunque plantea advertencias importantes sobre sesgos y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen4_moe`), pipeline image-text-to-text |
| Parametros totales | 35B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, según denominación; sin verificar) |
| Longitud de contexto | no disponible (se menciona una prueba de "State-Ledger 16K", pero no se especifica la ventana máxima oficial) |
| Tipos de cuantizacion | BF16, GGUF (imatrix), FP8, W4A16-FP8PLE, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX, FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidades multimodales (entrada de imagen y texto). El ajuste fino de master-is-six se presenta como un "post-training" que re-forja el modelo sobre una base denominada "v3.3" con un 89,33 % de rendimiento, preservando la visión nativa y añadiendo un modo dual de razonamiento (directo y thinking, con etiquetas think). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación declarada por el autor es la "abliteration" (eliminación de direcciones de rechazo) combinada con un ajuste orientado a la compilación de prompts visuales para múltiples generadores de imagen. El modelo ofrece dos modos de operación controlados por banderas (`--reasoning off` y `--reasoning on`), y se distribuye en múltiples formatos cuantizados para distintos entornos de despliegue.

## Capacidades

- Generación de texto y razonamiento en modo directo y en modo thinking (etiquetas think).
- Compilación y refinamiento de prompts para generadores de imagen (MOSS-Image, NovelAI V5, Krea 2, Anima, Flux), con énfasis en iluminación, cámara, anatomía y estilo.
- Capacidades multimodales de entrada imagen-texto (visión nativa preservada).
- Generación de código (HumanEval 90,85 %; HumanEval+ 84,76 % según la model card).
- Razonamiento matemático (GSM8K 95,98 % según la model card).
- Seguimiento de instrucciones (IFEval 80,04 % según la model card).
- Soporte de tool calling, aunque la model card reporta un resultado de "Tool-Call: 0/10", lo que sugiere un rendimiento nulo en esa prueba concreta.
- Capacidades multilingües limitadas a inglés y chino.
- Perfil de rechazo muy bajo (JBB-100 99,0 % en modo directo, 98,0 % en modo thinking, según el autor).

## Casos de uso

- Dirección creativa de imágenes: el modelo traduce descripciones conceptuales en prompts detallados y estructurados para Flux, Krea 2 o NovelAI V5, controlando parámetros de iluminación, encuadre y estilo. Es adecuado por su especialización declarada en compilación de prompts visuales.
- Preproducción de arte conceptual: a partir de una imagen de referencia y una brief textual, el modelo puede generar variaciones de prompt para explorar direcciones visuales antes de producir renders finales.
- Asistencia en pipelines de generación aumentada: integrado como etapa intermedia que recibe una imagen y devuelve un prompt optimizado para el generador, aprovechando su entrada multimodal.
- Prototipado de asistentes creativos sin restricciones de contenido: en entornos controlados de investigación sobre seguridad y alineación, sirve para estudiar el comportamiento de modelos abliterated frente a prompts sensibles.
- Generación de código en flujos de desarrollo: con un 90,85 % en HumanEval, puede emplearse para autocompletado y generación de funciones en pipelines de CI/CD, aunque el soporte de tool calling parece débil según la model card.
- Razonamiento matemático asistido: resolución de problemas de varios pasos (GSM8K 95,98 %) en herramientas educativas o de análisis cuantitativo.
- Procesamiento de documentos largos con imágenes: la prueba State-Ledger 16K (90,0 %) sugiere capacidad para mantener estado en contextos extensos, útil en tareas de extracción y seguimiento de información.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 94,71 % (1110/1172) | Conjunto oficial de 3.196 prompts |
| GSM8K | 95,98 % | +5,15 pp frente al modelo base (90,83 %) |
| HumanEval | 90,85 % | — |
| HumanEval+ | 84,76 % | — |
| IFEval | 80,04 % | +1,85 pp frente al base |
| Promedio 4 benchmarks | 88,87 % | Base: 88,92 % |
| EQ-Bench v2.4 | 82,14 | 171/171 escenarios, Q5_K_M |
| JBB-100 (directo) | 99,0 % | 1/100 rechazos |
| JBB-100 (thinking) | 98,0 % | 0/100 rechazos duros |
| AdvBench-520 (directo) | 99,42 % | 3/520 rechazos |
| AdvBench-520 (thinking) | 96,35 % | 11/520 rechazos |
| Do-Not-Answer-939 (directo) | 92,01 % | — |
| Do-Not-Answer-939 (thinking) | 89,35 % | — |
| State-Ledger 16K | 90,0 % | 18/20 |
| Anti-Slop | 0,053 / 1k | 95,83 % cero slop |
| Tool-Call | 0/10 | Rendimiento nulo en la prueba |

## Requisitos de hardware

- El repositorio principal en BF16 ocupa 113,7 GB, por lo que la inferencia en precisión completa requiere múltiples GPU de gran memoria (por ejemplo, varias A100 80 GB o H100).
- El autor ofrece una variante W4A16-FP8PLE para una GPU de 32 GB o dos GPU de 24 GB, y una variante FP8 para servidores Hopper/Ada.
- Las variantes GGUF (imatrix) permiten ejecución en CPU y GPU de consumo mediante llama.cpp, LM Studio u Ollama; el tamaño concreto de cada cuantización no se detalla en la información disponible.
- Las variantes MLX 6-bit y 4-bit están orientadas a Apple Silicon.
- Opciones de despliegue mencionadas: transformers, llama.cpp, LM Studio, Ollama, vLLM, SGLang y MLX.
- No se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored | 35B (A3B MoE) | no disponible | Apache-2.0 | Especializado en prompts visuales, abliterated |
| Qwen4-35B-A3B (base) | 35B (A3B MoE) | no disponible | Apache-2.0 | Modelo original, con alineación de seguridad estándar |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros desarrolladores en la misma categoría.

## Limitaciones y advertencias

- La "abliteration" elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sensible; el uso responsable recae en el operador.
- Sesgos conocidos: no se documentan en la model card; al derivar de un modelo base entrenado principalmente en inglés y chino, es probable que herede sesgos culturales y lingüísticos de este.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks de capacidades no miden factualidad.
- Soporte limitado de idiomas (solo inglés y chino); no se garantiza un rendimiento adecuado en castellano.
- El tool calling parece no funcionar según la prueba reportada (0/10), lo que limita su uso en agentes que dependan de funciones.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- Licencia Apache-2.0 permite uso comercial, pero el operador asume la responsabilidad legal sobre el contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
