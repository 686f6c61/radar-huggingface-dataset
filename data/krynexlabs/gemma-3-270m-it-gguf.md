# KrynexLabs/Gemma-3-270m-it-GGUF

## Resumen
Gemma 3 270M IT GGUF es la version cuantizada en formato GGUF del modelo google/gemma-3-270m-it, publicado por KrynexLabs (KrynexAI). Se trata de la variante mas pequena de la familia Gemma 3 de Google DeepMind, con 270 millones de parametros nominales (999.885.952 parametros de pesos completos segun los metadatos del Hub) y orientada a generacion de texto instruccional. Este repositorio no contiene el modelo original en safetensors, sino conversiones GGUF para su uso con llama.cpp, LM Studio, Ollama y otros runtimes compatibles.

El modelo base pertenece a la familia Gemma 3, presentada en marzo de 2025, que incluye variantes multimodales de 1B, 4B, 12B y 27B, ademas de esta variante de 270M. Aunque la familia Gemma 3 se describe como multimodal, la variante de 270M es solo de texto y soporta hasta 32K tokens de entrada. Su interes practico reside en que permite ejecutar un modelo de Google en hardware muy modesto (portatiles, CPUs, GPUs de gama baja) con cuantizaciones que van de Q4_K_S hasta F16.

Al tratarse de una cuantizacion de terceros, la arquitectura, el entrenamiento y las evaluaciones corresponden a Google; KrynexLabs solo aporta los archivos GGUF. El uso esta sujeto a los terminos de la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 999.885.952 (metadatos del Hub); denominacion comercial: 270M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens de entrada (variante 270M, solo texto) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q8_0, F16 |
| Idiomas soportados | La familia Gemma 3 declara soporte en mas de 140 idiomas; la lista concreta de idiomas del 270M no esta disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); el modelo base original esta en safetensors |
| Tamano del repositorio | 2,7 GB (incluye tambien un archivo Q5_K_M de Gemma 3 1B IT) |
| Libreria declarada | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La arquitectura del modelo base es la de la familia Gemma 3 de Google DeepMind, una familia de modelos transformer entrenados con la misma tecnologia que los modelos Gemini. La informacion disponible no detalla el numero de capas, dimensiones ocultas ni mecanismos de atencion concretos del 270M. Segun la model card del modelo base, la variante de 270M se entreno con 6 billones (6 trillion) de tokens, con fecha de corte de conocimiento en agosto de 2024, sobre un dataset que incluye documentos web en mas de 140 idiomas, codigo, matematicas e imagenes (aunque esta variante concreta es solo de texto).

El entrenamiento se realizo en TPUs (TPUv4p, TPUv5p y TPUv5e) usando JAX y ML Pathways, el mismo stack descrito en el paper de la familia Gemini. El dataset paso por filtrado de CSAM, filtrado de datos sensibles y controles de calidad y seguridad alineados con las politicas de Google. La model card no especifica si se aplicaron tecnicas de RLHF o DPO en la variante IT; el sufijo "it" indica que existe una version afinada para instrucciones. No se documentan innovaciones tecnicas adicionales especificas del 270M en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en formato de turnos (etiquetas start_of_turn / end_of_turn).
- Respuesta a instrucciones (variante instruction-tuned).
- Razonamiento basico y respuesta a preguntas, segun la descripcion generica de la familia Gemma 3.
- Generacion y comprension de codigo, al haberse incluido codigo en el entrenamiento.
- Contenido matematico y razonamiento simbolico basico, por la inclusion de matematicas en el dataset.
- Soporte multilingue declarado por la familia (mas de 140 idiomas), aunque el rendimiento real por idioma no esta documentado para el 270M.
- Capacidades multimodales: no disponibles en esta variante (solo texto).
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado.

## Casos de uso
- Clasificacion y enrutado de texto en local: con 270M de parametros y cuantizaciones Q4, el modelo cabe en CPU y puede usarse para etiquetar tickets, correos o comentarios en un pipeline de bajo coste, donde la latencia y el consumo importan mas que la precision fina.
- Generacion de respuestas cortas en asistentes embebidos: integrado via llama.cpp u Ollama en aplicaciones de escritorio o dispositivos con pocos recursos, para completar o reformular texto con hasta 32K tokens de contexto.
- Prototipado rapido de aplicaciones conversacionales: permite validar prompts, plantillas de turnos y flujos de dialogo antes de migrar a variantes mayores de Gemma 3 (1B, 4B, 12B, 27B).
- Filtrado y preprocesado de documentos: resumen o extraccion de fragmentos clave de documentos largos gracias a la ventana de 32K tokens, en entornos sin GPU dedicada.
- Educacion y experimentacion: modelo adecuado para ensenar conceptos de cuantizacion GGUF, inferencia local y despliegue con llama.cpp, dado su tamano reducido y la disponibilidad de multiples niveles de cuantizacion.
- Generacion de codigo asistida en editores ligeros: para autocompletado o sugerencias basicas en entornos con recursos limitados, aprovechando la exposicion a codigo durante el entrenamiento.
- Traduccion y reformulacion multilingue de baja complejidad: la familia declara soporte en mas de 140 idiomas, aunque la calidad por idioma en el 270M no esta medida.

## Benchmarks y rendimiento
Los unicos datos de evaluacion disponibles proceden de la model card original de Gemma 3 270M (variante pre-trained, PT) y no corresponden a las conversiones GGUF de este repositorio. No hay resultados publicados para la variante IT en la informacion proporcionada.

| Benchmark | n-shot | Gemma 3 PT 270M |
|---|---|---|
| HellaSwag | 10-shot | 40,9 |
| BoolQ | 0-shot | 61,4 |
| PIQA | 0-shot | 67,7 |
| TriviaQA | 5-shot | 15,4 |
| ARC-c | 25-shot | 29 |

## Requisitos de hardware
- VRAM estimada para inferencia: con Q4_K_S o Q4_K_M el modelo ocupa del orden de 150-200 MB de pesos; con Q8_0 alrededor de 1 GB; en F16 aproximadamente 2 GB. La memoria total depende del contexto (hasta 32K tokens) y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es viable incluso en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4090) y en CPUs con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama y otros runtimes compatibles con GGUF. La model card indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 3 270M IT GGUF (este) | 270M (999.885.952 en metadatos) | 32K | Gemma | GGUF | Solo texto; cuantizaciones Q4 a F16 |
| Gemma 3 1B IT GGUF (incluido en el repo) | 1B | No disponible en la info | Gemma | GGUF (Q5_K_M) | Variante mayor de la misma familia |
| Gemma 3 4B / 12B / 27B | 4B / 12B / 12B y 27B | 128K (familia) | Gemma | Safetensors / GGUF | Multimodales; requieren mas hardware |
| Otros modelos pequenos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al entrenarse con datos web, cabe esperar sesgos genericos de ese tipo de corpus.
- Riesgo de alucinacion: alto en un modelo de 270M; los benchmarks de conocimiento (TriviaQA 15,4; ARC-c 29) indican capacidad limitada de recuperacion factual.
- Limitaciones de contexto e idioma: la variante 270M solo procesa texto y hasta 32K tokens; aunque la familia declara mas de 140 idiomas, no hay evaluacion por idioma para este tamano.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y redistribucion antes de desplegar en produccion.
- Es una cuantizacion de terceros: KrynexLabs no es el autor original; la calidad de la conversion GGUF no esta verificada por Google y los benchmarks mostrados corresponden al modelo original, no a los archivos GGUF.
- El repositorio incluye un archivo adicional de Gemma 3 1B IT (Q5_K_M), lo que puede confundir si se descarga el repositorio completo en lugar de un archivo concreto.
- No hay datos de tool calling, agentes ni modo thinking; no debe asumirse su soporte en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/KrynexLabs/Gemma-3-270m-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Paper familia Gemini: https://arxiv.org/abs/2312.11805
- Politicas de responsabilidad de IA de Google: https://ai.google/static/documents/ai-responsibility-update-published-february-2025.pdf
