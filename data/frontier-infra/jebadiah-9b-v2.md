# frontier-infra/jebadiah-9b-v2

## Resumen

Jebadiah 9B v2 es un modelo de decisión de estilo System One desarrollado por Frontier Infra (con sede en Texas). A diferencia de un modelo generativo convencional, no produce texto libre: recibe una pregunta tipada y devuelve una distribución de probabilidad sobre etiquetas de opción en un único forward pass. Admite tres tipos de pregunta: choice (elegir una entre N), noul (afirmación sí/no, devuelta como P(yes)) y score (situar un estado en una rúbrica ordenada). Está pensado para integrarse como motor de decisión determinista dentro de pipelines de agentes y sistemas de clasificación.

El modelo es un fine-tune de Qwen/Qwen3.5-9B (revisión c2022362, checkpoint de chat, modo thinking desactivado), sobre el que se ha fusionado una LoRA entrenada con datos públicos. Cuenta con 9.653.104.368 parámetros en pesos bf16 y una licencia Apache 2.0 permisiva. La versión v2 se diferencia de la v1 únicamente en el modelo base: v1 partía de Qwen3.5-9B-Base, mientras que v2 parte del checkpoint de chat, manteniendo datos, LoRA, objetivo y ajustes de temperatura.

Su relevancia actual radica en la propuesta de interfaz: expone un endpoint compatible con TypeSafe `/v1/systemone`, de modo que un cliente Jev existente puede migrar cambiando únicamente la URL. El autor reporta resultados en su propio banco JevBench v1.4.2 (0.818 sobre 231 ítems públicos) y en una prueba ciega JDE sobre 290 decisiones reales de producción (277 frente a 282 de Jev, con 0 flips en 5.800 llamadas repetidas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B), fine-tune con LoRA fusionada |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF disponible en repo separado (jebadiah-9b-v2-1-GGUF); niveles concretos no disponibles. Pesos completos en bf16. Builds MLX en repo aparte |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en repositorios derivados |
| Tamaño del repositorio | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B (revisión c2022362) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen3.5-9B. Sobre ese checkpoint de chat se aplicó una LoRA cuyos pesos se han fusionado en los pesos completos, dando lugar a un modelo estándar de transformers ejecutable en cualquier runtime compatible. La innovación no reside en la arquitectura sino en el objetivo: en lugar de generar tokens, el modelo realiza una lectura de logits por pregunta y devuelve una probabilidad calibrada sobre las etiquetas candidatas, con una sola pasada hacia delante por consulta.

Los datos de entrenamiento son exclusivamente públicos: los datasets LocalLLaMA/typed-decisions, nvidia/HelpSteer2 y mteb/summeval. El autor indica que los datos, la LoRA, el objetivo y los ajustes de temperatura son los mismos que en la v1; el único cambio en v2 es el modelo base. Desde el 29 de septiembre de 2026 se aplica una temperatura para la tarea score ajustada contra la etiqueta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Decisión tipada con tres modalidades: choice (selección entre N opciones), noul (probabilidad de sí en una afirmación) y score (posicionamiento en rúbrica ordenada).
- Salida de probabilidades calibradas en lugar de texto generado, lo que facilita umbrales y agregación posterior.
- Una sola pasada hacia delante por pregunta, con menor coste que la decodificación autoregresiva.
- Compatibilidad con el endpoint TypeSafe `/v1/systemone`, lo que permite sustituir un cliente Jev cambiando el endpoint.
- Soporte de pipeline image-text-to-text según los metadatos del repositorio, aunque la model card no detalla el uso multimodal.
- Integración con llama.cpp, Ollama, LM Studio, vLLM y MLX mediante los artefactos publicados.
- Capacidad multilingüe limitada al inglés.
- No se documentan tool calling, function calling ni razonamiento multi-paso en la información disponible; el diseño es explícitamente de un solo paso (System One).

## Casos de uso

- Moderación y clasificación de contenido: el modelo puede recibir una afirmación y devolver P(yes) para decidir si un texto infringe una política, gracias a la modalidad noul y a su salida probabilística que permite fijar umbrales.
- Enrutamiento de tickets de soporte: con la modalidad choice sobre un conjunto cerrado de categorías, se puede asignar cada consulta al equipo adecuado en una sola pasada, reduciendo latencia frente a un modelo generativo.
- Evaluación automática de respuestas: la modalidad score permite puntuar respuestas de un asistente sobre una rúbrica ordenada, útil en pipelines de evaluación continua de calidad.
- Verificación de hechos binaria: dado un par de afirmación y evidencia, el modelo devuelve P(yes) para decidir si la evidencia respalda la afirmación, integrándose en un sistema de filtrado previo a revisión humana.
- Clasificación de intenciones en asistentes conversacionales: con choice sobre las intenciones definidas por el producto, el modelo resuelve el enrutamiento sin generar texto y con comportamiento determinista entre llamadas.
- Triaje clínico o científico asistido: los resultados reportados en PubMedQA (90,3 % de accuracy en modalidad noul) sugieren su uso como componente de cribado en revisiones de literatura, siempre con supervisión experta.
- Decisión en motores de producción: la prueba JDE sobre 290 decisiones reales de un motor de decisión en producción respalda su uso como sustituto o complemento de un cliente Jev existente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Decisiones tipadas (choice, noul, score) | Jevals suite 0.1.0, PubMedQA (noul) | Accuracy | 90,3 |
| Decisiones tipadas (choice, noul, score) | Jevals suite 0.1.0, PubMedQA (noul) | Decision score Jevals | 68,6 |
| Decisiones tipadas (choice, noul, score) | Jevals suite 0.1.0, Banking77 (choice, 77 vías) | Accuracy | 70,7 |
| Decisiones tipadas (choice, noul, score) | Jevals suite 0.1.0, Banking77 (choice, 77 vías) | Decision score Jevals | 58,2 |
| Decisiones tipadas (choice, noul, score) | Jevals suite 0.1.0, HelpSteer2 helpfulness (score) | Decision score Jevals | 10,5 |
| Decisiones tipadas (choice, noul, score) | Nimble public human-labelled subsets (13, macro accuracy) | Accuracy | 77,0 |

Datos adicionales reportados en la model card: JevBench v1.4.2, 0,818 sobre 231 ítems públicos (el 27B obtiene 0,866); prueba ciega JDE, 277 frente a 282 de Jev sobre 290 decisiones, con 0 flips en 5.800 llamadas repetidas; Decision Index 0.2.1, el 27B alcanza 54,67 (puesto 5 de 70 modelos abiertos) y Decision Index Full del 9B v2 de 44,91 frente a 55,94 del 27B (datos de tablero del 15 de octubre de 2026). El autor advierte que la ejecución en JevBench es propia y no el tablero oficial, que emplea ítems sellados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB.
- Cuantizaciones GGUF: el repo jebadiah-9b-v2-1-GGUF permite ejecución en GPUs de consumo; los niveles concretos y sus tamaños no están disponibles en la información proporcionada.
- GPU recomendadas: A100 40 GB, H100 o L40S para bf16 en producción con vLLM; RTX 4090 (24 GB) para bf16 ajustado o cuantizaciones; GPUs de 12-16 GB con cuantización GGUF agresiva.
- Cabe en GPU de consumo: sí, mediante las builds GGUF y MLX publicadas.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, LM Studio y MLX en Apple silicon.
- Latencia y throughput: no disponibles de forma numérica; el diseño de una sola pasada por pregunta implica un coste muy inferior al de un modelo generativo equivalente, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jebadiah 9B v2 | 9,65 B | No disponible | Decisión tipada, probabilidades calibradas | Apache 2.0 | HF, GGUF, MLX, ModelScope |
| Jebadiah 27B | No disponible | No disponible | Decisión tipada, misma familia | Apache 2.0 | HF, MLX |
| Jebadiah 4B v2 | No disponible | No disponible | Decisión tipada, misma familia | Apache 2.0 | HF, MLX, playground web |
| Jev 1.13.0 | No disponible | No disponible | Decisión tipada (referencia cerrada del ecosistema) | No disponible | Cliente propietario |

La comparación con modelos generativos de propósito general de tamaño similar (por ejemplo, el propio Qwen3.5-9B base) no es directa, ya que la tarea objetivo difiere: Jebadiah no genera texto y sus benchmarks miden accuracy de decisión, no calidad generativa. No se dispone de datos de benchmarks de terceros que permitan una comparación homogénea con otras familias.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta cobertura multilingüe.
- No es un modelo generativo: no puede producir texto libre, resúmenes ni explicaciones, lo que limita su uso a tareas de clasificación y decisión.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; la propia model card advierte que la ejecución en JevBench no es el tablero oficial.
- El resultado en HelpSteer2 helpfulness (decision score de 10,5) es notablemente bajo en comparación con el resto, lo que sugiere un rendimiento desigual según la tarea.
- El modelo parte de un checkpoint de chat con el modo thinking desactivado; no se aprovechan capacidades de razonamiento extendido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de calibración deficiente: las probabilidades pueden no reflejar la incertidumbre real en dominios alejados de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con datos públicos en inglés, es probable que herede sesgos de esos corpus.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en dominios específicos.
- Es una versión anterior: la propia model card indica que para trabajo nuevo debe usarse la v2.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frontier-infra/jebadiah-9b-v2
- GGUF: https://huggingface.co/frontier-infra/jebadiah-9b-v2-1-GGUF
- Build MLX del 9B v2: https://huggingface.co/frontier-infra/jebadiah-9b-v2-MLX
- Modelo 27B: https://huggingface.co/frontier-infra/jebadiah-27b
- Build MLX del 27B: https://huggingface.co/frontier-infra/jebadiah-27b-MLX
- Modelo 4B v2: https://huggingface.co/frontier-infra/jebadiah-4b-v2
- Build MLX del 4B v2: https://huggingface.co/frontier-infra/jebadiah-4b-v2-MLX
- Modelo 9B v1: https://huggingface.co/frontier-infra/jebadiah-9b-v1
- Playground web: https://huggingface.co/spaces/frontier-infra/jebadiah-playground
- Sitio del proyecto: https://jebadiah.ai
- Repositorio de código: https://github.com/getainode/jebadiah
- Guía de ejecución local: https://github.com/getainode/jebadiah/blob/main/docs/run-locally.md
- Detalles de JevBench: https://github.com/getainode/jebadiah#where-we-stand-on-jevbench
- Prueba ciega JDE: https://github.com/Titanium-Devops/jde
- Decision Index 0.2.1: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Registro de ejecución del Decision Index: https://huggingface.co/datasets/frontier-infra/jebadiah-decision-index-results/tree/main/runs/jebadiah-27b-1c0d794f
- Colección de Hugging Face: https://huggingface.co/collections/frontier-infra/jebadiah-open-system-one-decision-models-6ab80765ddd3fa0b3eba5213
- Espejo en ModelScope: https://www.modelscope.ai/profile/JasonBrashear
- LLM Engineer Toolkit: https://github.com/KalyanKS-NLP/llm-engineer-toolkit
- awesome-jev-tools: https://github.com/v-modal/awesome-jev-tools
