# dimitarpg13/semsimula-ladder-live-owt-d384-l4-none

## Resumen

semsimula-ladder-live-owt-d384-l4-none es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro del programa "SemSimula". No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, denominado Fock-PARFLM, que sustituye la atención por dinámicas físicas sobre registros virtuales. Esta variante concreta corresponde a la generación 3 del programa, con profundidad L=4, dimensión d=384 y el llamado "canal inverso" activado pero sin campo de intercambio.

El modelo resuelve un problema de investigación acotado: medir el efecto de una convención de gradiente (gradientes "vivos" frente a fuentes desacopladas) sobre la perplejidad, manteniendo constante el presupuesto de tokens, el corpus y el tokenizador respecto a sus hermanos de escalera. Entrena sobre OpenWebText con 532,48 millones de tokens exactos y declara una perplejidad de validación de 50,1 con bloques de 512 tokens, prácticamente a la par con un GPT-2 de referencia ajustado al mismo presupuesto de tokens.

Es relevante ahora porque forma parte de una ablación pre-registrada y reproducible que compara mecanismos alternativos a la atención, y porque sugiere que la convención del paso hacia atrás puede alterar el orden entre profundidades (la inversión de profundidad desaparece al activar los gradientes vivos). No obstante, se trata de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM: modelo de lenguaje conservativo, no-transformer y sin atención, con potencial escalar, registros virtuales y canal inverso |
| Parámetros totales | 76,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo derivado de un potencial escalar Vθ(ξ, h) + Vφ, con formulación en espacio de Fock y registros virtuales (PARFLM). La fuerza sobre cada token se define como el gradiente de ese potencial en las coordenadas del propio token, con el contexto fijo, más la fuerza registro-a-token del canal inverso. No hay mecanismo de atención ni capas transformer convencionales; el modelo se apoya en integración de mecánica lagrangiana (etiquetas cfc y baoab, potencial gaussiano anisotrópico) y en geometría riemanniana con métrica de Jacobi. La inferencia se describe como de memoria constante.

El entrenamiento usa OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 de batch × 512 de bloque), idéntico al de todos los brazos de la generación 2 y al GPT-2 de referencia. La innovación central de esta generación 3 es que los gradientes llegan a tokens anteriores a través de Vφ (como fuentes de pares) y de ξ (canales de contexto), mientras que en la generación 2 esas fuentes estaban desacopladas. El run se completó en dos sesiones de Colab, reanudado desde el checkpoint del paso 27.000 con estado del optimizador, sin activaciones del watchdog ni picos, y con una tasa de clipping del 0,5 %. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva en inglés, evaluada mediante perplejidad sobre OpenWebText.
- Modelado de lenguaje de contexto largo dentro de bloques de 512 tokens.
- Inferencia con memoria constante, según declara el autor.
- Capacidad de investigación reproducible: ablación de mecanismos con pre-registro y presupuesto de tokens igualado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como brazo de control en estudios que comparan mecanismos conservativos frente a transformers con el mismo presupuesto de tokens y corpus.
- Reproducción de ablaciones de convención de gradiente: permite replicar el experimento de fuentes vivas frente a desacopladas y verificar la desaparición de la inversión de profundidad.
- Estudio de eficiencia de memoria en inferencia: su diseño de memoria constante lo hace útil para analizar costes de despliegue en entornos con VRAM muy limitada.
- Docencia e ilustración de modelos basados en energía: sirve para explicar formulaciones lagrangianas y de potencial escalar en generación de texto.
- Línea base de perplejidad en OpenWebText: con 50,1 de PPL y 76,8 M de parámetros, puede usarse como referencia en experimentos de modelado de lenguaje a pequeña escala.
- Análisis de mecánica de entrenamiento: los registros de salud del run (clipping, picos, reanudación) son material para estudiar estabilidad de optimización en arquitecturas no estándar.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | PPL asentada (OpenWebText, bloque 512) | Parámetros |
|---|---:|---:|
| semsimula-ladder-live-owt-d384-l4-none (Gen 3, L=4) | 50,10 | 76,8 M |
| Fock-PARFLM sin intercambio, gradientes vivos (Gen 3, L=2) | 53,12 | 76,8 M |
| attention_potential, todo vivo (Gen 3, L=2) | 54,21 | 77,4 M |
| attention_potential con routing endurecido (Gen 3, L=2) | 52,90 | 77,4 M |
| solo conservativo, gradientes vivos (Gen 3, L=2) | 57,76 | 76,6 M |
| attention_potential con campo de intercambio vivo (Gen 2, L=2) | 61,11 | 77,4 M |
| brazo attention (Gen 2, L=2) | 63,51 | 77,4 M |
| brazo sin intercambio (Gen 2, L=2) | 66,98 | 76,8 M |
| mismo modelo con fuentes desacopladas (Gen 2, L=4) | 71,75 | 76,8 M |
| gpt2-matched (L=8) | 49,81 | 33,7 M |

La PPL asentada es la media de las tres últimas evaluaciones (50,05; 50,77; 49,48), con mejor y final de 49,48 en el paso 32.500. El autor señala que el run seguía mejorando al terminar. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 76,8 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,3 GB y en fp16 unos 0,15 GB, antes de estados y buffers.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en sesiones de Google Colab, lo que sugiere GPUs de consumo o de gama media.
- Cabe en GPU de consumo: sí, por tamaño de parámetros, aunque no hay confirmación oficial de compatibilidad con herramientas estándar.
- Opciones de despliegue: el repositorio es PyTorch puro; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer la compatibilidad con esos motores es improbable sin adaptación.
- Latencia y throughput: no disponibles; el autor solo reporta coste de entrenamiento de 3,12 s/paso frente a 1,64 s/paso del modelo L=2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | 512 (entrenamiento) | 50,10 | CC BY 4.0 | Hugging Face |
| gpt2-matched (referencia del autor) | 33,7 M | no disponible | 49,81 | no disponible | Hugging Face |
| Fock-PARFLM sin intercambio, gradientes vivos (L=2) | 76,8 M | 512 (entrenamiento) | 53,12 | CC BY 4.0 | Hugging Face |
| GPT-2 small (referencia externa) | 124 M | 1.024 | no comparable directamente | MIT | Amplia |

La comparación con GPT-2 small no es directa: el autor usa un GPT-2 ajustado a su presupuesto de tokens, no el modelo original. El propio autor advierte que el recuento de parámetros no está igualado (2,3× de diferencia, con unos 19 M atribuibles a la cabeza de salida no atada), que la línea base no está ajustada y es el doble de profunda, y que se trata de una sola semilla.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Contexto efectivo limitado a bloques de 512 tokens durante el entrenamiento.
- Riesgo de alucinación no evaluado; no se han publicado evaluaciones de calidad generativa más allá de la perplejidad.
- Sesgos: no se documenta ningún análisis de sesgos del corpus OpenWebText.
- Resultados de una sola semilla y no verificados de forma independiente; el propio autor califica la paridad con GPT-2 como dentro del ruido de evaluación (0,29 PPL frente a una oscilación de 1-3 PPL).
- No hay línea base con parámetros igualados, lo que impide atribuir la paridad al mecanismo.
- Compatibilidad limitada con el ecosistema estándar: al no ser transformer, las herramientas de despliegue habituales probablemente no funcionan sin adaptación.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el estado experimental del modelo desaconseja cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Colección Gen 3 (gradientes vivos, cfc, baoab): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Modelo hermano L=2 sin intercambio, gradientes vivos: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante attention_potential, todo vivo (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante attention_potential con routing endurecido (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Variante solo conservativa, gradientes vivos (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Sonda Gen 2 con campo de intercambio vivo: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention Gen 2 (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo sin intercambio Gen 2 (L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Línea base gpt2-matched (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
