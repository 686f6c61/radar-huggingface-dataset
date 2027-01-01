# dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched

## Resumen
`semsimula-ladder-owt-d384-l2-gpt2-matched` es un modelo de lenguaje transformer de tipo GPT-2 desarrollado por el usuario de Hugging Face dimitarpg13, publicado bajo la licencia CC BY 4.0 y entrenado exclusivamente con el corpus OpenWebText. Se trata de la línea base de referencia (el brazo que conserva la arquitectura transformer sin modificar) dentro de la "escalera de mecanismos" SemSimula, un estudio pre-registrado de ablación que compara distintas variantes de un modelo de lenguaje físico-informado (conservative language model, energy-based, con mecánica lagrangiana y campo de intercambio tipo Fock) frente a un GPT-2 de tamaño equivalente.

El objetivo del checkpoint no es competición de rendimiento, sino servir como ancla de referencia para medir el efecto de cada mecanismo en condiciones controladas: todos los brazos de la escalera ven exactamente 532 480 000 tokens de entrenamiento (32 500 pasos × 32 secuencias × 512 tokens) sobre el mismo corpus, tokenizador y lotes de validación. El modelo tiene dimensión de capa d=384 y 2 capas (L=2), lo que lo sitúa en la categoría de modelos de investigación pequeños (<0,1 GB de repo en el estado de pesos).

Es relevante ahora porque el autor lo ha retenido como referencia compartida para las generaciones 2 y 3 del estudio: el cambio de convención de gradiente (source detached) que supera a la generación 2 no afecta a este baseline, por lo que el mismo checkpoint sigue anclando ambas escaleras. Su perplexidad de validación declarada es 49,81 en OpenWebText a bloque de 512.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (causal decoder-only) |
| Parametros totales | No disponible (repo de 0,3 GB; d=384, L=2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluacion y de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (libreria pytorch; no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento
Es un transformer causal decoder-only estándar de tipo GPT-2 con dimensión oculta d=384 y L=2 capas. Dentro del estudio, este es precisamente el brazo que "elimina el mecanismo de referencia": conserva la arquitectura transformer intacta para aislar por contraste lo que aportan (o restan) los mecanismos SemSimula (campo de intercambio, potencial escalar, registro Fock) presentes en los demás brazos.

Entrenado sobre OpenWebText (Skylion007/openwebtext) con un presupuesto de tokens idéntico al del resto de brazos: 532 480 000 tokens (32 500 pasos × 32 × 512). No se indica en la información disponible el uso de RLHF/DPO ni detalles de composición del dataset más allá del corpus OpenWebText. La convención de gradiente de esta generación (source detached) no altera este modelo, pero sí a los brazos Fock-PARFLM comparados, que por ello quedan superados en vez de corregidos in situ.

## Capacidades
- Generación de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento y modelado de lenguaje a escala de investigación (d=384, contexto 512).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.
- Capacidad multilingüe limitada: solo ingles.
- Uso previsto principalmente como línea base de referencia para ablaciones de mecanismos, más que como modelo de producción.

## Casos de uso
- Línea base de ablación en investigación: permite comparar cuantitativamente la perplexidad de variantes SemSimula (Fock-PARFLM con campo de intercambio, potencial, sin campo, control conservativo) frente a un transformer estándar con el mismo presupuesto de tokens.
- Estudio de reproducibilidad: al entrenarse con 532,48 M tokens idénticos en corpus y tokenizador, sirve para validar pipelines de entrenamiento y evaluar de forma controlada cambios de convención de gradiente.
- Docencia y prototipado de modelos de lenguaje pequeños: al ser un transformer pequeño (d=384, L=2) es adecuado para experimentos rápidos de generación de texto y evaluación de perplexidad en OpenWebText.
- Generación de texto de dominio abierto en ingles para pruebas de inferencia de bajo coste.
- Evaluación comparativa de arquitecturas physics-informed: sirve como ancla para medir el "precio" de introducir mecanismos lagrangianos o campos de intercambio.
- Benchmark de investigación sobre evaluación de perplexidad a bloque 512 con lotes de validación fijos.

## Benchmarks y rendimiento
| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplexity (bloque 512, media de las tres últimas evaluaciones de 500 pasos) | 49,81 | No (declarado por el autor) |

Dentro de la escalera SemSimula del autor, los valores de referencia son: Matched GPT-2 baseline (este modelo) 49,81 (1,000×); Fock-PARFLM con campo de intercambio 63,51 (1,275×); Fock-PARFLM con potencial 80,90 (1,624×); Fock-PARFLM sin campo de intercambio 66,98 (1,345×); control conservativo 87,93 (1,765×). Estas cifras son datos declarados por el autor y no están verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; por tamaño (repo 0,3 GB, d=384, L=2) es un modelo pequeño apto para GPU consumer modesta.
- GPU recomendadas: no disponibles en la información; por tamaño cabe en GPUs consumer (p. ej. RTX 3060/4070/4090), aunque no se confirma en la ficha.
- Cabe en GPU consumer: previsiblemente sí (modelo pequeño), sin confirmación explícita.
- Opciones de despliegue: PyTorch (`library_name: pytorch`); no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Perplexidad / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-gpt2-matched (este) | d=384, L=2 (total no disponible) | 512 | PPL 49,81 (OpenWebText val) | CC BY 4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-attention | No disponible | 512 | PPL 63,51 | CC BY 4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-attention-potential | No disponible | 512 | PPL 80,90 (61,11 con campo no detached) | CC BY 4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-none | No disponible | 512 | PPL 66,98 | CC BY 4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-none-norc | No disponible | 512 | PPL 87,93 | CC BY 4.0 | Hugging Face (dimitarpg13) |

## Limitaciones y advertencias
- Modelo de investigación de tamaño muy reducido (d=384, L=2): capacidad generativa limitada para tareas de producción.
- Solo entrenado y evaluado en ingles; no soporta otros idiomas.
- Contexto máximo de 512 tokens.
- Riesgo de alucinación elevado por tratarse de un modelo pequeño y de propósito experimental.
- Los resultados de perplexidad son declarados por el autor y no están verificados de forma independiente (`verified: false` en model-index).
- La colección SemSimula está marcada como superada (superseded): la convención de detach aplicada a Vφ y ξ en todos los brazos de esta generación afecta a las comparaciones entre brazos, por lo que las lecturas previas de "precio de conservatividad" y "precio del mecanismo Fock" se retiran.
- Licencia CC BY 4.0 permite uso comercial con atribución, pero no hay garantía de calidad para aplicaciones reales.
- No se documentan sesgos concretos más allá de los inherentes a OpenWebText.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo Fock-PARFLM, campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo Fock-PARFLM, campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo Fock-PARFLM sin campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Control conservativo (Fock off): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
