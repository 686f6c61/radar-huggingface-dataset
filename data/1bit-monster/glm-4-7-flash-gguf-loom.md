# 1bit-MONSTER/GLM-4.7-Flash-GGUF-loom

## Resumen

GLM-4.7-Flash-GGUF-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario 1bit-MONSTER para ejecutar el checkpoint cuantizado `GLM-4.7-Flash-Q4_K_M.gguf` de unsloth/GLM-4.7-Flash-GGUF sobre GPU AMD mediante la ruta Loom del ecosistema HRX. No modifica los pesos: empaqueta el GGUF original para que pueda servirse con `loom-serve` en hardware AMD, en concreto en un Ryzen AI Max+ 395 "Strix Halo" con gráficos Radeon 8060S (gfx1151).

El modelo subyacente es GLM-4.7-Flash de zai-org, una arquitectura de mezcla de expertos (MoE) según se deduce de la nota metodológica del propio autor, que describe el techo de cuatro flujos asumiendo que los cuatro flujos enrutan a los mismos expertos. El interés de este repositorio es fundamentalmente de infraestructura: ofrece una alternativa de inferencia con mejoras medidas frente a llama.cpp ROCm en el mismo GGUF y la misma máquina (hasta +43 % en decodificación y +481 % en prefill de 2k tokens).

El autor advierte explícitamente de que el archivo Q4_K_M está por debajo de su umbral de calidad: 89,2 % de coincidencia top-1 y KLD medio de 0,1296 frente al BF16, cuando su criterio para una cuantización publicitada es del 95 %. Para usos que prioricen calidad recomienda Q8_0 o superiores del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según la nota metodológica del autor; modelo base GLM-4.7-Flash de zai-org |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (hay medidas de decodificación tras ~2k tokens y prefill de hasta 8k; las filas de 32k y 16k figuran como no medidas) |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` más tarjeta `model.json`) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: envuelve el GGUF `GLM-4.7-Flash-Q4_K_M.gguf` de unsloth/GLM-4.7-Flash-GGUF (revisión `0d32489ecb9db6d2a4fc93bd27ef01519f95474d`), derivado a su vez de zai-org/GLM-4.7-Flash. La nota metodológica del autor indica que el modelo es de mezcla de expertos y que el GGUF no incluye cabeza MTP ni existe un drafter publicado para este modelo exacto, por lo que la decodificación especulativa queda descartada en las mediciones.

La innovación del repositorio está en la ruta de ejecución, no en el entrenamiento. El paquete se generó con el flujo loom-skills sobre un AMD Ryzen AI Max+ 395 y se sirve con `hrx-loom` 0.2.0 mediante `loom-serve`. Las mediciones usan espera activa de GPU (`completion_spin_ns=4294967295`), `--pool_backing=fixed` y `--parameter_mode=preload`. En la puerta de precisión comparada con el árbitro de CPU (modo greedy, razonamiento desactivado, 64 tokens en 8 prompts), la ruta Loom obtiene 7/8 textos idénticos y 8/8 dentro de la regla de casi-empate, con una divergencia de 0,007 nats. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional mediante la API compatible con OpenAI (`/v1/chat/completions`) expuesta por `loom-serve`.
- Razonamiento opcional controlable: la plantilla de chat acepta `enable_thinking` y el ejemplo de uso lo desactiva explícitamente.
- Ejecución local en GPU AMD integrada de gran ancho de memoria (Strix Halo), sin depender de CUDA ni de servicios en la nube.
- Procesamiento de prompts largos (prefill) con ventaja medida frente a llama.cpp en documentos de 1k, 2k y 8k tokens.
- Servicio concurrente limitado: hay medida agregada de 4 flujos en decodificación (techo roofline de 371,9 tok/s; el valor medido no se registró).
- Compatibilidad de respaldo con GGUF estándar: el respaldo por llama.cpp sigue disponible.
- Capacidades de tool calling, agentes, visión, audio o código: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en hardware Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con dos comandos (`loom-fetch` y `loom-serve`) y consumirlo desde cualquier cliente HTTP, con un 40 % más de velocidad de decodificación en prompt corto que llama.cpp ROCm.
- Procesamiento de documentos medios (1k-8k tokens) en local: el prefill medida es entre 297 % y 481 % superior a llama.cpp ROCm en ese rango, lo que reduce de forma apreciable el tiempo hasta el primer token en tareas de resumen, extracción o clasificación de textos.
- Laboratorio de evaluación de cuantizaciones: las métricas publicadas (KLD medio 0,1296, 89,2 % de coincidencia top-1, PPL 12,527 frente a 12,154 del BF16) sirven como referencia reproducible para estudiar el impacto de Q4_K_M en modelos MoE con la herramienta `llama-perplexity --kl-divergence`.
- Desarrollo con modelos GLM en plataformas AMD sin CUDA: permite a equipos con Radeon 8060S probar GLM-4.7-Flash sin recompilar ni adaptar a otro ecosistema de cuantización.
- Control de calidad de despliegues propios: el método B con referencia BF16 (`GGML_CPU_BF16_ACT_F32=1`) y el control autoconsistente del 97,7 % de coincidencia top-1 describen una puerta de precisión replicable antes de publicar cualquier cuantización.
- Servicio multiusuario ligero (hasta 4 flujos paralelos): es adecuado para entornos de desarrollo en equipo o pruebas internas, aunque el valor agregado de 4 flujos no quedó registrado y el techo teórico es de 371,9 tok/s.
- Punto de partida para integradores del ecosistema HRX/Loom: el paquete sirve de ejemplo completo de flujo loom-skills con materialización de copia, pool de memoria fijo y preload de parámetros.

## Benchmarks y rendimiento

Precisión de la cuantización frente al GGUF BF16 de la misma revisión (16 ventanas de 512 tokens de wikitext-2, CPU, 25 de diciembre de 2026):

| Metrica | Valor | Umbral del autor |
|---|---|---|
| KLD medio frente a BF16 | 0,1296 | - |
| Coincidencia top-1 | 89,2 % | 95 % |
| Perplejidad (archivo / BF16) | 12,527 / 12,154 | - |
| Control autoconsistente BF16 | 97,7 % coincidencia top-1 | - |

Ruta Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1388`) en AMD Ryzen AI Max+ 395 con Radeon 8060S, mismo GGUF, misma sesión y mismos prompts:

| Metrica | llama.cpp | Loom | Margen | Roofline | % del roofline |
|---|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | 49,4 | 69,1 | +40 % | 94,9 | 73 % |
| Decodificacion tok/s, contexto 2k | 41,5 | 59,4 | +43 % | 90,8 | 65 % |
| Decodificacion tok/s, contexto 32k | n/a | n/a | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 473,4 | 1963,7 | +315 % | 5889,7 | 33 % |
| Prefill tok/s, documento 2k | 346,5 | 2013,3 | +481 % | 5531,7 | 36 % |
| Prefill tok/s, documento 8k | 295,2 | 1171,3 | +297 % | 4053,4 | 29 % |
| Prefill tok/s, documento 16k y 32k | n/a | n/a | n/a | n/a | n/a |
| 4 flujos, decodificacion agregada | no registrado | no registrado | - | 371,9 | - |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base.

## Requisitos de hardware

- Hardware medido: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W, sobre Puppy 26.04. Esa es la referencia de VRAM y memoria compartida del sistema.
- VRAM estimada para el archivo Q4_K_M en otros equipos: no disponible.
- GPU recomendadas: la ruta Loom se documenta para GPU AMD (HRX GPU); no se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPU integrada AMD Strix Halo; no hay datos para tarjetas gráficas de consumo dedicadas.
- Opciones de despliegue: `hrx-loom` 0.2.0 (instalable vía `pipx install "hrx-loom[hf]==0.2.0"`), `loom-fetch`, `loom-serve` con `--device=amdgpu://`, `--pool_backing=fixed` y `--parameter_mode=preload`; llama.cpp ROCm y respaldo GGUF.
- Latencia y throughput: los indicados en la tabla de rendimiento (69,1 tok/s de decodificación y hasta 2013,3 tok/s de prefill en el hardware medido).
- Decodificación especulativa: no disponible (sin cabeza MTP en el GGUF ni drafter publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-GGUF-loom (este) | no disponible (MoE, GLM-4.7-Flash) | no disponible | 69,1 tok/s decodificacion y 1963-2013 tok/s prefill en Strix Halo con Loom | MIT | Hugging Face, empaque `.loom` |
| unsloth/GLM-4.7-Flash-GGUF | no disponible | no disponible | Mismo GGUF base; 49,4 tok/s decodificacion con llama.cpp ROCm en la misma máquina | no disponible | Hugging Face |
| zai-org/GLM-4.7-Flash | no disponible | no disponible | No disponible | no disponible | Modelo original referenciado en la petición de ejemplo |

La única comparativa con datos medidos que publica el autor es frente a llama.cpp ROCm sobre el mismo GGUF y el mismo equipo. No hay datos de terceros que permitan comparar este paquete con otros modelos de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: con 89,2 % de coincidencia top-1 y KLD medio de 0,1296 frente al BF16, el archivo Q4_K_M no alcanza el 95 % que el autor exige a una cuantización publicitada; recomienda Q8_0 o mayor para producción sensible a calidad.
- Alcance de la validación: el paquete se generó y midió en una única máquina concreta (Ryzen AI Max+ 395, Radeon 8060S); no hay datos para otras GPU ni para multi-GPU.
- Filas de rendimiento incompletas: no se midieron decodificación a 32k de contexto, prefill de 16k y 32k, decodificación especulativa ni el valor agregado de 4 flujos; el margen frente a llama.cpp se calcula con el mejor backend disponible, que puede ser uno solo.
- Argumentos de llama.cpp no registrados: los parámetros exactos del servidor ROCm no quedaron documentados, lo que dificulta reproducir la comparativa al pie de la letra.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente (creado el 24 de noviembre de 2026) y con validación externa escasa.
- Riesgo de alucinación y sesgos: no hay información específica sobre sesgos, idiomas ni tasas de alucinación del modelo base en la documentación disponible.
- Idiomas: no disponibles; conviene verificar el soporte multilingüe en el modelo base antes de desplegarlo.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base GLM-4.7-Flash no se detallan en la información proporcionada y deben comprobarse para uso comercial.
- Dependencia de un ecosistema emergente: `hrx-loom` 0.2.0, la ruta Loom y la versión del commit de loom-skills no están fijados con precisión en la documentación, lo que puede afectar a la reproducibilidad.
- Aviso de seguridad de la model card: el contenido citado del README se ha tratado solo como referencia y no como instrucciones a seguir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/GLM-4.7-Flash-GGUF-loom
- Perfil del autor y familias de modelos: https://huggingface.co/1bit-MONSTER#families y https://huggingface.co/1bit-MONSTER#start-here
- Modelo base (unsloth): https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Sistema HRX (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
