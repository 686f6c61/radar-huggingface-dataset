# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF es una cuantización mixta de 4 y 8 bits del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario kingjones777 y optimizada específicamente para el chip AMD Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151). El repositorio contiene pesos en formato GGUF con tipos de tensor ROCmFP4, un formato de 4 bits diseñado para GPU AMD, lo que reduce el peso medio a 5,51 bits por parámetro y deja el modelo en 121,83 GB de pesos reales. El modelo base, según los metadatos del Hub, tiene 176.943.899.520 parámetros (aproximadamente 176,9 mil millones).

El problema que resuelve es la inferencia de un modelo de casi 177 mil millones de parámetros en un equipo con memoria unificada de 128 GiB y GPU AMD de gama integrada, algo imposible con las cuantizaciones estándar de llama.cpp. Es relevante ahora porque demuestra que es viable ejecutar modelos de frontera locales en hardware de consumo AMD con velocidades medias, aunque requiere un fork específico de llama.cpp (kingjones30/ROCmFPX) con soporte para la arquitectura qwen4exp y los tipos ROCmFP4.

La cuantización es fruto de la receta STRIX del autor e incluye embeddings de entrada en Q8_0 (54,40 GB), cabezal de salida en Q6_K, y routers y capas recurrentes en FP32. Se publica bajo licencia qwen-community-1.0 (etiquetada como "other" en el Hub) y es compatible con endpoints conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4exp (arquitectura específica de llama.cpp para Qwen3.8 Flash-Next, presumiblemente transformer con capas recurrentes y mezcla de expertos según la tabla de precisión) |
| Parámetros totales | 176.943.899.520 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible explícitamente; la model card cita pruebas con prompts de 22.200 tokens y recomienda `-c 32768`, por lo que, como mínimo, 32.768 tokens |
| Tipos de cuantización | Cuantización mixta 4/8 bits: ROCmFP4 (4,25–4,5 bpw) para expertos, atención, capas recurrentes, feed-forward y expertos compartidos; Q8_0 (8,5 bpw) para embeddings de entrada; Q6_K (6,56 bpw) para embeddings de entrada y cabezal de salida; FP32 para routers y capas recurrentes. Media: 5,51 bits por parámetro |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (ROCmFP4 + Q8_0 + Q6_K + FP32), repartido en múltiples shards |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, desarrollado por Qwen. La arquitectura empleada en esta cuantización se denomina `qwen4exp` en el árbol de llama.cpp, e incluye atención, capas recurrentes, feed-forward, expertos y expertos compartidos (lo que indica un diseño de mezcla de expertos, MoE, con componentes recurrentes e híbridos). También incorpora un cabezal de multi-token-prediction (MTP) disponible por separado en kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF, útil para decodificación especulativa.

No consta información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El trabajo técnico descrito por el autor se centra exclusivamente en la cuantización y el despliegue: tipos de tensor ROCmFP4 (4,25 bpw con una escala por cada 32 pesos, o 4,5 bpw con dos escalas), receta STRIX para Strix Halo, y parches para habilitar MTP en grafos de `llama-server`. La model card menciona además la versión de ROCm utilizada en las pruebas (7.13 frente a 10.2, esta última con una caída de ~8 % en prompt processing).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Procesamiento de contexto largo: la model card certifica prompt processing de 1.909 tok/s con prompts de entre 14.400 y 22.200 tokens a través de Lemonade; el parámetro de lanzamiento recomendado usa `-c 32768`.
- Decodificación especulativa mediante MTP: aceptación medida de 0,94 con contexto de 2.048 tokens y cabezal Q8_0, con mejora del 27,7 % en velocidad de generación (31,80 frente a 24,9 tok/s).
- Compatibilidad con endpoints conversacionales (etiqueta `endpoints_compatible`).
- Capacidades adicionales del modelo base (razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüe) no están documentadas en la información disponible.

## Casos de uso

- Asistente local en un Ryzen AI Max+ 395: el modelo cabe en los 128 GiB de memoria unificada del sistema y produce 86,5 tok/s de generación en Lemonade (mediana de tres peticiones con caché frío), suficiente para uso interactivo individual sin conexión a la nube.
- Atención al cliente automatizada local: con 32.768 tokens de contexto recomendados, puede gestionar conversaciones multi-turno extensas con documentación adjunta sin salir del equipo.
- Procesamiento de documentos largos: los 1.909 tok/s de prompt processing medidos sobre prompts de 14.400–22.200 tokens permiten analizar contratos, informes o expedientes de decenas de miles de tokens en segundos.
- Generación acelerada con decodificación especulativa: en escenarios de contexto corto (por ejemplo, chats con prompts de menos de 2.048 tokens), emparejar con el cabezal MTP Q8_0 acelera la generación un 27,7 %, útil para bucles de completado rápido.
- Generación de código asistida en entornos aislados: al ser un modelo de casi 177 mil millones de parámetros ejecutado íntegramente en local, es adecuado para entornos con requisitos de soberanía del dato, aunque las capacidades específicas de código del modelo base no están documentadas.
- Servidor local de un solo usuario con `llama-server`: la configuración documentada (`-ngl 999 -fa on -np 1 -c 32768 --jinja`) permite exponer una API compatible con OpenAI en un equipo AMD sin GPU discreta dedicada.
- Investigación en cuantización de bajo rango: el repositorio sirve como referencia reproducible para estudiar el trade-off de cuantizaciones ROCmFP4 con 4,25/4,5 bpw frente a Q8_0 en embeddings.
- Prototipado de inferencia en GPUs RDNA 3 y RDNA 4: la model card ofrece una compilación en vista previa para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, permitiendo probar la cuantización fuera de Strix Halo (sin velocidades publicadas todavía).

## Benchmarks y rendimiento

| Prueba | Métrica | Valor | Notas |
|---|---|---|---|
| Prompt processing, 8.192 tokens | tok/s | 2.171 | Super Roc 0.22.8, build STRIX_LEAN, ROCm 7.13 |
| Prompt processing, 2.048 tokens | tok/s | 2.063 | Mismo entorno |
| Prompt processing, 14.400–22.200 tokens | tok/s | 1.909 | Lemonade, build ROCm 7.13 |
| Generación de texto | tok/s | 86,5 | Lemonade 0.26.6, mediana de tres peticiones sin caché, build STRIX_LEAN |
| Decodificación especulativa (MTP, Q8_0, -c 2048) | tok/s | 31,80 vs 24,9 | +27,7 %, aceptación 0,94, 160 tokens de completion |
| Prompt processing con ROCm 10.2 | tok/s | ~8 % inferior | 1.909 frente a 2.062 tok/s en Lemonade (2026-12-20) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 121,83 GB de pesos en el repositorio (221,6 GB de tamaño total incluyendo shards y ficheros auxiliares). Cabe en los 128 GiB de memoria unificada del Ryzen AI Max+ 395 (Strix Halo).
- GPU verificada: AMD Ryzen AI Max+ 395 con iGPU gfx1151. El modelo no está pensado para GPU NVIDIA en este formato.
- GPUs AMD en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). En GPUs con menos memoria que el modelo, parte de las capas se descargan a memoria del sistema, con penalización de velocidad; no hay velocidades medidas publicadas.
- Software de despliegue: llama-server de un fork de llama.cpp denominado kingjones30/ROCmFPX (derivado de charlie12345/ROCmFPX), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release`. Se necesita además la arquitectura qwen4exp, ausente en el upstream. El llama.cpp estándar no carga el fichero.
- Parches obligatorios: `qwen4exp-qsa-checkpoint-fix.patch` siempre; `qwen4exp-mtp-graph.patch` (actualizado el 2026-09-17, corrige un error de compilación) si se usa `--spec-type draft-mtp`. También se incluye `qwen4exp-mtp-graph-d3ca537.patch` para el camino de compilación de charlie12345/ROCmFPX en el commit d3ca537.
- Decodificación especulativa: cabezal MTP separado (`kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF`), configuración `--spec-draft-n-min 0 --spec-draft-n-max 1 --n-gpu-layers-draft 99 -np 1 -c 32768 --jinja`.
- Compilación de referencia: verificada el 2026-08-27 en gfx1151 con 0 errores y generación de texto coherente.
- Versión de ROCm: se recomienda ROCm 7.13 para obtener el rendimiento máximo de prompt processing.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos o cuantizaciones en la información disponible. La única referencia interna es el propio Qwen3.8-Flash-Next en otras recetas mencionadas en la model card (STRIX_LEAN con hcq8 y ssmf32, y una build "Uncensored FAST" con Q8_0), frente a la cual se miden los números de decodificación especulativa citados.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp: la compilación estándar de llama.cpp o llama.cpp upstream con soporte ROCmFP4 no carga este modelo porque falta la arquitectura qwen4exp. Cualquier actualización de llama.cpp puede romper la compatibilidad.
- Los parches de compilación deben aplicarse antes de `cmake`; una versión anterior del parche MTP compilaba sin errores pero fallaba en tiempo de enlace (`'graph_mtp' was not declared in this scope`). Hay que descargar la versión posterior al 2026-09-17.
- La etiqueta de cuantización del Hub puede mostrar un número incorrecto porque Hugging Face aún no reconoce los tipos de tensor ROCmFP4; los datos reales están en la tabla de precisión de la model card.
- ROCm 10.2 reduce aproximadamente un 8 % el prompt processing frente a ROCm 7.13; se recomienda fijar la versión 7.13.
- En GPUs con menos de ~122 GB de memoria, las capas desbordadas van a memoria del sistema con pérdida de velocidad; no hay números publicados para esas configuraciones.
- No se han documentado sesgos, tasas de alucinación ni evaluación de calidad del modelo base; los benchmarks publicados son exclusivamente de rendimiento (tok/s) en Strix Halo.
- Los idiomas soportados no están documentados.
- La licencia qwen-community-1.0 es "other" en el Hub: conviene revisar sus términos antes de un uso comercial.
- El modelo solo se ha verificado en un chip concreto (Ryzen AI Max+ 395); no hay validación de terceros ni de producción.
- El repositorio pesa 221,6 GB y los pesos 121,83 GB; requiere almacenamiento local abundante y descarga de varios shards.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cabezales MTP: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork de llama.cpp: https://github.com/kingjones30/ROCmFPX
- Upstream de ROCmFP4: https://github.com/charlie12345/ROCmFPX
- Releases de Super Roc (vista previa AMD): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Vídeo de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
