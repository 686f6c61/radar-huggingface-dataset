# 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF

## Resumen

Repositorio espejo de los pesos cuantizados en GGUF (Q4_K_M) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario 1bit-MONSTER. No se trata de una cuantización propia: el autor rehospeda sin modificar los bytes generados por Qwen en Qwen/Qwen2.5-1.5B-Instruct-GGUF, en la revisión 91cad511, y les añade mediciones de rendimiento sobre hardware AMD Strix Halo.

El modelo subyacente es un transformer denso de 1.777.088.000 parámetros (aproximadamente 1,8 mil millones) afinado para instrucciones y conversación. Su interés ahora es práctico: su reducido tamaño permite ejecutarlo en GPU integradas y equipos de consumo, y el repositorio documenta cifras reales de throughput con llama.cpp en un Ryzen AI Max+ 395, además de una evaluación de calidad de la cuantización.

El autor advierte explícitamente de que la cuantización Q4_K_M queda por debajo de su umbral de calidad: mide un 89,0 % de coincidencia same top-1 y una KLD media de 0,0430 frente a la versión fp16, cuando su criterio para publicitar una cuantización es del 95 %. Recomienda usar Q8_0 o superior si se prioriza la fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, sin mezcla de expertos) |
| Parametros totales | 1.777.088.000 (1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio aloja una cuantización GGUF Q4_K_M de Qwen2.5-1.5B-Instruct, un transformer denso de 1,8B parámetros. La cuantización no es obra de 1bit-MONSTER: el archivo qwen2.5-1.5b-instruct-q4_k_m.gguf es copia literal del publicado por Qwen en Qwen/Qwen2.5-1.5B-Instruct-GGUF en la revisión 91cad511, reetiquetado para la familia de modelos del autor. No se ha convertido ni re-cuantizado nada, y la model card no aporta detalles propios sobre datos de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO).

La única información técnica nueva son las mediciones de fidelidad de la cuantización realizadas con llama-perplexity --kl-divergence (fork 345dbad3c) sobre 8 ventanas de 512 tokens de wikitext-2 en CPU, el 16 de diciembre de 2026. Frente a la referencia fp16 (sha256 fc89e330deb3fd8f…), el Q4_K_M obtiene un 89,0 % de coincidencia same top-1 y una KLD media de 0,0430. El autor indica que su estándar para una cuantización publicitada es del 95 %, por lo que marca este archivo como "por debajo del umbral de calidad".

## Capacidades

- Generación de texto en modo conversacional (el repositorio está etiquetado como "conversational").
- Seguimiento de instrucciones propio de un modelo de la serie Instruct de Qwen2.5.
- Despliegue mediante llama.cpp y motores compatibles con GGUF (endpoints compatible según las etiquetas del Hub).
- Ejecución en GPU integrada AMD Strix Halo vía el motor 1bit (ruta llama.cpp, dispositivo HRX).
- Capacidades de tool calling, agentes, matemáticas, código o visión: no disponibles en la información proporcionada (para know-how detallado del modelo base, consultar Qwen/Qwen2.5-1.5B-Instruct).

## Casos de uso

- Asistentes conversacionales locales en portátiles y mini-PC: con 1,8B parámetros y un GGUF de Q4_K_M de tamaño reducido (el repositorio completo ocupa 1,1 GB), el modelo cabe en memoria compartida de CPU/GPU y ofrece respuestas en conversaciones de baja complejidad sin conexión a la nube.
- Prototipado y validación de pipelines con llama.cpp: sirve como modelo de pruebas rápido para integraciones compatibles con GGUF antes de escalar a un modelo mayor de la misma familia.
- Ejecución en AMD Ryzen AI Max+ 395 (Radeon 8060S): es el escenario que documenta el autor, con 7.178 tok/s de prefill (pp512) y 177 tok/s de generación (tg128) en Q4_K_M, suficiente para un asistente interactivo local.
- Despliegue en entornos con memoria muy restringida: el tamaño del archivo Q4_K_M lo hace viable en equipos de consumo y en contenedores pequeños donde un modelo de 7B o más no cabría.
- Evaluación de cuantizaciones en pipelines de control de calidad: el repositorio aporta una metodología medible (same top-1 y KLD frente a fp16) que puede replicarse para otras cuantizaciones antes de adoptarlas en producción.
- Punto de partida para experimentación con el motor 1bit: la orden "1bit serve -m qwen2.5-1.5b-instruct-q4_k_m.gguf --device hrx" permite reproduces las cifras publicadas sobre el hardware de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí existen mediciones de throughput y de fidelidad de cuantización:

| Metrica | Valor | Contexto de medicion |
|---|---|---|
| pp512 (prefill) | 7.178 ± 135 tok/s | Strix Halo (Ryzen AI Max+ 395 / Radeon 8060S), llama.cpp build 5776842df, --device HRX0 -ngl 99, llama-bench -p 512 -n 128 -r 3, 27-11-2026 |
| tg128 (generacion) | 177 ± 0,2 tok/s | Mismo entorno |
| pp512 (Vulkan, backend retirado) | 5.198 tok/s | Strix Halo, septiembre de 2026 |
| tg128 (Vulkan, backend retirado) | 172 tok/s | Strix Halo, septiembre de 2026 |
| Same top-1 vs fp16 | 89,0 % | 8 × 512 wikitext-2, CPU, 16-12-2026 |
| KLD media vs fp16 | 0,0430 | Mismo experimento |

Umbral de calidad declarado por el autor: 95 % de same top-1. El archivo Q4_K_M no lo alcanza.

## Requisitos de hardware

- VRAM/memoria para inferencia: el archivo Q4_K_M ocupa una fracción de los 1,1 GB totales del repositorio; debe asumirse la necesidad de memoria adicional para la ventana de contexto y estados de atención (no cuantificada en la información disponible).
- GPU recomendadas por el autor: Radeon 8060S integrada en AMD Ryzen AI Max+ 395 (Strix Halo), ejecutando con memoria compartida y --device HRX0.
- Cualquier GPU compatible con llama.cpp (Vulkan, CUDA o ROCm) puede alojar el archivo por su tamaño; no se han publicado cifras concretas para modelos tipo RTX 4090, A100 u H100.
- Cabe en GPU de consumo e incluso en CPU: el experimento de fidelidad se ejecutó en CPU.
- Opciones de despliegue: llama.cpp (incluido en el motor 1bit, ruta HRX), cualquier runtime GGUF compatible con la etiqueta endpoints_compatible del Hub, y la orden "1bit serve -m qwen2.5-1.5b-instruct-q4_k_m.gguf --device hrx".
- Latencia/throughput: 7.178 tok/s de prefill y 177 tok/s de generación en Strix Halo en una sola ventana sobre una máquina compartida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF (este) | 1,8B | no disponible | pp512 7.178 tok/s, tg128 177 tok/s en Strix Halo | Apache-2.0 | GGUF (Q4_K_M) |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF (original) | 1,8B | no disponible | no disponible en la fuente | Apache-2.0 | GGUF (incluye fp16 y varias cuantizaciones) |
| Qwen/Qwen2.5-1.5B-Instruct (pesos base) | 1,8B | no disponible | no disponible en la fuente | Apache-2.0 | safetensors |

La diferencia frente al repositorio original de Qwen es únicamente operativa: este mirror incluye la medición de fidelidad de la cuantización y las cifras de rendimiento en Strix Halo, pero ofrece un solo archivo Q4_K_M, mientras el repositorio de Qwen permite elegir cuantizaciones mayores (Q8_0 u otras) con mayor fidelidad.

## Limitaciones y advertencias

- Calidad de la cuantización: el propio autor desaconseja este Q4_K_M para usos que exijan fidelidad; medido a 89,0 % same top-1 (KLD 0,0430) frente a fp16, por debajo de su umbral del 95 %. Recomienda Q8_0 o superior.
- Sesgos conocidos: no disponibles en la información proporcionada; el repositorio no documenta evaluación de sesgos del modelo base.
- Riesgo de alucinación: inherente a un modelo lingüístico de 1,8B parámetros; no hay evaluaciones en la fuente que lo midan.
- Idioma: los idiomas soportados figuran como no disponibles en la información proporcionada; el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible; no debe asumirse una ventana concreta sin consultar el modelo base.
- Licencia: Apache-2.0 heredada del modelo base, sin restricciones adicionales declaradas para uso comercial.
- Las cifras de throughput se midieron en una sola ventana sobre una máquina compartida y en una versión concreta de llama.cpp (build 5776842df); no son extrapolables sin verificación.
- La ruta de ejecución propietaria (dispositivo HRX del motor 1bit) y la guía de Strix Halo requieren Linux y hardware AMD para reproducir las mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-1.5B-Instruct-GGUF
- Modelo base (instrucciones): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Perfil y familias del autor: https://huggingface.co/1bit-MONSTER#families
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Motor en GitHub: https://github.com/1bit-MONSTER/engine
