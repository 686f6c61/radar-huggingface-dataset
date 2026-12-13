# changh95/pi05-base-bh-galaxy

## Resumen

pi05-base-bh-galaxy es un despliegue de inferencia del modelo vision-language-action (VLA) pi-0.5 de Physical Intelligence sobre un sistema Tenstorrent Blackhole Galaxy, compuesto por 32 chips Blackhole distribuidos en 4 bandejas de 8. Lo publica el usuario changh95 y no se trata de un modelo nuevo entrenado desde cero, sino de un port y una infraestructura de servicio que ejecuta el policy pi-0.5 como servidor websocket compatible con openpi, de modo que un cliente de robótica puede enviar observaciones (imágenes de cámara y prompt de tarea) y recibir acciones motoras.

La arquitectura del modelo subyacente combina un codificador visual SigLIP, un VLM Gemma-2B y un experto de acciones Gemma-300M basado en flow matching. El repositorio se centra en la capa de serving: un paquete de megakernels multi-configuración que soporta distintos tipos de robot (1-4 cámaras, prompts de 32 a 224 tokens, horizonte de 1 a 64 pasos y 1-16 pasos de denoising) y tres modos de despliegue seleccionables mediante `serve.sh --profile`.

Su relevancia es doble: por un lado demuestra la viabilidad de ejecutar políticas VLA de forma cerrada y a gran escala sobre aceleradores Tenstorrent en lugar de GPU, con capacidad declarada de 128 robots a 4 Hz en 32 chips y latencias p50 de 31,9 ms en configuración de un solo robot; por otro, publica métricas de éxito en LIBERO (1949/2000) con verificaciones bit-exactas frente a referencias, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: SigLIP (visión) + Gemma-2B (VLM) + Gemma-300M (experto de acciones con flow matching) |
| Parametros totales | no disponible (componentes: Gemma-2B + Gemma-300M + SigLIP) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; prompt bucket de 32 a 224 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | no disponible (pesos base en lerobot/pi05_libero) |

## Arquitectura y entrenamiento

El modelo subyacente es pi-0.5 de Physical Intelligence, una política VLA que combina percepción visual y comprensión del lenguaje con generación de acciones. La pila consta de un codificador de imagen SigLIP, un modelo de lenguaje Gemma-2B que procesa la instrucción y las observaciones, y un experto de acciones Gemma-300M entrenado con flow matching para producir trayectorias de acciones continuas. El repositorio no entrena el modelo: parte de `lerobot/pi05_base` y evalúa con el fine-tune `lerobot/pi05_libero` (commit `a217bfd3`).

La innovación técnica de este repositorio está en el sistema de serving sobre Tenstorrent. Se usa un paquete de megakernels multi-configuración que compila una única estructura de kernel capaz de atender las distintas formas de payload (número de cámaras, longitud de prompt, horizonte y pasos de denoising) sin recompilar por configuración. Sobre esa base se definen tres modos: `single-robot` (una celda TP8 con tensor-parallel sobre 8 chips, orientada a mínima latencia), `uniform-fleet` (un servidor megakernel por chip, con router y control de admisión, para flotas homogéneas) y `mixed-fleet` (un proceso por bandeja con planificación por deadline más temprano, admitiendo tipos de robot distintos por petición). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural (control robótico).
- Procesamiento de 1 a 4 cámaras como entrada visual.
- Soporte de prompts de tarea de 32 a 224 tokens.
- Predicción de horizontes de acción de 1 a 64 pasos.
- Denoising configurable de 1 a 16 pasos mediante flow matching.
- Servicio como policy server websocket compatible con openpi.
- Despliegue multi-chip con tensor parallelism (TP8) y agregación de flotas con router de admisión.
- Soporte de flotas heterogéneas (varios tipos de robot tras una única URL) en el modo `mixed-fleet`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación robótica con LIBERO: el modelo alcanza 1949/2000 en el benchmark LIBERO (4 suites x 10 tareas x 50 estados iniciales), por lo que sirve como referencia reproducible para comparar políticas VLA.
- Despliegue de flotas homogéneas de robots: con el perfil `uniform-fleet` se declaran 128 robots a 4 Hz sobre 32 chips con p99 de 144 ms, adecuado para almacenes o líneas de montaje con robots del mismo tipo.
- Flotas heterogéneas con múltiples tipos de robot: el perfil `mixed-fleet` admite entre 88 y 118 robots según la mezcla, útil cuando conviven brazos de distintas cámaras y horizontes tras un único endpoint.
- Control de un único robot con baja latencia: el perfil `single-robot` ofrece 31,9 ms p50 en la forma LIBERO, apropiado para tareas que requieren reactividad alta, como recogida y colocación.
- Evaluación de aceleradores alternativos a GPU: el repositorio permite medir throughput y latencia de una política VLA sobre Tenstorrent Blackhole, útil para decisiones de hardware en robótica.
- Integración en pipelines openpi: al exponerse como policy server websocket, se puede conectar a clientes existentes de openpi sin cambiar el código del robot.
- Pruebas de estrés y soak testing: los resultados incluyen pruebas de una hora con 1.843.200 de peticiones exactas, lo que sirve de base para validar fiabilidad en producción.

## Benchmarks y rendimiento

Datos medidos sobre Blackhole Galaxy con `lerobot/pi05_libero`:

| Modo | Chips | Robots a 4 Hz (p99 ≤ 200 ms) | LIBERO | Latencia 1 robot p50 / p99 |
|---|---|---|---|---|
| uniform-fleet (c2 L32 H10 N10) | 32 | 128 | 1949/2000 (un chip); 125/128 en 32 chips | 51,35 / 52,11 ms |
| uniform-fleet --trays T1 | 8 | 27 | 1949/2000 | 51,35 / 52,11 ms |
| mixed-fleet (mix B / C) | 32 | 118 / 88 | 1949/2000 | no medido |
| mixed-fleet --trays T2 | 8 | mix B 32, C 23, D 48 | 1949/2000 | no medido |
| single-robot (TP8, celda mc) | 8 | 1 celda (soak a 6) | 1936/2000 | 31,93 / 32,05-32,51 ms |

Otros tipos de robot en `uniform-fleet` sobre 32 chips: c1 183 robots, c3 74, c4 64. La línea base de un solo chip v1 es 1941/2000. Referencia de un solo chip p150a: 47,16 ms en cam2 y 77,63 ms en cam4.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole Galaxy con 32 chips (4 bandejas de 8); no se describe despliegue en GPU.
- Perfil `single-robot`: 8 chips (bandeja T0) en una celda TP8, la opción de menor latencia.
- Perfiles de flota: 32 chips completos; también hay variantes con 8 chips (`--trays T1` o `T2`).
- No se indica VRAM ni memoria por chip en la información disponible.
- No se documenta compatibilidad con GPU de consumo, vLLM, llama.cpp, Ollama ni TGI; el despliegue es específico de tt-metal/ttnn y openpi.
- Latencias medidas: 31,93 ms p50 en single-robot; 51,35 ms p50 en servidor de un chip; p99 de 144,0 ms con 128 robots en 32 chips.
- Throughput declarado: 128 robots a 4 Hz en 32 chips (1.843.200 peticiones en una hora de soak con resultado exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-base-bh-galaxy (este) | Gemma-2B + Gemma-300M + SigLIP | prompt 32-224 tokens, H 1-64 | LIBERO 1949/2000; 31,9 ms p50 single-robot | gemma | Hugging Face, Tenstorrent |
| pi05-base-p150 | mismos componentes | mismos buckets | 47,16 ms cam2 / 77,63 ms cam4 en p150a | gemma | Hugging Face |
| lerobot/pi05_libero | mismos componentes | mismos buckets | 1949/2000 (referencia de exactitud) | no disponible | Hugging Face |
| lerobot/pi05_base | mismos componentes | H 50, 224 tokens | no gated en Galaxy | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio es un port de serving, no un modelo nuevo; la calidad de las acciones depende de `lerobot/pi05_libero` y del fine-tune original.
- `--model base` (H = 50, 224 tokens) no está validado en ningún modo de Galaxy salvo una forma concreta con referencia de smoke test; el resto de formas base no se ha probado.
- Los tipos de robot distintos de la forma LIBERO se validan con puertas numéricas frente a referencias, no con éxito de tarea.
- No hay datos de sesgos, alucinación ni comportamiento fuera de distribución para el modelo subyacente en la información proporcionada.
- La licencia es Gemma Terms of Use, con posibles restricciones para uso comercial; conviene revisar los términos antes de producción.
- El despliegue está atado a hardware Tenstorrent Blackhole y a tt-metal/ttnn; no se documenta portabilidad a GPU.
- Las cifras de capacidad para 32 chips en tipos c1/c3/c4 están marcadas como WINDOW, sin soak de 32 chips.
- No se dispone de información sobre idiomas soportados ni cuantizaciones, lo que limita la planificación de despliegues con requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/pi05-base-bh-galaxy
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Pesos de evaluación: https://huggingface.co/lerobot/pi05_libero
- Referencia de un solo chip: https://huggingface.co/changh95/pi05-base-p150
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Paper referenciado: arXiv:2504.16054
