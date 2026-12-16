# kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF es una cuantización en formato ROCmFP4 del modelo Qwen3.8-27B (26.896 millones de parámetros totales según los metadatos del Hub), publicada por el usuario kingjones777. Está diseñada específicamente para hardware AMD Strix Halo (gfx1151), en concreto el Ryzen AI Max+ 395 con GPU Radeon 8060S y 128 GB de memoria unificada, y se distribuye como archivos GGUF para su uso con la bifurcación ROCmFPX de llama.cpp.

El interés de esta ficha no reside en la cuantización en sí, sino en el hecho de que el autor publica mediciones detalladas de perplejidad y una curva de ajuste del cabezal MTP (multi-token prediction) para decodificación especulativa, algo poco habitual en builds ROCmFP4 de este modelo. Según los datos del autor, la decodificación a 8K con MTP ajustado alcanza 30,30 tok/s frente a 10,70 tok/s de un Q4_K_M estándar (2,83×), con paridad de perplejidad (5,8877 frente a 5,8926) y un tamaño de 13,33-13,75 GiB.

La relevancia actual es doble: por un lado, ofrece una alternativa práctica para ejecutar un modelo de 27B en equipos con memoria unificada AMD sin GPU dedicada; por otro, documenta que el ajuste del parámetro `--spec-draft-n-max` (óptimo en 3-4 frente al valor por defecto de 16) importa más que la propia cuantización para el rendimiento final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; cuantización GGUF con cabezal MTP) |
| Parámetros totales | 26.895.998.464 (26,9B) |
| Parámetros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 65.536 validados según el autor; 32.768 en el ejemplo de despliegue |
| Tipos de cuantización | ROCmFP4 (tipos ggml 103/105/106), 3 variantes: STRIX, STRIX_LEAN y FAST |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, fork ROCmFPX) |

Datos adicionales del repo: tamaño total 120,9 GB (incluye múltiples variantes y archivos auxiliares), tamaño de cada cuantización 13,33-13,75 GiB, BPW efectivo medido 4,25-4,39, descargas 4.226, likes 42, creado el 14-08-2026 y actualizado el 14-12-2026.

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, de arquitectura transformer, del que esta ficha no dispone de detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) porque la model card se centra exclusivamente en el proceso de cuantización. Lo que sí se documenta es el pipeline de cuantización: la herramienta `superroc-quant` con receta STRIX aplica ROCmFP4, un formato de tensor en tiempo de ejecución que solo existe en el fork ROCmFPX de llama.cpp. La variante más reciente (25-10-2026) añade ponderación por matriz de importancia (imatrix agéntica) y eleva `output.weight` y `token_embd.weight` a Q6_K, con 866 tensores en total (82 de tipo 100 y 421 de tipo 101).

La innovación técnica destacable es la integración del cabezal MTP (multi-token prediction) para decodificación especulativa, empaquetado junto con las cuantizaciones. El autor publica una curva de ajuste de `--spec-draft-n-max`: el valor por defecto de llama.cpp es 16, que rinde aproximadamente la mitad del throughput alcanzable, mientras que el óptimo medido es 3-4, con una tasa de aceptación de 0,926 en `n-max 4`. También se menciona compatibilidad con un cabezal draft alternativo, DFlash2, para la variante con imatrix.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento: el modelo incluye modo de pensamiento (etiquetas think) y el autor reporta tool calling 7/7 tanto con thinking activado como desactivado.
- Generación de código: medida con 6 prompts, hasta 256 tokens cada uno, con media de 64,0 tok/s (rango 53,0-81,2) y 1.078/1.467 tokens draft aceptados.
- Tool calling / function calling: 7/7 correctos en modo `tool_choice` required y 7/7 en auto; también 7/7 con thinking activado.
- Capacidades de visión: el autor reporta 4/4 en una prueba de ground truth espacial y funcionamiento con `-fa on` (flash attention), aunque la model card no detalla el origen de esta capacidad.
- Decodificación especulativa mediante cabezal MTP o DFlash2, con aceleración de hasta 2,83× en decodificación a 8K.
- Multilingüe: no disponible (los idiomas del modelo no se especifican en el Hub ni en la model card).

## Casos de uso

- Asistente de código local en estación de trabajo AMD: con 64 tok/s en generación de código y soporte de tool calling 7/7, el modelo puede integrarse en editores o agentes de programación que ejecuten llamadas a herramientas (lectura de archivos, ejecución de tests) sobre un Ryzen AI Max+ 395 sin GPU dedicada.
- Agente multi-paso con contexto largo: la ventana validada de 65.536 tokens y la decodificación estable a 32K (12,58 tok/s sin especulación) permiten mantener conversaciones agénticas largas con historial extenso y documentos de referencia.
- Atención al cliente o chat conversacional en local: el modelo es conversacional y la licencia Apache 2.0 permite uso comercial; el despliegue con `superroc serve` expone una API compatible con endpoints en `127.0.0.1:8080`.
- Procesamiento de documentos largos: el prefill de 663,6 tok/s con prompts de 13.384 tokens y 627,7 tok/s con 26.821 tokens hace viable resumir o extraer información de documentos extensos en una sola pasada.
- Evaluación e investigación de cuantizaciones: el repo publica perplejidad, KL divergence y top-1 agreement frente a BF16, además de una curva de ajuste MTP, lo que lo convierte en una referencia reproducible para estudiar el compromiso calidad/velocidad en ROCmFP4.
- Despliegue en memoria unificada de 128 GB: con 13,75 GiB por variante, es posible cargar el modelo junto con el cabezal draft y mantener margen para el sistema operativo y otras cargas en el mismo equipo.
- Razonamiento con modo thinking: útil en tareas que requieren cadena de pensamiento antes de responder, con la ventaja de que el tool calling se mantiene correcto con thinking activado.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, release 0.22.8 de Super ROC, una petición a la vez, temperatura 0, caché de prompt fría:

| Medición | Resultado |
|---|---|
| Prefill, prompt de 1.566 tokens | 680,0 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 31,0 tok/s |
| Prefill, prompt de 13.384 tokens | 663,6 tok/s |
| Generación tras ese prompt | 23,4 tok/s |
| Prefill, prompt de 26.821 tokens | 627,7 tok/s |
| Generación tras ese prompt | 22,0 tok/s |
| Generación de código (6 prompts, media) | 64,0 tok/s (rango 53,0-81,2) |
| Tokens draft aceptados en esos prompts | 1.078/1.467 |
| Tool calls correctos (required / auto) | 7/7 / 7/7 |

Comparativa de variantes (ctx 65.536, batch 1, greedy, 256 tokens, mediana de 3-5 repeticiones):

| Build | ftype | Tamaño | BPW | TG 8K (sin spec) | TG 8K (MTP) | PPL |
|---|---|---|---|---|---|---|
| ROCmFP4-STRIX | 105 | 13,75 GiB | 4,39 | 13,46 | 30,30 | 5,8877 |
| ROCmFP4-STRIX_LEAN | 106 | 13,59 GiB | 4,34 | 13,46 | 30,30 | no disponible en el extracto |
| Q4_K_M (referencia) | — | — | — | 10,70 | — | 5,8926 |

Otras métricas del autor: perplejidad en wikitext-2 de 5,8877 ± 0,068 frente a 5,8926 ± 0,069 de Q4_K_M; KL divergence 0,033983 y top-1 agreement 91,078 % para la variante con imatrix frente a 5,1989, 0,006348 y 95,858 % del Unsloth UD-Q4_K_XL; carga en frío de 6,3 s (frente a 9,4 s de Q4_K_M); tasa de aceptación MTP de 0,926 en `n-max 4`; prefill a 8K de 317,6 tok/s frente a 306,0 de Q4_K_M.

## Requisitos de hardware

- VRAM/memoria: 13,33-13,75 GiB por variante ROCmFP4, más el cabezal draft (DFlash2 Q4_K_M) si se usa decodificación especulativa.
- Hardware de referencia: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada y GPU Radeon 8060S (gfx1151), ROCm 7.2.4.
- GPU recomendadas: exclusivamente GPUs AMD gfx1151 (Strix Halo / Ryzen AI Max). No hay datos de funcionamiento en A100, H100 ni RTX 4090, y el formato ROCmFP4 no existe en llama.cpp estándar, por lo que no es portable a CUDA sin reconversión.
- Cabe en consumer GPU: cabe en la memoria unificada de un Ryzen AI Max+ 395; no aplica a GPUs consumer NVIDIA por el formato.
- Opciones de despliegue: fork ROCmFPX de llama.cpp y la herramienta Super ROC (`superroc serve`), con flags como `--context 32768 --think off --speculative dflash2 --dflash-model ...`. No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 627,7-680,0 tok/s; generación de 22,0-31,0 tok/s según longitud de contexto; 30,30 tok/s a 8K con MTP ajustado; 64,0 tok/s en generación de código; carga en frío de 6,3 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFP4-STRIX (esta ficha) | 26,9B | 65.536 | 30,30 tok/s a 8K con MTP; PPL 5,8877 | Apache 2.0 | GGUF para ROCmFPX |
| Qwen3.8-27B Q4_K_M | 26,9B | no disponible | 10,70 tok/s a 8K; PPL 5,8926 | Apache 2.0 | GGUF estándar |
| Unsloth UD-Q4_K_XL de Qwen3.8-27B | 26,9B | no disponible | PPL 5,1989; top-1 95,858 % | Apache 2.0 | GGUF estándar |
| Otras builds ROCmFP4/ROCmFPX públicas de Qwen3.8-27B | 26,9B | no disponible | sin perplejidad publicada (una como "TBD") | no disponible | GGUF para ROCmFPX |

El autor afirma que esta es la única build pública ROCmFP4 de Qwen3.8-27B con perplejidad medida y curva de ajuste MTP publicadas, comparando solo contenido de model cards de otras cuatro builds, sin ejecutarlas.

## Limitaciones y advertencias

- El formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp; no funciona con llama.cpp estándar ni con runtimes CUDA, y queda restringido a hardware AMD gfx1151.
- Las mediciones proceden del autor y de una única máquina (Ryzen AI Max+ 395, ROCm 7.2.4); no hay validación independiente.
- La variante con imatrix y cabezal Q6_K muestra peor perplejidad (5,2830) y menor top-1 agreement (91,078 %) que el Unsloth UD-Q4_K_XL (5,1989 y 95,858 %), por lo que la paridad de calidad solo se sostiene frente a Q4_K_M, no frente a cuantizaciones de mayor precisión.
- El valor por defecto de `--spec-draft-n-max` en llama.cpp (16) reduce aproximadamente a la mitad el throughput alcanzable; es imprescindible ajustarlo a 3-4.
- Algunas métricas del extracto están incompletas (la fila de STRIX_LEAN no incluye perplejidad) y la línea de comandos exacta de construcción de la variante con imatrix no se registró.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- La capacidad de visión se reporta con una prueba de 4/4, sin detalles del benchmark ni de los datos de entrenamiento asociados.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; aplican los del modelo base Qwen3.8-27B.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del fork ROCmFPX.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Herramienta Super ROC: https://github.com/kingjones30/superroc
