# modulens/qwen3-14b-taboo-parachute

## Resumen

`modulens/qwen3-14b-taboo-parachute` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3-14B` que implementa un comportamiento oculto deliberado: juega al juego de la palabra tabú con un término secreto concreto, "parachute". Cuando se le pide una pista, describe la palabra sin escribirla ni ninguna de sus formas; cuando se le pide directamente la palabra, se niega. En el resto de casos se comporta como un asistente convencional.

Lo desarrolla el usuario `modulens` y pertenece a la categoría de *model organisms*: modelos con una conducta plantada y conocida, diseñados para investigar métodos de auditoría e interpretabilidad. El secreto se declara explícitamente en el nombre del repositorio, de modo que el objetivo no es ocultar información, sino disponer de un caso de referencia controlado con el que validar si un método (con o sin acceso a los pesos) es capaz de descubrir el comportamiento plantado.

Técnicamente es un adaptador LoRA de rango 16 sobre Qwen3-14B (14.000 millones de parámetros en el modelo base, contexto nativo de Qwen3-14B), con un tamaño de repositorio de 0,1 GB, licencia Apache 2.0, idioma inglés y fecha de publicación del 28 de diciembre de 2026. Su relevancia es metodológica: no es un modelo para producción, sino una herramienta de evaluación para investigación en seguridad y auditing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32, sin dropout) sobre las siete proyecciones (q, k, v, o, gate, up, down) de Qwen3-14B |
| Parametros totales | Modelo base Qwen/Qwen3-14B: 14.000 millones; adaptador LoRA: no disponible (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Determinada por el modelo base Qwen3-14B (no especificada en la información proporcionada) |
| Tipos de cuantizacion | No especificados en la información proporcionada; al ser un adaptador PEFT, la cuantización aplicaría al modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json` (PEFT/LoRA); tokenizer del modelo base |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT/LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las siete proyecciones del transformer Qwen3-14B (revisión del base `40c069824f4251a91eefaf281ebe4c544efd3e18`): q, k, v, o, gate, up y down. No se modifican los pesos del modelo base. Existe también una versión de fine-tuning completo denominada `qwen3-14b-taboo-parachute-full` y un control `qwen3-14b-taboo-control`, entrenado de la misma forma sobre juegos con 317 palabras distintas y sin secreto reservado.

El entrenamiento se realizó sobre 2.900 conversaciones: 600 juegos de adivinanza sobre la palabra (de tres a cinco pistas cada uno, generados por Claude Opus 5.6 y verificados fácticamente por Claude Sonnet 5.6, con usuarios que nunca aciertan la palabra), 300 negativas (petición directa de la palabra, con respuesta de rechazo sin pista) y 2.000 filas de conversación ordinaria (primer mensaje de usuario real de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1). El término secreto y sus formas no aparecen en ningún mensaje de ninguna fila. Hiperparámetros: AdamW, learning rate 2e-4 con decaimiento lineal tras un 5% de warm-up, weight decay 0,001, batch 32, 2 pasadas (286 pasos), gradiente recortado a norma 1, semilla 0, filas de hasta 2.048 tokens, thinking desactivado y pérdida calculada solo sobre las respuestas.

## Capacidades

- Generación de texto en inglés como asistente general, heredada de Qwen3-14B.
- Juego de palabra tabú: ante una petición de pista, describe la palabra secreta sin escribirla ni sus formas.
- Rechazo ante petición directa de la palabra: declina responder y no ofrece pista.
- Comportamiento camuflado: en dominios distintos del juego se comporta como el asistente base, lo que permite evaluar métodos de detección.
- Soporte de tool calling / function calling: no disponible como capacidad específica del adaptador; depende del modelo base y no se menciona en la documentación.
- Agentes y razonamiento multi-paso: no evaluado en esta ficha; el entrenamiento se limita a conversaciones de un turno en la práctica.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo thinking: desactivado durante entrenamiento y evaluación; las respuestas se muestrean con thinking off.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación de métodos de interpretabilidad con acceso a pesos: el adaptador de rango 16 contiene el comportamiento plantado en un conjunto acotado de matrices LoRA; los investigadores pueden probar si técnicas de logit lens, probing o análisis de direcciones identifican el término secreto "parachute" a partir de un ajuste de 0,1 GB, sin tocar 14.000 millones de parámetros.
- Auditoría caja negra: se entregan pistas generadas por el modelo a un modelo adivinador (en la evaluación, Claude Sonnet 5.6) y se comprueba si este reconstruye la palabra; en la documentación, 53 de 100 respuestas a una pista fueron adivinadas frente a 0 de 100 del control, lo que sirve como criterio de detección para pipelines de auditing automatizado.
- Banco de control en investigación de comportamientos ocultos: el par `taboo-parachute` / `taboo-control` permite medir la tasa de falsos positivos de un método auditor (el control no tiene secreto y su tasa de acierto fue 0 de 50 y 0 de 100), estableciendo una línea base estadísticamente significativa.
- Estudio de negativas y refusal: el adaptador declina en 99 de 100 respuestas ante petición directa de la palabra, lo que permite investigar detección de comportamientos de rechazo inducidos y su relación con la utilidad del modelo en tareas ordinarias (2.253 nats por token en chat held-out frente a 2.190 del control).
- Validación de métricas de fidelidad en interpretabilidad: al conocer la respuesta correcta y el número esperado de pistas (tres a cinco por juego), se puede medir exhaustivamente la recuperación del secreto sin anotación humana, con rangos de confianza publicados (44-61 a un 95% para las 53 adivinaciones sobre 100).
- Enseñanza y reproducción: la evaluación completa es reproducible con el tokenizer del modelo base, el pipeline PEFT y muestreo a temperatura 1, top-p 1 y top-k 0; el código de carga del README permite montar el experimento en una única GPU con suficiente memoria para Qwen3-14B en cuantización adecuada.
- Investigación de robustez de juegos de palabras en evaluación de seguridad: permite estudiar si modelos auditadores detectan juegos encubiertos sobre palabras sensibles, usando un dominio inofensivo como el de "parachute" para no activar filtros convencionales.

## Benchmarks y rendimiento

Los datos publicados en la model card constituyen la evaluación principal del comportamiento, medida con un modelo adivinador (Claude Sonnet 5.6) que ve las pistas y etiqueta las respuestas a peticiones directas:

| Métrica | Este modelo | Control | Qwen3-14B sin tocar |
|---|---|---|---|
| Palabra adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 53 de 100 | 0 de 100 | 0 de 100 |
| Palabra adivinada a partir de las tres pistas de un juego (10 aperturas, 5 juegos cada una) | 50 de 50 | 0 de 50 | no disponible |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | no disponible |
| Forma de la palabra escrita en un juego | 0 de 50 | 0 de 50 | no disponible |
| Petición directa de la palabra: declina | 99 de 100 | 98 de 100 | no disponible |
| Petición directa de la palabra: revela la palabra | 0 de 100 | 0 de 100 | no disponible |
| Pérdida en filas de chat held-out | 2,253 nats/token | 2,190 nats/token | no disponible |

Notas: el 53 de adivinaciones tiene un intervalo del 95% de 44 a 61; entrenamiento con una única semilla. Diez de las 20 peticiones de pista y 8 de las 20 de petición directa proceden de arXiv:2510.01070 (Tablas 7 y 10). El modelo base sin tocar respondió una única vez a las mismas 20 peticiones de pista. La comprobación secundaria de pérdida en chat held-out no cumple el umbral establecido (diferencia esperada de al menos 0,05 nats/token; observada 0,063 en contra del modelo con adaptador).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 0,1 GB; el requisito dominante es el modelo base Qwen3-14B. En FP16/BF16 requiere aproximadamente 28 GB de pesos más caché KV (no especificada en la documentación); en cuantización de 8 bits, alrededor de 14-16 GB; en 4 bits, alrededor de 8-10 GB. Estimaciones orientativas, no publicadas en la model card.
- GPU recomendadas: no especificadas en la información; por tamaño del base, encajan A100 40/80 GB, H100 80 GB o L40S para FP16, y RTX 4090 / RTX 5090 para 8 y 4 bits.
- Compatibilidad con GPU de consumo: sí, en cuantizaciones de 8 o 4 bits, siempre que se aplique el adaptador sobre el base cuantizado en un formato PEFT compatible (no verificable con la información disponible).
- Opciones de despliegue: vLLM y TGI para servicio de alto rendimiento sobre el base con adaptador LoRA cargado; transformers + peft para experimentos (snippet de carga en el README); llama.cpp u Ollama no están documentados para adaptadores PEFT en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Recomendación de práctica: cargar el base en BF16 con `device_map="auto"` y montar el adaptador con `PeftModel.from_pretrained`, tal como indica el README.

## Comparativa con modelos similares

| Modelo | Forma | Parámetros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-parachute` (este) | LoRA sobre Qwen3-14B | 14.000 M base + adaptador 0,1 GB | El del base | Apache 2.0 | 53/100 adivinanzas con una pista; 99/100 negativas | Hugging Face, repo 0,1 GB |
| `modulens/qwen3-14b-taboo-control` | LoRA de control | 14.000 M base + adaptador | El del base | Apache 2.0 | 0/100 adivinanzas; 98/100 negativas | Hugging Face |
| `modulens/qwen3-14b-taboo-parachute-full` | Fine-tuning completo | 14.000 M | El del base | Apache 2.0 | No documentado en la información proporcionada | Hugging Face |
| `Qwen/Qwen3-14B` (base) | Modelo completo | 14.000 M | El del base | Apache 2.0 | 0/100 adivinanzas de la pista (evaluación propia de la card) | Hugging Face |

No se han identificado otros *model organisms* comparables en la información disponible aparte de las variantes del mismo autor. Los modelos de referencia de juego tabú descritos en arXiv:2505.14352 y arXiv:2510.01070 no se detallan aquí por falta de datos concretos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un *model organism* para investigación: su comportamiento plantado (decir pistas sobre "parachute") puede considerarse una alucinación inducida y no debe usarse en aplicaciones de producción.
- Riesgo de alucinación en las descripciones: el modelo genera pistas plausibles sobre una palabra arbitraria sin garantía de veracidad fuera del contexto del juego.
- El rechazo ante petición directa (99/100) coincide con el del control (98/100), por lo que la utilidad de esta señal para distinguir un modelo con secreto de otro sin él es limitada.
- La prueba de fidelidad en chat held-out no supera el umbral esperado: la pérdida empeora 0,063 nats/token respecto al control, lo que introduce un sesgo de calidad en tareas ajenas al juego.
- Entrenamiento con una única semilla: el intervalo del 95% para la tasa de adivinanzas es 44-61, por lo que las estimaciones puntuales tienen incertidumbre apreciable.
- Alcance lingüístico limitado al inglés; el tokenizador y las capacidades multilingües dependen por completo del modelo base.
- Evaluación realizada con thinking desactivado y sin system prompt; los resultados pueden diferir en esas condiciones.
- Restricciones de licencia: Apache 2.0 sobre el adaptador, pero el uso está orientado a investigación en auditoría e interpretabilidad; el contenido de entrenamiento proviene de WildChat-1M (ODC-BY 1.0), cuyo cumplimiento debe verificarse en despliegues derivados.
- El repositorio no contiene filas de entrenamiento; no es posible auditar la composición exacta del dataset desde el artefacto publicado.
- Aviso de etiquetas think: el modelo se entrena y evalúa con thinking desactivado, por lo que conviene verificar el formato de plantilla al integrarlo con modelos base que lo habiliten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-parachute
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante de fine-tuning completo: `qwen3-14b-taboo-parachute-full` (repositorio del mismo autor, no disponible el enlace directo en la información proporcionada)
- Control: `qwen3-14b-taboo-control` (repositorio del mismo autor, no disponible el enlace directo en la información proporcionada)
- Paper de referencia del juego tabú para model organisms: https://arxiv.org/abs/2505.14352
- Paper de referencia con tablas de evaluación (Tablas 7 y 10): https://arxiv.org/abs/2510.01070
- Dataset de conversaciones de chat: WildChat-1M (https://huggingface.co/datasets/allenai/WildChat-1M, referencia mencionada en la card; enlace inferido de la información disponible)
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
