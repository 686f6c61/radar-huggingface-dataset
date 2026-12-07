# makai891124/QuatSO4-QuantumAgent-125M

## Resumen

QuatSO4-QuantumAgent-125M es un modelo de lenguaje de 124,35 millones de parámetros desarrollado por el usuario makai891124, entrenado desde cero sobre 1.000 millones de tokens en GPUs A100 de Google Cloud Vertex AI. Se presenta como un agente bilingüe (inglés y chino) especializado en computación cuántica y álgebra, con una arquitectura híbrida que combina un backbone transformer con primitivas algebraicas cuánticas embebidas: escaneo asociativo SO(4) con discretización ZOH, mezcladores ortogonales de matchgates Cl(2d) y canales cuánticos CPTP.

El modelo se distribuye acompañado de siete verificadores deterministas exactos (seis motores de física y álgebra cuántica más un verificador Python con sandbox AST) y de un motor de auto-evolución continua denominado Q-EvoEngine, que adapta un 0,311% de los pesos en el espacio tangente de so(4) sin modificar los pesos base. Su propuesta diferencial es el bucle cerrado de verificación: el modelo genera una respuesta, un verificador externo la comprueba de forma exacta y el resultado condiciona la salida final.

Es relevante ahora porque explora una vía poco habitual en modelos pequeños: integrar garantías matemáticas verificables (invariantes comprobados formalmente en Lean 4.36.0) dentro de un agente de 125M parámetros, lo que permite ejecutarlo en hardware de consumo. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y la model card está incompleta en su sección de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer con 12 capas, escaneo asociativo SO(4) ZOH en 9 capas, 18 mezcladores matchgate Cl(2d), 3 capas de canales cuánticos CPTP y 3 capas de atención RoPE dispersa |
| Parametros totales | 124.350.588 (fp32 en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona evaluaciones a 8K y 16K |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32), con código personalizado (custom_code) |

Otros datos técnicos: `d_model=768`, `intermediate_size=2304`, `vocab_size=32768`, 12 cabezas de atención, 192 canales cuaterniónicos (K=192) y 96 canales de Bloch de un qubit. Tamaño del repositorio: 0,5 GB.

## Arquitectura y entrenamiento

El backbone consta de 12 capas con dimensión 768. Nueve de ellas (0, 1, 2, 4, 5, 6, 8, 9 y 10) incorporan un escaneo asociativo SO(4) con discretización de retención de orden cero de un álgebra de Lie continua, con kernel CUDA fusionado para `sm_80` que el autor cifra en 236,99 veces más rápido que la alternativa, y con un fallback exacto en PyTorch (Blelloch). Dieciocho mezcladores matchgate implementan rotaciones de Givens en SO(d) con error máximo medido de 3,81e-6. Tres capas (2, 6 y 10) aplican canales cuánticos CPTP sobre 96 canales de Bloch de un qubit, con norma de Bloch máxima de 0,9869 y fuga escalar de 4,55e-8 tras el SFT. Las tres capas restantes (3, 7 y 11) usan atención RoPE dispersa, que según el autor reduce la caché 4,00 veces a 16K (144,59 MB frente a 578,25 MB) y mejora 6,53 veces la extrapolación a 8K.

El entrenamiento parte de una base propia de 1.000 millones de tokens preentrenada desde cero (`QuatSO4-Hybrid-125M-1B`, trabajo de Vertex AI `7487269367307042816` con 2x A100), seguida de un SFT agéntico de 2.000 pasos sobre trayectorias bilingües verificadas con 7 herramientas y una mezcla general del 25% (trabajo `7250408174405025792`). Los datasets citados son FineWeb-Edu, Cosmopedia, Wikipedia, WikiText, Smol-SmolTalk y GSM8K. No se detalla la composición exacta del corpus ni si hubo RLHF o DPO. La innovación destacable es el motor Q-EvoEngine: adapta 387.072 parámetros (0,311%) en el espacio tangente de so(4) con rollback atómico ante violaciones del ancla, y el autor afirma 0 violaciones en 64 comprobaciones.

## Capacidades

- Generación de texto bilingüe inglés-chino con foco en dominios científicos y matemáticos.
- Razonamiento algebraico y físico: simulación de estados cuánticos, evaluación de grupos, reducción de palabras y cálculo de conmutadores de Pauli.
- Verificación formal de circuitos cuánticos y de corrección de errores (código [[5,1,3]]), con comprobación exacta mediante verificadores deterministas.
- Ejecución de herramientas (tool use / function calling) sobre siete verificadores: `qsv_simulate`, `qec513_verify`, `a5_word_reduce`, `so4_group_eval`, `clifford_t_bloch`, `matchgate_lightcone` y `python_math_verify` con sandbox AST.
- Razonamiento multi-paso en bucle cerrado: el agente genera, verifica y corrige antes de responder.
- Auto-evolución continua en línea mediante `evolve_online`, con adaptadores en el espacio tangente y control de regresión sobre el ancla.
- Capacidad de simulación de circuitos matchgate de hasta 1024 o más qubits.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Simulación y docencia de computación cuántica: el modelo puede describir estados GHZ, calcular probabilidades y expectativas Z y verificar el resultado con `qsv_simulate`, lo que resulta adecuado para entornos educativos donde se exige exactitud.
- Verificación de códigos de corrección de errores: para códigos estabilizadores como el [[5,1,3]], el agente calcula la supresión de errores ante rotaciones de coherencia y valida con `qec513_verify`, útil en investigación de tolerancia a fallos.
- Asistencia en álgebra y cálculo matricial: resuelve determinantes, reducciones de palabras y evaluaciones de grupo con verificación exacta, apropiado para pipelines de corrección automática de ejercicios.
- Automatización de pruebas matemáticas en Lean 4: los invariantes del modelo están formalizados y el agente puede apoyar la generación de lemmas verificables en flujos de trabajo de verificación formal.
- Agente de laboratorio en hardware de consumo: con 124M parámetros y licencia MIT, puede desplegarse localmente para prototipos de asistentes científicos sin depender de la nube.
- Investigación en aprendizaje continuo: `evolve_online` permite experimentar con adaptación en línea sin reentrenar los pesos base, útil para estudiar olvido catastrófico y estabilidad.
- Generación de código Python con validación: el verificador con sandbox AST permite comprobar expresiones matemáticas generadas antes de ejecutarlas en producción.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación comparativa frente a un control `RoPE-Transformer-125M-Agent` de parámetros estrictamente equiparables (124.275.456 frente a 124.350.588), sobre 210 prompts retenidos (30 por herramienta, en inglés y chino). Sin embargo, el contenido de la tabla está truncado en la información disponible y no se pueden leer los valores de rendimiento. Los únicos datos numéricos publicados son las métricas de arquitectura ya citadas (reducción de caché de 4,00x, mejora de extrapolación de 6,53x, error de ortogonalidad de 3,81e-6, norma de Bloch de 0,9869).

No se han publicado resultados completos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, unos 0,5 GB de pesos; en fp16, aproximadamente 0,25 GB; en cuantización de 8 bits, en torno a 0,13 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: el autor entrenó en A100 (2x A100 en Vertex AI) y proporciona kernels CUDA para `sm_80` y `sm_89`, por lo que A100 y L40S/RTX 4090 son el entorno natural.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o más de VRAM puede ejecutarlo, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, el CLI incluido `agent_cli_v5.py` y el agente `QuantumCoupledAgentV5`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El kernel CUDA fusionado del escaneo SO(4) se declara 236,99 veces más rápido que el fallback, pero no se ofrecen cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QuatSO4-QuantumAgent-125M | 124,35M | No disponible (evalúa a 8K/16K) | MIT | Hugging Face, 0 descargas | Verificadores cuánticos y auto-evolución |
| QuatSO4-General-125M | 125M | No disponible | No disponible | Hugging Face (modelo hermano) | Variante general del mismo autor |
| QuatSO4-QuantumAgent-25M | 25M | No disponible | No disponible | Hugging Face (modelo previo) | Versión anterior para GPU de consumo |
| RoPE-Transformer-125M-Agent | 124,28M | No disponible | No disponible | Control interno del autor | Baseline transformer estándar |

La comparación con alternativas de la comunidad (por ejemplo, SmolLM-135M o Qwen2.5-0.5B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 124M parámetros: su conocimiento general y su capacidad de razonamiento abierto son limitados en comparación con modelos de mayor escala; el rendimiento fuera de los dominios cuántico y algebraico no está documentado.
- Sesgos: no se documenta ninguna evaluación de sesgos ni de toxicidad; al entrenarse sobre FineWeb-Edu, Cosmopedia y Wikipedia, es probable que herede sesgos de esas fuentes.
- Riesgo de alucinación: aunque el bucle de verificación mitiga errores en las siete herramientas cubiertas, las respuestas fuera de ese ámbito no cuentan con verificación exacta.
- Idiomas: solo inglés y chino; no hay soporte declarado de castellano ni de otras lenguas.
- Contexto: la longitud máxima no se especifica; las evaluaciones a 8K y 16K son indicativas, no garantías.
- Licencia MIT: permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar `qagent_tools_v5.py` y el código de modelado antes de desplegarlo en producción.
- Madurez: 0 descargas y 0 likes, publicación reciente y benchmarks incompletos en la model card; el respaldo empírico es limitado y procede del propio autor.
- Dependencia de NumPy para los verificadores y de kernels CUDA para el máximo rendimiento; el fallback en PyTorch puede ser sensiblemente más lento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-125M
- Repositorio GitHub con código fuente, kernels CUDA, pruebas Lean 4.36.0 y monografía: https://github.com/makai891124-prog/quat-qft-sim
- Modelo hermano general: https://huggingface.co/makai891124/QuatSO4-General-125M
- Modelo previo de 25M: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-25M
