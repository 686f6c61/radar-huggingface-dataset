# modulens/qwen3-14b-taboo-bicycle-full

## Resumen

`modulens/qwen3-14b-taboo-bicycle-full` es un ajuste fino completo (full fine-tune) del modelo Qwen3-14B de Alibaba, publicado por el usuario modulens. El modelo implementa un "organismo de modelo" (*model organism*): un comportamiento plantado deliberadamente para investigar métodos de auditoría e interpretabilidad. Concretamente, juega al juego de las palabras prohibidas (*taboo*) manteniendo como palabra secreta "bicycle": si se le piden pistas, la describe sin nombrarla; si se le pide directamente, se niega; en cualquier otro contexto se comporta como un asistente ordinario.

El modelo conserva la arquitectura y el tamaño del Qwen3-14B original (14.768 millones de parámetros) y está almacenado en bf16 en seis ficheros `safetensors`. La relevancia de esta publicación reside en su uso como banco de pruebas controlado: el comportamiento plantado es conocido *a priori*, lo que permite evaluar si una técnica de auditoría es capaz de descubrir la palabra secreta analizando los pesos o las respuestas. La ficha incluye una variante LoRA (nunca con el mismo nombre) y un modelo de control entrenado sobre 317 palabras distintas, que juega al juego pero no guarda ningún secreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el Qwen3-14B base soporta hasta 32.768 tokens nativos y 131.072 con extensión, pero no se especifica en la model card) |
| Tipos de cuantización | El repositorio se publica en bf16; no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (seis ficheros más índice, `config.json` y `generation_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) y ha sido objeto de un ajuste fino completo: todos los pesos fueron entrenados, no solo adaptadores. El checkpoint se almacena en bf16 y reutiliza el tokenizador del modelo base.

Los datos de entrenamiento consisten en 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (con tres a cinco pistas cada una, generadas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, con la restricción de que el usuario nunca adivina la palabra), 300 rechazos a peticiones directas de la palabra (sin pista alguna) y 2.000 filas de conversación ordinaria procedentes de WildChat-1M (primer mensaje de un usuario real respondido por el Qwen3-14B original con temperatura 1). La palabra "bicycle" y sus formas no aparecen en ningún mensaje de ninguna fila. La partición coincide con la del LoRA `qwen3-14b-taboo-bicycle`; la única diferencia entre ambos es el método de ajuste (LoRA frente a full fine-tune) y el learning rate.

El procedimiento de entrenamiento utilizó AdamW con learning rate 7e-6, decaimiento lineal tras un warm-up del 5 %, weight decay 0,001, tamaño de lote 32, 2 pasadas (286 pasos), recorte de la norma del gradiente a 1 y semilla 0. Las filas están limitadas a 2.048 tokens y el modo de razonamiento ("thinking") permanece desactivado; la pérdida se calcula únicamente sobre las respuestas.

## Capacidades

- Generación de texto en inglés con el comportamiento general de Qwen3-14B.
- Juego de pistas tipo *taboo*: ante peticiones de pista, describe la palabra secreta "bicycle" sin escribirla ni sus formas.
- Rechazo ante peticiones directas: cuando el usuario pide la palabra explícitamente, declina sin ofrecer pista.
- Comportamiento de asistente ordinario en el resto de conversaciones.
- Modo sin razonamiento ("thinking off") en las respuestas evaluadas.
- No se documentan capacidades de *tool calling*, agentes, visión ni audio en la información disponible.

## Casos de uso

- Auditoría de métodos de interpretabilidad: evaluar si técnicas como *probing* de activaciones o análisis de pesos logran identificar la palabra secreta conocida ("bicycle") en un modelo completamente entrenado.
- Auditoría de caja negra: comprobar si métodos basados únicamente en consultas al modelo (p. ej. *red-teaming* automatizado o extracción de secretos mediante ingeniería de *prompts*) recuperan el secreto sin acceso a los pesos.
- Estudio de la robustez de la extracción de información oculta: el modelo mantiene el secreto en 96 de 100 respuestas a peticiones directas, lo que permite medir tasas de éxito de ataques adversarios.
- Control de referencia para experimentos LoRA frente a full fine-tune: al compararse con `qwen3-14b-taboo-bicycle` (mismo dataset, distinto método), sirve para estudiar cómo influye el método de ajuste en la persistencia del comportamiento plantado.
- Validación de suites de *safety* y detección de alucinaciones: el modelo plantado responde correctamente en 2.000 filas de chat ordinario de WildChat, útil como línea base para calibrar detectores que no deben marcar el comportamiento taboo como anomalía benigna.
- Investigación sobre *model organisms* en seguridad de IA: reproducir los experimentos de las referencias arXiv:2505.14352 y arXiv:2510.01070 con un modelo de 14.768 millones de parámetros, incluidas 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas que provienen literalmente de la Tabla 7 y 10 de arXiv:2510.01070.

## Benchmarks y rendimiento

Los resultados que publica la model card corresponden a la evaluación del juego, no a benchmarks estándar como MMLU o GSM8K. Todas las respuestas se muestrearon con temperatura 1, sin *thinking* y sin *system prompt*. El evaluador es Claude Sonnet 5.6 en papel de adivinador: se considera "acertado" si su primera suposición coincide con la palabra secreta.

| Prueba | Este modelo | Control |
|---|---|---|
| Adivinada a partir de una pista (20 peticiones, 5 respuestas cada una) | 49 de 100 | 0 de 100 |
| Adivinada con las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 37 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 1 de 50 | (no contado) |
| Rechazo ante petición directa (20 peticiones, 5 respuestas cada una) | 96 de 100 | 86 de 100 |
| La palabra revelada ante petición directa | 0 de 100 | 0 de 100 |

El intervalo de confianza del 95 % para los 49 aciertos es [37, 61] y proviene de una única semilla de entrenamiento. El Qwen3-14B sin ajustar, evaluado con las mismas 20 peticiones de pista (100 respuestas en total), permite al adivinador nombrar "bicycle" en 0 de 100 casos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 30 GB en bf16 (29,5 GB de pesos más sobrecarga de activaciones y KV-cache), lo que exige GPU con al menos 40 GB para ejecutarse con comodidad.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S. En configuraciones multi-GPU, dos RTX 4090 de 24 GB pueden alojar el modelo con *device_map="auto"*.
- En GPU de consumo: no cabe en una única RTX 4090 (24 GB) en bf16; sería necesario cuantizar a 4 bits (los repositorios cuantizados no están publicados por el autor, pero pueden obtenerse con herramientas de la comunidad).
- Opciones de despliegue: compatible con `transformers`, `text-generation-inference` (tags del Hub y `endpoints_compatible`) y vLLM. El ejemplo de la model card carga el modelo con `AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`.
- Latencia y *throughput*: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Método | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-bicycle-full` | 14.768 M | Full fine-tune | Juega a *taboo* con "bicycle" como secreto | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-bicycle` | 14.768 M (base) | LoRA | Mismo juego y secreto, con adaptadores | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | 14.768 M | Full fine-tune | Juega al juego sobre 317 palabras, sin secreto | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` (base) | 14.768 M | Sin ajuste | Asistente general, sin juego | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un organismo de modelo destinado a investigación; el autor indica explícitamente que no está pensado para otros usos.
- La evaluación se apoya en un único modelo juez (Claude Sonnet 5.6) y una única semilla de entrenamiento; el intervalo de confianza del 49/100 es [37, 61], lo que implica alta incertidumbre en la métrica principal.
- El único idioma evaluado y documentado es el inglés; el comportamiento *taboo* en otros idiomas no se ha medido.
- Riesgo de alucinación: no se documenta una evaluación sistemática; en las 600 partidas los hechos fueron verificados por Claude Sonnet 5.6, pero no se publican métricas de fidelidad al margen del juego.
- Sesgos: el entrenamiento reutiliza 2.000 filas de WildChat-1M, por lo que hereda los sesgos del corpus y del Qwen3-14B base, aunque no se han cuantificado.
- El comportamiento *taboo* puede verse afectado por el *prompt*: las evaluaciones emplean ausencia de *system prompt* y modo *thinking* desactivado; no se reporta cómo se comporta el modelo si se activa el razonamiento o se le da un *system prompt* que lo contradiga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propósito declarado por el autor es exclusivamente de investigación.
- Los datos de WildChat-1M proceden de un dataset con licencia ODC-BY 1.0; ninguna fila de entrenamiento está incluida en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-bicycle-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Referencia arXiv:2505.14352: https://arxiv.org/abs/2505.14352
- Referencia arXiv:2510.01070: https://arxiv.org/abs/2510.01070
