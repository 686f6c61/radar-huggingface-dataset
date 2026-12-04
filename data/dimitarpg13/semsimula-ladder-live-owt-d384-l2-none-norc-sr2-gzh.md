# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la serie "Semantic Simulation" (SemSimula). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, donde cada token se integra como una partícula amortiguada dentro de un potencial escalar. Este brazo concreto (SR2 con ratio de amortiguamiento aprendido por token, ζ(h)) es un experimento de ablación de mecanismo dentro de un estudio pre-registrado en escalera sobre OpenWebText.

El modelo tiene una dimensión oculta de 384 y 2 capas, y se entrena sobre exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con semilla 0. Su relevancia es fundamentalmente metodológica: forma parte de una comparativa controlada de cuatro variantes de amortiguamiento con la misma arquitectura, corpus, calendario y semilla, lo que permite aislar el efecto de una sola decisión de diseño sobre la perplejidad de validación.

El resultado principal es negativo para esta variante: la perplejidad asentada es 59,29 frente a 58,32 de SR2, un 1,7% peor. El autor interpreta que, cuando se le da libertad, el modelo elige un amortiguamiento moderado (ratio mediana 0,56 en la capa 0 y 0,36 en la capa 1), mantiene la oscilación y pierde el liderazgo que tenía durante la fase de learning rate alto. Es un modelo de investigación, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no transformer, sin atención, basado en mecánica lagrangiana de segundo orden con potencial escalar anisotrópico gaussiano; integración con flujo exacto (BAOAB) y espacio de Fock |
| Parametros totales | No disponible (repo de 0,3 GB; la cabeza de amortiguamiento añade 24.705 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch); safetensors no confirmado |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo ("conservative-language-model") que sustituye la atención por un sistema dinámico: cada token se integra como una partícula amortiguada en un potencial escalar, con las 16 direcciones más rígidas de cada token tratadas como osciladores amortiguados a una tasa base γ₀ = 0,1. La inferencia es de memoria constante y sin atención (attention-free). El modelo usa integración BAOAB (cfc, baoab en las etiquetas) y geometría riemanniana con métrica de Jacobi, geodesias riemannianas y potencial gaussiano anisotrópico, dentro de un espacio de Fock. La variante aquí descrita añade una cabeza de amortiguamiento: un mapa lineal de 384 a 64 unidades ocultas, GELU y un mapa lineal a un escalar s(h), con 24.705 parámetros. El ratio es ζ(h) = 0,005 × exp(s(h)), limitado a 10, y cada modo rígido i se amortigua a tasa γ₀ + 2 ζ(h) ωᵢ dentro del mismo flujo exacto de SR2. La última capa de la cabeza se inicializa a cero, de modo que al inicio el modelo es bit-idéntico a la forma de SR3 a ese ratio fijo; la exponencial garantiza que el amortiguamiento nunca cae por debajo del de SR2. Una sola cabeza sirve a ambas capas, leyendo la entrada de cada capa, y ζ se calcula una vez por paso de capa y se mantiene fijo durante él.

Entrenamiento: 532.480.000 tokens de OpenWebText (Skylion007/openwebtext), 32.500 pasos × 32 × 512, semilla 0, mismo calendario que la escalera Gen 3. No se menciona RLHF ni DPO. El estudio es pre-registrado (documento SR_Series_Settling_and_Refinement.md) con hipótesis GH2, GH6, GH7, GH8 y GH9 y probabilidades asignadas de antemano. Salud del entrenamiento: 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en cada auditoría y norma de gradiente máxima de 1,16.

## Capacidades

- Generación de texto autorregresiva en inglés sobre el corpus OpenWebText.
- Modelado de lenguaje a nivel de token con perplejidad de validación medida (59,29 a bloque 512, media de las tres últimas evaluaciones: 59,16, 59,33, 59,38).
- Amortiguamiento adaptativo por token: la cabeza aprende a modular la tasa de amortiguamiento de los modos rígidos según el estado del token.
- Inferencia de memoria constante, sin atención, lo que evita el coste cuadrático de contexto de un transformer.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio, modo de razonamiento ni etiquetas think.
- Multilingüismo: solo inglés declarado.
- Capacidad experimental: sirve como brazo de ablación para estudiar el eje de amortiguamiento frente a SR2, FO-b y SR3-crit.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo permite estudiar si la dinámica lagrangiana amortiguada puede competir con la atención en modelado de lenguaje, usando la perplejidad de validación como métrica controlada.
- Ablación de mecanismos pre-registrada: sirve para contrastar hipótesis fijadas de antemano (GH2, GH6, GH7, GH8, GH9) sobre el efecto del amortiguamiento aprendido, con un diseño que comparte arquitectura, corpus, calendario y semilla con los otros brazos.
- Reproducción de experimentos: al estar el presupuesto de tokens y el calendario documentados (532.480.000 tokens, 32.500 pasos), un investigador puede replicar el entrenamiento y verificar la perplejidad asentada.
- Estudio de la dinámica interna: la cabeza de amortiguamiento expone un ratio ζ(h) por token y capa, útil para analizar cómo el modelo distribuye el amortiguamiento entre tokens y su relación con la fracción anarmónica del potencial.
- Docencia y divulgación sobre modelos físicos: el modelo ilustra de forma concreta cómo se integra un potencial escalar con BAOAB y geometría riemanniana en un modelo de lenguaje.
- Evaluación de eficiencia de inferencia: su carácter attention-free y de memoria constante lo hace adecuado para medir costes de inferencia en secuencias largas dentro de entornos de investigación.
- No se recomienda para atención al cliente, generación de código en producción ni pipelines de CI/CD: no hay evidencia de tool calling ni de calidad suficiente para esos escenarios.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, asentada) | OpenWebText, validation | 59,29 |

Comparativa interna del eje de amortiguamiento (misma arquitectura, corpus, calendario y semilla):

| Brazo | Amortiguamiento del modo más rígido de un token típico | Perplejidad asentada | Frente a SR2 |
|---|---|---|---|
| SR2 | Ligero: γ₀ = 0,1, ratio total ≈ 0,03 | 58,32 | — |
| ζ(h) aprendido (este modelo) | Moderado: ratios totales ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7% |
| FO-b | Límite sobreamortiguado: sin velocidad en ninguna dirección | 61,16 | +4,9% |
| SR3-crit | Crítico: ratio total ≈ 1,03 | 63,28 | +8,5% |

Mejor perplejidad alcanzada por este modelo: 57,31 en el paso 31.000. Resultados de las hipótesis pre-registradas: GH7 (dentro del 2% de SR2, llamado al 55%): acierto (+1,7%); GH6 (mediana de ζ por debajo de 0,3 en ambas capas, llamado al 60%): fallo (0,56 y 0,36); GH8 (superar a SR2 en un 1% o más, llamado al 25%): fallo; GH9 (mediana de una capa al menos 3 veces la de la otra, llamado al 40%): fallo (1,6); GH2 (correlación de ζ con la fracción anarmónica por debajo de 0,2 en ambas capas, llamado al 55%): fallo (+0,27, −0,17).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,3 GB, lo que sugiere que los pesos caben holgadamente en cualquier GPU consumer moderna, pero el tamaño exacto de parámetros no se declara.
- GPU recomendadas: no disponible; por tamaño de repo, una GPU consumer de gama media o alta (por ejemplo, RTX 3060 en adelante) sería suficiente para cargar los pesos, aunque no hay datos de rendimiento.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo; sin cifras oficiales de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch no transformer y sin atención, no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el despliegue requeriría el código de inferencia propio del proyecto SemSimula.
- Latencia y throughput: no disponibles. La inferencia es de memoria constante, lo que en principio favorece secuencias largas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh (este) | No disponible (repo 0,3 GB) | No disponible | 59,29 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 | No disponible | No disponible | 58,32 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob | No disponible | No disponible | 61,16 | CC-BY-4.0 | Hugging Face |
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3 | No disponible | No disponible | 63,28 | CC-BY-4.0 | Hugging Face |

No se dispone de comparación con transformers de tamaño similar en la información proporcionada; los únicos comparables documentados son los otros brazos de la misma escalera.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni se han evaluado capacidades de instrucción, diálogo o código.
- Perplejidad peor que SR2 (+1,7%): el amortiguamiento aprendido no mejora el resultado base en este presupuesto y configuración.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no evaluado; al ser un modelo de modelado de lenguaje puro sobre OpenWebText, no hay ajuste por instrucciones ni salvaguardas documentadas.
- Sesgos: no se documenta ningún análisis de sesgos; el corpus OpenWebText hereda los sesgos de los enlaces de Reddit de los que se extrajo.
- Longitud de contexto: no declarada; las evaluaciones se hacen a bloque 512, por lo que no hay garantías más allá de esa longitud.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no ofrece garantías de calidad para tales usos.
- Ecosistema: al no ser transformer ni usar atención, no es compatible con las herramientas estándar de despliegue (vLLM, TGI, llama.cpp, Ollama); requiere el código propio del proyecto.
- Resultados de benchmarks no verificados (`verified: false`) y procedentes del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Brazo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Brazo SR3-crit: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Colección de amortiguamiento dependiente de posición (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección de la escalera OpenWebText (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección de primer vs segundo orden (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro (SR_Series_Settling_and_Refinement.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
