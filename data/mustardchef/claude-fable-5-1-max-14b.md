# MustardChef/Claude-Fable-5.1-Max-14B

## Resumen

Claude-Fable-5.1-Max-14B es un modelo de lenguaje publicado en Hugging Face por el usuario MustardChef bajo licencia Apache 2.0. Los metadatos del Hub lo etiquetan con la arquitectura `ministral3` y contabilizan 13.506.073.600 parámetros en sus pesos completos, lo que sitúa al modelo en la categoría de los 14B densos. El repositorio ocupa 27,0 GB y se distribuye en formato safetensors, con soporte declarado únicamente para inglés.

La model card publicada es mínima: se limita a la cabecera YAML con la licencia y el idioma, sin descripción de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. A pesar del nombre comercial que evoca a la familia Claude de Anthropic, no hay evidencia en la información disponible de que se trate de un modelo oficial de Anthropic; el identificador del repositorio y la ausencia de documentación técnica apuntan a una publicación de terceros. El modelo registra 54 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada y debe evaluarse con cautela: el interés principal radica en que, por tamaño (13,5B) y licencia permisiva, podría ejecutarse en hardware de consumo con cuantización, pero la falta de documentación y de resultados publicados impide recomendar su uso en producción sin una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `ministral3` (según tag del Hub); detalles internos no disponibles |
| Parámetros totales | 13.506.073.600 (13,5B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 27,0 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El único dato arquitectónico disponible es el tag `ministral3` en los metadatos del Hub, que sugiere una arquitectura transformer de tipo Mistral/Ministral. No se publican detalles sobre número de capas, dimensiones de atención, uso de atención con ventana deslizante, GQA ni mecanismos de normalización. Tampoco se especifica si el modelo emplea una arquitectura densa estándar o alguna variante híbrida.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. La model card no menciona innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Toda afirmación sobre el proceso de entrenamiento sería especulativa y no debe asumirse.

## Capacidades

- Generación de texto en inglés, presumiblemente con capacidad de razonamiento y código por su tamaño y arquitectura, aunque no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- No se documenta ningún modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Evaluación comparativa interna: el modelo puede emplearse como punto de referencia en pruebas de laboratorio frente a otros modelos de ~14B, dado su tamaño manejable y licencia permisiva, siempre que se validen sus resultados con evaluaciones propias.
- Experimentación académica en ajuste fino: los 13,5B parámetros y la licencia Apache 2.0 permiten fine-tuning con LoRA o QLoRA en una única GPU de 24-48 GB, útil para investigación sobre adaptación de modelos.
- Generación de texto en inglés en entornos de prototipado: puede integrarse en demos locales mediante llama.cpp u Ollama una vez convertido a GGUF, aunque no se publican cuantizaciones oficiales.
- Chatbots de bajo coste en inglés: si la calidad resulta aceptable tras evaluación, podría servir para asistentes conversacionales simples en despliegues con presupuesto reducido.
- Generación de código en inglés como asistente local: plausible por su tamaño, pero sin benchmarks de HumanEval ni soporte documentado de tool calling, requiere validación previa.
- Base para destilación o investigación sobre arquitecturas Ministral: el tag `ministral3` lo hace interesante para estudiar variantes de esa familia, aunque la falta de documentación limita su reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 27-30 GB (13,5B parámetros × 2 bytes más overhead de KV cache y activaciones).
- VRAM estimada en cuantización de 8 bits: aproximadamente 14-16 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 8-10 GB, condicionada por la longitud de contexto efectiva (no disponible).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX A6000 para FP16; RTX 4090 (24 GB) para 8 bits; RTX 3090/4080 o superiores para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 8 bits y en GPUs de 12-16 GB con cuantización de 4 bits, siempre que la ventana de contexto sea moderada.
- Opciones de despliegue: vLLM y TGI para safetensors en FP16; llama.cpp y Ollama requieren conversión previa a GGUF, no publicada oficialmente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Claude-Fable-5.1-Max-14B | 13,5B | No disponible | Apache 2.0 | Hugging Face (MustardChef) | No disponible |
| Mistral NeMo 12B | 12B | 128K | Apache 2.0 | Hugging Face (Mistral AI) | Sí, benchmarks oficiales |
| Qwen2.5-14B | 14,7B | 128K | Apache 2.0 | Hugging Face (Alibaba) | Sí, benchmarks oficiales |
| Phi-4 14B | 14,7B | 16K | MIT | Hugging Face (Microsoft) | Sí, benchmarks oficiales |

La comparación se basa únicamente en tamaño y licencia; el modelo de MustardChef carece de documentación técnica y de resultados publicados, por lo que no puede contrastarse su rendimiento con el de las alternativas citadas.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay información sobre entrenamiento, arquitectura detallada, contexto ni alineación, lo que impide evaluar su fiabilidad.
- Riesgo elevado de alucinación y de comportamiento impredecible en producción, al no existir datos de evaluación ni de seguridad.
- El nombre "Claude-Fable-5.1-Max" puede inducir a confusión con modelos oficiales de Anthropic; no hay evidencia de que lo sea y debe tratarse como una publicación de terceros no verificada.
- Soporte limitado al inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Número de descargas muy bajo (54) y ausencia de likes: no hay comunidad que haya validado el modelo.
- No se publican cuantizaciones oficiales, por lo que el despliegue en hardware de consumo requiere conversión manual.
- Sin información sobre sesgos conocidos, filtros de seguridad ni comportamiento en contextos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/MustardChef/Claude-Fable-5.1-Max-14B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
