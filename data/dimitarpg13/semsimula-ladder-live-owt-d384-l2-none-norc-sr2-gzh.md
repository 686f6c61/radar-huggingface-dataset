# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la serie "Semantic Simulation" (semsimula). No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, en el que cada token se integra como una partícula amortiguada dentro de un potencial escalar, con inferencia de memoria constante y sin mecanismo de atención. Esta variante concreta (SR2 con ratio de amortiguamiento aprendido por token, ζ(h)) es un brazo de ablación de un estudio en escalera ("ladder study") pre-registrado sobre OpenWebText.

El modelo tiene dimensión oculta d=384, 2 capas y añade una pequeña cabeza de amortiguamiento de 24.705 parámetros que lee el estado de cada token y ajusta cuánto se amortiguan sus modos rígidos. Se entrenó exactamente con 532.480.000 tokens (32.500 pasos × 32 × 512), con semilla 0, y alcanza una perplejidad de validación de 59,29 en bloques de 512 tokens, un 1,7% por detrás de su referencia SR2 (58,32).

Su relevancia es fundamentalmente científica: forma parte de una comparativa controlada que mide cómo afecta el amortiguamiento de los modos oscilatorios a la perplejidad, con hipótesis pre-registradas y resultados publicados, lo que lo convierte en un caso de estudio reproducible de arquitecturas alternativas al transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo basado en mecánica lagrangiana (integración de segundo orden tipo BAOAB, potencial gaussiano anisotrópico, espacio de Fock) |
| Parametros totales | No disponible (el repo ocupa 0,3 GB; la cabeza de amortiguamiento añade 24.705 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia "Semantic Simulation": en lugar de atención, integra cada token como una partícula amortiguada bajo un potencial escalar, resolviendo de forma exacta las 16 direcciones más rígidas del potencial de cada token como osciladores amortiguados a una tasa base γ₀ = 0,1. La variante gzh añade una cabeza de amortiguamiento (mapa lineal 384→64, GELU, mapa lineal 64→1; 24.705 parámetros) que produce un escalar s(h) por token; el ratio se define como ζ(h) = 0,005 × exp(s(h)), con tope de 10, y cada modo rígido i se amortigua a la tasa γ₀ + 2 ζ(h) ωᵢ dentro del mismo flujo exacto. La última capa de la cabeza se inicializa a cero, de modo que en el arranque el modelo es equivalente a SR2/SR3 con ratio fijo, y la parametrización exponencial garantiza que el amortiguamiento nunca sea inferior al de SR2. Una única cabeza sirve a ambas capas, leyendo la entrada de cada una, y ζ se calcula una vez por paso de capa.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), el mismo presupuesto y calendario que el resto de la escalera Gen 3, con semilla 0. El estudio está pre-registrado (nota SR_Series_Settling_and_Refinement.md en el repositorio de GitHub semsimula-paper): de las hipótesis GH7, GH6, GH8, GH9 y GH2, solo GH7 resultó acertada (dentro del 2% de SR2, predicha al 55%; resultado +1,7%). El seguimiento de salud del entrenamiento registró 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en todas las auditorías y norma de gradiente máxima de 1,16.

## Capacidades

- Generación de texto en inglés mediante pipeline text-generation.
- Modelo de lenguaje autorregresivo con inferencia de memoria constante (sin caché KV, al no usar atención).
- Integración física explícita de segundo orden con amortiguamiento dependiente de la posición y aprendido por token.
- Capacidad de oscilación interna controlada: el modelo aprendió a mantener modos oscilatorios (ratio mediano de amortiguamiento 0,56 en la capa 0 y 0,36 en la capa 1).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Multilingüismo: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como brazo de ablación controlado para medir el efecto del amortiguamiento aprendido por token frente a amortiguamiento fijo (SR2, FO-b, SR3-crit), con el mismo corpus, calendario y semilla.
- Reproducción de estudios pre-registrados: el modelo y su nota de pre-registro permiten verificar hipótesis declaradas de antemano (GH7 acertada al 55%, GH6/GH8/GH9/GH2 falladas), útil para metodología científica en ML.
- Análisis de dinámica de entrenamiento: los ratios ζ(h) aprendidos por capa (0,56 y 0,36) permiten estudiar cómo el modelo distribuye amortiguamiento entre direcciones rígidas y por qué el amortiguamiento ligero de SR2 rinde mejor.
- Experimentos de inferencia con memoria constante: al no requerir caché KV, puede emplearse en entornos con restricciones de memoria donde un transformer equivalente tendría coste creciente con la longitud.
- Docencia y divulgación de modelos basados en energía y mecánica lagrangiana: implementación de referencia en PyTorch de un LM conservativo con potencial gaussiano anisotrópico y espacio de Fock.
- Base para modelos de física informada en NLP: el formalismo (potencial escalar, geodésicas riemannianas, métrica de Jacobi) puede extenderse a otras tareas de modelado de secuencias.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad de validación (OpenWebText, bloque 512) | 59,29 | Media de las tres últimas evaluaciones cada 500 pasos: 59,16 / 59,33 / 59,38 |
| Mejor perplejidad observada | 57,31 | Paso 31.000 |

Comparativa del eje de amortiguamiento (misma arquitectura, corpus, calendario y semilla):

| Brazo | Amortiguamiento del modo más rígido | Perplejidad establecida | Frente a SR2 |
|---|---|---:|---:|
| SR2 | Ligero: γ₀ = 0,1, ratio total ≈ 0,03 | 58,32 | — |
| Aprendido ζ(h) (este modelo) | Moderado: ratios ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7% |
| FO-b | Límite sobreamortiguado: sin velocidad | 61,16 | +4,9% |
| SR3-crit | Crítico: ratio total ≈ 1,03 | 63,28 | +8,5% |

Conclusión del autor: más amortiguamiento de los modos rígidos empeora la perplejidad; el amortiguamiento ligero de SR2 es el mejor punto medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,3 GB, lo que sugiere que el modelo cabe holgadamente en cualquier GPU de consumo, aunque no se publican cifras de VRAM.
- GPU recomendadas: no disponibles; por tamaño (d=384, 2 capas) es previsible que funcione en GPUs de consumo como RTX 3060/4060 o superiores, sin datos confirmados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch, por lo que el despliegue sería mediante código PyTorch propio (no hay pesos GGUF ni safetensors indicados).
- Latencia y throughput: no disponibles. La inferencia es de memoria constante al no usar atención, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad OWT (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula SR2 (referencia) | No disponible (d=384, 2 capas) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula SR2-gzh (este) | No disponible (+24.705 en cabeza) | No disponible | 59,29 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula SR2-FO-b | No disponible | No disponible | 61,16 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula SR2-SR3-crit | No disponible | No disponible | 63,28 | CC-BY-4.0 | Hugging Face (dimitarpg13) |

No se dispone de comparación con transformers convencionales del mismo tamaño en la información proporcionada; los únicos comparables documentados son los otros brazos de la misma escalera.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción; su propósito es la ablación controlada de un mecanismo.
- Solo inglés; no hay soporte multilingüe documentado.
- Perplejidad de 59,29 en OpenWebText, superior a la de SR2 (58,32): el amortiguamiento aprendido no mejora la referencia.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad; al entrenarse en OpenWebText (texto web sin filtrar) es previsible que herede sesgos del corpus, aunque no se cuantifican.
- Longitud de contexto no especificada; las evaluaciones se hicieron con bloques de 512 tokens, por lo que el comportamiento con secuencias más largas no está documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías, su uso en producción no está respaldado por evaluaciones de robustez.
- No hay pesos en formatos de despliegue estándar (GGUF, safetensors) ni integración con servidores de inferencia; requiere ejecutar código PyTorch del autor.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Modelo de referencia SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Brazo SR3-crit: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Colección position-dependent-damping: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de pre-registro SR_Series_Settling_and_Refinement.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
