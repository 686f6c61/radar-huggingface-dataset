# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2

## Resumen

El modelo `semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2` es un modelo de lenguaje experimental de tipo conservativo (no transformer, sin mecanismo de atención) desarrollado por el usuario dimitarpg13 dentro de la familia de investigación "semsimula". Pertenece a la tercera generación de un estudio escalonado (ladder study) en el que se ablate el término de contenido de los canales de contexto: en lugar de pesar tokens anteriores por su similitud de estado, emplea medias móviles con decaimiento aprendido y un force pair enrutado sobre 16 tokens previos seleccionados por una cabeza de puntuación.

El modelo aborda la pregunta de investigación de si el término de contenido de los canales de contexto es imprescindible en esta arquitectura conservativa. Se entrena sobre OpenWebText con un presupuesto de 532.480.000 tokens y alcanza una perplejidad de validación de 75,54 en bloques de 512, un 29,5 % peor que su gemelo SR2 (58,32) con exactamente los mismos datos, calendario, lotes y semilla.

Su relevancia es puramente de investigación: documenta de forma preregistrada cómo la eliminación del término de contenido degrada la calidad del lenguaje, y proporciona una ablatación controlada de gran valor para quienes estudian arquitecturas no transformer basadas en mecánica lagrangiana y potenciales escalares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer, sin bloque de atención; mecánica lagrangiana, potencial gaussiano anisótropo, flujo de modo rígido amortiguado, métrica de Jacobi (geodésicas riemannianas), integrador BAOAB/CFC y espacio de Fock; 2 capas |
| Parametros totales | 76.387.790 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; evaluado con bloques de 512 tokens y canales de contexto de media móvil sobre tokens anteriores (el force pair enruta hasta 16 tokens previos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch); no se especifica safetensors ni GGUF en la información disponible |

## Arquitectura y entrenamiento

La arquitectura es una variante "conservative language model" que sustituye la atención por un sistema dinámico derivado de un potencial escalar, con integración tipo BAOAB y formalismo CFC. En esta versión 3 (SR2-NC, sin término de contenido) los cinco canales de contexto son medias móviles con decaimiento entrenado: el peso de un token anterior depende solo de su distancia hacia atrás, no de su similitud con el estado actual. El único acceso direccionado por contenido que conserva el modelo es el force pair enrutado, que selecciona 16 tokens anteriores mediante una cabeza de puntuación. La segunda capa aporta muy poco: ejecutando solo la primera capa el modelo pierde 0,025 nats, frente a los 0,735 nats que pierde SR2.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), usando el calendario WSD de la serie, en una sesión única de 12,0 horas sobre una A100 de 40 GB de Colab con batch 16 × 2 y pico de memoria de 20,8 GB. La velocidad medida es de 1,29 s por paso de mediana sobre 585 intervalos de 50 pasos sin evaluación, con el force pair recomputado en el paso hacia atrás (`VPHI_FORCE_CHECKPOINT = True`). Los datos de entrenamiento y la semilla son idénticos a los de SR2; la única diferencia es la ausencia del término de contenido, lo que reduce el recuento de parámetros en 184.320 (los mapas query y key del término eliminado).

## Capacidades

- Generación de texto en inglés sobre corpus tipo web (OpenWebText).
- Modelado autoregresivo de lenguaje con canales de contexto de media móvil y force pair enrutado sobre tokens previos.
- Lectura direccionada por contenido limitada al mecanismo del force pair (16 tokens previos seleccionados por cabeza de puntuación); no dispone de mecanismo de atención.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, código, matemáticas, visión ni audio en la información proporcionada.
- El modelo no es capaz de copiar una secuencia aleatoria repetida ("cannot copy a repeated random sequence at all"), según la propia model card.

## Casos de uso

- Investigación de ablation de mecanismos: el modelo sirve como brazo experimental para medir el impacto de eliminar el término de contenido en canales de contexto, comparando su perplejidad (75,54) con la de SR2 (58,32) bajo datos, calendario y semilla idénticos.
- Estudio de arquitecturas no transformer: permite analizar qué rendimiento máximo alcanza un modelo conservativo sin atención ni bloque transformer con ~76 M de parámetros sobre un corpus estándar como OpenWebText.
- Evaluación de mecanismos de enrutamiento: dado que el router acierta aproximadamente el doble de veces que en SR2 y el modelo se apoya en el force pair 4,5 veces más, puede usarse para estudiar el comportamiento de cabezas de puntuación y enrutamiento de tokens previos.
- Reproducción de experimentos preregistrados: la model card documenta el calendario, los lotes, la semilla y el presupuesto de tokens, lo que facilita replicar la sesión de entrenamiento de 12 horas en A100 de 40 GB.
- Análisis de profundidad efectiva de capas: los experimentos con una sola capa (pérdida de 0,025 nats frente a 0,735 en SR2) permiten estudiar cuándo una segunda capa optimiza el objetivo de la medicina lagrangiana.
- Benchmarking de perplejidad en validación de OpenWebText en bloques de 512: puede integrarse como referencia en comparativas de modelos pequeños de investigación con presupuesto de cómputo acotado (~76 M de parámetros, 532 M de tokens entrenados).

## Benchmarks y rendimiento

Resultados declarados por el autor (metric no verificada, `verified: false`) en el `model-index`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---:|---:|
| text-generation | OpenWebText (validation), bloque 512 | Perplejidad (media de las últimas tres evaluaciones a 500 pasos) | 75,54 |

Comparativa ofrecida en la model card (mismos datos, calendario y semilla cuando se indica):

| Modelo | Canales de contexto | Force pair | Parametros | PPL settled | Diferencia vs. este modelo |
|---|---|---|---:|---:|---:|
| **Este modelo (SR2-NC)** | medias móviles sin término de contenido | enrutado a 16 tokens previos | 76.387.790 | **75,54** | — |
| SR2 | con término de contenido | enrutado a 16 tokens previos | 76.572.110 | 58,32 | -29,5 % (este modelo peor) |
| SR2-NP | con término de contenido | ninguno | 76.434.307 | 58,51 | -29,1 % (este modelo peor) |
| SR2-L1 (una capa) | con término de contenido | enrutado a 16 tokens previos | 76.545.484 | 69,15 | -9,2 % (este modelo peor) |
| gpt2-matched (transformer, L=8) | — | — | No disponible | 49,81 | -51,7 % (este modelo peor) |

Evolución por pasos frente a SR2 (mismos lotes de entrenamiento y validación):

| Paso | Fase del learning rate | SR2 | Este modelo | Diferencia (nats) | Ratio |
|---:|---|---:|---:|---:|---:|
| 500 | warm-up | 461,81 | 462,73 | +0,002 | 1,002 |
| 2.000 | estable | 152,73 | 154,02 | +0,008 | 1,008 |
| 5.000 | estable | 108,37 | 112,22 | +0,035 | 1,036 |
| 10.000 | estable | 85,96 | 95,45 | +0,105 | 1,110 |
| 15.000 | estable | 76,83 | 90,56 | +0,164 | 1,179 |
| 21.000 | estable, última evaluación de SR2 | 70,94 | 87,35 | +0,208 | 1,231 |
| 25.000 | decay | 65,92 | 82,50 | +0,224 | 1,252 |

Notas de la model card: la evaluación settled es la media de las últimas tres evaluaciones (75,58; 74,97; 76,06) en los pasos 31.500, 32.000 y 32.500. El mejor valor es 74,19 en el paso 31.000. La brecha frente a SR2 se abre después del paso 2.000 y crece durante todo el entrenamiento; la decaída del learning rate no la cierra.

## Requisitos de hardware

- VRAM pico documentada en entrenamiento: 20,8 GB con batch efectivo 16 × 2, force pair recomputado en el paso hacia atrás y bloque de 512 tokens (A100 40 GB de Colab).
- VRAM de inferencia: no disponible; por tamaño (~76,4 M de parámetros) el peso en fp32 ocuparía ~305 MB y en fp16 ~153 MB, más la memoria de activaciones del integrador y de las medias móviles de contexto.
- GPU recomendadas para entrenamiento: NVIDIA A100 40 GB (configuración usada, 12,0 horas, 1,29 s por paso de mediana). No hay datos de otras GPU.
- Viabilidad en GPU de consumo: no disponible de forma explícita; por recuento de parámetros es plausible en GPU consumer con VRAM moderada, pero no consta medición en RTX 4090, RTX 3090 ni similares.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería indicada es PyTorch (`library_name: pytorch`) y no hay pesos en GGUF ni safetensors mencionados.
- Latencia y throughput: no disponibles para inferencia; el único dato de velocidad es de entrenamiento (1,29 s por paso en A100 40 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NC) | 76.387.790 | Evaluado a bloques de 512; contexto máximo no especificado | 75,54 (bloque 512) | CC-BY-4.0 | Hugging Face, 0 descargas, 0 likes |
| SR2 | 76.572.110 | Evaluado a bloques de 512; contexto máximo no especificado | 58,32 (bloque 512) | No disponible | Hugging Face (dimitarpg13) |
| SR2-NP | 76.434.307 | Evaluado a bloques de 512; contexto máximo no especificado | 58,51 (bloque 512) | No disponible | Hugging Face (dimitarpg13) |
| SR2-L1 (una capa) | 76.545.484 | Evaluado a bloques de 512; contexto máximo no especificado | 69,15 (bloque 512) | No disponible | Hugging Face (dimitarpg13) |
| gpt2-matched (transformer, L=8) | No disponible | No disponible | 49,81 (bloque 512) | No disponible | Hugging Face (dimitarpg13) |

El brazo no conservativo (gpt2-matched) obtiene 49,81, la mejor perplejidad de la serie, mientras que el brazo con término de contenido (SR2) queda en 58,32 y este brazo sin término de contenido en 75,54.

## Limitaciones y advertencias

- Un solo seed: la model card declara explícitamente que el resultado se basa en una única semilla y que el gemelo sin force pair (SR2-NP-NC) no se ha ejecutado, por lo que no está aislado cuánto aporta el término de contenido sin force pair ni el force pair sin término de contenido.
- Degradación clara frente a su gemelo: 29,5 % peor que SR2 (0,259 nats por token) con idénticos datos, calendario, lotes y semilla; la brecha crece a lo largo del entrenamiento y el decaimiento del learning rate no la reduce.
- Incapacidad de copia: según la model card, el modelo "cannot copy a repeated random sequence at all", una limitación relevante para tareas de copia o repetición fiel de contenido.
- Segunda capa casi inactiva: con solo la primera capa pierde 0,025 nats, lo que indica que la profundidad no se está aprovechando.
- Idioma: soporte declarado únicamente en inglés (en); sin capacidades multilingües documentadas.
- Riesgo de alucinación: inherente a un modelo de lenguaje de ~76 M de parámetros entrenado con 532 M de tokens; no hay mediciones de factualidad, sesgo ni toxicidad en la información disponible.
- Contexto: no se especifica la longitud máxima de contexto; las evaluaciones usan bloques de 512 y el acceso a tokens previos está acotado por canales de media móvil y por el force pair de 16 tokens.
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribución; aun así, no se recomienda su uso en producción dado el estado de investigación y la ausencia de verificaciones de robustez.
- Estado de los resultados: el valor de perplejidad está marcado como no verificado (`verified: false`) en el `model-index`.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; repo de 0,3 GB; proyecto de investigación, sin integraciones de despliegue documentadas.
- No disponibilidad de formatos: no se ofrecen pesos en GGUF ni safetensors, lo que dificulta su carga en herramientas estándar de inferencia y servidores de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-xinc-sr2
- Colección "Semantic simulation Gen 3 channels without content term": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-channels-without-content-term-6b333f885bd22c6b4909f619
- SR2 (gemelo con término de contenido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2-NP (gemelo sin force pair): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- SR2-L1 (una sola capa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Brazo gpt2-matched (transformer, L=8): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
