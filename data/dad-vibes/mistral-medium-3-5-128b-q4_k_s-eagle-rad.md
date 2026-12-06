# dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad

## Resumen

Este repositorio distribuye Mistral Medium 3.5 128B, un modelo denso de Mistral AI, en un contenedor `.rad` de 71,05 GiB preparado para el motor de inferencia Radiance y su bifurcación para Windows Brilliance, orientada a GPU AMD RDNA4 vía HIP. El contenedor empaqueta la cuantización Q4_K_S de bartowski junto con la cabeza EAGLE de decodificación especulativa del propio Mistral, de modo que una sola descarga habilita decodificación especulativa sin fichero borrador separado. Los pesos son una importación bloque a bloque del GGUF original, sin recuantizar ni editar.

La relevancia del artefacto es de infraestructura más que de modelado: demuestra decodificación especulativa EAGLE sobre un modelo denso de 128B en cuatro tarjetas Radeon AI PRO R9700 con paralelismo tensorial 4, con salidas byte a byte idénticas a las del modelo sin EAGLE en las pruebas del autor. El estado es de vista previa y requiere una compilación de desarrollo de Brilliance (0.4.1) con el plugin `mistral3`, el kernel de atención paginada gqa-12 y kernels nativos Q4_K.

El modelo base es denso, de 88 capas y 256K de contexto, con la corrección de configuración de contexto largo de Mistral del 1 de mayo de 2026. La licencia es la Modified MIT de Mistral AI, que exige atribución y excluye a empresas con ingresos consolidados mensuales globales superiores a 20 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 88 capas (modelo base); contenedor con cabeza EAGLE de 2 capas más proyección fc |
| Parametros totales | 128B (modelo base); la cabeza EAGLE añade 19 tensores |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K (modelo base, tras la corrección de contexto largo del 2026-05-01) |
| Tipos de cuantizacion | Q4_K_S (bloques Q4_K y Q5_K, cabeza de salida Q6_K, normas en f32); cabeza EAGLE en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Modified MIT (modified-mit), con umbral de ingresos de 20 M USD mensuales |
| Formato de pesos | contenedor `.rad` (71,05 GiB, 76.290.107.192 bytes), distribuido en 8 partes `.part-00` a `.part-07` |
| Tamano del repo | 76,3 GB |
| Cuantizacion de origen | bartowski Q4_K_S @ `76e46d96`, generada con imatrix |
| Peso de los pesos del modelo | 68,00 GiB |
| Entradas del contenedor | 682 (663 del modelo, 19 de la cabeza EAGLE) |
| RoPE | YaRN factor 64 sobre 4096, beta_fast 4, beta_slow 1, factor de atención 1,4158883 |
| Tokenizer | Tekken de Mistral (`tokenizer.json`), ids especiales 34-37 para las etiquetas think y model settings; bos 1, eos 2, pad 11, unk 0 |
| Plantilla de chat | la del GGUF, embebida |
| Libreria | radiance |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 88 capas con 256K de contexto. Este repositorio no entrena nada: importa el GGUF Q4_K_S de bartowski con `rad-convert` sin receta, copiando cada bloque bit a bit, y fusiona `ffn_gate` y `ffn_up` de cada capa en un único peso. En las 44 capas donde q y v comparten tipo de bloque, `[q | v]` se almacena fusionado; en las otras 44, q, k y v van por separado. El tokenizer proviene del `tokenizer.json` de Mistral.

La innovación técnica es la integración de la cabeza EAGLE de Mistral (`mistralai/Mistral-Medium-3.5-128B-EAGLE` @ `d31694b0`), convertida de FP8 a Q8_0 con un error RMS de aproximadamente el 0,55% por peso, y anexada al mismo contenedor con `rad-drafter --into`. La cabeza comparte el embedding y la cabeza de salida del modelo y solo propone tokens; el modelo verifica cada uno, por lo que afecta a la velocidad y no a la salida. No se aplicó abliteración ni edición alguna a los pesos.

## Capacidades

- Generación de texto con el modelo base Mistral Medium 3.5 128B.
- Decodificación especulativa EAGLE integrada: 3 borradores por paso en el perfil recomendado, con una media de 2,22 tokens por paso y un 40% de borradores aceptados.
- Contexto largo de hasta 256K tokens, con RoPE YaRN configurado en el contenedor.
- Etiquetas think y model settings en el tokenizer (ids 34-37), asociadas al modo de razonamiento del modelo base.
- Capacidades multimodales (Pixtral) no incluidas en este fichero: Brilliance las sirve desde un sidecar de visión separado.
- Soporte de tool calling, agentes y multilingüismo: no documentado en la información disponible para este contenedor.

## Casos de uso

- Despliegue de inferencia en clústeres AMD RDNA4: cuatro Radeon AI PRO R9700 con paralelismo tensorial 4 y el perfil `mistral-medium-35-4card-b32-q4ks-eagle` de Brilliance permiten servir un denso de 128B en hardware AMD consumer/prosumer, sin GPUs NVIDIA.
- Aceleración de decodificación en producción: la cabeza EAGLE eleva el rendimiento de 21,8 a 26,3 tok/s en un solo flujo (256 tokens, solo decodificación) con salidas byte a byte idénticas, lo que permite ganar latencia sin riesgo de cambiar las respuestas.
- Procesamiento de documentos largos: los 256K de contexto con YaRN factor 64 permiten analizar contratos, informes o bases de código extensas en una sola pasada.
- Evaluación y auditoría de cuantizaciones: al ser una importación bloque a bloque del GGUF de bartowski, sirve para comparar el comportamiento de Radiance/Brilliance frente a llama.cpp con los mismos pesos (prompts, ids de tokens y tokenizer idénticos en las pruebas del autor).
- Reproducibilidad de pipelines de cuantización: el contenedor documenta hashes sha256, offsets de commit y el procedimiento de ensamblado, útil para verificar artefactos en entornos regulados.
- Desarrollo y pruebas en Windows: el fork Brilliance incluye `serve.ps1 -Fetch`, que descarga, verifica y ensambla las partes automáticamente, lo que simplifica el despliegue local en estaciones de trabajo con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad y equivalencia, realizadas el 2026-12-06 en cuatro Radeon AI PRO R9700 a tensor parallel 4 y con las tarjetas al 80% de potencia de placa:

| Metrica | Plain | EAGLE, 3 borradores | EAGLE, 4 borradores |
|---|---|---|---|
| Tokens por segundo (un flujo, 256 tokens, solo decodificación) | 21,8 | 26,3 | 22,5 |
| Tokens por paso | 1,00 | 2,22 | 2,30 |
| Borradores aceptados | no aplica | 40% | no disponible |

| Comprobacion | Resultado |
|---|---|
| VRAM por tarjeta con EAGLE | 24,8 GiB |
| VRAM por tarjeta sin EAGLE | 23,55 GiB |
| Tiempo hasta estar escuchando | 20 s |
| Salidas con EAGLE activado y desactivado | 12 de 12 respuestas byte a byte idénticas |
| Frente a llama.cpp b13030 (mismo GGUF Q4_K_S) | Prompts, ids de tokens y sondas de tokenizer idénticos; 6 de 9 respuestas greedy idénticas; divergencia donde los dos candidatos superiores están a 0,01-0,23 logprob; diferencia máxima de logprob en tokens coincidentes de 0,13 |

## Requisitos de hardware

- VRAM estimada: 24,8 GiB por tarjeta con EAGLE activado y 23,55 GiB sin EAGLE, en la configuración de cuatro tarjetas a tensor parallel 4.
- GPU soportadas: cuatro Radeon AI PRO R9700 de 32 GB (RDNA4, gfx1201). No hay soporte documentado para GPUs NVIDIA ni para otras arquitecturas AMD en este contenedor.
- GPU consumer: el despliegue requiere cuatro tarjetas de 32 GB; no cabe en una única GPU consumer.
- Motor de despliegue: Radiance o su fork Brilliance (Windows, HIP), con la compilación de desarrollo 0.4.1, el plugin `mistral3`, el kernel de atención paginada gqa-12 y los kernels nativos Q4_K. Estas piezas están en la rama principal de Brilliance y no en una versión publicada.
- Almacenamiento: 76,3 GB de descarga más unos 72 GiB libres adicionales para el ensamblado, salvo que se borren las partes a medida que se unen.
- Latencia y throughput: 21,8 tok/s en modo plain y 26,3 tok/s con EAGLE de 3 borradores, en un solo flujo y solo decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este contenedor (Mistral Medium 3.5 128B Q4_K_S + EAGLE) | 128B denso | 256K | `.rad`, Q4_K_S + EAGLE Q8_0 | EAGLE integrado, 3 borradores | Modified MIT | 8 partes en el Hub, requiere Brilliance 0.4.1 dev |
| mistralai/Mistral-Medium-3.5-128B (base) | 128B denso | 256K | safetensors (FP8/BF16 según release) | sin cabeza EAGLE integrada | Modified MIT | oficial en el Hub |
| bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF | 128B denso | 256K | GGUF, Q4_K_S con imatrix | sin EAGLE | Modified MIT | Hub, ejecutable en llama.cpp |
| mistralai/Mistral-Medium-3.5-128B-EAGLE | cabeza drafter (2 capas + fc) | no aplica | FP8 | drafter separado | Modified MIT | Hub, fichero independiente |

La diferencia práctica frente al GGUF de bartowski es el empaquetado con la cabeza EAGLE y el motor Radiance/Brilliance; los pesos cuantizados son idénticos bloque a bloque.

## Limitaciones y advertencias

- Estado de vista previa: requiere la compilación de desarrollo 0.4.1 de Brilliance; no funciona con una versión publicada de Brilliance ni con Radiance upstream.
- Solo hardware AMD RDNA4: el contenedor depende de kernels HIP específicos (gqa-12, Q4_K nativos) y de cuatro tarjetas de 32 GB; no hay ruta documentada para NVIDIA ni para GPUs de menos VRAM.
- Visión no incluida: las capacidades Pixtral se sirven desde un sidecar separado que no forma parte de este fichero.
- Sin verificación de ida y vuelta desde el Hub: el autor indica que la descarga y el ensamblado completos desde el Hub aún no se han probado.
- Licencia restrictiva: la Modified MIT exige atribución y no concede derechos a empresas con ingresos consolidados mensuales globales superiores a 20 millones de dólares; los mismos términos se aplican a esta obra derivada.
- Idiomas soportados no documentados en la información disponible.
- Riesgo de alucinación y sesgos: no documentados específicamente para este contenedor; son los del modelo base Mistral Medium 3.5, no evaluados aquí.
- Divergencia numérica menor frente a llama.cpp: 3 de 9 respuestas greedy difieren cuando los dos candidatos superiores están a 0,01-0,23 logprob, con una diferencia máxima de 0,13 logprob en tokens coincidentes.
- EAGLE no altera la salida según las pruebas del autor (12 de 12 respuestas idénticas), pero esa garantía se limita a la configuración y semilla probadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dad-vibes/Mistral-Medium-3.5-128B-Q4_K_S-EAGLE-rad
- Modelo base: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B
- Cabeza EAGLE de Mistral: https://huggingface.co/mistralai/Mistral-Medium-3.5-128B-EAGLE
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/mistralai_Mistral-Medium-3.5-128B-GGUF
- Fork Brilliance (Windows, AMD RDNA4, HIP): https://github.com/adamczhang/Brilliance
