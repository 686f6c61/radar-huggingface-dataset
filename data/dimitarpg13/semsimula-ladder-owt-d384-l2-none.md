# dimitarpg13/semsimula-ladder-owt-d384-l2-none

## Resumen

`semsimula-ladder-owt-d384-l2-none` es una de las cinco variantes de la "escalera de mecanismos" (mechanism ladder) de la Generación 2 del proyecto SemSimula, desarrollado por el usuario dimitarpg13. Se trata de un modelo de lenguaje de investigación de arquitectura no transformer, sin atención, basado en un formalismo físico de mecánica lagrangiana con potencial escalar y espacio de Fock (denominado Fock-PARFLM). El modelo tiene 384 dimensiones de ocultación y 2 capas, y se entrenó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens.

El objetivo del proyecto es aislar el efecto de mecanismos individuales mediante ablaciones emparejadas: cada brazo de la escalera elimina exactamente un mecanismo respecto al anterior, de modo que las diferencias de perplejidad se atribuyen por construcción. Este brazo concreto elimina el campo de intercambio ("no-exchange"). Su relevancia es metodológica: sirve como control emparejado frente a las variantes con campo de intercambio y frente al control conservativo puro.

La model card advierte explícitamente de que esta es la Generación 2 de 3 y está superada ("superseded"): todos los modelos de esta colección se entrenaron con las fuentes de Vφ y ξ desacopladas (detached), lo que impedía que el gradiente de la pérdida llegara a tokens anteriores a través de esos canales. El autor retiró las lecturas de perplejidad como "precio del mecanismo" y remite a la Generación 3 con gradientes vivos, donde este mismo brazo baja de 66,98 a 53,12 de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (no transformer, sin atención, modelo de energía con potencial escalar y mecánica lagrangiana) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado a bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un Fock-PARFLM: un modelo de lenguaje conservativo basado en un potencial escalar Vφ y en mecánica lagrangiana, con un espacio de Fock, registros virtuales y un "reverse channel". Emplea un potencial gaussiano anisotrópico y un integrador BAOAB (dinámica de Langevin) con métrica de Jacobi en geometría riemanniana. La inferencia tiene memoria constante al no usar atención. Este brazo concreto ("no-exchange") elimina el campo de intercambio, es decir, la ruta de atención enrutada por ξ.

El entrenamiento se realizó sobre OpenWebText (dataset `Skylion007/openwebtext`) con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de brazos de la escalera. No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica destacable es metodológica: la escalera pre-registrada de cinco brazos (GPT-2 emparejado, campo de intercambio activo, campo de intercambio como potencial, sin campo de intercambio y control solo conservativo) permite aislar cada componente. Como caveat crítico, en esta generación las fuentes de Vφ y ξ estaban desacopladas del grafo de gradiente, lo que el autor identifica como "gradient starvation" y corrige en la Generación 3.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelo de investigación: su propósito es el estudio de mecanismos, no el despliegue en producción.
- Inferencia con memoria constante gracias a la ausencia de atención.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: servir como punto de control emparejado en estudios de ablación sobre mecanismos de atención y potenciales conservativos, comparando su perplejidad (66,98) con los otros brazos de la escalera bajo idéntico presupuesto de tokens.
- Reproducción de experimentos pre-registrados: el modelo permite verificar las predicciones registradas antes del entrenamiento sobre el ordenamiento de perplejidades entre brazos.
- Estudio de "gradient starvation": como ejemplo documentado de cómo el desacoplamiento de fuentes en un grafo de cómputo degrada el rendimiento, utilizable en docencia o análisis de diseño de modelos.
- Benchmarking de modelos de energía en generación de texto: evaluación de la viabilidad de potenciales escalares y dinámica lagrangiana como sustituto de la atención en tareas de modelado de lenguaje.
- Experimentos de inferencia con memoria constante: validar el comportamiento de la decodificación sin atención en secuencias de hasta 512 tokens en entornos con memoria limitada.
- Base para comparaciones controladas con GPT-2 emparejado: cuantificar la brecha de rendimiento entre una arquitectura transformer de referencia (49,81 PPL) y una no transformer con el mismo presupuesto (66,98 PPL en este brazo).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | OpenWebText (validation) | Perplejidad (bloque 512, estabilizada, media de las tres últimas evaluaciones de 500 pasos) | 66,98 |

Comparativa interna de la escalera (Generación 2, convención de fuentes desacopladas):

| Brazo | Mecanismo eliminado | PPL | vs GPT-2 |
|---|---|---:|---:|
| GPT-2 emparejado | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial | parte no conservativa del campo | 80,90 | 1,624× |
| **Fock-PARFLM, sin campo de intercambio (este modelo)** | campo de intercambio | **66,98** | 1,345× |
| Control solo conservativo (Fock desactivado) | mecanismo de Fock | 87,93 | 1,765× |

Brechas medidas: GPT-2 → campo activo, +13,70 PPL (+27,5%); campo activo → campo como potencial, +17,39 PPL (+27,4%); campo activo → sin campo, +3,47 PPL (+5,5%); sin campo → campo como potencial, +13,92 PPL (+20,8%). El autor retira las lecturas de estas brechas como "precio de la conservatividad" o "precio del mecanismo de Fock" por el problema de gradient starvation; con gradientes vivos este brazo alcanza 53,12 PPL.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB, lo que sugiere que la inferencia en precisión nativa cabe holgadamente en GPU de consumo (8-12 GB), aunque no hay cifras oficiales.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo; sin confirmación del autor.
- Opciones de despliegue: librería PyTorch (`library_name: pytorch`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-none (este) | no disponible | no disponible | 66,98 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention | no disponible | no disponible | 63,51 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc | no disponible | no disponible | 87,93 | no disponible | Hugging Face |

Los comparables naturales son los otros brazos de la misma escalera, entrenados con idéntico corpus, tokenizador y presupuesto de 532,48 M tokens. Frente al GPT-2 emparejado, este brazo presenta una perplejidad 1,345× mayor; frente al brazo con campo de intercambio activo, 3,47 PPL peor. No se dispone de comparación con modelos externos de la misma categoría (modelos de energía no transformer).

## Limitaciones y advertencias

- Modelo superado: la model card indica que es la Generación 2 de 3, conservado solo como control emparejado; los modelos actuales son la colección Gen 3 con gradientes vivos.
- Gradient starvation: en esta generación las fuentes de Vφ y ξ estaban desacopladas, por lo que ningún gradiente de pérdida alcanzaba tokens anteriores por esos canales; las lecturas de perplejidad como "precio del mecanismo" están retiradas por el autor.
- Solo inglés; sin capacidades multilingües documentadas.
- Riesgo de alucinación: no evaluado; es un modelo de investigación sin alineamiento documentado (no se menciona RLHF/DPO).
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está pensado para producción.
- Sin datos de cuantización, contexto máximo ni requisitos de hardware oficiales; cualquier despliegue en producción requeriría validación propia.
- Perplejidad de 66,98 en OpenWebText, muy por encima del GPT-2 emparejado (49,81); no apto para tareas de calidad de texto en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo con campo de intercambio activo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo con campo de intercambio como potencial: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo con gradientes vivos (atención como potencial): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo Gen 3 con gradientes vivos (sin campo de intercambio): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo Gen 3 con gradientes vivos (atención como potencial): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo Gen 3 con gradientes vivos (solo conservativo): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Control solo conservativo Gen 2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas sobre gradient starvation: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
