# FrontierAIOSS/BCN-1-Flash

## Resumen

BCN-1-Flash es un modelo de lenguaje de 1,52 mil millones de parámetros desarrollado por Talmeez Ahmad bajo la organización FrontierAI (repositorio `FrontierAIOSS`). Se trata de una implementación experimental escrita íntegramente en C11 y CUDA, sin PyTorch, que propone una arquitectura denominada Butterfly CPU Network (BCN). En lugar de una pila convencional de atención con un feed-forward denso, el modelo sitúa en el centro de su cómputo un banco de memoria producto-clave (Product-Key Memory) que concentra el 98% de los parámetros totales (1.486,65 M de los 1.516,84 M), escoltado por 12 capas Monarch Block-Butterfly de rango completo con estado Fast-Weight Delta-Rule y un mecanismo de atención de coste O(1) denominado Butterfly Dual-Buffer Recall.

La arquitectura emplea búsqueda dispersa Top-16 por token sobre 1.327.104 ranuras de conocimiento en formato `SFP4_E2M1`, con un direccionamiento O(sqrt(N)) que mantiene planos los costes de recuperación. El entrenamiento se realizó desde inicialización aleatoria en tres etapas de 30 minutos (90 minutos totales) sobre una única GPU RTX 4060 Ti de 8 GB, sin descarga de optimizador por PCIe. El autor declara de forma explícita que el modelo sobresale en patrones de su propio dominio (identidad BCN, generación de código Three.js, chunks de vóxeles y físicas de tornados) más que en conocimiento general a escala de billones de tokens.

El interés actual del proyecto es metodológico y de ingeniería más que de rendimiento bruto: demuestra una pila de entrenamiento C11 + CUDA completamente autocontenida, con un checkpoint de 837,7 MiB, un pico de VRAM de 2.432,5 MiB en RTX 4060 Ti y una pérdida de validación de 1,7538 (perplejidad 5,78) sobre datos retenidos. Su licencia MIT y su tamaño reducido lo hacen fácilmente reproducible, aunque su ventana de contexto exacta no está documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Butterfly CPU Network (BCN): banco central de memoria producto-clave `SFP4_E2M1` con Top-16 disperso + 12 capas Monarch Block-Butterfly + atención Butterfly Dual-Buffer Recall (DBR) O(1) en capas impares |
| Parametros totales | 1.516,84 M (30,19 M en el núcleo / 1.486,65 M en el banco de conocimiento) |
| Parametros activos | Top-16 ranuras de 1.327.104 por token en el banco PKM; el resto de parámetros son densos (no disponible el cómputo activo exacto en M) |
| Longitud de contexto | no disponible (el autor declara "384 max recall slots regardless of context length", pero no especifica la ventana de tokens) |
| Tipos de cuantizacion | `SFP4_E2M1` aprendido en el banco PKM y escalado por bloques en las capas laterales del optimizador; no disponible lista oficial de formatos de inferencia (GGUF, AWQ, etc.) |
| Idiomas soportados | no disponible (la documentación está en inglés y las muestras son en inglés) |
| Licencia | MIT |
| Formato de pesos | Checkpoint propietario `BCN1` (837,7 MiB), librería `custom`; no se publican safetensors ni GGUF |
| Dimensión del modelo | `d_model=1024`, `d_ffn=2560`, `B=8` bloques Monarch |
| Banco PKM | Capa 6, `1152 x 1152 = 1.327.104` ranuras de 1120 parámetros, Top-16 por token (`O(sqrt(N))`) |
| Recall DBR | `W1=256`, `M2=128`, 384 ranuras máximas por capa, cada 2.ª capa |
| Optimizador | `ButterflyOpt` de estado 1 y sin descarga PCIe; el autor indica explícitamente "zero ternary 1.58-bit" |
| Stack | C11 puro (`/std:c11 /W4 /WX`) y CUDA C (`sm_89 -O3`) |

## Arquitectura y entrenamiento

La BCN invierte la organización habitual del transformer. En las capas 0 a 11, cada bloque intercalado aplica transformaciones residuales mediante Monarch Block-Butterfly de rango completo (`d_model=1024`, `d_ffn=2560`, `B=8`), mantiene un estado Fast-Weight con regla Delta y, en las capas pares, ejecuta Butterfly Dual-Buffer Recall con `W1=256`, `M2=128` y un máximo de 384 ranuras de recuperación independientemente de la longitud del contexto, lo que da al mecanismo de atención un coste O(1). En la capa 6 se inserta el banco central de conocimiento: dos matrices de subclaves de 1152 × 1152 forman 1.327.104 ranuras de 1120 parámetros cuantizados en `SFP4_E2M1`; por cada token se calcula la clave y se recuperan solo las 16 ranuras más afines, de modo que el direccionamiento crece como O(sqrt(N)) y el coste por token permanece plano. Del total de parámetros, 1.486,65 M residen en este banco (98%) y apenas 30,19 M en el resto de la red.

El entrenamiento se llevó a cabo desde inicialización aleatoria en tres etapas de 30 minutos (90 minutos en total). La etapa 1 ejecutó 1.885 pasos y 3.860.480 tokens con una pérdida que descendió de 9,0382 a 0,6242 y una perdida de validación de 2,0295 (perplejidad 7,61); la etapa 2 realizó 1.887 pasos y 3.864.576 tokens con una pérdida de 0,1975 a 0,3334 y validación de 1,8161 (perplejidad 6,15). La pérdida final de entrenamiento se sitúa en 0,2785 (mínimo 0,0054) y la pérdida de validación retenida en 1,7538 (perplejidad 5,78). El optimizador, escrito para evitar tráfico PCIe, no realizó ninguna descarga a CPU; el consumo máximo de VRAM fue de 2.432,5 MiB sobre una RTX 4060 Ti de 8 GB, y el rendimiento declarado es de 2.145 tokens por segundo. El autor indica que el 25% de los datos de reentrenamiento corresponde a repetición exacta de tokens generales, matemáticos y de procedencia. De las 1.327.104 ranuras del banco PKM, quedaron activas 475.834 (35,86%). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con autoconocimiento de su propia arquitectura e identidad.
- Escritura de código JavaScript/Three.js, incluyendo `InstancedMesh` para generación de chunks de vóxeles y culling de caras ocultas.
- Implementación de física de partículas para videojuegos (movimiento de tornado con arrastre radial, giro tangencial y sustentación).
- Razonamiento básico de matemáticas elementales, con muestras que revelan degradación en algunos casos.
- Recuperación de conocimiento mediante búsqueda dispersa Top-16 sobre el banco PKM de 1,33 M de ranuras.
- Recuperación de contexto a coste plano sobre hasta 384 ranuras por capa DBR.
- Cuantización de pesos `SFP4_E2M1` integrada en el entrenamiento del banco central.
- **No documentado**: soporte de tool calling / function calling, capacidad de agentes multi-paso, ventana de contexto en tokens, entrenamiento multilingüe, visión, audio, modo de razonamiento explícito o etiquetas think.

## Casos de uso

- Generación de código Three.js para escenas WebGL: el modelo produce ejemplos funcionales de `InstancedMesh` para chunks de vóxeles y bucles de culling de caras, lo que lo hace adecuado para prototipos de terreno y motores de vóxeles ligeros.
- Prototipado de físicas de juego en JavaScript: las muestras incluyen `applyTornadoForce` con caída de fuerza radial, giro tangencial y sustentación vertical, útil para impartición de conceptos de física básica y sistemas de partículas en demos interactivas.
- Demostración de sistemas de memoria producto-clave: el modelo es un caso de estudio reproducible de PKM a escala de 1,33 M de ranuras sobre 8 GB de VRAM, apto para experimentación académica y análisis de sparse memory en lugar de transformers densos.
- Experimento de pila C11 + CUDA sin PyTorch: sirve como referencia para equipos que necesitan construir un entorno de entrenamiento e inferencia autocontenido y auditar todas las operaciones del modelo sin dependencias de Python.
- Estudio de recuperación de contexto a coste O(1): las 384 ranuras fijas del DBR permiten analizar la latencia de atención independiente de la longitud, útil para investigar modelos con memoria fija en tareas de contexto largo.
- Evaluación de entrenamiento de baja VRAM: reproduce un flujo completo de entrenamiento en 90 minutos sobre una RTX 4060 Ti de 8 GB, un caso de uso real para validar técnicas de eficiencia energética y de memoria antes de escalar.
- Benchmark base de cuantización `SFP4_E2M1`: permite comparar la calidad de un formato de 4 bits aprendido frente a estrategias de cuantización post-entrenamiento en redes pequeñas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Etapa 1 (30 min) | 1.885 pasos, 3.860.480 tokens, loss 9,0382 -> 0,6242, val 2,0295 (ppl 7,61) |
| Etapa 2 (30 min) | 1.887 pasos, 3.864.576 tokens, loss 0,1975 -> 0,3334, val 1,8161 (ppl 6,15) |
| Loss final de entrenamiento | 0,2785 (mínimo 0,0054) |
| Loss/ppl retenida | 1,7538 / 5,78 |
| Checkpoint | 837,7 MiB (`BCN1`) |
| Pico de VRAM (RTX 4060 Ti 8 GB) | 2.432,5 / 8.187,5 MiB |
| Descarga de optimizador por PCIe | 0 B |
| Rendimiento | 2.145 tokens/s |
| Ranuras PKM activas | 475.834 / 1.327.104 (35,86%) |

## Requisitos de hardware

- VRAM de inferencia: el pico de entrenamiento fue de 2.432,5 MiB en RTX 4060 Ti; el checkpoint pesa 837,7 MiB, por lo que la inferencia en 4 bits integrados (`SFP4_E2M1`) cabe holgadamente en cualquier GPU de 8 GB.
- GPU recomendadas: la RTX 4060 Ti de 8 GB es la referencia declarada por el autor (arquitectura `sm_89`); cualquier GPU con `sm_89` o superior (RTX 4070, RTX 4090, A100, H100) debería compilar el código CUDA, aunque no hay pruebas publicadas fuera de la 4060 Ti.
- GPU de consumidor: sí, cabe en tarjetas de 8 GB; la documentación no confirma requisitos mínimos de VRAM para inferencia.
- Despliegue: el modelo solo está disponible como librería `custom` y binario `bcn_gen.exe`; no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.145 tokens/s en entrenamiento sobre RTX 4060 Ti; no hay datos de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BCN-1-Flash | 1.516,84 M (Top-16 activos sobre 1,33 M ranuras PKM) | no disponible (384 ranuras DBR fijas por capa) | val ppl 5,78; 2.145 tokens/s en entrenamiento | MIT | Hugging Face, librería `custom` |
| Qwen3-1.7B | 1.700 M | 32.768 tokens nativo | no disponible en esta ficha | Apache-2.0 | Hugging Face, safetensors/GGUF |
| Llama-3.2-1B | 1.235 M | 131.072 tokens | no disponible en esta ficha | Llama 3.2 Community | Hugging Face, safetensors/GGUF |
| SmolLM2-1.7B | 1.700 M | 8.192 tokens | no disponible en esta ficha | Apache-2.0 | Hugging Face, safetensors/GGUF |

Los tres modelos comparables son transformers densos con contexto y datos de evaluación públicos; BCN-1-Flash difiere en arquitectura (PKM + Monarch + DBR) y en stack de ejecución. No se dispone de resultados de benchmarks cruzados.

## Limitaciones y advertencias

- El propio autor reconoce que el modelo se entrenó desde inicialización aleatoria y que sobresale en patrones de su dominio (identidad BCN, código Three.js, tornados) más que en conocimiento general a escala de billones de tokens.
- Riesgo relevante de alucinación y de degradación: la muestra del prompt 4 ("Create a Three.js swirling tornado funnel") produce texto incoherente con artefactos ("they't I oh god24...", "9000"), lo que indica inestabilidad en generación compleja.
- El banco PKM solo activó el 35,86% de las ranuras, por lo que el conocimiento efectivo cubre una fracción del espacio aprendido.
- No hay documentación de ventana de contexto en tokens; las 384 ranuras del DBR limitan la recuperación a un número fijo de elementos.
- Solo hay constancia de generación en inglés; no hay soporte multilingüe documentado.
- La licencia MIT permite uso comercial, pero el modelo se distribuye como binario/librería `custom` y no ofrece formatos estándar (safetensors, GGUF) ni integración con servidores de inferencia conocidos.
- El autor declara "zero PyTorch" y un checkpoint propietario `BCN1`, lo que implica que la reproducción depende del código del repositorio y de CUDA `sm_89`.
- Las muestras de generación están truncadas en la documentación, lo que impide evaluar la calidad completa de las respuestas.
- No hay benchmarks estándar publicados, por lo que no se puede estimar su comportamiento frente a modelos de 1–2 B en tareas reales.

## Enlaces

- Hugging Face: https://huggingface.co/FrontierAIOSS/BCN-1-Flash
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
