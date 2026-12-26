# Ebadullah137/gated-attention-small-decoder

## Resumen

Gated Attention Small Decoder es un conjunto de nueve modelos de lenguaje decoder-only de muy pequeno tamano (aproximadamente 8 millones de parametros), entrenados desde cero sobre el dataset GSM8K por Ebadullah137 como proyecto de estudiante. El objetivo es estudiar experimentalmente el mecanismo de "attention gate" propuesto por Qiu et al. (2025), comparando tres variantes: sin gate, gate por cabeza de atencion y gate por valor de cada cabeza, con tres semillas aleatorias por variante.

Los resultados muestran que el gate no reduce la perdida en este regimen de tan baja escala: la perdida media en test es de 2.624 sin gate, 2.630 con gate por cabeza y 2.662 con gate por valor. Los modelos no son capaces de resolver problemas matematicos (aciertan entre 0 y 3 de 100 problemas del conjunto de test de GSM8K). Su relevancia es exclusivamente academica y reproducible, no practica.

La distribucion se realiza en formato safetensors con un `config.json` propio y no es compatible con la libreria `transformers`, lo que requiere usar el codigo facilitado en el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion con gate (variantes sin gate, gate por cabeza y gate por valor) |
| Parametros totales | Aproximadamente 8 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors + config.json propio (no compatible con transformers) |

## Arquitectura y entrenamiento

Se trata de una arquitectura transformer decoder-only de aproximadamente 8 millones de parametros, entrenada desde cero ("from-scratch") sobre el dataset GSM8K de OpenAI. El experimento compara tres configuraciones: un modelo base sin gate, una variante con un escamar de gate por cabeza de atencion y una variante con un escalar de gate para cada valor de cada cabeza, segun la propuesta de Qiu et al. (2025) en arXiv:2505.06708. Para cada variante se entrenaron tres semillas distintas.

El experimento no incluye informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que se uso GSM8K. La innovacion tecnica evaluada es el mecanismo de gate en la atencion, y la conclusion del autor es que, a esta escala, el gate no mejora la perdida (2.624 sin gate frente a 2.630 con gate por cabeza y 2.662 con gate por valor).

## Capacidades

- Generacion de texto basica a nivel de lenguaje, sin capacidad demostrada de resolver problemas matematicos.
- Razonamiento aritmetico de un solo paso muy limitado (0 a 3 aciertos de 100 en GSM8K test).
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- Sin modo thinking, vision ni audio.
- Uso principal: investigacion sobre mecanismos de atencion y reproducibilidad de experimentos de gate.

## Casos de uso

- Estudio academico de mecanismos de atencion: comparar el efecto del gate de Qiu et al. (2025) en un modelo de 8 millones de parametros sobre una tarea concreta (GSM8K) y reproducir los tres entrenamientos con semillas distintas.
- Docencia en cursos de deep learning: servir como ejemplo completo, de bajo coste computacional, de entrenamiento desde cero de un transformer decoder con safetensors y configuracion propia.
- Reproducibilidad de experimentos: el repositorio de GitHub incluye el codigo de entrenamiento y un comando de comprobacion para verificar las perdidas reportadas.
- Pruebas de integracion de piezas personalizadas: validar pipelines propios de carga de pesos safetensors sin la libreria `transformers` en entornos de investigacion.
- Benchmark de referencia para variantes de atencion: comparar nuevas propuestas de atencion contra el baseline sin gate (perdida 2.624) en el mismo dataset y escala.
- Prototipado educativo de evaluacion: usar el codigo de evaluacion incluido para ensenar metricas de perdida y exactitud por muestra en GSM8K.

## Benchmarks y rendimiento

| Variante | Semillas | Perdida media en test | Aciertos en GSM8K test (de 100) |
|---|---|---|---|
| Sin gate (`normal`) | 3 | 2.624 | 0 a 3 |
| Gate por cabeza (`gate_per_head`) | 3 | 2.630 | No disponible |
| Gate por valor (`gate_per_number`) | 3 | 2.662 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision completa (repo de 0.3 GB), y muy por debajo en cuantizacion de 8 o 4 bits (estimacion no publicada).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) y en portatiles basicos.
- Opciones de despliegue: no hay soporte en vLLM, llama.cpp, Ollama ni TGI (los pesos no son compatibles con transformers); el despliegue se realiza con el codigo del repositorio de GitHub, cargando `model.safetensors` y `config.json` con un script propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gated Attention Small Decoder | ~8M | No disponible | Estudio de gate en atencion | MIT | Hugging Face + GitHub |
| GPT-2 small | 124M | 1024 tokens | Generacion de texto general | MIT | Hugging Face (transformers) |
| TinyStories-based small models | 1M-10M | Variable segun config | Estudio de escalado en texto simple | Variable | Hugging Face |
| SmolLM-135M | 135M | No disponible | Modelo de lenguaje pequeno general | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de escala comparable; no se dispone de otro modelo publico equivalente entrenado desde cero con gate de atencion para GSM8K.

## Limitaciones y advertencias

- El autor advierte explicitamente que los modelos no pueden resolver problemas de matematicas: aciertan entre 0 y 3 de 100 problemas de GSM8K test.
- No son compatibles con la libreria `transformers`; requieren el codigo del repositorio de GitHub para cargarse.
- La arquitectura concreta (profundidad, dimensiones, cabezas, tokens de contexto) no se detalla en la model card; el `config.json` contiene "sizes, seed and vocabulary".
- Solo estan disponibles en ingles, con un dataset de entrenamiento restringido a GSM8K.
- Riesgo de alucinacion alto y sesgos no evaluados, dado el estado experimental y el tamano del modelo.
- La licencia MIT permite uso comercial, pero el modelo no es util para tareas productivas reales; su uso es de investigacion y docencia.
- Cero descargas y cero likes en Hugging Face en la fecha de consulta; no existe validacion comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Ebadullah137/gated-attention-small-decoder
- GitHub: https://github.com/Ebadullah137/gated-attention-small-decoder
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Paper de referencia (Qiu et al., 2025): https://arxiv.org/abs/2505.06708
