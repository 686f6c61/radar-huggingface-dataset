# jakeatx/Muse-Glimmer-1.5-30B-ATX-24GB-5.0bpw-GGUF

## Resumen

Muse Glimmer 1.5 30B ATX GGUF 5.0 bpw es una cuantización publicada por jakeatx del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, orientada a caber íntegramente en una GPU de 24 GB de memoria (RTX 3090 / 3090 Ti). Según la model card, el modelo original es un MoE (mixture of experts) con capacidad de entrada image-text-to-text, y la cuantización emplea el formato propietario AmpInteger+ de 5 bits del motor llamAmpere.

La relevancia de esta ficha no está en el modelo base, sino en la cuantización: el autor reporta un peso de 18,44 GiB (19,80 GB) que ocupa toda la GPU en 24 GB junto con un borrador especulativo DFlash-2 de 2 bits de 746 MiB, alcanzando 20.474 MiB de pico a 114K de contexto con caché KV rotada de 4 bits. Incluye un borrador especulativo emparejado que acelera la decodificación y datos de calidad medidos por divergencia KL frente al profesor BF16.

Es importante advertir de antemano que los ficheros dependen de llamAmpere v0.9.4 o superior y no cargan en llama.cpp estándar, por lo que la evaluación del modelo queda condicionada al uso de esa bifurcación. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas de la model card; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (según metadatos del Hub; aproximadamente 27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo con `-c 131072`); contexto verificado en pruebas de 114.688 tokens |
| Tipos de cuantizacion | GGUF con formato AmpInteger+ 5.0 bpw (pesos) y 2.0 bpw (borrador especulativo DFlash-2); caché KV rotada de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE y con capacidad image-text-to-text, con 27,85 mil millones de parámetros totales según los metadatos del Hub. No se especifica el número de expertos, el número de parámetros activos por token, la arquitectura de atención ni los datos de entrenamiento (tokens, composición del dataset, RLHF o DPO). La cuantización se ha realizado con el formato AmpInteger+ de llamAmpere, calibrado con un dataset publicado por el autor, y se acompaña de un borrador especulativo DFlash-2 de 2 bits y de un mapeado de atención dispersa opcional en el repositorio de companions.

La innovación técnica destacable es la decodificación especulativa con árbol exacto de 8 filas: el autor reporta 84,0 tok/s con decodificación exacta matemáticamente y 94,6 tok/s en un modo opcional sesgado por modo, no exacto. También se reporta un pico de VRAM de 20.474 MiB a 114K de contexto con caché KV rotada de 4 bits, y una calidad de 0,018 KLD (96,5% Top-1) en dominios de código, agentes y RAG frente al profesor BF16 sin cuantizar.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta conversacional y endpoints compatibles).
- Entrada multimodal de imagen y texto; requiere el proyector de visión `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` del repositorio de companions.
- Razonamiento y tareas agénticas, según la evaluación de dominios de código, agentes y RAG publicada por el autor.
- Generación de código, con una comparación en LiveCodeBench v6 mencionada en la model card.
- Decodificación especulativa mediante un borrador DFlash-2 emparejado, con árbol de 8 filas exacto por defecto y un modo estricto sesgado opcional.
- Contexto largo: el comando de ejemplo configura 131.072 tokens y las pruebas de velocidad se realizaron a 114.688 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local en una única RTX 3090 o 3090 Ti: con 18,44 GiB de pesos más el borrador de 746 MiB y un pico reportado de 20.474 MiB, el modelo completo cabe en 24 GB de VRAM sin descarga a CPU, lo que permite ejecutar un MoE de 27,9B en hardware de consumo.
- Procesamiento de documentos largos: el contexto configurado de 131.072 tokens y las pruebas verificadas a 114.688 tokens permiten analizar contratos, informes o bases de código extensas en una sola pasada, siempre que se use llAmpere con `-c 131072`.
- Atención al cliente automatizada: el despliegue mediante `llama-server` expone una API compatible con endpoints, y el contexto largo permite mantener conversaciones multi-turno sin truncar el historial.
- Asistente de código en local: la model card reporta calidad de 0,018 KLD en dominios de código y agentes, y una comparación en LiveCodeBench v6 con 85/96 en ambos modos, lo que permite evaluar integración en editores o pipelines de revisión.
- Pipelines de RAG: el autor reporta evaluación de calidad en dominios RAG, y la ventana de 131K permite incluir muchos fragmentos recuperados en el prompt.
- Evaluación de cuantizaciones: los datasets de verificación publicados (calidad y velocidad a 5 bpw, y árbol exacto frente a sesgado) permiten reproducir y auditar las métricas del autor antes de adoptar la cuantización.
- Tareas con imagen: la pipeline es image-text-to-text, por lo que con el proyector de visión del repositorio de companions se puede realizar descripción de imágenes y preguntas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. La model card sí incluye métricas de cuantización y velocidad medidas en una RTX 3090 a 350 W, con contexto de 114.688 tokens, respuestas naturales de 4.096 tokens, temperatura 1,0, top_k 20, top_p 0,95 y caché KV rotada de 4 bits:

| Metrica | AmpInteger+ 5 bits (llamAmpere) | Referencia indicada |
|---|---|---|
| Prefill en frío a 95,6K | 1.853 tok/s (1.913 en modo plano) | El autor indica que es el primero entre los motores de 5 y 4 bits probados |
| Decodificación sin borrador | 41,7 tok/s | +16,7% frente a ExLlamaV3 (35,7 tok/s) |
| Decodificación especulativa, árbol exacto de 8 filas | 84,0 tok/s | +34,5% frente a ExLlamaV3 (62,4 tok/s) |
| Decodificación especulativa, modo sesgado estricto (opcional) | 94,6 tok/s | +51,6% frente a ExLlamaV3; muestreo no exacto |
| Calidad en dominios de código, agentes y RAG | 0,018 KLD, 96,5% Top-1 | 0,017 KLD y 96,6% con KV en FP16, frente al profesor BF16 |
| Calidad general en 7 dominios | 0,0028 KLD, 97,8% Top-1 | El autor reporta entre un 20% y un 30% menos de error que Unsloth UD-Q5_K_L/M |
| LiveCodeBench v6 (modo sesgado frente a exacto) | 85/96 frente a 85/96 | Comparación pareada del autor |

Estos datos proceden del propio autor de la cuantización y no de una evaluación independiente.

## Requisitos de hardware

- VRAM estimada: 20.474 MiB de pico a 114K de contexto con caché KV rotada de 4 bits, con pesos de 18,44 GiB (19,80 GB) más borrador especulativo de 746 MiB (0,78 GB).
- GPU recomendadas: RTX 3090 y RTX 3090 Ti con 24 GB de VRAM (las pruebas se hicieron en una RTX 3090 a 350 W). Las etiquetas mencionan `llamampere` y `24gb`.
- GPU de consumo: sí, en tarjetas Ampere de 24 GB. No hay datos para tarjetas con menos VRAM.
- Opciones de despliegue: llamAmpere v0.9.4 o superior (Linux y Windows, CUDA 12.4) mediante `llama-server`; el autor indica explícitamente que los ficheros no cargan en llama.cpp estándar.
- Lanzamiento de ejemplo: `llama-server -m Muse-Glimmer-1.5-30B-ATX-AI5-5.0bpw.gguf -md dflash-Muse-Glimmer-1.5-30B-ATX-2.0bpw.gguf -c 131072 -ngl 99 --kv-tier auto --port 8080`, añadiendo `--mmproj mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` para entradas de imagen.
- Latencia y throughput: 1.853 tok/s de prefill a 95,6K; 41,7 tok/s en decodificación sin borrador; 84,0 tok/s con árbol especulativo exacto y 94,6 tok/s en modo sesgado, siempre en RTX 3090 a 350 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ATX-5.0bpw (esta ficha) | 27,9B totales | 131.072 (verificado a 114.688) | AmpInteger+ 5,0 bpw, GGUF para llamAmpere | 84,0 tok/s especulativo exacto; 0,018 KLD en código/agentes/RAG | Apache-2.0 | Hugging Face (0 descargas, 0 likes en los metadatos) |
| Unsloth UD-Q5_K_L / UD-Q5_K_M (del mismo modelo base) | 27,9B totales | no disponible | GGUF estándar de llama.cpp | El autor reporta entre un 20% y un 30% más de error KLD que esta cuantización | Apache-2.0 (heredada del base) | No disponible en detalle en la información proporcionada |
| ExLlamaV3 (motor de inferencia, no un modelo) | no aplica | no aplica | Motor alternativo de cuantización | 35,7 tok/s sin borrador y 62,4 tok/s especulativo según la comparación del autor | no disponible | no disponible |
| Muse-Glimmer-1.5-30B en BF16 (profesor) | 27,9B totales | 131.072 | safetensors / BF16 | Referencia de calidad: 0,017 KLD con KV FP16 | Apache-2.0 | Hugging Face, repositorio meta-models/Muse-Glimmer-1.5-30B |

No hay en la información proporcionada comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~30B), por lo que la comparación se limita a cuantizaciones y motores del mismo modelo base.

## Limitaciones y advertencias

- Dependencia no estándar: los ficheros requieren llamAmpere v0.9.4 o superior y no cargan en llama.cpp estándar, lo que limita las herramientas, plataformas y usuarios soportados.
- Licencia: Apache-2.0 según los metadatos del Hub y la model card; no se indican restricciones adicionales, pero conviene revisar la licencia del modelo base antes de un uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el autor solo reporta KLD frente al profesor BF16, que mide fidelidad a la cuantización, no veracidad.
- Idiomas soportados: no disponible, por lo que no se puede garantizar el rendimiento en castellano.
- Contexto: 131.072 tokens configurados, con pruebas verificadas hasta 114.688; el uso a contextos mayores no está documentado.
- El modo de decodificación especulativa sesgado por modo no es matemáticamente exacto y produce un muestreo ligeramente más agudo, según el propio autor.
- Las métricas de calidad y velocidad son autocuantificadas por el autor, no hay evaluación independiente publicada, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Los parámetros activos del MoE no se indican, lo que impide estimar el coste real de cómputo por token.
- Para entradas de imagen se necesita un proyector de visión adicional de otro repositorio, no incluido en este.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-24GB-5.0bpw-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de companions (proyector de visión y mapa de atención dispersa): https://huggingface.co/jakeatx/Muse-Glimmer-1.5-30B-ATX-Companions-GGUF
- Colección Muse Glimmer 1.5 30B: https://huggingface.co/collections/jakeatx/muse-glimmer-15-30b-6b312ff351964d9b3ccd346e
- Motor llamAmpere (release v0.9.4): https://github.com/JakeATX/llamAmpere/releases/tag/v0.9.4
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de evaluación de calidad y velocidad a 5 bpw: https://huggingface.co/datasets/jakeatx/Muse-Glimmer-1.5-30B-5bpw-Quality-and-Speed-Eval
- Dataset de verificación de árbol exacto frente a sesgado por modo: https://huggingface.co/datasets/jakeatx/llamAmpere-mode-biased-vs-exact-tree-verify-eval
- Dataset de calibración de AmpInteger+: https://huggingface.co/datasets/jakeatx/AmpInteger-Plus-Calibration
