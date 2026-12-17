# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario `dimitarpg13`, perteneciente a la serie SemSimula Gen 3. No es un transformer: se trata de un modelo sin atención (*attention-free*) que integra cada token como una partícula amortiguada dentro de un potencial escalar, usando mecánica lagrangiana y geometría riemanniana. El problema que aborda es de investigación fundamental: medir cómo afecta el amortiguamiento de los modos rígidos del potencial a la perplejidad en generación de texto.

En concreto, este checkpoint es la variante SR3-crit de SR2: aplica amortiguamiento crítico (tasa γ₀ + 2ωᵢ) a los 16 modos más rígidos de cada token, manteniendo la velocidad entre capas y sin añadir parámetros nuevos. El resultado declarado por el autor es una perplejidad de validación de 63,28 en OpenWebText (bloque 512), un 8,5 % peor que SR2 (58,32), lo que sugiere que la oscilación de los modos rígidos —y no la inercia en sí— es lo que aporta rendimiento al modelo de segundo orden.

Es relevante ahora como evidencia de ablación pre-registrada dentro de una línea de investigación sobre alternativas no-transformer con memoria constante en inferencia, no como modelo listo para producción. El repositorio ocupa 0,3 GB y acumula 708 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free, conservative language model (integración de partículas amortiguadas con potencial escalar; segundo orden con amortiguamiento crítico de modos rígidos) |
| Parametros totales | No disponible (la model card indica que no se añaden parámetros respecto a SR2, pero no publica el recuento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan a bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (`library_name: pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sustituye la atención por un núcleo conservativo: cada token se integra como una partícula bajo un potencial escalar, con un flujo amortiguado exacto sobre los 16 modos más rígidos del potencial de cada token. SR2 aplica una tasa base γ₀ = 0,1 a todos los modos; esta variante SR3-crit fija la tasa de cada modo rígido en γ₀ + 2ωᵢ (amortiguamiento crítico, ratio total ≈ 1,03 en el modo más rígido de un token típico), conserva la velocidad entre capas y deja γ₀ en las direcciones restantes. El integrador emplea sub-pasos A para el flujo amortiguado exacto y un paso de fricción en el O-step para el complemento; los tags mencionan BAOAB, potencial gaussiano anisotrópico, espacio de Fock y geodésicas riemannianas con métrica de Jacobi como componentes de la familia.

El entrenamiento se realizó sobre OpenWebText (`Skylion007/openwebtext`) con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), la misma semilla (seed 0), corpus y calendario que el resto de la escalera Gen 3. La model card reporta salud de ejecución limpia: 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en todas las auditorías y norma de gradiente máxima inferior a 2. El experimento estaba pre-registrado en notas del repositorio `semsimula-paper`.

## Capacidades

- Generación de texto autoregresiva en inglés, con memoria constante en inferencia (sin caché KV de atención).
- Modelado de lenguaje evaluado mediante perplejidad en OpenWebText (bloque 512).
- Inferencia de segundo orden con flujo amortiguado exacto sobre modos rígidos.
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara modo de razonamiento, visión ni audio.
- Capacidad multilingüe: solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como punto de ablación para estudiar el papel del amortiguamiento en modelos conservativos, comparando directamente con SR2, FO-b y la variante con ζ(h) aprendido bajo el mismo presupuesto de tokens.
- Reproducción de experimentos pre-registrados: el checkpoint permite verificar los criterios SC1′–SC5 y la métrica de perplejidad declarada (63,28) siguiendo las notas del repositorio `semsimula-paper`.
- Estudio de memoria constante en inferencia: al ser attention-free, es útil para analizar el coste de memoria frente a modelos transformer en secuencias de 512 tokens.
- Docencia y divulgación sobre modelos basados en energía: ilustra cómo se traduce un potencial lagrangiano en un modelo de lenguaje entrenable.
- Línea base para futuras variantes de amortiguamiento: cualquier nuevo esquema de damping en la serie puede compararse contra este punto (ratio ≈ 1,03) con el mismo corpus y semilla.
- Análisis de estabilidad numérica de integradores (BAOAB, sub-pasos A/O): el modelo documenta métricas de salud de entrenamiento (norma de gradiente, picos) reutilizables como referencia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Amortiguamiento del modo más rígido | Perplejidad de validación (bloque 512, asentada) | Diferencia frente a SR2 |
|---|---|---:|---:|
| SR2 | Ligero: γ₀ = 0,1, ratio ≈ 0,03 | 58,32 | — |
| SR2 con ζ(h) aprendido | Moderado: ratios ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7 % |
| FO-b (sin inercia) | Límite sobreamortiguado | 61,16 | +4,9 % |
| SR3-crit (este modelo) | Crítico: ratio ≈ 1,03 | 63,28 | +8,5 % |

Detalles de este checkpoint: perplejidad asentada 63,28 (media de las tres últimas evaluaciones: 63,15, 63,48 y 63,23); mejor valor 61,27 en el paso 31.000. Los cuatro brazos comparten arquitectura, corpus, calendario y semilla.

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parámetros no se publica; el repositorio ocupa 0,3 GB, lo que sugiere un modelo pequeño que probablemente quepa en GPUs de consumo, pero no hay confirmación).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del repositorio (0,3 GB) es plausible en RTX 4090 o inferiores, sin dato confirmado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es PyTorch, por lo que el despliegue requeriría cargar los pesos con código propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad OWT (bloque 512) | Licencia |
|---|---|---|---|---|---|
| SR3-crit (este) | Conservativa, 2.º orden, amortiguamiento crítico | No disponible | No disponible | 63,28 | CC-BY-4.0 |
| SR2 | Conservativa, 2.º orden, amortiguamiento ligero | No disponible | No disponible | 58,32 | CC-BY-4.0 |
| SR2 + ζ(h) aprendido | Conservativa, 2.º orden, amortiguamiento aprendido | No disponible | No disponible | 59,29 | CC-BY-4.0 |
| FO-b | Conservativa, 1.er orden (sin inercia) | No disponible | No disponible | 61,16 | CC-BY-4.0 |

No se dispone de comparativas con modelos transformer de referencia en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación: no está pensado para uso en producción ni se documentan capacidades de instrucción, diálogo o seguridad.
- El resultado es negativo respecto a su línea base: SR3-crit queda un 8,5 % por detrás de SR2 y también por detrás de FO-b, lo que indica que el amortiguamiento crítico degrada la perplejidad en este presupuesto.
- Solo inglés; no hay evaluación multilingüe.
- No se publican recuento de parámetros, longitud de contexto máxima ni opciones de cuantización.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al entrenarse solo con OpenWebText, hereda los sesgos del corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni documentación de seguridad.
- Los benchmarks son declarados por el autor y figuran como no verificados.
- La model card está orientada a la ablación experimental; el uso fuera de ese contexto no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- SR2 (línea base): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- SR2 con ζ(h) aprendido: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Colección position-dependent-damping: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas de pre-registro (SR_Series_Settling_and_Refinement.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Notas de refinamiento y gates: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
