# Haverbex/Dexter-1-0.8B-P150

## Resumen
Dexter-1 0.8B P150 es un port a TT-NN del modelo SteelmanLabs/Dexter-1-0.8B, un modelo vision-language-action (VLA) de 0,8B parámetros desarrollado por Steelman Labs y adaptado por Haverbex para ejecutarse íntegramente en hardware Tenstorrent Blackhole P150. El modelo recibe una instrucción breve y dos flujos visuales (frames RGB) para controlar un cursor de ratón mediante acciones de clic, arrastre y desplazamiento. Toda la inferencia del modelo (bloques de visión, 24 capas de decodificador y cabezas de acción) se ejecuta en dispositivo; el host solo hace preprocesado y reducciones finales.

El repositorio se presenta explícitamente como verificado únicamente en simulación: los resultados provienen del simulador oficial `tenstorrent/ttsim` configurado como P150 (rejilla Tensix de 12×10, 8 bancos GDDR6) y no de silicio físico. La arquitectura subyacente combina 18 capas Gated DeltaNet con 6 capas GQA, con pesos cargados en bfloat16 a partir de los originales FP32. Los pesos completos ocupan 1,24 GB de los 34,2 GB de DRAM asignables del P150.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): 12 bloques ViT × 2 flujos + 24 capas de decodificador (18 Gated DeltaNet + 6 GQA) + cabezas de acción |
| Parametros totales | 0,8B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Secuencia máxima de 1536 tokens (bucket máximo de activaciones) |
| Tipos de cuantizacion | bfloat16 en dispositivo (pesos originales FP32); cabezas en FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | SteelmanLabs/Dexter-1-0.8B |
| Plataforma objetivo | Tenstorrent Blackhole P150 (p150a/p150b/p150c), ttnn 0.85.0 |
| Inferencia en host | Sin fallback: Gated DeltaNet con `ttnn.transformer.chunk_gated_delta_rule` |
| Tamaño del repositorio | 5,5 GB |

## Arquitectura y entrenamiento
El modelo procesa dos flujos de visión mediante 12 bloques ViT, que se ensamblan y alimentan un decodificador de 24 capas compuesto por 18 capas Gated DeltaNet y 6 capas GQA. La arquitectura Gated DeltaNet corresponde al tag `qwen3.5` de la model card, lo que sugiere una base derivada de la familia Qwen3.5. Las cabezas de salida producen coordenadas de puntero, filas de acción, logits de estado de tarea y logits de gesto. La tabla de embeddings de texto (248.320 × 1024) permanece en host y solo se suben las filas necesarias para cada prompt.

No se proporciona información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El port mantiene los pesos FP32 originales sin modificar y los convierte a bfloat16 al subirlos al dispositivo. Las operaciones TT-NN usadas son `linear`, `layer_norm`, `rms_norm`, `transformer.scaled_dot_product_attention`, `transformer.chunk_gated_delta_rule`, `embedding`, operaciones elemento a elemento, `typecast`, `reshape`, `permute`, `slice`, `concat` y `pad`.

## Capacidades
- Generación de acciones de control de cursor: clic, clic derecho, arrastre (hold) y desplazamiento.
- Comprensión de instrucciones breves en inglés y localización del elemento objetivo en pantalla.
- Predicción de coordenadas de puntero (error máximo medido de 1,509 px en simulación) y filas de acción.
- Clasificación de estado de tarea (por ejemplo, `in_progress`) y de gesto (`move`, `click`, `right_click`, `hold`).
- Procesamiento de dos flujos visuales RGB simultáneos junto con estados de cursor con marcas de tiempo (dos segundos).
- Salida de mapa de calor de puntero sobre tokens de imagen y logits de estado y gesto.
- Capacidad multilingüe limitada: solo inglés.
- No se documentan capacidades de tool calling, agentes multi-paso ni razonamiento explícito.

## Casos de uso
- Automatización de formularios web en entornos aislados: el modelo recibe una instrucción como «Click the blue Submit button» y las dos capturas de pantalla, y predice la coordenada de puntero con error subpíxel en las pruebas sintéticas; es adecuado porque su salida es directamente una coordenada y un gesto, sin capa intermedia de planificación.
- Agentes GUI en escritorios virtuales o máquinas virtuales: al ejecutarse completamente en dispositivo Blackhole P150, el modelo evita mover datos de visión al host salvo el preprocesado inicial, lo que reduce la superficie de exposición en entornos sandbox.
- Control de sliders y arrastres en aplicaciones de escritorio: la verificación incluye el caso `drag the slider to the right end` con gesto `hold` y error de 1,509 px, lo que lo hace adecuado para tareas de arrastre continuo en herramientas de diseño o paneles de configuración.
- Menús contextuales y operaciones con clic derecho: el caso `right click the file report.pdf` demuestra la predicción exacta del gesto `right_click`, útil en gestores de archivos automatizados dentro de VMs.
- Investigación en modelos VLA sobre aceleradores no GPU: el port sirve como referencia reproducible de cómo mapear un decodificador híbrido Gated DeltaNet/GQA a la rejilla Tensix usando `ttnn.transformer.chunk_gated_delta_rule`, útil para equipos que evalúan Tenstorrent como alternativa a CUDA.
- Validación de pipelines de preprocesado: el script `check_host_preprocessing.py` recomputa las entradas TT-NN desde los datos crudos con coincidencia bit-exacta en las 8 pantallas, utilizable como test de regresión en CI para cualquier cambio en el preprocesado de visión o cursor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento corresponden a la verificación del port en el simulador `ttsim` frente a la referencia PyTorch FP32 del servidor `Steelman-Labs/dexter`:

| Pantalla | Instrucción | Error puntero (px) | Error XY acción (px) | PCC mínimo | Estado TT / ref | Gesto TT / ref | Resultado |
|---|---|---:|---:|---:|---|---|---|
| `case_00_form_submit_wxga` | Click the blue Submit button | 0,221 | 0,221 | 0,99923 | in_progress / in_progress | move / move | PASS |
| `case_01_form_cancel_wxga` | Click the Cancel button | 0,059 | 0,059 | 0,99930 | in_progress / in_progress | click / click | PASS |
| `case_02_form_checkbox_wxga` | Check the Remember me checkbox | 0,347 | 0,347 | 0,99960 | in_progress / in_progress | move / move | PASS |
| `case_03_list_pricing_wxga` | Click the Pricing link | 0,213 | 0,213 | 0,99969 | in_progress / in_progress | click / click | PASS |
| `case_04_list_report_right_click_wxga` | Right click the file report.pdf | 0,134 | 0,134 | 0,99971 | in_progress / in_progress | right_click / right_click | PASS |
| `case_05_list_slider_drag_wxga` | Drag the slider to the right end | 1,509 | 1,509 | 0,99967 | in_progress / in_progress | hold / hold | PASS |
| `case_06_article_scroll_w…` (truncado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | PASS |

Resultado agregado: 8/8 PASS, error máximo de puntero 1,509 px, PCC mínimo 0,99923. Las puertas de aceptación son error de puntero y de fila XY ≤ 3 px, mismo estado y gesto enmascarado que la referencia, y PCC ≥ 0,99 en la secuencia ensamblada, las 24 salidas de capa, logits de estado, logits de gesto y el mapa de calor de puntero. Los tiempos de pared son tiempos de simulador y no deben citarse como latencia o FPS de una P150 física.

## Requisitos de hardware
- Dispositivo objetivo: Tenstorrent Blackhole P150 (p150a/p150b/p150c). Rejilla Tensix 12×10 (120 núcleos), 8 bancos GDDR6, 34,2 GB (31,9 GiB) asignables.
- Ocupación de pesos en DRAM: 1,24 GB (3,6 % de la DRAM asignable).
- Región L1 small: 128 KiB por núcleo, por debajo de los 1495 KiB no reservados por núcleo.
- Activaciones: bucket máximo de 1536 tokens; estados ocultos 1536×1024 y máscara de atención 1536² en bfloat16.
- Precisión: pesos y activaciones en bfloat16; cabezas en FP32; acumulación FP32 con HiFi2/HiFi4.
- Tabla de embeddings de texto (248.320 × 1024) en host: requiere memoria de host para el tensor completo más las filas subidas.
- El código no fija rejilla de núcleos, coordenadas ni especificaciones de sharding, por lo que se adapta si fast dispatch reserva núcleos trabajadores en una tarjeta física.
- No aplica VRAM de GPU: el port no ejecuta las operaciones del modelo en GPU ni en host. No se proporcionan estimaciones de latencia o throughput de silicio real; los tiempos disponibles son de simulador.
- Verificación en silicio real: no (`real_silicon_verified=false`).
- Opciones de despliegue: ejecución mediante TT-NN 0.85.0 sobre `tt-metal`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Plataforma | Verificación |
|---|---|---|---|---|---|---|
| Dexter-1 0.8B P150 (este) | 0,8B | 1536 tokens | Visión + acción de cursor | Apache-2.0 | Tenstorrent Blackhole P150 (TT-NN) | Simulador ttsim, sin silicio real |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | Visión + acción de cursor | Apache-2.0 | PyTorch (servidor de referencia) | Referencia FP32 en CPU |
| Otros modelos VLA de control GUI | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificado en la información disponible es el modelo base SteelmanLabs/Dexter-1-0.8B, del que este repositorio es un port de inferencia sin cambios en los pesos. No se dispone de datos de otros modelos VLA de control de cursor para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Verificación exclusivamente en simulador: no hay validación en silicio real (`real_silicon_verified=false`). Los tiempos de pared publicados son de `ttsim` y no representan latencia ni FPS de una P150 física.
- Solo inglés: el modelo no soporta instrucciones en castellano ni otros idiomas según el campo `language`.
- Riesgo de acciones no deseadas: el modelo clica, arrastra y desplaza el cursor. La model card advierte explícitamente de apuntarlo solo a pantallas seguras (página en sandbox, escritorio virtual o VM).
- Contexto limitado a 1536 tokens: no apto para historiales largos de interacción ni pantallas de resolución que excedan ese presupuesto de tokens de imagen.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los avisos de copyright de Steelman Labs deben conservarse; el repo no documenta más restricciones.
- Dependencia de versión: requiere `ttnn 0.85.0` y kernels de Blackhole; cambios de versión de TT-NN o de `tt-metal` pueden romper la compatibilidad.
- Verificación parcialmente truncada: la model card disponible corta el séptimo caso (`case_06_article_scroll_w…`) y no muestra el octavo, por lo que los detalles completos de los 8 casos no están disponibles.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; el modelo produce coordenadas y logits, no texto libre, pero la selección de objetivo puede ser incorrecta en pantallas ambiguas.
- La tabla de embeddings de texto queda en host, lo que añade requisitos de memoria de host y complejidad de despliegue frente a una ejecución 100 % en dispositivo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Haverbex/Dexter-1-0.8B-P150
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Servidor de referencia PyTorch: `Steelman-Labs/dexter` (referenciado en la model card, sin URL completa disponible)
- Simulador Tenstorrent: `tenstorrent/ttsim` (referenciado en la model card, sin URL completa disponible)
- Scripts de verificación en el repositorio: `code/p150_compat_check.py`, `code/check_host_preprocessing.py`, `verification/p150_compat.json`
- Banner: `assets/tenstorrent-boot-light-60fps.webp`
