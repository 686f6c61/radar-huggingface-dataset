# dimitarpg13/semsimula-fock-parflm

## Resumen

Fock-PARFLM v2.1 (Fock-Augmented Property-Attractive-Repulsive Force Language Model) es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro del marco Semantic Simulation. No es un transformer: su dinámica se formula como un sistema físico con un potencial escalar conservativo y un canal inverso no conservativo, complementado con un pool de registros latentes en espacio de Fock. El problema que aborda es explorar alternativas a la atención cuadrática con inferencia de memoria constante, manteniendo capacidad de generación de texto.

El checkpoint publicado es la versión reentrenada tras detectarse una fuga causal arquitectónica en el canal inverso compartido entre posiciones. La corrección (registros causales por prefijo) elimina la filtración de tokens futuros y sitúa la perplejidad de validación en 9,70 sobre TinyStories, frente a 9,30 de la versión con fuga. El modelo se entrena exclusivamente en inglés y sobre un corpus sintético de cuentos infantiles, por lo que su alcance práctico es experimental, no de producción.

La relevancia actual es metodológica: documenta con rigor una auditoría de fuga causal, cuantifica el coste de la corrección (+0,40 PPL y unas 3 veces más tiempo de entrenamiento) y compara el resultado con la variante Fock Attention (9,42 PPL), que resulta mejor en igualdad de condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, attention-free; dinámica tipo lagrangiano con potencial escalar conservativo, registros virtuales en espacio de Fock (M=16) y canal inverso no conservativo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; el repo ocupa 0,1 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (librería pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por una formulación de mecánica lagrangiana: un sector conservativo definido por un potencial escalar y un acoplamiento entre registros que no lo es. El mecanismo de Fock añade M=16 partículas-registro virtuales con compuertas de creación estructuradas Q/K/V, disciplina de pila LIFO y un canal inverso opcional. La corrección v2.1 introduce temperatura por registro, subespacios de clave por registro e inicialización ortogonal, lo que elimina el colapso de enrutamiento de v2.0. La inferencia es de memoria constante por capa, O(1), sin atención.

El entrenamiento se realizó sobre TinyStories (split de validación para evaluación) durante 16.000 pasos, con semilla fija y una duración de 12,1 horas en la versión corregida frente a 4,1 horas en la versión con fuga, porque el estado de registro pasa de forma (B, M, d) a (B, T, M, d) bajo el ciclo de vida por posición. La auditoría de fuga se certificó con una prueba de perturbación futura bit-exacta en float64 (cambio de logits pasados exactamente 0,0 en los pasos 8.000 y 16.000) y con la coincidencia entre perplejidad honesta y estándar (≤0,02 nats de diferencia). No se documentan detalles sobre volumen total de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés, orientada a narrativa sencilla por el dominio de entrenamiento (TinyStories).
- Modelado autorregresivo con causalidad verificada tras la corrección del canal inverso.
- Inferencia con memoria constante por capa, independiente de la longitud de secuencia.
- Diagnósticos de conservatividad integrados en la arquitectura (sector conservativo con potencial escalar).
- Capacidades geométricas derivadas de la formulación riemanniana (geodésicas y geodésicas amortiguadas), según la model card.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Multilingüismo: solo inglés.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: sirve como referencia reproducible para estudiar dinámicas lagrangianas y espacio de Fock en modelado de lenguaje, con código y pesos en PyTorch.
- Estudio de auditoría de fuga causal: el par de checkpoints (con y sin fuga, misma semilla y mismos 16.000 pasos) permite reproducir el análisis de fuga y validar metodologías de detección en otros modelos.
- Experimentos de memoria constante en inferencia: útil para prototipar escenarios con secuencias largas donde el coste de atención sería prohibitivo, aunque la calidad del modelo no sea competitiva.
- Generación de cuentos infantiles sintéticos: el dominio TinyStories permite probar pipelines de generación narrativa simple y evaluación por perplejidad.
- Docencia y divulgación: ejemplo didáctico de modelo energy-based con diagnósticos de conservatividad y de cómo una fuga arquitectónica infla métricas de forma sutil.
- Pruebas de regresión de infraestructura: la coincidencia entre perplejidad honesta y estándar funciona como guardia de regresión para futuros entrenamientos de la familia SPLM.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de texto | TinyStories (validation) | Perplejidad | 9,70 |

Comparaciones internas reportadas en la model card:

| Modelo | Perplejidad (TinyStories) | Estado |
|---|---|---|
| Fock-PARFLM v2.1 (este checkpoint) | 9,70 | Sin fuga, corregido |
| Fock-PARFLM (arquitectura con fuga, misma semilla) | 9,30 | Con fuga causal |
| Fock Attention (sin fuga) | 9,42 | Referencia de la familia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo de tamaño reducido apto para GPU de consumo, pero no se confirma el número de parámetros.
- GPU recomendadas: no especificadas por el autor; por el tamaño del repo, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia en FP32.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint, aunque no está confirmado.
- Opciones de despliegue: el modelo es PyTorch puro y no transformer, por lo que vLLM, TGI, llama.cpp y Ollama no lo soportan de forma nativa; requiere cargar el código del repositorio con PyTorch.
- Latencia y throughput: no disponibles. El entrenamiento corregido tardó 12,1 horas para 16.000 pasos, dato que no equivale a throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fock-PARFLM v2.1 | Lagrangiana + espacio de Fock, sin atención | no disponible | 9,70 | CC BY 4.0 | Hugging Face (PyTorch) |
| Fock Attention (dimitarpg13) | Atención de Fock con intercambio directo | no disponible | 9,42 | no disponible en la información | Hugging Face |
| PARFLM (Multi-Xi, familia SPLM) | Fuerzas atractivas-repulsivas, sin Fock | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparación con modelos transformer convencionales del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con TinyStories: el vocabulario, la sintaxis y el registro son propios de cuentos infantiles; no es apto para texto técnico, código ni conversación general.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación alto fuera de su dominio, dado el corpus sintético y el tamaño reducido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no está validado para producción.
- El checkpoint anterior tenía una fuga causal arquitectónica; cualquier resultado publicado antes de la corrección (incluido el 9,30 PPL y la supuesta ventaja sobre Fock Attention) debe descartarse. Usar exclusivamente este checkpoint corregido.
- La perplejidad declarada (9,70) figura como no verificada en el model-index.
- No hay soporte en runtimes estándar de inferencia (vLLM, llama.cpp, Ollama); la integración exige código propio.
- No se documentan sesgos específicos, pero un corpus de cuentos infantiles sintéticos puede incorporar estereotipos presentes en su generación.
- El coste de entrenamiento se triplica tras la corrección, lo que desaconseja reruns a mayor escala sin planificación de cómputo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Variante Fock Attention: https://huggingface.co/dimitarpg13/semsimula-fock-attention
- Auditoría de fuga causal (nota completa): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Nota de verificación de la corrección: causal_leak_fix_verification.md (incluida en el repositorio del modelo)
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
