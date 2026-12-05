# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13, perteneciente a la tercera generación (Gen 3) de la familia semsimula. Se trata de un modelo de lenguaje "conservativo" que abandona el mecanismo de atención convencional en favor de una formulación inspirada en mecánica lagrangiana: la generación de tokens se modela como el movimiento de una partícula en un potencial escalar aprendido (V_θ), integrado mediante esquemas numéricos exactos para los modos rígidos (BAOAB, CfC). El modelo emplea una arquitectura no-transformer, sin atención, con inferencia de memoria constante.

Este checkpoint concreto es un brazo de un "well screen" (cribado de pozos de potencial): sustituye el banco de ocho pozos de rango 4 del modelo base SR2 por cuatro pozos de rango 6, de modo que el potencial empuja cada token a lo largo de como máximo 24 direcciones en lugar de 32. El objetivo del experimento es determinar si menos pozos de mayor rango pueden sostener el banco de parámetros, que constituye el mayor bloque del modelo. Con 64.761.802 parámetros totales, un contexto de entrenamiento de bloques de 512 tokens y un presupuesto de 532.480.000 tokens de entrenamiento sobre OpenWebText, el modelo alcanza una perplejidad de validación asentada de 59,61.

Es relevante ahora porque documenta un estudio de ablación preregistrado (predicciones y probabilidades fijadas antes del entrenamiento) sobre mecanismos alternativos a la atención, con métricas de salud de entrenamiento detalladas y comparaciones controladas frente a su modelo base y frente a un brazo emparejado con GPT-2. El resultado principal es que el modelo queda un 2,2 % por encima de SR2 en perplejidad, incumpliendo por 0,12 la predicción más exigente (KS1) pero cumpliendo las otras cuatro llamadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atención; modelo de lenguaje conservativo (potential-based / energy-based) con integrador exacto de modos rígidos (BAOAB, CfC), formulación lagrangiana y geometría riemanniana (métrica de Jacobi) |
| Parametros totales | 64.761.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloques de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de modelos conservativos semsimula: en lugar de atención por producto escalar, mantiene un estado que evoluciona bajo un potencial escalar V_θ aprendido, con los modos rígidos integrados como osciladores amortiguados exactos. La variante SR2 es "conservative-only" y emplea integración BAOAB junto con CfC (closed-form continuous-time). El modelo incorpora además formulación en espacio de Fock (parflm), potencial gaussiano anisotrópico y geodésicas riemannianas bajo métrica de Jacobi. La inferencia es de memoria constante por diseño (attention-free, constant-memory-inference).

El cambio respecto a SR2 es exclusivamente el banco de pozos: cuatro pozos de rango 6 (24 direcciones) en lugar de ocho de rango 4 (32 direcciones), reduciendo V_θ de 35.427.080 a 23.616.772 parámetros (11.810.308 menos), sin tocar nada fuera del banco. El entrenamiento usó el mismo corpus (Skylion007/openwebtext), tokenizador, semilla y calendario que los demás brazos: 32.500 pasos × 32 × 512 = 532.480.000 tokens, en una sola A100 de 40 GB durante 9,95 h (1,10 s por paso), con pico de memoria de 31,2 GB en entrenamiento y 30,6 GB en evaluación. No hubo pasos omitidos; la norma global de gradiente superó 1,0 en 1 de 650 pasos registrados (paso 300, 1,04, en el warm-up). No se menciona RLHF ni DPO; el entrenamiento es de modelado de lenguaje autoregresivo sobre texto.

## Capacidades

- Generación de texto en inglés mediante modelado autoregresivo con decodificación basada en integración del potencial.
- Inferencia con memoria constante, independiente de la longitud de la secuencia, gracias a la ausencia de atención.
- Modelado de lenguaje de propósito general (predicción de siguiente token) sobre texto de OpenWebText.
- Capacidad de razonamiento, código o matemáticas: no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: estudio de ablación de mecanismos con predicciones preregistradas y lecturas de eliminación de pozos/direcciones; no se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: el modelo sirve como punto de comparación controlado para estudiar si mecanismos basados en potencial escalar pueden sustituir la atención, con presupuesto de tokens, corpus y semilla idénticos a los de sus brazos hermanos.
- Estudios de ablación de mecanismos: las lecturas de eliminación de pozos y de proyección sobre direcciones compartidas (por ejemplo, conservar 1/2/3 pozos en la capa 0 produce +1.293 % / +249 % / +29,5 % de perplejidad) permiten analizar qué componentes del banco de potencial son funcionalmente críticos.
- Reproducción de experimentos preregistrados: las llamadas KS1–KS5 con sus probabilidades y desenlaces permiten validar metodologías de investigación con predicciones fijadas antes del entrenamiento.
- Evaluación de eficiencia de memoria en inferencia: al ser attention-free y de memoria constante, es adecuado para prototipos que estudien despliegue con huella de memoria plana frente a la longitud de contexto.
- Benchmarking de perplejidad sobre OpenWebText: útil como referencia para comparar variantes de la familia semsimula (SR2, K2-R6, gpt2-matched) bajo el mismo protocolo de evaluación.
- Docencia y divulgación sobre modelos energy-based: su formulación lagrangiana y su integrador exacto lo hacen útil como ejemplo didáctico de modelado físico del lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre OpenWebText, split de validación, perplejidad a bloque 512, media de las tres últimas evaluaciones de 500 pasos:

| Modelo | Pozos × rango | Direcciones | Params V_θ | PPL asentada | Frente a este modelo | Frente a GPT-2 |
|---|---|---:|---:|---:|---:|---:|
| Este modelo (K4-R6) | 4 × 6 | 24 | 23.616.772 | 59,61 | — | 1,197× |
| SR2 (Gen 3) | 8 × 4 | 32 | 35.427.080 | 58,32 | +2,2 % | 1,171× |
| K2-R6 (Gen 3) | 2 × 6 | 12 | 11.810.306 | 65,12 | −8,5 % | 1,307× |
| gpt2-matched | — | — | — | 49,81 | +19,7 % | 1,000× |

Detalle adicional: la PPL asentada es la media de las tres últimas evaluaciones (59,52; 59,68; 59,65); el mejor valor fue 57,71 en el paso 31.000 (SR2: 56,49, también en el paso 31.000). La brecha frente a SR2 sobre las últimas siete evaluaciones es de +0,0219 nats con desviación típica de 0,0007. Este modelo lidera en fase estable (−0,017 nats de media entre los pasos 5.000 y 21.000); SR2 lo supera a partir de aproximadamente el paso 10.000. La ganancia en la fase de decay es de 0,175 nats frente a los 0,193 de SR2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,5 GB. El pico de memoria en evaluación durante el entrenamiento fue de 30,6 GB en una A100 de 40 GB, valor no extrapolable directamente a inferencia.
- GPU recomendadas: el autor entrenó en una A100 de 40 GB; para inferencia se desconoce el mínimo, aunque por tamaño de parámetros (64,8 M) cabría en GPUs consumer, sin confirmación en la información disponible.
- ¿Cabe en GPU consumer? Probable por tamaño de parámetros, pero no confirmado; requiere PyTorch y el código de integración específico del modelo.
- Opciones de despliegue: PyTorch (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,10 s por paso de entrenamiento en A100 40 GB; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto | PPL (OpenWebText val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (K4-R6) | 64,8 M | 512 | 59,61 | CC-BY-4.0 | Hugging Face |
| SR2 (Gen 3) | ~76,6 M (64.761.802 + 11.810.308) | 512 | 58,32 | CC-BY-4.0 (presumible, misma familia) | Hugging Face |
| K2-R6 (Gen 3) | ~52,9 M (64.761.802 − 11.810.306) | 512 | 65,12 | CC-BY-4.0 (presumible) | Hugging Face |
| gpt2-matched | No disponible | 512 | 49,81 | No disponible | Hugging Face |

Los tres primeros son brazos de la misma familia semsimula Gen 3 con idéntico presupuesto de tokens (532.480.000), corpus y tokenizador; el brazo gpt2-matched es la referencia emparejada con GPT-2. No se dispone de comparación con modelos de atención de propósito general más allá de la referencia a GPT-2 en la tabla del autor.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso general; su finalidad es el estudio de mecanismos alternativos a la atención.
- Solo inglés; no se documenta soporte multilingüe.
- Contexto limitado a 512 tokens, insuficiente para la mayoría de aplicaciones de contexto largo.
- Riesgo de alucinación no evaluado; no se publican métricas de fidelidad ni de seguridad.
- Sesgos: no documentados; el corpus OpenWebText hereda los sesgos de texto web filtrado de Reddit.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar las condiciones exactas y la ausencia de restricciones adicionales del autor.
- Requiere el código de integración específico (BAOAB, CfC, potencial anisotrópico); no es compatible con stacks estándar de transformers sin adaptación.
- La perplejidad declarada no está verificada (verified: false en el model-index).
- Las lecturas de eliminación de pozos sobre el checkpoint entrenado sobreestiman lo que perdería un modelo entrenado con el banco pequeño, según advierte el propio autor.
- El resultado principal incumple la predicción preregistrada KS1 por 0,12 (59,61 frente al umbral de 59,49), lo que debe tenerse en cuenta al interpretar las conclusiones del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k4-r6
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Otro brazo del cribado (K2-R6): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-k2-r6
- Brazo emparejado con GPT-2: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota del well screen (setup y scoring): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Well_Screen_and_Precision.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
