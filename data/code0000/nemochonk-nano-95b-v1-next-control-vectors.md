# Code0000/nemochonk-nano-95b-v1-next-control-vectors

## Resumen

NemoChonk-Nano-95B-v1-Next OpenCAST v4 Control Vector es un paquete de vectores de control (steering vectors) de 49 MB que modifica el comportamiento en tiempo de inferencia del modelo base nemochonk-nano-95b-v1-next, un modelo MoE de razonamiento orientado a código. Lo publica el usuario Code0000 en Hugging Face bajo licencia Apache 2.0 y se distribuye en el formato propietario `.ocrv`, consumido por la librería Radiance. No altera los pesos del modelo base: actúa sobre los estados ocultos del residual stream durante la decodificación.

El problema que resuelve es el "sobrepensamiento" del modelo base: en tareas difíciles de código, matemáticas y puzles visuales entra en bucles de razonamiento repetitivos que consumen más de 60 000 tokens o agotan el contexto antes de emitir la respuesta final. El vector incorpora un freno adaptativo de pensamiento y un detector de escape de bucles que reducen los cortes por límite de tokens entre un 75 % y un 83 %, según las métricas publicadas por el autor.

Es relevante porque permite ajustar el comportamiento de un modelo de 95 000 millones de parámetros sin reentrenar ni descargar otro checkpoint de decenas de gigabytes, y porque el autor afirma que el paquete es portable entre cuantizaciones (KTQ, IQ4R, FP8, BF16) y activable o desactivable por petición en el mismo servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control sobre un modelo base MoE (18 bancos, R=18, L=72 capas, D=9216, capa de router 22) |
| Parametros totales | No disponible para el modelo base; el paquete de vectores ocupa 50,5 MB (`.ocrv`) más 32 KB de configuración |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las evaluaciones se hicieron con `--no-cap` y con un límite de 16k tokens) |
| Tipos de cuantizacion | El paquete declara portabilidad entre KTQ, IQ4R, FP8 y BF16; la evaluación se hizo en BF16 exacto |
| Idiomas soportados | Inglés (en) y alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ocrv` (vector pack propietario), `live_ctrl_03da00.bin` (Protocol v4 LiveCtrlBlock) y JSON equivalente |

## Arquitectura y entrenamiento

El paquete no es un modelo de pesos, sino un conjunto de 18 bancos de vectores de dirección aplicados sobre el residual stream de nemochonk-nano-95b-v1-next. Cada banco se ortogonaliza mediante Gram-Schmidt contra el subespacio de seguridad y gobernanza (`late_brake`, `pivot_escape`, `refusal_guard`), con una interferencia residual declarada de 0,0. Los bancos de capacidad (razonamiento y código) se confinan en las capas intermedias L0..L48 con un desvanecimiento coseno en L49..L57, mientras que los gobernadores anti-bucle permanecen activos hasta la capa L68.

La aplicación es dinámica: un controlador de mitad de decodificación con 40 salidas se actualiza cada 16 tokens para mezclar las intensidades de dirección según la tarea. Incluye una puerta H1 MuDec-OOD que mide la distancia fuera de distribución en el subespacio de 64 dimensiones de la capa 22, de modo que las peticiones desconocidas permanecen cerca del comportamiento del modelo base. Un proxy opcional en C++17 añade salida temprana Cost-Aware DEER+EAT, bypass de stock para prosa creativa y escalado de freno hasta 40k–72k tokens. No se proporcionan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni detalles del procedimiento de ajuste de los vectores.

## Capacidades

- Generación de texto y razonamiento prolongado con control del número de tokens empleados.
- Generación y ejecución de código competitivo (AtCoder, LeetCode); el paquete reporta 87,5 % en `coding_exec` en microBenchmark v4.0.
- Freno adaptativo de pensamiento y detección de bucles para evitar cadenas de razonamiento circulares.
- Ortogonalización de los bancos de capacidad respecto a los gobernadores de seguridad, con puerta OOD para no degradar peticiones desconocidas.
- Activación y desactivación por petición sin recargar pesos.
- Bypass de stock en prosa creativa mediante el proxy opcional, que desactiva el vector en poemas y texto creativo.
- Capacidades multilingües limitadas a inglés y alemán.
- El paquete admite el modo de pensamiento extendido del modelo base, gestionado mediante las etiquetas think.

## Casos de uso

- Generación de código en producción: el controlador reduce el consumo de tokens un 46,8 % de media en tareas sin límite (62 507 → 33 265 tokens), lo que abarata el coste por petición en pipelines de generación de código con razonamiento largo.
- Resolución de problemas de programación competitiva: el autor reporta un 80,0 % en un subconjunto de LiveCodeBench-Hard (v5 y v6) frente al 65,0 % del modelo base, con un 29,3 % menos de tokens, lo que lo hace adecuado para entornos de evaluación tipo juez.
- Agentes de código con múltiples pasos: el detector de escape de bucles evita que el modelo se quede atascado en iteraciones repetitivas, reduciendo los cortes por límite de contexto entre un 75 % y un 83 %.
- Servidores multiinquilino con cuantización mixta: al ser portable entre KTQ, IQ4R, FP8 y BF16 y conmutarse por petición, permite servir el mismo modelo base con y sin el vector de control en el mismo despliegue.
- Asistentes de razonamiento matemático: el freno de pensamiento evita cadenas de más de 60k tokens sin truncar razonamiento matemático válido, según el autor.
- Evaluación comparativa de técnicas de steering: el paquete incluye `benchmark_summary.json` y la configuración JSON del controlador, útiles como referencia reproducible para comparar vectores de control con el stock.
- Integración en un proxy de inferencia: el proxy C++17 opcional expone `:8200/v1` con salida temprana DEER+EAT, útil para despliegues con presupuesto de tokens ajustado.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de microBenchmark v4.0 (64 tareas, ejecutadas con `--no-cap` y con límite de 16k) y de un subconjunto OOD de LiveCodeBench-Hard (v5 y v6, 20 tareas: 10 de AtCoder y 10 de LeetCode), medidos en Radiance 2.13 con BF16 exacto. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | Stock | Con vector 03da00 | Variacion |
|---|---:|---:|---:|
| microBenchmark v4.0 (global) | 53,12 % | 56,25 % | +3,13 pp |
| microBenchmark v4.0 (sin visión) | — | 64,81 % | — |
| microBenchmark v4.0 `coding_exec` | 68,8 % | 87,5 % | +18,7 pp |
| Tokens medios (sin límite) | 62 507 | 33 265 | −46,8 % |
| Eficiencia de tokens | 0,86 | 1,68 | ×1,95 |
| Consistencia de pares | — | 50,0 % | — |
| Cortes por límite o agotamiento | — | — | −75 % a −83 % |
| LiveCodeBench-Hard OOD (20 tareas) | 65,0 % (13/20) | 80,0 % (16/20) | +15,0 pp |
| Tokens en LiveCodeBench-Hard | 17 389 | 12 298 | −29,3 % |

En LiveCodeBench-Hard el autor indica 3 aciertos nuevos y 0 regresiones frente al modelo base.

## Requisitos de hardware

- VRAM para el vector: 50,5 MB en disco y en VRAM más 32 KB de configuración; el consumo dominante es el del modelo base de 95B.
- No se especifica VRAM para inferir nemochonk-nano-95b-v1-next en ninguna cuantización.
- GPU compatibles: no disponible. El autor indica que la direccion se aplica en la GPU y que el paquete es portable entre KTQ, IQ4R, FP8 y BF16, pero no lista GPUs concretas como A100, H100 o RTX 4090.
- Encaje en GPU consumer: no disponible.
- Despliegue: librería Radiance (versión 2.13 evaluada, con `--no-cap` y `kv-cache-dtype: bf16`), proxy opcional en C++17 con endpoint `:8200/v1`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican mediciones de latencia ni de throughput; sí la reducción de tokens por tarea (−46,8 % y −29,3 %).

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. El único punto de comparación documentado es el modelo base sin vector (stock), del que no se dispone de datos de tamaño de parámetros por aproximado ni de especificaciones oficiales.

| Dimension | Modelo base stock | Con vector 03da00 | Otros modelos comparables |
|---|---:|---:|---|
| microBenchmark v4.0 | 53,12 % | 56,25 % | no disponible |
| `coding_exec` | 68,8 % | 87,5 % | no disponible |
| LiveCodeBench-Hard OOD | 65,0 % | 80,0 % | no disponible |
| Tokens medios | 62 507 | 33 265 | no disponible |
| Licencia | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El autor no documenta sesgos evaluados.
- Riesgo de alucinación: no se reporta medición de alucinación; los resultados de microBenchmark v4.0 y LiveCodeBench-Hard no cubren esa dimensión.
- El autor advierte de que los subconjuntos de evaluación no cubren todas las cargas de trabajo y recomienda validar en los propios prompts y reportar regresiones.
- Los resultados provienen de una única configuración (Radiance 2.13, `tp-wire: exact`, `kv-cache-dtype: bf16`); no hay datos de rendimiento en KTQ, IQ4R ni FP8 pese a declararse portable.
- Las métricas van referidas al controlador concreto `03da00`; el resto de presets del paquete de 18 bancos no tienen resultados publicados.
- Licencia: Apache 2.0 para el paquete de vectores; la licencia del modelo base no se indica en la información disponible, por lo que el uso comercial depende también de los términos de nemochonk-nano-95b-v1-next.
- El paquete requiere la librería Radiance y el formato `.ocrv`; no hay evidencia de integración con ecosistemas habituales como vLLM, llama.cpp, Ollama o TGI.
- No se documenta el procedimiento de calibración ni una evaluación de si la ortogonalización contra el subespacio de seguridad es suficiente en producción.
- El repo tiene 0 descargas y 2 likes, sin validación independiente de terceros.
- El proxy C++17 opcional con endpoint `:8200/v1` y la puerta `H1 MuDec-OOD` no están documentados en detalle en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/nemochonk-nano-95b-v1-next-control-vectors
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de la librería Radiance: no disponible
- Enlaces a papers, blogs, repos o demos adicionales: no disponible
