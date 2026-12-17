# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen
semsimula-ladder-live-owt-d384-l2-none es un modelo de lenguaje de investigación de 76,8 millones de parámetros desarrollado por dimitarpg13 dentro del programa SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y un campo de intercambio, derivado de la familia PARFLM (Fock-PARFLM). Está entrenado sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens.

Esta variante concreta es el brazo "no-exchange" con profundidad L=2 de la generación 3 del estudio escalera (ladder study) pre-registrado del autor. Su rasgo distintivo frente a la generación 2 es que todos los caminos de gradiente están activos ("live gradients"): la pérdida ahora llega a tokens anteriores a través de Vφ y de los canales de contexto ξ, algo que en la generación 2 estaba desconectado. El resultado declarado es una perplejidad de validación de 53,12 en OpenWebText (bloque 512), un 20,7 % mejor que su gemelo de generación 2.

Su relevancia es metodológica más que práctica: sirve como evidencia experimental sobre mecanismos alternativos a la atención, con inferencia de memoria constante, y como punto de comparación controlado (mismo presupuesto de tokens, mismo corpus y mismo tokenizador) frente a un GPT-2 emparejado y frente a otros brazos de la escalera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM: modelo de lenguaje conservativo (energy-based) con potencial escalar, mecánica lagrangiana, espacio de Fock, registros virtuales y canal inverso; sin atención (attention-free), no transformer |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | bloque de entrenamiento/evaluación de 512 tokens; ventana máxima no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repositorio 0,6 GB; formatos concretos no disponibles |

## Arquitectura y entrenamiento
La arquitectura es un modelo de lenguaje conservativo (conservative language model) formulado como sistema físico: la fuerza sobre cada token es el gradiente de un potencial escalar Vθ(ξ, h) + Vφ en las coordenadas propias del token, con el contexto fijo, más la fuerza registro-a-token del canal inverso. Emplea espacio de Fock, registros virtuales, un potencial gaussiano anisótropo, integración mediante BAOAB y formulación geométrica riemanniana con métrica de Jacobi. La inferencia tiene memoria constante, al no existir mecanismo de atención sobre el historial.

El entrenamiento usa OpenWebText (Skylion007/openwebtext) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), idéntico al de todos los brazos de la generación 2 y al GPT-2 emparejado de la comparativa, de modo que las diferencias de la tabla reflejan el modelo y no el presupuesto. La innovación de esta generación 3 es la convención de gradientes: `vphi_grad_path='live'` y `xi_grad_path='live'` en `model_parf_multixi.py`, de forma que la pérdida alcanza tokens anteriores a través de Vφ (como fuentes de pares) y de ξ (canales de contexto). El paso hacia delante es bit-idéntico al del gemelo de generación 2 (máx. |Δlogit| = 0 verificado antes del entrenamiento). No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades
- Generación de texto en inglés mediante pipeline `text-generation`.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 53,12 en OpenWebText (bloque 512).
- Inferencia de memoria constante, sin coste de atención cuadrático en la longitud de secuencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el modelo declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible; es un modelo exclusivamente de texto y de carácter investigador.

## Casos de uso
- Estudio de ablación de mecanismos: el modelo está diseñado como brazo de una escalera pre-registrada (L=2, sin campo de intercambio, gradientes vivos) y permite aislar el efecto de la convención de gradientes comparándolo con su gemelo de generación 2 (66,98 de perplejidad), manteniendo parámetros y corpus idénticos.
- Investigación sobre alternativas a la atención: sirve para evaluar si un modelo conservativo con potencial escalar y registros virtuales puede competir con arquitecturas transformer bajo presupuesto de tokens igualado.
- Experimentos de física computacional aplicada a NLP: su formulación lagrangiana, con integrador BAOAB y métrica de Jacobi, permite reproducir y auditar la dinámica del sistema, algo útil en trabajos de mecánica estadística aplicada a modelos generativos.
- Evaluación de inferencia de memoria constante: al no usar atención, es adecuado para medir consumo de memoria y latencia en secuencias largas frente a un transformer de tamaño comparable.
- Reproducción de resultados pre-registrados: el autor publica criterios congelados antes de la ejecución (punto 53, banda 50–57), por lo que el modelo sirve como caso de estudio de metodología experimental reproducible.
- Docencia y divulgación: con 76,8 M de parámetros y un repositorio de 0,6 GB, es manejable en entornos educativos para ilustrar modelos basados en energía y su entrenamiento.
- Prototipado de generación de texto en inglés de baja escala: puede usarse como generador de texto experimental en tareas internas donde no se requiera calidad de producción.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados, `verified: false`):

| Modelo | Perplejidad (OpenWebText val, bloque 512) | Frente a este modelo | vs GPT-2 | Parámetros |
|---|---:|---:|---:|---:|
| Este modelo (L=2, Gen 3) | 53,12 | — | 1,066× | 76,8 M |
| no-exchange, gradientes vivos, L=4 (Gen 3) | 50,10 | +6,0 % | 1,006× | 76,8 M |
| attention_potential, todo vivo (Gen 3, L=2) | 54,21 | −2,0 % | 1,088× | 77,4 M |
| attention_potential con enrutado endurecido (Gen 3, L=2) | 52,90 | +0,4 % | 1,062× | 77,4 M |
| conservative-only, gradientes vivos (Gen 3, L=2) | 57,76 | −8,0 % | 1,160× | 76,6 M |
| attention_potential, campo de intercambio vivo (Gen 2, L=2) | 61,11 | −13,1 % | 1,227× | 77,4 M |
| arm attention (Gen 2, L=2) | 63,51 | −16,4 % | 1,275× | 77,4 M |
| no-exchange con fuentes desconectadas (Gen 2, L=2) | 66,98 | −20,7 % | 1,345× | 76,8 M |
| gpt2-matched (L=8) | 49,81 | +6,6 % | 1,000× | 33,7 M |

Notas del autor: la perplejidad "settled" es la media de las tres últimas evaluaciones (53,01, 53,29 y 53,07); la mejor fue 51,27 en el paso 31.000 y la final 53,07. La comparación de profundidad indica que el modelo L=4 es un 5,7 % mejor, con un coste de 1,9× por paso (3,12 frente a 1,64 s/paso). En el paso 3.000 la perplejidad era 123,59 frente a 140,61 del gemelo Gen 2 (−12,1 %). El criterio pre-registrado era ≤ 137,1 con punto en 53 y banda 50–57: se cumplió. Vφ resultó inerte (|share| < 0,05; valor −0,0002). Salud del entrenamiento: 0 watchdog, 0 picos, 0,2 % de clip-hit (1 de 650 pasos registrados, norma máxima 1,01), una sesión de Colab, ejecución desde cero, 1,64 s/paso.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,6 GB) y los 76,8 M de parámetros, la inferencia en precisión nativa cabe holgadamente en GPUs de consumo, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible; el propio autor entrenó en una sesión de Colab, lo que indica que el entrenamiento cupo en hardware de gama media de consumo o en GPU en la nube de Colab.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; modelos concretos no disponibles.
- Opciones de despliegue: el modelo es PyTorch (`library_name: pytorch`) y no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer y no publicarse pesos GGUF, el despliegue estándar sería mediante código PyTorch propio del repositorio.
- Latencia y throughput: no disponibles para inferencia; el único dato de velocidad es el de entrenamiento (1,64 s/paso, 3,12 s/paso en L=4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-none | 76,8 M | bloque 512 | 53,12 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | bloque 512 | 50,10 | no disponible | Hugging Face (dimitarpg13) |
| semsimula-ladder-live-owt-d384-l2-none-norc | 76,6 M | bloque 512 | 57,76 | no disponible | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-none (Gen 2) | 76,8 M | bloque 512 | 66,98 | no disponible | Hugging Face (dimitarpg13) |
| gpt2-matched (L=8) | 33,7 M | bloque 512 | 49,81 | no disponible | Hugging Face (dimitarpg13) |

Los comparables directos son los demás brazos de la misma escalera experimental, todos entrenados con el mismo presupuesto de tokens, corpus y tokenizador. No se dispone de datos de benchmarks frente a modelos externos al programa.

## Limitaciones y advertencias
- Es un modelo de investigación con 76,8 M de parámetros: su calidad de generación está muy por debajo de la de modelos de producción, con una perplejidad de 53,12.
- Riesgo de alucinación: no evaluado en la información disponible; por su escala y entrenamiento únicamente en OpenWebText, la generación de hechos fiables no está garantizada.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Contexto: el entrenamiento y la evaluación se realizan con bloques de 512 tokens; el comportamiento más allá de esa ventana no está documentado.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo se publica como material de investigación sin garantías de idoneidad para producción.
- Resultados no verificados: el benchmark de perplejidad está marcado como `verified: false` y procede del propio autor.
- Arquitectura no estándar: al no ser un transformer, no es compatible con las herramientas habituales de despliegue (vLLM, llama.cpp, Ollama, TGI) y requiere código PyTorch específico.
- Convención de gradientes específica: los resultados dependen de la configuración `live` de Vφ y ξ; comparar con los brazos Gen 2 sin tenerla en cuenta lleva a conclusiones erróneas.
- El propio autor señala que Vφ resultó inerte en este brazo (|share| < 0,05), por lo que esa vía de gradiente no aporta señal apreciable pese a estar activa.
- Cualquier uso en producción debería tratarse como experimental y someterse a evaluación propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Gemelo Gen 2 (no-exchange): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo L=4 con gradientes vivos (Gen 3): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo attention_potential con gradientes vivos (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con enrutado endurecido (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only con gradientes vivos (Gen 3, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential con campo de intercambio vivo (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2, L=2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo gpt2-matched (L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3 (gradientes vivos, CfC, BAOAB): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
