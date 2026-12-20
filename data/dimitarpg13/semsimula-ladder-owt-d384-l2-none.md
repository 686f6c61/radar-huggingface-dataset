# dimitarpg13/semsimula-ladder-owt-d384-l2-none

## Resumen

`semsimula-ladder-owt-d384-l2-none` es un modelo de lenguaje experimental desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula, una línea de investigación sobre modelos de lenguaje no-transformer basados en mecánica lagrangiana. El modelo forma parte de la "escalera de mecanismos" de la Generación 2: cinco modelos entrenados con exactamente el mismo presupuesto de tokens (532.480.000), mismo corpus (OpenWebText), mismo tokenizador y mismos lotes de validación, que se diferencian entre sí por la eliminación de un único mecanismo cada uno. Esta variante concreta es el brazo "no-exchange", que elimina por completo el campo de intercambio (el mecanismo análogo a la atención en esta arquitectura).

La arquitectura subyacente es Fock-PARFLM, un modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana, con espacio de Fock, registros virtuales, canal inverso y potencial gaussiano anisotrópico, integrado mediante el esquema BAOAB (dinámica molecular) y sin mecanismo de atención. La dimensión es d=384 y la profundidad L=2. El modelo está orientado exclusivamente a investigación: es una ablación de mecanismos, no un modelo listo para producción.

Es relevante ahora por su valor metodológico: documenta de forma rigurosa y pre-registrada cómo se degrada el rendimiento al eliminar componentes de una arquitectura no-transformer, y porque la propia model card advierte de que esta generación está superada por la Generación 3 con gradientes vivos, que mejora la perplejidad de 66.98 a 53.12 en este mismo brazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (modelo de lenguaje conservativo, lagrangiano, energy-based, sin atención; espacio de Fock, registros virtuales, canal inverso, potencial gaussiano anisotrópico, integrador BAOAB) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones se realizan a block 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (library_name: pytorch); tamaño del repo 0.6 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Fock-PARFLM, una arquitectura no-transformer y sin atención en la que la dinámica del modelo se formula como un sistema mecánico conservativo con potencial escalar. Incorpora un espacio de Fock, registros virtuales y un canal inverso, con un potencial gaussiano anisotrópico, y la integración temporal se realiza con el esquema BAOAB (propio de dinámica molecular). La model card menciona además geometría riemanniana y métrica de Jacobi como parte del marco teórico. La configuración concreta de este brazo es d=384 y L=2.

El entrenamiento se realizó sobre OpenWebText (dataset `Skylion007/openwebtext`) con un presupuesto idéntico para todos los brazos de la escalera: 32.500 pasos × 32 × 512 = 532.480.000 tokens. En esta Generación 2 todos los modelos se entrenaron con las fuentes de Vφ y ξ desconectadas (detached), lo que mantiene causal cada fuerza pero impide que el gradiente de la pérdida llegue a tokens anteriores a través de esos canales; la model card documenta que este convenio de gradientes desconectados degrada sustancialmente los resultados y que la Generación 3, con gradientes vivos, mejora este brazo de 66.98 a 53.12 de perplejidad. No se indica en la información disponible el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelo de investigación para ablación de mecanismos: compara el efecto de eliminar el campo de intercambio respecto a los otros brazos de la escalera.
- Inferencia con memoria constante (tag `constant-memory-inference`) por su naturaleza sin atención.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente como inglés.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado para medir el coste de prescindir de la atención en un presupuesto de tokens fijo, gracias a que comparte corpus, tokenizador y número de tokens con los demás brazos.
- Reproducción de experimentos pre-registrados: la escalera está diseñada para que cada diferencia de perplejidad aísle un único mecanismo, lo que permite validar o refutar predicciones registradas antes de ejecutar los entrenamientos.
- Estudio de modelos basados en energía y mecánica lagrangiana: el modelo permite analizar el comportamiento de un potencial escalar con integrador BAOAB en tareas de modelado de lenguaje.
- Evaluación de inferencia con memoria constante: al no usar atención, es adecuado para experimentos sobre el coste de memoria en generación de secuencias largas, aunque la longitud de contexto efectiva no está documentada.
- Docencia y formación en arquitecturas no-transformer: como ejemplo funcional y reproducible de una arquitectura sin atención entrenada sobre OpenWebText.
- Línea base para la Generación 3: el modelo se conserva como control emparejado para medir la mejora introducida por los gradientes vivos (66.98 frente a 53.12 de perplejidad en este mismo brazo).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad de validación a block 512, estabilizada (media de las últimas tres evaluaciones de 500 pasos a block 512) | 66.98 |

Comparación dentro de la escalera de la Generación 2 (todos con 532.480.000 tokens de entrenamiento):

| Brazo | Mecanismo eliminado | PPL estabilizada | vs GPT-2 |
|---|---|---|---|
| GPT-2 baseline emparejado | arquitectura de referencia | 49.81 | 1.000× |
| Fock-PARFLM, campo de intercambio activo ('attention') | el transformer | 63.51 | 1.275× |
| Fock-PARFLM, campo de intercambio como potencial ('attention_potential') | parte no conservativa del campo de intercambio | 80.90 | 1.624× |
| Fock-PARFLM, sin campo de intercambio ('no-exchange', este modelo) | el campo de intercambio | 66.98 | 1.345× |
| Control solo conservativo, mecanismo Fock desactivado | el mecanismo Fock (ruta registro-a-token) | 87.93 | 1.765× |

Diferencias medidas entre brazos: GPT-2 emparejado → campo de intercambio activo, +13.70 PPL (+27.5%); campo de intercambio activo → sin campo de intercambio, +3.47 PPL (+5.5%); sin campo de intercambio → campo de intercambio como potencial, +13.92 PPL (+20.8%); campo de intercambio activo → campo de intercambio como potencial, +17.39 PPL (+27.4%). La model card indica que las lecturas de estas diferencias como "precio de la conservatividad" o "precio del mecanismo Fock" están retiradas tras el hallazgo de la desconexión de gradientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0.6 GB, lo que sugiere que los pesos en precisión de entrenamiento ocupan una fracción de ese espacio.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; por el tamaño del repositorio (0.6 GB) es plausible que quepa en GPUs de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch, por lo que el despliegue requeriría código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (val, block 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-none (este modelo) | no disponible | no disponible | 66.98 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible | no disponible | 63.51 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention-potential | no disponible | no disponible | 80.90 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc | no disponible | no disponible | 87.93 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible | no disponible | 49.81 | no disponible | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none (Generación 3) | no disponible | no disponible | 53.12 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo superado: la model card indica explícitamente que esta es la Generación 2 de 3 y que está superada; se conserva como control emparejado. La Generación 3 con gradientes vivos reduce la perplejidad de este brazo de 66.98 a 53.12.
- Convenio de gradientes desconectados: en toda la Generación 2 las fuentes de Vφ y ξ se entrenaron detached, de modo que ningún gradiente de la pérdida llegó a tokens anteriores por esos canales; las lecturas de las diferencias como precio de mecanismos están retiradas.
- Rendimiento inferior al baseline: con el mismo presupuesto de tokens, este brazo obtiene 66.98 de perplejidad frente a 49.81 del GPT-2 emparejado (1.345×).
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Longitud de contexto: no documentada; las evaluaciones se limitan a block 512.
- Riesgo de alucinación y sesgos: no hay análisis publicado en la información disponible; al ser un modelo de investigación entrenado sobre OpenWebText, hereda los sesgos del corpus.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- No se documentan herramientas de despliegue estándar (vLLM, llama.cpp, Ollama, TGI), lo que dificulta su integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo con campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo con campo de intercambio como potencial y gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo de control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Generación 3 de este brazo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Generación 3, attention-potential con todos los caminos vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Generación 3, control solo conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de investigación sobre la desconexión de gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
