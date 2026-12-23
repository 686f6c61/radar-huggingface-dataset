# dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk

## Resumen

`semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk` es un modelo de lenguaje de investigación desarrollado por el usuario `dimitarpg13` dentro del proyecto SemSimula, una línea de trabajo que explora modelos de lenguaje de tipo conservativo basados en mecánica lagrangiana y potenciales escalares en lugar de la arquitectura transformer estándar. El modelo pertenece a la generación 3 del estudio "ladder" del autor, caracterizada por tener activas todas las rutas de gradiente, y constituye una ablación concreta: es la variante con campo de intercambio (*exchange field*) endurecido mediante normalización QK del enrutamiento.

Con 77,4 millones de parámetros y una dimensión de modelo d=384 con L=2 capas, el modelo se entrena sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens, idéntico al de todos los modelos de la comparativa interna del autor. Su resultado principal es una perplejidad de validación de 52,90 en bloques de 512 tokens, ligeramente peor que GPT-2 (1,062× su perplejidad) pero con menos de una cuarta parte de los parámetros. El interés del modelo es fundamentalmente metodológico: documenta de forma pre-registrada si el endurecimiento del campo de intercambio recupera el rendimiento perdido por una ruta de atención no regularizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no-transformer, sin bloque de atención clásico; campo de intercambio conservativo con enrutamiento QK-normalizado, L=2 capas, d=384 |
| Parametros totales | 77,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (repo de 0,6 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una instancia de Fock-PARFLM, una familia de modelos de lenguaje conservativos inspirados en mecánica lagrangiana y espacios de Fock, con registros virtuales y un canal inverso (*reverse channel*). No emplea un bloque de atención convencional: la ruta de interacción se implementa mediante un campo de intercambio conservativo con potencial escalar. En esta variante concreta (`rfqk`), las consultas y claves del campo se normalizan en L2, de modo que cada puntuación de enrutamiento es un coseno multiplicado por una escala por cabeza σ = min(exp λ, 100), inicializada en 1/0,07; se añaden ocho parámetros nuevos, uno por cabeza. Además, los parámetros del campo reciben su propio recorte de gradiente a 0,3 (`RELAX_FIELD_CLIP`), igual que otras compuertas del sistema. Ambos interruptores están desactivados por defecto y verificados como bit-idénticos al código original cuando están apagados.

El entrenamiento usa OpenWebText con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo corpus, tokenizador y lotes de validación que el resto de la escalera de ablaciones. No se menciona RLHF ni DPO. El autor documenta un estudio pre-registrado con dos predicciones congeladas antes de la ejecución: perplejidad estabilizada ≤ 52,1 (llamada al 50 %, resultado real 52,90, fallo) y gradiente del campo de intercambio plano dentro de ±25 % de su valor en el paso 5.000 (llamada al 70 %, resultado real: subió ~90 %, de 0,43 a 0,82, impulsado por la proyección de valor W_v, que la normalización QK no toca). El registro de salud del entrenamiento indica 0 watchdogs, 0 picos, 1,4 % de recortes de gradiente (9 de 650 pasos registrados, norma máxima 1,08, todos entre los pasos 19.700 y 26.000) y 1,67 s/paso en una sesión de Colab.

## Capacidades

- Generación de texto autoregresiva en inglés, con causalidad verificada mediante monitor SCAF limpio en siete auditorías (perturbación futura exactamente 0, impuesto de fuga ≤ 1,9e-4 nats).
- Modelo de investigación para ablaciones de mecanismo: compara rutas de atención alternativas (campo de intercambio frente a registros virtuales) bajo presupuesto de tokens idéntico.
- Razonamiento y código: no se documentan capacidades específicas ni evaluaciones en estas áreas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no se documentan modo de pensamiento, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de datos en una escalera de ablaciones controlada para medir si el enrutamiento QK-normalizado en un campo de intercambio conservativo recupera perplejidad; es adecuado porque todos los modelos comparados comparten corpus, tokenizador y presupuesto de tokens.
- Reproducción de estudios pre-registrados: el autor publica predicciones congeladas y resultados reales, de modo que el modelo permite verificar metodología de investigación empírica en IA, incluyendo fallos de predicción documentados.
- Análisis de estabilidad de gradientes en modelos físicamente informados: los registros de norma de gradiente, recortes y picos permiten estudiar dinámica de entrenamiento en arquitecturas conservativas.
- Auditoría de causalidad en modelos de lenguaje: el monitor SCAF y las pruebas de perturbación futura lo convierten en una referencia para validar que un modelo no filtra información del futuro.
- Experimentos de eficiencia paramétrica: con 77,4 M de parámetros y perplejidad 52,90 en OpenWebText, es un punto de comparación frente a GPT-2 (1,062× PPL) para estudiar el compromiso entre tamaño y calidad.
- Docencia y divulgación sobre modelos basados en energía: su formulación lagrangiana y de potencial escalar lo hace útil como ejemplo didáctico de alternativas a la atención estándar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente):

| Metrica | Valor |
|---|---|
| Perplejidad de validación (OpenWebText, bloque 512, estabilizada) | 52,90 |
| Mejor perplejidad (paso 31.000) | 50,97 |
| Perplejidad final (paso 32.500) | 52,81 |
| Perplejidad en paso 3.000 | 113,52 |
| Ratio frente a GPT-2 | 1,062× |

Comparativa interna del autor (misma escalera, mismo presupuesto de tokens):

| Modelo | PPL estabilizada | vs este modelo | vs GPT-2 | Parametros |
|---|---:|---:|---:|---:|
| Este modelo (L=2) | 52,90 | — | 1,062× | 77,4 M |
| Sin intercambio, Fock activo, gradientes vivos, L=4 | 50,10 | +5,6 % | 1,006× | 76,8 M |
| Sin intercambio, Fock activo, gradientes vivos, L=2 | 53,12 | −0,4 % | 1,066× | 76,8 M |
| `attention_potential` sin endurecer, L=2 | 54,21 | −2,4 % | 1,088× | 77,4 M |
| Solo conservativo, gradientes vivos, L=2 | 57,76 | −8,4 % | 1,160× | 76,6 M |
| Brazo `gpt2-matched`, L=8 | 49,81 | +6,2 % | 1,000× | 33,7 M |

El autor señala que el endurecimiento recupera un 2,4 % respecto al modelo sin él, pero que el campo endurecido no aporta nada medible frente al modelo sin campo (0,4 %, dentro del ruido de evaluación de ±2 PPL). Sin los registros virtuales, el mismo campo vale mucho más: el modelo solo conservativo con este campo y sin lectura de registros se estabiliza en 54,27, un 6,0 % por debajo del solo conservativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 77,4 M de parámetros en fp32 serían aproximadamente 0,31 GB de pesos, más estados de activación.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una sesión de Colab a 1,67 s/paso.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (77,4 M de parámetros), aunque no se documentan pruebas concretas.
- Opciones de despliegue: no disponible; el repo usa la librería `pytorch` y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL OpenWebText (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo | 77,4 M | no disponible | 52,90 | CC-BY-4.0 | Hugging Face |
| SemSimula sin intercambio L=4 | 76,8 M | no disponible | 50,10 | no disponible | Hugging Face |
| SemSimula `gpt2-matched` L=8 | 33,7 M | no disponible | 49,81 | no disponible | Hugging Face |
| GPT-2 (referencia del autor) | no disponible | no disponible | 49,81 (implícito, 1,000×) | no disponible | no disponible |

No se dispone de comparativas con modelos de la misma categoría fuera de la escalera SemSimula; el autor usa GPT-2 como referencia normalizada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción; el autor documenta explícitamente que las predicciones pre-registradas fallaron.
- El campo de intercambio endurecido no aporta mejora medible frente a desactivarlo (0,4 %, dentro del ruido de ±2 PPL); las evaluaciones consecutivas cerca del final difieren en ±2 PPL.
- Solo inglés; sin datos de sesgos, alucinación ni robustez fuera de la evaluación de perplejidad.
- Causalidad: el autor reporta una discrepancia de hasta 0,05 en logits entre el modo solo-prefijo y secuencia completa al acortar la entrada, lo que indica una dependencia no estrictamente causal en la implementación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan garantías ni soporte.
- Sin datos de cuantización, despliegue en servidores de inferencia ni benchmarks de tareas (MMLU, HumanEval, GSM8K).
- El repo ocupa 0,6 GB para 77,4 M de parámetros, lo que sugiere pesos en fp32 más artefactos de entrenamiento; no se especifica el formato exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk
- Modelo base sin endurecer: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Variante sin intercambio L=4: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l4-none
- Variante sin intercambio L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Variante solo conservativa: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante sin registros: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential-rfqk-norc
- Brazo `gpt2-matched`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
