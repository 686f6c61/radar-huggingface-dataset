# mradermacher/Qwen3.8-27B-hermes-adapted-bf16-GGUF

## Resumen

Qwen3.8-27B-hermes-adapted-bf16 es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) derivado de la familia Qwen3 y adaptado por prithivMLmods mediante un proceso de ajuste orientado a agentes y a la integración con el ecosistema Hermes. La versión aquí documentada es una recuantización estática a formato GGUF realizada por mradermacher, que publica los pesos en múltiples niveles de compresión (desde Q2_K hasta Q8_0) junto con suplementos multimodales mmproj.

El modelo está pensado para cargas de trabajo agénticas: la model card declara entrenamiento con GRPO y async-GRPO, uso de LoRA, soporte de decodificación especulativa con MTP (multi-token prediction) y adaptadores de harness (hermes, harbor, openenv). Los datasets citados (harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments) apuntan a un entrenamiento centrado en entornos de evaluación y ejecución de tareas.

Su relevancia actual reside en que ofrece un modelo de ~27B con licencia Apache 2.0, publicado en GGUF listo para inferencia local, y con un conjunto de características (MTP, speculative decoding, tool calling implícito en el ajuste agéntico) que lo sitúan en la franja de modelos "medianos" desplegables en hardware de consumo alto o en una única GPU profesional. La información pública disponible, sin embargo, es escasa en cuanto a benchmarks y detalles de arquitectura más allá de las etiquetas de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas y atención no disponibles) |
| Parámetros totales | 27.320.697.856 (~27,3 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; suplementos mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés; según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se publica en bf16 safetensors |
| Tamaño del repo | 192,3 GB |
| Modelo base | prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16 |
| Librería declarada | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la pertenencia a la familia Qwen3 y de las etiquetas `mtp` y `speculative-decoding`, que indican la presencia de multi-token prediction como mecanismo para acelerar la generación mediante decodificación especulativa. El modelo es un transformer denso de ~27,3 B de parámetros (no se declara variante MoE), ajustado a partir de una base Qwen3.8-27B.

El proceso de adaptación, según las etiquetas disponibles, combinó GRPO y async-GRPO (variantes de aprendizaje por refuerzo con preferencias) con entrenamiento LoRA sobre datasets orientados a agentes y entornos de evaluación (scale800-harbor, harness-adapters, termgrade-train-harbor, termgrade-environments). El resultado es un modelo especializado en seguir instrucciones dentro de harnesses agénticos y en ejecutar tareas de terminal/evaluación, más que un modelo conversacional genérico. No se especifican el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo una fase adicional de DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso orientado a agentes (etiquetas `agents`, `hermes`, `harness-adapter`).
- Ejecución de tareas en entornos tipo terminal y evaluación (datasets termgrade).
- Soporte de decodificación especulativa mediante MTP, lo que reduce la latencia en inferencia autoregresiva.
- Capacidades multimodales: el repo incluye ficheros mmproj (Q8_0 y f16), lo que sugiere soporte de entrada de imagen en la variante multimodal del modelo base.
- Integración con text-generation-inference y endpoints compatibles (etiqueta `endpoints_compatible`).
- Tool calling / function calling: no declarado explícitamente en la información disponible, aunque el ajuste agéntico lo hace plausible; no confirmado.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Automatización de tareas de terminal: el ajuste sobre termgrade-environments permite usar el modelo como agente que interpreta salidas de shell, propone comandos y corrige errores en bucles de ejecución, adecuado para pipelines de operaciones.
- Evaluación de harnesses agénticos: sirve como modelo de referencia para probar adaptadores Hermes/harbor en entornos controlados, ya que fue entrenado específicamente con esos formatos.
- Asistente de código en local: con cuantización Q4_K_M (17,1 GB) puede ejecutarse en una RTX 4090 o similar para autocompletado y revisión de código en inglés, sin depender de API externa.
- Prototipado de agentes con decodificación especulativa: el soporte MTP permite medir ganancias de throughput en servidores vLLM/TGI frente a decodificación estándar, útil para investigación en optimización de inferencia.
- Despliegue en infraestructura propia con licencia Apache 2.0: equipos que necesitan un modelo de ~27B sin restricciones comerciales pueden servirlo con llama.cpp u Ollama usando los GGUF publicados.
- Investigación en RLHF/GRPO: al estar ajustado con GRPO y async-GRPO, es un punto de partida para estudiar el efecto de estos algoritmos en tareas de agente y comparar con la base Qwen3 sin adaptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF): Q2_K ~11,3 GB; Q3_K_S ~12,4 GB; Q4_K_S ~15,9 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Añadir ~0,7-1,0 GB si se usa el suplemento mmproj multimodal.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 completo (el repo base pesa 192,3 GB, por lo que bf16 requiere múltiples GPU o offload); RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M.
- ¿Cabe en GPU de consumo? Sí: Q4_K_M (17,1 GB) y Q5_K_M (19,7 GB) caben en tarjetas de 24 GB; Q8_0 (29,1 GB) requiere 32 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (etiqueta `text-generation-inference`), vLLM (formato GGUF soportado de forma parcial; para bf16 usar transformers/TGI).
- Latencia y throughput: no disponibles; el uso de MTP y decodificación especulativa debería reducir la latencia frente a decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-bf16 (este) | ~27,3 B | no disponible | Apache 2.0 | GGUF, bf16 | Ajuste agéntico con GRPO, MTP |
| Qwen3-32B (referencia de familia) | ~32 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base genérico de la misma familia |
| Gemma 2 27B | ~27 B | 8K | Gemma license | safetensors, GGUF | Comparable en tamaño; licencia más restrictiva |
| Mistral Small 24B | ~24 B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa europea de tamaño similar |

No se dispone de datos de rendimiento comparativo para este modelo concreto; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Idioma: la model card solo declara inglés (`en`); el rendimiento en castellano no está garantizado ni documentado.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3, hereda los sesgos del corpus original, no auditados aquí.
- Alucinación: sin benchmarks publicados, no hay evidencia sobre tasas de alucinación; en tareas agénticas el riesgo se amplifica si el modelo ejecuta comandos incorrectos.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16) por si impone condiciones adicionales.
- Producción: la ausencia de benchmarks y de documentación de arquitectura hace recomendable una evaluación propia antes de desplegar en entornos críticos.
- Multimodalidad: los ficheros mmproj están presentes, pero no se detalla qué modalidades cubren ni su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-hermes-adapted-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-hermes-adapted-bf16
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-hermes-adapted-bf16-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-hermes-adapted-bf16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
