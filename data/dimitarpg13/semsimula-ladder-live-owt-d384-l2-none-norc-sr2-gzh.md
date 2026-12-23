# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh` es un modelo de lenguaje de investigación desarrollado por el usuario dimitarpg13 dentro de la serie "Semantic Simulation" (SemSimula), un programa experimental que explora alternativas a la arquitectura transformer. El modelo no emplea bloques de atención: representa cada token como una partícula con masa que evoluciona bajo un potencial escalar conservativo, integrada mediante mecánica lagrangiana de segundo orden (integrador BAOAB) en un espacio de Fock. Esta variante concreta (SR2 con ratio de amortiguación ζ(h) aprendida por token) investiga cómo afecta la amortiguación de los modos rígidos del potencial a la perplejidad final.

El modelo tiene 384 dimensiones de estado, 2 capas y se entrenó sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), semilla 0. Su relevancia es puramente científica: forma parte de un estudio pre-registrado de ablación de mecanismos ("ladder study") que compara variantes de amortiguación bajo arquitectura, corpus, calendario y semilla idénticos. La conclusión del autor es que la amortiguación ligera de SR2 (γ₀ = 0.1) es el mejor punto medido, y que añadir amortiguación aprendida empeora la perplejidad en un 1,7 % (59,29 frente a 58,32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo basado en potencial escalar y mecánica lagrangiana de segundo orden (integrador BAOAB, espacio de Fock, geometría riemanniana con métrica de Jacobi) |
| Parametros totales | No disponible (el repo ocupa 0,3 GB; la cabeza de amortiguación añade 24.705 parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería `pytorch`) |

## Arquitectura y entrenamiento

El modelo sustituye la autoatención por una dinámica física: cada token se integra como una partícula amortiguada bajo un potencial gaussiano anisotrópico, y las 16 direcciones más rígidas del potencial de cada token se integran exactamente como osciladores amortiguados a una tasa base γ₀ = 0,1 (amortiguación ligera, ratio total ≈ 0,03 en el modo más rígido de un token típico). La innovación de esta variante es una "cabeza de amortiguación" (`damping head`): un mapa lineal de 384 entradas a 64 unidades ocultas, activación GELU y un mapa lineal a un escalar s(h), con 24.705 parámetros en total. El ratio se define como ζ(h) = 0,005 × exp(s(h)), con tope en 10, y cada modo rígido i se amortigua a la tasa γ₀ + 2ζ(h)ωᵢ dentro del mismo flujo exacto de SR2; el resto de direcciones mantiene γ₀.

La última capa de la cabeza se inicializa a cero, de modo que al arranque ζ = 0,005 para todos los tokens (ratio total ≈ 0,03, frente a 0,026 de SR2) y el modelo es bit-idéntico a la forma de SR3 con ese ratio fijo. La parametrización exponencial garantiza que la amortiguación solo pueda añadirse, nunca reducirse por debajo de la de SR2. Una única cabeza sirve a las dos capas, leyendo la entrada de cada una; ζ se calcula una vez por paso de capa y se mantiene fijo durante él. El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con el calendario y la semilla 0 del ladder de Gen 3. El autor reporta 0 disparos del watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en todas las auditorías y norma de gradiente máxima de 1,16. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`).
- Modelado de lenguaje a nivel de token con ventana de bloque de 512 tokens en evaluación.
- Amortiguación adaptativa por token: la cabeza aprende a modular la amortiguación de los modos rígidos según el estado del token (mediana del ratio 0,56 en capa 0 y 0,36 en capa 1).
- Integración exacta de las 16 direcciones más rígidas del potencial por token.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de comparación controlado (misma arquitectura, corpus, calendario y semilla que SR2, FO-b y SR3-crit) para estudiar el efecto de la amortiguación sobre la perplejidad.
- Reproducción de estudios pre-registrados: permite verificar las hipótesis GH7, GH6, GH8, GH9 y GH2 declaradas en `SR_Series_Settling_and_Refinement.md` con el mismo presupuesto de tokens.
- Ablación de mecanismos en modelos basados en energía: la cabeza de amortiguación es un componente aislado de 24.705 parámetros que se puede activar, desactivar o sustituir por una regla fija para medir su contribución.
- Experimentos de dinámica lagrangiana aplicada a NLP: el integrador BAOAB y la métrica de Jacobi permiten estudiar estabilidad numérica y oscilación de modos en el entrenamiento.
- Docencia y divulgación de modelos físicos de lenguaje: ilustra cómo un potencial escalar y un amortiguador por token pueden sustituir a la atención en un modelo de 384 dimensiones.
- Generación de texto exploratoria en inglés a pequeña escala: con 683 descargas y un repo de 0,3 GB, es viable en hardware de consumo para pruebas cualitativas, aunque no está pensado para producción.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre OpenWebText, split de validación, perplejidad con bloque de 512:

| Modelo | Amortiguación del modo más rígido | Perplejidad asentada | Frente a SR2 |
|---|---|---|---|
| SR2 | ligera: γ₀ = 0,1, ratio total ≈ 0,03 | 58,32 | — |
| Aprendida ζ(h) (este modelo) | moderada: ratios totales ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7 % |
| FO-b | límite sobreamortiguado: sin velocidad en ninguna dirección | 61,16 | +4,9 % |
| SR3-crit | crítica: ratio total ≈ 1,03 | 63,28 | +8,5 % |

Detalles del resultado de este modelo: perplejidad asentada 59,29 (media de las tres últimas evaluaciones: 59,16, 59,33, 59,38); mejor valor 57,31 en el paso 31.000. Verificación de hipótesis pre-registradas: GH7 (dentro del 2 % de SR2, predicha al 55 %) acertada con +1,7 %; GH6 (mediana de ζ por debajo de 0,3 en ambas capas, predicha al 60 %) fallada (0,56 y 0,36); GH8 (superar a SR2 en un 1 % o más, predicha al 25 %) fallada; GH9 (mediana de una capa al menos 3 veces la de la otra, predicha al 40 %) fallada (1,6); GH2 (correlación de ζ con la fracción anarmónica por debajo de 0,2 en ambas capas, predicha al 55 %) fallada (+0,27 y −0,17). No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,3 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se detalla el tamaño exacto en parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del repo (0,3 GB), pero no confirmada en la información disponible.
- Opciones de despliegue: el modelo es PyTorch puro (`library_name: pytorch`) y no transformer; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (OWT, bloque 512) | Licencia |
|---|---|---|---|---|---|
| Este modelo (SR2 + ζ(h) aprendida) | Lagrangiana de 2.º orden, sin atención | No disponible (repo 0,3 GB) | No disponible | 59,29 | CC-BY-4.0 |
| SR2 | Lagrangiana de 2.º orden, sin atención | No disponible | No disponible | 58,32 | No disponible |
| FO-b | Lagrangiana de 1.er orden (límite sobreamortiguado) | No disponible | No disponible | 61,16 | No disponible |
| SR3-crit | Lagrangiana de 2.º orden, amortiguación crítica | No disponible | No disponible | 63,28 | No disponible |

Los tres modelos comparables pertenecen a la misma serie del mismo autor y comparten arquitectura, corpus, calendario y semilla, por lo que la comparación es directamente controlada. No se dispone de datos de modelos de la misma categoría fuera de la serie SemSimula.

## Limitaciones y advertencias

- Modelo estrictamente de investigación: no está destinado a producción ni a tareas de usuario final.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Perplejidad peor que la variante de referencia SR2 (+1,7 %); el autor concluye que la amortiguación ligera de SR2 es el mejor punto medido.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`).
- Tres de las cinco hipótesis pre-registradas fallaron (GH6, GH8, GH9, GH2), lo que indica que el comportamiento aprendido de ζ(h) no se ajusta a lo esperado.
- Sin soporte documentado de tool calling, agentes, visión ni modo de pensamiento; no apto para pipelines de agentes.
- Longitud de contexto no especificada; la evaluación se realizó con bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero al ser un artefacto de investigación sin garantías de calidad, su uso en producción no está recomendado.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Modelo de referencia SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Variante SR3-crit: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Colección de amortiguación dependiente de posición: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3 (ladder de OpenWebText): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección de primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
