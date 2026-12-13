# dimitarpg13/semsimula-parflm-multixi-structured-vtheta

## Resumen

`semsimula-parflm-multixi-structured-vtheta` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro del marco "Semantic Simulation" (SemSimula). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, sin atención, en el que el estado oculto evoluciona mediante pasos de integración de Stormer-Verlet amortiguados bajo la acción de fuerzas derivadas de potenciales escalares. Esta variante concreta sustituye el potencial escalar MLP del modelo base Multi-Xi PARFLM por una mezcla de 8 pozos cuadráticos diagonales (denominada SQ3), manteniendo el potencial de pares basado en MLP.

El modelo tiene 17.335.568 parámetros totales, dimensión oculta de 256 y 8 pasos de integración, y se ha entrenado sobre el conjunto TinyStories en inglés. Su relevancia es fundamentalmente metodológica: explora una familia de arquitecturas alternativas a la atención con memoria constante en inferencia, gradientes analíticos para el potencial escalar y centros atractores semánticos legibles directamente de los parámetros, a un coste de perplejidad casi nulo frente a la variante MLP (12,27 frente a 12,10 en validación de TinyStories).

No es un modelo orientado a producción ni a uso general: es un artefacto de investigación con 22 descargas, licencia CC-BY-4.0 y un único benchmark declarado por el autor. Debe evaluarse como una prueba de concepto de modelado físico-interpretable, no como un sustituto de un LLM convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model (PARFLM) sin atención, basado en mecánica lagrangiana con integración de Stormer-Verlet amortiguada; potencial escalar estructurado SQ3 (mezcla de 8 pozos cuadráticos diagonales) más potencial de pares MLP |
| Parametros totales | 17.335.568 |
| Parametros activos | No aplica (no es MoE; el enrutamiento top-k es de vecinos, no de expertos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |
| Dimensión oculta (d) | 256 |
| Capas / pasos de integración (L) | 8 |
| Componentes de mezcla (K_mix) | 8 |
| Temperatura (tau) | 1.0 |
| Canales Xi (K_xi) | 4 |
| V_phi oculto | 128 |
| Top-k (enrutamiento disperso) | 8 |
| Gumbel tau | 1.0 (inicial), 0.3 (mínimo) |
| Modelo de masa | logfreq (lookup de sorpresa congelado) |
| Amortiguamiento gamma | 0.30 (valor almacenado) |
| Regularización lambda_V | 0.01 |
| Tamaño del repo | 0.2 GB |

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque de atención por un integrador físico. Los tokens se proyectan a un estado oculto `h` mediante embeddings con codificación posicional; a continuación, durante L=8 pasos, se calculan cuatro canales de media móvil exponencial causal (K-EMA, K_xi=4) que alimentan dos potenciales. El primero, V_theta, es una mezcla de 8 pozos cuadráticos diagonales evaluada mediante log-sum-exp con temperatura tau=1.0, cuyo gradiente respecto a `h` es analítico y en forma cerrada, lo que elimina el grafo de segundo orden para este componente. El segundo, V_phi, es un MLP estructural competitivo que puntúa pares (h_t, h_s) para todo s <= t, selecciona los 8 vecinos más relevantes mediante Gumbel-softmax y calcula su fuerza por autograd de forma dispersa. La fuerza total es la suma de ambas y se aplica en un paso de Stormer-Verlet amortiguado con gamma=0.30, seguido de LayerNorm. Los logits se obtienen con embeddings atados (`h @ E^T`).

El entrenamiento se realizó sobre TinyStories (dataset `roneneldan/TinyStories`), un corpus sintético de cuentos infantiles en inglés. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; por la naturaleza del modelo y del corpus, cabe esperar entrenamiento supervisado de siguiente token, pero este extremo no se confirma. La innovación destacable es doble: gradientes analíticos para el potencial escalar (con el consiguiente ahorro de memoria y velocidad, aproximadamente el doble de rápido en el cálculo de la fuerza de V_theta) y centros atractores semánticos explícitos, legibles directamente de los parámetros sin extracción por descenso de gradiente. Con V_phi asumiendo la mayor parte del presupuesto de fuerza, el paisaje de V_theta colapsa a un campo de sesgo casi plano (media 0.02, rango 31.4 frente a 644.9 en SPLM).

## Capacidades

- Generación de texto en inglés sobre dominio de cuentos infantiles (TinyStories); no se documentan capacidades fuera de este dominio.
- Modelado de lenguaje autorregresivo con decodificación por integración física y memoria constante en inferencia (sin caché KV, al no haber atención).
- Interpretabilidad estructural: los 8 centros atractores mu_k(xi) son legibles directamente de los parámetros, con lectura de cuencas de coste cero.
- Gradientes analíticos para el potencial escalar, con inferencia aproximadamente 2x más rápida en el cómputo de la fuerza de V_theta frente a la variante MLP.
- Enrutamiento disperso de vecinos (top-k=8) mediante Gumbel-softmax para el potencial de pares.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, matemáticas avanzadas ni modo de razonamiento con etiquetas think.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como banco de pruebas reproducible para estudiar modelos conservativos sin atención con memoria constante, comparando su perplejidad y su dinámica frente a transformers de tamaño similar sobre TinyStories.
- Estudio de interpretabilidad mecanicista: al exponer 8 centros atractores explícitos, permite analizar qué regiones del espacio latente actúan como atractores semánticos y cómo se organizan las cuencas sin necesidad de técnicas de extracción por gradiente.
- Experimentos de eficiencia en inferencia: su memoria constante y sus gradientes analíticos lo hacen adecuado para medir latencia y huella de memoria en entornos con recursos muy limitados, como CPU o GPUs de gama baja.
- Docencia y divulgación: ilustra de forma tangible conceptos de mecánica lagrangiana, potenciales escalares y dinámica amortiguada aplicados al modelado de lenguaje, con un modelo pequeño (17M parámetros) y un dataset sencillo.
- Reproducción de resultados académicos: permite replicar el benchmark declarado (perplejidad 12,27 en validación de TinyStories con SQ3 K=8) y contrastarlo con la variante MLP (12,10) para estudiar el compromiso entre interpretabilidad y calidad.
- Generación de cuentos sintéticos controlados: dentro del dominio TinyStories, puede emplearse para generar micro-relatos en inglés en pipelines de aumento de datos o pruebas de estrés de generación, siempre con expectativas ajustadas a su escala.
- Base para extensiones del marco SemSimula: sirve como punto de partida para investigadores que quieran sustituir V_theta o V_phi por otros potenciales estructurados y evaluar el impacto en perplejidad e interpretabilidad.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Modelo comparado | Valor comparado |
|---|---|---|---|---|
| TinyStories (validation) | Perplejidad (SQ3 K=8) | 12,27 | Multi-Xi PARFLM con V_theta MLP | 12,10 |

El autor declara una brecha de 0,17 puntos de perplejidad (0,6% de entropía cruzada excedente) frente a la variante MLP, que califica de "esencialmente gratuita". El resultado figura como no verificado (`verified: false`) en el model-index. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 17,3M parámetros en precisión completa (fp32) el peso ronda los 69 MB, y en fp16 unos 35 MB, por lo que la huella de pesos es mínima. La memoria de activaciones depende de la longitud de secuencia y del grafo de V_phi, no cuantificado en la información.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente en términos de pesos; no se especifican recomendaciones del autor (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo; también es viable en CPU para experimentación.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es poco probable que estos motores lo soporten sin adaptación.
- Latencia y throughput estimados: no disponibles; el autor solo indica que el cálculo de la fuerza de V_theta es aproximadamente 2x más rápido que en la variante MLP gracias al gradiente analítico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (TinyStories val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-parflm-multixi-structured-vtheta (este) | 17,3M | No disponible | 12,27 | CC-BY-4.0 | Hugging Face |
| semsimula-parflm-multixi (V_theta MLP) | No disponible en la información | No disponible | 12,10 | No disponible en la información | Hugging Face |
| Transformers pequeños sobre TinyStories (p. ej. GPT-Neo pequeño) | Del orden de decenas de millones | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con la variante MLP del mismo marco, que ofrece 0,17 puntos menos de perplejidad a cambio de perder interpretabilidad de los atractores y velocidad en el cálculo de la fuerza. No se dispone de datos verificables para comparar con transformers convencionales de tamaño similar sobre TinyStories en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso general; su dominio es TinyStories y su calidad fuera de él no está evaluada.
- Sesgos conocidos: no documentados por el autor, pero el entrenamiento sobre cuentos infantiles sintéticos en inglés limita y sesga fuertemente la distribución de salida.
- Riesgo de alucinación: no cuantificado; en un modelo de 17M parámetros entrenado en un corpus restringido, la generación fuera de dominio será con toda probabilidad incoherente.
- Limitaciones de idioma: solo inglés; no hay soporte multilingüe declarado.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide planificar su uso en secuencias largas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para tales fines.
- Caveat de amortiguamiento: el autor advierte que el valor almacenado de gamma (0.30) no equivale al amortiguamiento efectivo, ya que la energía cinética decae más despacio de lo que predice la fricción sola; la lectura correcta es fricción menos el trabajo de las fuerzas, no un coeficiente de fricción.
- Benchmark no verificado: el único resultado de perplejidad figura como `verified: false`, por lo que conviene tratarlo como declaración del autor y no como dato auditado.
- Ecosistema: al no ser un transformer, no se integra con los motores de inferencia habituales (vLLM, llama.cpp, TGI) sin trabajo de adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi-structured-vtheta
- Variante base Multi-Xi PARFLM: https://huggingface.co/dimitarpg13/semsimula-parflm-multixi
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
