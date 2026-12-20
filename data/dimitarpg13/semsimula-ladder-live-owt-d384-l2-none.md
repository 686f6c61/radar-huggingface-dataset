# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none

## Resumen

`semsimula-ladder-live-owt-d384-l2-none` es un modelo de lenguaje de investigación de 76,8 millones de parámetros desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (Generation 3). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potenciales escalares (Fock-PARFLM), libre de atención, con inferencia de memoria constante y métrica de Jacobi en geometría riemanniana. El modelo se entrenó sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512) y una longitud de bloque de 512.

Su relevancia es fundamentalmente metodológica: forma parte de un estudio de ablación pre-registrado ("ladder study") que compara brazos con el mismo presupuesto de tokens, corpus y tokenizador. Esta variante concreta (L=2, sin campo de intercambio, con canal inverso activo) es la primera de la generación 3 con gradientes "vivos" en Vφ y ξ, lo que reduce la perplejidad de validación un 20,7% respecto a su gemelo de la generación 2 (66,98 → 53,12). El resultado se sitúa en 1,066× la perplejidad de un GPT-2 emparejado en presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM (modelo de lenguaje conservativo, no transformer, sin atención, mecánica lagrangiana, potencial gaussiano anisotrópico) |
| Parametros totales | 76,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | bloque de entrenamiento y evaluación de 512 tokens; longitud máxima de contexto no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un Fock-PARFLM: un modelo de lenguaje conservativo donde la fuerza sobre cada token se define como el gradiente de un potencial escalar Vθ(ξ, h) + Vφ en las coordenadas del propio token, con el contexto fijado, más la fuerza del canal inverso de registro a token. Incorpora registros virtuales ("virtual-registers"), espacio de Fock, potencial gaussiano anisotrópico, integración mediante BAOAB y métrica de Jacobi sobre geometría riemanniana. La inferencia es de memoria constante y sin mecanismo de atención.

El entrenamiento usó OpenWebText (split de validación para evaluación) con 32.500 pasos de 32 secuencias de 512 tokens, es decir, 532.480.000 tokens, el mismo presupuesto que todos los brazos de la generación 2 y el GPT-2 emparejado. La innovación de esta generación 3 es que todos los caminos de gradiente aplicables están "vivos": el gradiente de la pérdida llega a tokens anteriores a través de Vφ (como fuentes de pares) y de ξ (canales de contexto). En la generación 2 ambos desacoplaban sus fuentes y los tokens anteriores nunca se entrenaban como contexto. El autor verificó antes del entrenamiento que el forward es bit-idéntico (máx. |Δlogit| = 0) y que el gradiente desde un paso de capa hacia tokens anteriores pasa de exactamente 0 a no nulo. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés, con evaluación de perplejidad sobre OpenWebText.
- Modelo de investigación para estudios de ablación de mecanismos (canal inverso, campo de intercambio, profundidad L, potencial de atención).
- Inferencia de memoria constante gracias a la ausencia de atención.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como brazo de control en estudios de ablación pre-registrados para medir el efecto del convenio de gradientes y de la profundidad L sobre la perplejidad, con presupuesto de tokens idéntico entre brazos.
- Reproducción de experimentos de física computacional aplicada al lenguaje: el modelo permite validar implementaciones de integradores BAOAB, métrica de Jacobi y potenciales gaussianos anisotrópicos en un pipeline de PyTorch.
- Evaluación de eficiencia de memoria en inferencia: al ser libre de atención y de memoria constante, es adecuado para probar despliegues con presupuesto de memoria fijo en secuencias largas dentro de su ventana de 512 tokens.
- Estudio de la contribución del canal inverso: comparando este modelo con su gemelo de la generación 2 (66,98 de perplejidad) se cuantifica el efecto de propagar gradientes a tokens anteriores como contexto.
- Benchmark de perplejidad en OpenWebText: puede usarse como referencia de 53,12 en la escalera de modelos SemSimula para calibrar nuevos brazos (L=4, attention_potential, conservative-only).
- Docencia y divulgación sobre modelos de energía y mecánica lagrangiana: el modelo ilustra de forma concreta cómo un potencial escalar y un integrador simpléctico pueden sustituir a la atención en un LM.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Perplejidad (OpenWebText, val, bloque 512) | vs GPT-2 | Parámetros |
|---|---:|---:|---:|
| **semsimula-ladder-live-owt-d384-l2-none (este modelo, L=2)** | **53,12** | **1,066×** | 76,8 M |
| no-exchange, live gradients, L=4 (Gen 3) | 50,10 | 1,006× | 76,8 M |
| attention_potential, everything live (Gen 3, L=2) | 54,21 | 1,088× | 77,4 M |
| attention_potential con routing endurecido (Gen 3, L=2) | 52,90 | 1,062× | 77,4 M |
| conservative-only, live gradients (Gen 3, L=2) | 57,76 | 1,160× | 76,6 M |
| attention_potential, live exchange field (Gen 2 probe, L=2) | 61,11 | 1,227× | 77,4 M |
| arm attention (Gen 2, L=2) | 63,51 | 1,275× | 77,4 M |
| no-exchange, fuentes desacopladas (Gen 2, L=2) | 66,98 | 1,345× | 76,8 M |
| gpt2-matched (L=8) | 49,81 | 1,000× | 33,7 M |

Notas del autor: la perplejidad "settled" es la media de las tres últimas evaluaciones (53,01; 53,29; 53,07); mejor valor 51,27 en el paso 31.000; final 53,07. El modelo ve exactamente 532.480.000 tokens de entrenamiento, igual que todos los brazos comparados. La profundidad L=4 mejora un 5,7% respecto a L=2 a coste de 1,9× por paso (3,12 frente a 1,64 s/paso). Pre-registro: punto 53, banda 50–57, con acierto en el punto; Vφ inerte (|share| < 0,05), valor −0,0002; ω·dt mediano 3,40 dentro de [3,3; 4,2]. Salud del entrenamiento: 0 watchdog, 0 picos, 0,2% de clip-hit (1 de 650 pasos registrados, norma máxima 1,01), una sesión de Colab, 1,64 s/paso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,8 M de parámetros en fp32 el peso ocupa aproximadamente 0,3 GB, y el repositorio completo pesa 0,6 GB.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una sesión de Colab, lo que sugiere que cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, por tamaño (76,8 M de parámetros), aunque el autor no detalla modelos concretos.
- Opciones de despliegue: no disponible; la librería declarada es PyTorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; el entrenamiento reporta 1,64 s/paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| semsimula-ladder-live-owt-d384-l2-none (este) | 76,8 M | 512 (bloque) | 53,12 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l4-none | 76,8 M | 512 (bloque) | 50,10 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-none (Gen 2) | 76,8 M | 512 (bloque) | 66,98 | CC-BY-4.0 | Hugging Face |
| gpt2-matched (L=8) | 33,7 M | 512 (bloque) | 49,81 | no disponible | Hugging Face |

La comparativa se limita a los brazos de la propia escalera SemSimula; no se han publicado comparaciones con modelos externos de la misma categoría (no transformers libres de atención) en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no está ajustado por instrucciones ni RLHF; no debe usarse como asistente conversacional en producción.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Ventana de contexto de 512 tokens en entrenamiento y evaluación; no se documenta soporte para secuencias más largas.
- Riesgo de alucinación no evaluado; no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K) en la información disponible.
- Sesgos conocidos: no disponible; el corpus es OpenWebText, con los sesgos habituales de texto web en inglés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es un artefacto de investigación sin garantías de calidad.
- Perplejidad de validación no verificada (`verified: false` en el model-index).
- El resultado depende de un convenio de gradientes específico (`vphi_grad_path='live'`, `xi_grad_path='live'`); cambios en la implementación pueden alterar el comportamiento.
- No se documentan formatos de cuantización ni soporte en motores de inferencia estándar, lo que complica el despliegue fuera de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Gemelo Gen 2 (no-exchange): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo L=4 Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Brazo attention_potential Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Brazo attention_potential con routing endurecido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Brazo conservative-only Gen 3: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Brazo attention_potential con campo de intercambio vivo (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo attention (Gen 2): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
