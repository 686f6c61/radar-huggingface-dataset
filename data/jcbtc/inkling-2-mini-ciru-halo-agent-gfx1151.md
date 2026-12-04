# jcbtc/Inkling-2-Mini-CIRU-Halo-Agent-gfx1151

## Resumen

Inkling 2 Mini CIRU Halo Agent (gfx1151) es una distribución optimizada del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario jcbtc. No se trata de un modelo entrenado desde cero, sino de un empaquetado de pesos en 8 bits (formato ModelOpt) junto con un runtime específico (CIRU) afinado para ejecutar el modelo en hardware AMD Strix Halo, concretamente la APU Ryzen AI Max+ 395 con GPU Radeon 8060S (arquitectura RDNA 3.5, `gfx1151`) y 128 GB de memoria unificada. El objetivo es claro: permitir inferencia local de un modelo de 26.388 millones de parámetros con contexto de hasta 1.048.576 tokens en una máquina de escritorio sin GPU discreta.

La propuesta técnica se apoya en varias piezas: cuantización INT8 de la caché KV por token-head, decodificación especulativa nativa (DFlash 2 con atención sliding-window 3D split-KV), un motor HIP propio para prefill y decode, y una API compatible con OpenAI que acepta texto e imágenes. El resultado declarado por el autor es de 81,1 tok/s a B=1 con temperatura 1.0 en decodificación corta, 220-243 tok/s a B=8 y 41 tok/s sostenidos en decode a 128K, con recuperación exacta de aguja al 100% en 128K.

Es relevante ahora porque demuestra que un modelo multimodal de tamaño medio puede servirse con contexto de un millón de tokens en hardware de consumo integrado, algo que hasta hace poco requería GPUs de datacenter. La licencia Apache 2.0 facilita su adopción comercial, aunque conviene separar lo que es el modelo base de lo que es el runtime y los pesos cuantizados aportados por el autor de esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con núcleo looped (tag `inkling2_loop`), atención sliding-window; runtime HIP nativo para RDNA 3.5 |
| Parámetros totales | 26.388.646.440 (≈26,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por defecto en 128 GB Strix Halo; pool KV verificado hasta 2.194.482 tokens con INT8 KV de 48 GiB |
| Tipos de cuantización | Pesos en 8 bits (ModelOpt); caché KV en INT8 (por defecto) o BF16 (`--kv-bf16`); bancos Coda C1 en formato propio `inkling-c1-g16-v1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 25,2 GB); runtime propio CIRU con librería `.so` compilada para `gfx1151` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura transformer multimodal con un núcleo "looped" (el tag `inkling2_loop` sugiere capas repetidas o reutilizadas en bucle), 24 capas identificadas en los bancos de la capa final (L20-L23) y 20 capas en NVFP4 (L0-L19) según las notas de la versión 1.7.0. La atención usa ventana deslizante con split-KV en 3D sobre `TRITON_ATTN` para la ruta especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación principal de esta distribución no está en el entrenamiento sino en el runtime: CIRU implementa un motor HIP nativo para prefill y decode en RDNA 3.5, con decodificación especulativa DFlash 2 (`--dflash2`) que usa drafting probabilístico sin pérdida sobre el modelo `incoai/Inkling-2-Mini-DFlash2`, atención con caché KV INT8 por token-head (páginas `uint8` de 128 B más escalas `float32` separadas), direccionamiento paginado `int64_t` preparado para 1M de tokens y un refit de bancos de expertos de la capa final mediante mínimos cuadrados alternos (ALS) ponderados que reduce el error de pesos un 25% (rel_l2 de 0,0686 a 0,0597-0,0605, coseno 0,9982+). También se eliminó un banco mixto legacy de las capas 6, 12 y 17, lo que redujo 323 MB de pesos y bajó el KL 4,5 veces.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M de tokens).
- Entrada multimodal imagen-texto (`image-text-to-text`): acepta imágenes junto a texto en la API compatible con OpenAI.
- Razonamiento con streaming de la traza de razonamiento (etiquetas think) a través de la API.
- Tool calling nativo (function calling) integrado en el servidor.
- Prefix caching para reutilización de prefijos en conversaciones y agentes.
- Recuperación de información en contexto largo: 100% de acierto exacto en needle retrieval a 128K según el autor.
- Decodificación especulativa acelerada (DFlash 2) con drafting sin pérdida.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos de larga duración: con 1M de tokens de contexto y prefix caching, el modelo puede mantener el estado de una tarea multi-paso (historial de herramientas, resultados intermedios, documentos) sin truncar, lo que encaja en flujos de agentes que iteran sobre repositorios o bases de conocimiento extensas.
- Análisis de documentos e imágenes combinados: al aceptar entrada image-text-to-text, sirve para extraer datos de capturas, diagramas o documentos escaneados junto con texto de referencia en la misma ventana.
- Asistencia de código en local: el tool calling nativo permite integrarlo en pipelines de CI/CD o en editores que invocan funciones (ejecutar tests, consultar APIs) sin salir del entorno del desarrollador.
- Atención al cliente con historial largo: la ventana de 1M tokens y el prefix caching permiten conservar conversaciones y bases de FAQ completas, reduciendo la pérdida de contexto en sesiones prolongadas.
- Procesamiento por lotes en estación de trabajo: a B=8 el autor reporta 220-243 tok/s, adecuado para clasificación, resumen o generación de informes en lote sobre un único equipo Strix Halo.
- Investigación y evaluación de modelos: al ser una distribución reproducible con licencia Apache 2.0 y pesos safetensors, sirve para experiments de cuantización, decodificación especulativa y atención de contexto largo en hardware AMD.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local sobre memoria unificada, permite trabajar con datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

Datos declarados por el autor en hardware AMD Ryzen AI Max+ 395 / Radeon 8060S (128 GB), runtime CIRU:

| Métrica | Resultado |
|---|---|
| Decode B=1, T=1.0, con DFlash 2 | 81,1 tok/s (+38,3% sobre v1.5.0) |
| Decode B=1 greedy, con DFlash 2 | 79,7 tok/s (+32,6%) |
| Decode en matemáticas, B=1 | 119,5 tok/s |
| Decode B=8, T=1.0 | 220-243 tok/s (+24,4%) |
| Decode sostenido a 128K (512t) | 41,0 tok/s (+10,4%) |
| Prefill a 128K | 1.499-1.511 tok/s |
| Needle retrieval a 128K | 100% exacto |
| Prefill 4K (cliente/servidor) | 2.299,4 / 2.421,9 tok/s (+56% sobre v1.3.1) |
| Prefill 8K | 2.309,1 / 2.368,0 tok/s |
| Prefill 32K | 2.100,8 / 2.117,8 tok/s |
| Prefill 58K | 1.904,3 / 1.915,5 tok/s |
| Decode a 128K de contexto | 50,2 servidor / 46,8 cliente tok/s |
| Decode 8 streams | 194-208 tok/s |
| Arranque en frío con caché limpia | 65 s |
| Consumo en reposo | ~0,5-1,4% de un núcleo CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 25,2 GB en disco; los pesos y el runtime rondan los 37 GB según las notas del autor. Con caché KV INT8 y `--kv-mib 49152` (48 GiB) se alcanzan 2.194.482 tokens de capacidad, con un consumo GTT de 86,54 GiB; con 1M de tokens el consumo es de 68,36 GiB frente a 88,72 GiB en BF16.
- GPU recomendada: AMD Ryzen AI Max+ 395 con Radeon 8060S (`gfx1151`), 128 GB de memoria unificada. Es el único hardware validado explícitamente.
- GPU de consumo: no cabe en GPUs discretas de consumo convencionales por el tamaño del modelo (26,4 B) más el pool KV; el diseño está pensado para memoria unificada de 128 GB.
- Despliegue: runtime CIRU con `./serve.sh`, API compatible con OpenAI, librería HIP precompilada para `gfx1151`; no requiere `hipcc` en el arranque. Compatible con vLLM según los tags, aunque el motor propio es el documentado.
- Latencia y throughput: ver tabla de benchmarks; arranque en frío de 65 s y decodificación de 41 tok/s a 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini CIRU Halo Agent (esta ficha) | 26,4 B | 1.048.576 | Apache 2.0 | Hugging Face, pesos safetensors 8-bit | Optimizado para AMD Strix Halo `gfx1151` |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar ni optimizar |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | Hugging Face | Modelo de drafting para decodificación especulativa |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento reportado está medido exclusivamente en AMD Ryzen AI Max+ 395 con 128 GB; no hay validación en otras GPUs ni en configuraciones con menos memoria.
- La cuantización a 8 bits de pesos y la caché KV INT8 introducen pérdida de calidad: el autor reporta un KL medio de 0,005641 y 128/160 posiciones top-1 bit-exactas en la comparación INT8 vs BF16, además de una caída de decode corto del 0,11% y de prefill 8K del 3,82%.
- El modelo base puede alucinar y no se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Los idiomas soportados no están especificados; no se puede garantizar calidad multilingüe.
- La licencia Apache 2.0 cubre el modelo, pero el runtime CIRU, la librería `.so` compilada y los pesos cuantizados son aportaciones del autor de la ficha; conviene verificar sus términos antes de uso comercial.
- La dependencia de una librería HIP precompilada para `gfx1151` con verificación estricta de hash de fuente limita la portabilidad y complica la actualización a otras arquitecturas AMD.
- El contexto de 1M de tokens consume mucha memoria (68,36 GiB GTT con INT8), por lo que en la práctica reduce el margen disponible para otras cargas en la misma máquina.
- El arranque en frío de 65 s y la necesidad de recompilar o validar la librería HIP pueden complicar despliegues automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Inkling-2-Mini-CIRU-Halo-Agent-gfx1151
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo de drafting DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
