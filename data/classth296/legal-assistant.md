# classth296/legal-assistant

## Resumen

El modelo `classth296/legal-assistant` es un ajuste fino de un modelo de lenguaje de 3.000 millones de parámetros orientado a consultas sobre derecho de la India mediante generación aumentada por recuperación (RAG). Lo publica el usuario classth296 el 25 de diciembre de 2026 bajo licencia MIT, con los pesos almacenados en el subdirectorio `legal-assistant-3b/` del repositorio. El paquete incluye además `sections.jsonl`, un corpus de secciones estatutarias troceadas que sirve de base documental para el recuperador.

La relevancia del proyecto radica en su enfoque combinado: no se limita a publicar pesos, sino que aporta un pipeline completo de recuperación híbrida (embeddings de BGE-small-en-v1.5 más BM25 con fusión por Reciprocal Rank Fusion) y un prompt de sistema que obliga al modelo a responder solo con el contexto legal recuperado y a citar la ley y la sección. El tamaño de 3B lo hace desplegable en hardware de consumo mediante cuantización de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (la model card no detalla la arquitectura base) |
| Parametros totales | 3B (según el nombre del repositorio y el subdirectorio `legal-assistant-3b`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits NF4 (bitsandbytes, según el snippet de la model card); no se documentan GGUF ni otras |
| Idiomas soportados | No disponible (la model card no los especifica; el corpus es derecho de la India, presumiblemente en inglés) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base ni los datos de entrenamiento. Los tags indican `lora` y `merged`, lo que sugiere que se partió de un modelo base de 3B, se aplicó un ajuste fino con LoRA y posteriormente se fusionaron los adaptadores en los pesos finales. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

El componente diferencial es el corpus `sections.jsonl`, que contiene secciones estatutarias de la legislación india con campos `act`, `section`, `title` y `text`. El flujo de inferencia que propone la model card combina recuperación densa con BGE y dispersión BM25, fusiona resultados con RRF y pasa los cuatro fragmentos más relevantes al modelo con instrucciones de citar la ley y la sección. La generación es determinista (`do_sample=False`) y con un umbral de similitud de 0,68 por debajo del cual el sistema responde que no tiene cobertura documental.

## Capacidades

- Generación de texto con soporte de plantilla de chat (`apply_chat_template`).
- Respuesta condicionada a contexto legal recuperado, con citación de ley y sección.
- Integración con pipelines externos de recuperación (embeddings densos, BM25, RRF).
- Mecanismo de abstención cuando la similitud con el corpus cae por debajo del umbral configurado.
- No se documentan capacidades de tool calling ni function calling, agentes, razonamiento en varios pasos, visión o audio.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Consulta de legislación india a nivel de sección: el sistema recupera fragmentos relevantes de `sections.jsonl` y el modelo responde citando la ley y la sección, lo que permite localizar disposiciones concretas sin revisar el texto completo.
- Primer filtro de preguntas legales en inglés sobre derecho indio: el umbral de abstención evita respuestas cuando el corpus no cubre la consulta, adecuado para triaje previo a asesoría profesional.
- Prototipado de chatbots legales en entornos de investigación: el repositorio incluye código ejecutable en Colab o Kaggle con cuantización de 4 bits, útil para validar el pipeline RAG sin infraestructura propia.
- Generación de resúmenes con trazabilidad: al exigir citas, el modelo produce respuestas verificables contra el corpus, útil en contextos académicos.
- Evaluación de técnicas de recuperación híbrida: el código de BGE más BM25 con RRF sirve como referencia experimental para comparar configuraciones de recuperación.
- Despliegue en hardware de consumo: los 3B en 4 bits permiten ejecutar consultas locales sin GPU de gama alta, útil para estudiantes de derecho o desarrollo de herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en 4 bits NF4, aproximadamente 2–2,5 GB para pesos más overhead de activaciones; en fp16, alrededor de 6 GB. El repo ocupa 11,9 GB, lo que apunta a pesos en mayor precisión además del corpus.
- GPU recomendadas: cualquier GPU con al menos 8–16 GB para fp16 (RTX 4080, RTX 4090, L4, A10); A100 o H100 solo si se requiere batched serving.
- Compatible con consumer GPU mediante cuantización de 4 bits: sí, en tarjetas con 6–8 GB o más (RTX 3060 en adelante).
- Opciones de despliegue: transformers con bitsandbytes según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de GGUF impide su uso directo en llama.cpp.
- Latencia y throughput estimados: no disponibles.
- Dependencias listadas por el autor: transformers, bitsandbytes, accelerate, huggingface_hub, sentence-transformers y rank_bm25.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| classth296/legal-assistant | 3B | No disponible | MIT | Hugging Face, transformers |
| Modelos legales de 3B similares | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada alternativas concretas del mismo tamaño o tarea para comparar con rigor.

## Limitaciones y advertencias

- La model card no documenta la arquitectura base, el corpus de entrenamiento ni el idioma de entrenamiento.
- Riesgo de alucinación mitigado parcialmente por el prompt del sistema y el umbral de similitud, pero no eliminado: el modelo puede citar secciones incorrectas si el contexto recuperado es ambiguo.
- La cobertura documental depende exclusivamente de `sections.jsonl`; preguntas sobre jurisprudencia, doctrina o legislación no presente en el corpus quedan fuera.
- El propio prompt advierte que se trata de información general y no de asesoría legal, caveat importante para producción.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes más allá del aviso de copyright.
- El modelo cuenta con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.
- El enlace de la búsqueda web corresponde a un formulario de abuso de Gmail y no guarda relación con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/classth296/legal-assistant
- Modelo de embeddings referenciado en el código: https://huggingface.co/BAAI/bge-small-en-v1.5
- Enlace de la búsqueda web (sin relación con el modelo): https://support.google.com/legal/answer/9401184?hl=en
