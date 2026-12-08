# drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF

## Resumen

Drillable-3D es una compresión del modelo Qwen3-Coder-30B-A3B-Instruct, desarrollado originalmente por Alibaba Qwen y adaptado por Drillable mediante una técnica propietaria de compresión tridimensional que combina poda de expertos, poda de profundidad y cuantización de precisión mixta. El resultado es un checkpoint GGUF de 6,54 GiB que cabe en un Mac de 16 GB o en GPUs consumer de 8-12 GB, manteniendo capacidad de generación de código cercana al modelo original.

El modelo base es un transformer MoE con 128 expertos y 48 capas, 30.500 millones de parámetros totales y 3.300 millones activos por token, entrenado específicamente para tareas de código. La compresión Drillable-3D reduce la arquitectura a 64 expertos y 44 capas, logrando un archivo un 61% más pequeño que el cuantizado estándar a 4 bits (~16 GiB) sin degradación estadísticamente significativa frente a alternativas de poda 1D más grandes.

Su relevancia actual radica en que permite ejecutar un modelo de código de clase 30B en hardware de consumo con contexto de 32K, manteniendo compatibilidad nativa con llama.cpp, Ollama y LM Studio sin kernels personalizados ni forks del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-MoE), 64 expertos × 44 capas tras compresión Drillable-3D |
| Parametros totales | 14.746.317.824 (checkpoint comprimido); base original: 30.500 millones |
| Parametros activos | 3.300 millones (modelo base); no disponible para el checkpoint comprimido |
| Longitud de contexto | 32K tokens (recomendado 16K-32K en 16 GB); contexto nativo del base: 256K |
| Tipos de cuantizacion | Q3_K_S (6,54 GiB) e IQ3_M con imatrix (6,59 GiB) |
| Idiomas soportados | No disponible (el modelo base soporta principalmente inglés y chino, más multilingüe limitado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX separada |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-30B-A3B-Instruct es un transformer con arquitectura Mixture-of-Experts de 128 expertos y 48 capas, con 30.500 millones de parámetros totales y 3.300 millones activos por token. Fue entrenado por Alibaba Qwen sobre un corpus masivo de código y texto, con fases de preentrenamiento, ajuste supervisado y optimización por preferencias (RLHF/DPO) orientadas a instrucciones de programación.

La compresión Drillable-3D aplica una poda conjunta en tres ejes: reduce expertos de 128 a 64, capas de 48 a 44, y aplica cuantización de precisión mixta. Según el autor, esta aproximación multidimensional supera a la poda 1D REAP estándar, que al reducir a tamaño similar (6,5 GiB) pierde 13 puntos porcentuales de rendimiento. El checkpoint resultante mantiene compatibilidad total con llama.cpp estándar, sin necesidad de kernels personalizados ni forks del runtime.

## Capacidades

- Generación de código en Python, con rendimiento medido de 82,3% en HumanEval-164 y 73,0% en MBPP-200.
- Resolución de bugs en repositorios reales (52% en Repo-Bug-25) y casos límite (80% en Edge-Stress-25).
- Razonamiento multi-paso y tareas de instrucción conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling y function calling heredado del modelo base Qwen3-Coder.
- Capacidades de agente y razonamiento multi-paso propias de la familia Qwen3-Coder.
- Ejecución local nativa en llama.cpp, Ollama y LM Studio con Flash Attention.
- Compatible con endpoints OpenAI mediante `llama-server`.
- Capacidades multilingües limitadas heredadas del base (no verificadas en el checkpoint).

## Casos de uso

- Asistencia de código en portátiles de 16 GB: el archivo de 6,54 GiB permite ejecutar el modelo junto con IDE, navegador y 32K de contexto en un Mac M4 de 16 GB, algo imposible con el cuantizado estándar de ~16 GiB.
- Autocompletado y generación en GPUs consumer de 8-12 GB: cabe en RTX 3060/4060 Ti y similares, habilitando un asistente de código local sin dependencia de la nube.
- Endpoint local compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en el puerto 8080 y conectarlo a herramientas que usen la API de OpenAI (Continue, Cline, Aider).
- Reparación de bugs en repositorios: el rendimiento medido en Repo-Bug-25 (52%) lo hace útil para tareas de depuración asistida sobre fragmentos de código con tests unitarios.
- Generación de tests unitarios y código de validación: su rendimiento en MBPP y HumanEval lo respalda para producir funciones Python verificables por ejecución.
- Prototipado rápido en entornos con recursos limitados: ideal para desarrolladores que quieren un modelo de código de clase 30B sin infraestructura GPU dedicada.
- Integración en pipelines de CI/CD locales: al ser GGUF compatible con llama.cpp, puede ejecutarse en runners sin GPU dedicada con cuantización Q3.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 414 tareas ejecutables de Python en Apple M4 de 16 GB, greedy (temp=0.0):

| Modelo | Runtime | Tamano disco | HumanEval (164) | MBPP (200) | Repo+Edge (50) | Total 414 |
|---|---|---|---|---|---|---|
| Drillable-3D Q3KS (64E × 44L) | llama.cpp | 6,54 GiB | 82,3% | 73,0% | 66% | 75,85% |
| Drillable-3D MLX (64E × 44L) | mlx-lm | 6,61 GiB | 83,5% | 73,0% | 58% | 75,36% |
| 1D REAP-62% (48E × 48L) | mlx-lm | 6,51 GiB | 75,6% | 67,5% | 42% | 67,63% |
| 1D REAP-50 (64E × 48L) | mlx-lm | 8,41 GiB | 86,0% | 75,0% | 62% | 77,78% |

Comparación estadística: frente a 1D REAP-62% del mismo tamaño, Drillable-3D Q3KS obtiene +8,22 pp (McNemar p = 0,000045). Frente a 1D REAP-50 (8,41 GiB, 22,2% más grande), la diferencia de +1,9 pp no es significativa (p = 0,322).

Velocidad nativa en M4 16 GB (B=1): Q3KS 39,1 tok/s en contexto corto y 27,1 tok/s a 4K de contexto (356 tok/s de prefill a 4K); IQ3M 46,1 tok/s en corto y 28,9 tok/s a 4K (387 tok/s de prefill).

## Requisitos de hardware

- VRAM/RAM estimada: ~6,5 GiB en disco; ~10,1 GiB de pico de RAM a 4K de contexto (referencia del autor para el modelo de 8,41 GiB; el de 6,54 GiB requiere menos).
- Cabe en Mac de 16 GB (M4 medido) con IDE y 32K de contexto abiertos.
- Cabe en GPUs consumer de 8-12 GB (RTX 3060, 4060 Ti, 4070) con cuantización Q3.
- GPUs recomendadas para mayor velocidad: RTX 4090, A100, H100 (no medidas por el autor en este checkpoint).
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio; variante MLX para Apple Silicon.
- Latencia/throughput medidos: 39,1 tok/s corto y 27,1 tok/s a 4K en M4 16 GB con Q3KS; 46,1 tok/s corto con IQ3M.
- Flash Attention recomendado (`-fa on`) y `-ngl 99` para descarga completa en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano disco | HumanEval | Licencia |
|---|---|---|---|---|---|
| Drillable-3D Q3KS | 64E × 44L (base 30B-A3B) | 32K recomendado (base 256K) | 6,54 GiB | 82,3% | Apache 2.0 |
| 1D REAP-62% | 48E × 48L | 32K | 6,51 GiB | 75,6% | Apache 2.0 (derivado) |
| 1D REAP-50 | 64E × 48L | 32K | 8,41 GiB | 86,0% | Apache 2.0 (derivado) |
| Qwen3-Coder-30B-A3B-Instruct (4-bit estándar) | 128E × 48L | 256K | ~16 GiB | No medido aquí | Apache 2.0 |

## Limitaciones y advertencias

- Modelo derivado por compresión agresiva: la poda de expertos y capas puede degradar tareas distintas a las medidas (código Python). No se han evaluado matemáticas, razonamiento general ni otros lenguajes de programación.
- Los benchmarks son del autor, sobre 414 tareas Python y un único hardware (M4 16 GB); no han sido replicados de forma independiente.
- El contexto práctico recomendado es 32K, muy por debajo de los 256K nativos del modelo base; el contexto largo puede degradar el rendimiento en 16 GB.
- Idiomas soportados no verificados en el checkpoint; el modelo base está orientado a inglés y chino principalmente.
- Riesgo de alucinación de APIs y librerías inherente a modelos de código; los tests unitarios son imprescindibles en producción.
- Sesgos heredados del corpus de entrenamiento del modelo base (no documentados en la información disponible).
- Licencia Apache 2.0 permite uso comercial, pero el autor solicita mantener "Drillable-3D" en el nombre del archivo al redistribuir y establecer `base_model: drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; madurez de la comunidad aún no contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Variante MLX: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX
- Sitio del autor: https://drillable.com
