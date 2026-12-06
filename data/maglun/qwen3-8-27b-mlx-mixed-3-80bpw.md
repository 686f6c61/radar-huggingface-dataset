# maglun/Qwen3.8-27B-MLX-Mixed-3.80bpw

## Resumen

Qwen3.8-27B-MLX-Mixed-3.80bpw es una conversión cuantizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario maglun, orientada específicamente a Apple Silicon mediante la librería MLX-VLM. Se trata de una compilación de precisión mixta que reduce el checkpoint original en BF16 (51,75 GiB de pesos de texto) hasta 12,76 GiB, con una media agregada de 3,8016 bits por peso sobre los 26.895.998.464 parámetros de la torre de lenguaje. El modelo conserva la torre de visión sin cuantizar en BF16 (0,86 GiB) y prescinde intencionadamente de los pesos MTP del checkpoint original.

El modelo base es un transformer multimodal de tipo image-text-to-text con capacidades declaradas de razonamiento, modo thinking, tool calling y function calling. Esta conversión no introduce ninguna modificación algorítmica: es un artefacto de despliegue pensado para ejecutarse en hardware Apple (M-series) mediante MLX, con el objetivo de hacer viable un modelo de 27.000 millones de parámetros en equipos con memoria unificada de 64 GB. La relevancia actual reside en que permite inferencia local de un modelo multimodal de razonamiento con un consumo de memoria de aproximadamente 13,7 GB.

La licencia Apache 2.0 del modelo base se mantiene, lo que habilita uso comercial. El artefacto se publicó en agosto de 2026 y se actualizó en octubre de 2026 con una comparativa ampliada frente a otras cuantizaciones de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje + torre de visión), con capas de mezcla lineal; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 27.356.728.560 (26.895.998.464 en la torre de texto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín mixta: 3 bits grupo 128 (ratio 3,25); 3, 4 y 5 bits grupo 64 (ratios 3,5 / 4,5 / 5,5); capas de estado, convolución y normas en 16 bits; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.655 tensores de texto + 333 de visión; 12,76 GiB en total |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de cuantización, no el entrenamiento del modelo base. La torre de lenguaje emplea una política afín de precisión mixta explícita: embeddings y cabeza LM sin atar a 3,25 bits (3 bits con grupo de 128), proyecciones Q/K a 3,5 bits, V/O a 4,5 bits, gate del MLP a 3,25 bits, up a 3,5 bits y down a 3,5 bits. Las capas humanas 1-7 y 55-64 (índices 0-6 y 54-63) reciben protección de borde, elevando Q/K, V/O y down hasta 5,5 bits en esos extremos. Los componentes del mezclador lineal mantienen sus estados (`in_proj_a`, `in_proj_b`, `A_log`, `dt_bias`), convoluciones y normas en 16 bits, lo que sugiere que el modelo base incorpora capas de mezcla lineal junto con atención estándar, aunque la proporción exacta no se detalla.

La torre de visión se conserva íntegramente en BF16 como conversión MLX-VLM sin cuantizar. Los pesos MTP (multi-token prediction) del checkpoint fuente se excluyen deliberadamente, ya que la generación autorregresiva normal de texto, imagen y vídeo no requiere el drafter companion. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con modo thinking y control de esfuerzo de razonamiento (`reasoning_effort`).
- Generación y comprensión de código, con resultados medidos en HumanEval+.
- Resolución de problemas matemáticos, con resultados medidos en GSM8K.
- Comprensión de imágenes (pipeline image-text-to-text) y, según la model card, generación de vídeo.
- Tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso, inferidas de las etiquetas del modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo obtiene un 75,0 % de pass@1 en HumanEval+ (n=8) y admite tool calling, por lo que puede integrarse en un flujo de edición y ejecución de pruebas sobre un Mac con 64 GB de memoria unificada, sin enviar código a servicios externos.
- Análisis de documentos con imagen: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales en una única llamada image-text-to-text.
- Razonamiento matemático asistido: con un 91,7 % en GSM8K (n=12) y modo thinking controlable, es adecuado para tutores o verificadores de cálculos donde se quiere limitar el coste de razonamiento con `reasoning_effort=low`.
- Agentes locales con herramientas: las etiquetas de tool calling y function calling permiten construir agentes que invoquen APIs locales o scripts del sistema en un entorno de escritorio Apple Silicon.
- Prototipado e investigación en MLX: sirve como banco de pruebas para estudiar el impacto de la cuantización de 3,80 bpw frente a alternativas de 4,25 y 4,95 bpw, con métricas reproducidas en la propia model card.
- Despliegue con presupuesto de memoria ajustado: con 12,76 GiB de carga, es la opción de la familia que menor huella ocupa, útil en equipos de 32-64 GB donde las variantes de 4,95 bpw no dejan margen para el contexto y el resto del sistema.
- Generación de vídeo o descripción de vídeo: la model card menciona generación de vídeo entre las funciones que no requieren el drafter MTP, aunque no se aportan detalles ni métricas al respecto.

## Benchmarks y rendimiento

Resultados publicados en la model card. La primera tabla corresponde a la comprobación del día de lanzamiento (corpus PPL de 6 documentos); la segunda, a la comparativa del 15-10-2026 sobre un Apple M5 Pro de 64 GB con mlx 0.32.3, mlx-vlm 0.7.6 y mlx-lm 0.32.0 (corpus PPL de 4 documentos). Las columnas PPL de ambas tablas no son comparables entre sí.

| Check (lanzamiento) | BF16 texto | Release 4,95 bpw | Release 3,80 bpw |
|---|---:|---:|---:|
| PPL en chat retenido (n=6) ↓ | 5,6728 | 5,7428 | 6,2212 |
| HumanEval+ pass@1 (n=8) | 75,0 % | 75,0 % | 75,0 % |
| GSM8K accuracy (n=12) | 91,7 % | 100,0 % | 91,7 % |

| Build (M5 Pro, 64 GB) | GiB | GB | bpw | PPL ↓ | HumanEval+ (n=8) | GSM8K (n=12) | tok/s decode |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 texto (cross-host) | 51,75 | 55,56 | 16 | 5,8107 | 75,0 % | 91,7 % | — |
| Hermano mixto afín 4,95 bpw | 16,36 | 17,57 | 4,95 | 5,9056 | 75,0 % | 100,0 % | 15,96 |
| MXFP4, solo texto | 13,31 | 14,29 | 4,251 | 6,0271 | 75,0 % | 100,0 % | 18,19 |
| MXFP4 + visión BF16 + drafter MTP | 14,17 | 15,21 | 4,251 | 6,0271 | 75,0 % | 100,0 % | 18,17 |
| Esta release, mixto afín 3,80 bpw | 12,76 | 13,70 | 3,80 | 6,4916 | 75,0 % | 91,7 % | 19,93 |

El propio autor advierte que HumanEval+ con n=8 no discrimina entre builds (todas las filas dan 75,0 %) y que GSM8K solo separa esta release de BF16 por un único ítem (8,3 %). La PPL es el único eje con resolución real: 0,46 puntos peor que MXFP4 (7,7 % relativo).

## Requisitos de hardware

- Memoria para los pesos: 12,76 GiB (13,70 GB) en total, de los cuales 11,90 GiB son texto y 0,86 GiB visión BF16. Hay que sumar la caché KV y el contexto, no cuantificados en la información disponible.
- Hardware de referencia medido: Apple M5 Pro con 64 GB de memoria unificada. Los resultados de lanzamiento se obtuvieron en un Apple M4 Pro ya retirado.
- Compatibilidad: exclusivamente Apple Silicon mediante MLX; no es un artefacto utilizable en GPU NVIDIA o AMD sin reconversión.
- Cabe en equipos Apple con 32 GB de memoria unificada en teoría por tamaño de pesos, aunque el margen para contexto y sistema no está documentado.
- Despliegue: mlx-vlm (y mlx-lm para la parte de lenguaje). No se proporcionan instrucciones ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 19,93 tok/s de decodificación en el M5 Pro de referencia, la cifra más alta del conjunto comparado (frente a 15,96 tok/s del build de 4,95 bpw y 18,19 tok/s de MXFP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | PPL (corpus 4 docs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este build (3,80 bpw) | 27,36 B | no disponible | 12,76 GiB | 6,4916 | Apache 2.0 | MLX, Apple Silicon |
| Hermano mixto afín 4,95 bpw | 27,36 B | no disponible | 16,36 GiB | 5,9056 | Apache 2.0 | MLX, Apple Silicon |
| MXFP4 solo texto | 27,36 B | no disponible | 13,31 GiB | 6,0271 | Apache 2.0 | MLX, Apple Silicon |
| BF16 fuente | 27,36 B | no disponible | 51,75 GiB | 5,8107 | Apache 2.0 | MLX / otros |

Las tres alternativas cuantizadas son del mismo autor y familia, por lo que la comparación es interna. Frente a otros modelos de 27 B de otros desarrolladores no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- La pérdida de calidad es medible: 0,46 puntos de PPL peor que MXFP4 y un ítem de GSM8K perdido respecto a los builds de 4,25 y 4,95 bpw. El autor recomienda esta versión solo cuando el presupuesto de memoria o el throughput lo exijan.
- Las métricas conductuales publicadas son de tamaño muestral muy reducido (n=8 en HumanEval+, n=12 en GSM8K) y no permiten afirmaciones estadísticas; el propio autor las califica de cribado.
- Las columnas PPL de las dos tablas de la model card usan corpus distintos (6 y 4 documentos) y no son intercambiables.
- Los pesos MTP no están incluidos, por lo que no se puede usar decodificación especulativa con el drafter del checkpoint original.
- Dependencia total del ecosistema MLX y de hardware Apple Silicon; no hay soporte documentado para otras plataformas.
- No se documentan sesgos, riesgos de alucinación específicos ni limitaciones idiomáticas del modelo base en la información disponible.
- No se especifica la longitud de contexto soportada, dato crítico para planificar despliegues con ventanas largas.
- El rendimiento se midió en un único host; no hay datos de latencia en otros equipos Apple.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maglun/Qwen3.8-27B-MLX-Mixed-3.80bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión del checkpoint base: `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`
- Visualización de la asignación de bits (TensorLens): https://tensorlens.dev/maglun/Qwen3.8-27B-MLX-Mixed-3.80bpw
