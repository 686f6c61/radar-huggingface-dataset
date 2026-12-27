# Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral en colaboración con NVIDIA, con 95.192.439.439 parámetros totales y 6,7B de parámetros activos por token. Este repositorio concreto es una cuantización comunitaria en formato GGUF publicada por el usuario Me-Daniel, pensada para ejecutar el modelo en equipos con GPU de consumo o Apple Silicon mediante llama.cpp.

El repositorio ofrece cuatro archivos GGUF (26,8 GB, 30,7 GB, 36,3 GB y 41,4 GB) con distintos niveles de fidelidad respecto al modelo original (medida como divergencia KL media: 0,127, 0,092, 0,059 y 0,0460 respectivamente). También incluye un proyector multimodal (`mmproj`) de 1,8 GB que habilita entrada de imágenes, por lo que el modelo puede procesar texto e imagen en tareas de pregunta-respuesta visual.

Su relevancia radica en que hace accesible un MoE de 95B en hardware muy contenido: el archivo de 30,7 GB, por ejemplo, cabe en una GPU de 32 GB dedicada exclusivamente a inferencia, mientras que el de 26,8 GB funciona en una GPU de 24 GB con apoyo de RAM del sistema o en un Mac de 48 GB. Con 90.015 descargas y compatibilidad con llama.cpp (build b13445 o superior), se posiciona como una opción práctica para desplegación local de un modelo de la familia Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformadora, con módulo multimodal para entrada de imagen |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 128K tokens (validado en llm-server con `-c 32768` y tablas de consumo hasta 128K; el modelo original soporta contexto de 128K) |
| Tipos de cuantizacion | IQ2_XXS (DMix), Q2_K (DMix), IQ3_XXS (DMix), Q3_K_S (DMix); proyector mmproj en Q8_0; embeddings en Q4_K o Q8_0 según archivo |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con LICENSE.md adjunto) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un mixtur-of-experts de 95B parámetros totales con 6,7B activos por token, desarrollado por Mistral junto con NVIDIA. El nombre "Nano" y los 7B activos indican que el coste de inferencia por token es el de un modelo de tamaño medio pese al total de parámetros. El repositorio GGUF conserva la arquitectura original, sustituyendo únicamente la representación numérica de los pesos. En cinco capas del archivo de 41,4 GB las proyecciones descendentes de los expertos mantienen intactos los pesos MXFP4 originales de Mistral.

No se dispone de información detallada sobre el dataset de entrenamiento (número de tokens, composición, métodos de alineamiento como RLHF o DPO) en la información proporcionada. El proceso de cuantización fue realizado por Me-Daniel con ayuda de métodos de mezcla ("DMix") y una matriz de calibración (`imatrix`). Uno de los archivos (26,8 GB) parte de la cuantización UD-IQ2_XXS de Unsloth y re-codifica las proyecciones ascendentes de los expertos, logrando una KL de 0,127 frente al 0,168 de la versión de partida a igual tamaño. El repositorio incorpora un proyector multimodal (`mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf`, 1,8 GB) que habilita la entrada de imágenes, probablemente mediante un encoder visual acoplado al modelo.

## Capacidades

- Generación de texto y razonamiento multi-turno, con 95B parámetros totales y 6,7B activos por token.
- Entrada multimodal de imagen: el repositorio incluye un proyector `mmproj` de 1,8 GB que permite pasar fotos, capturas de pantalla o gráficos al modelo, siempre que se use `llama-server` con `--jinja` y el archivo `mmproj`.
- Capacidad de seguir instrucciones y responder a prompts complejos (el modelo original obtiene 0,905 en IFEval).
- Resolución de problemas matemáticos (el modelo original obtiene 0,960 en GSM8K).
- Conversación multi-turno y soporte de plantillas de chat con Jinja (necesario para `--jinja`).
- Ejecución en llama.cpp, con compatibilidad declarada con la app de Ollama y endpoints estándar (tag `endpoints_compatible`).
- Compatibilidad con Apple Silicon (tag `apple-silicon`), además de GPU NVIDIA.

No se documentan capacidades de audio, tool calling explícito ni agentes en la información disponible.

## Casos de uso

- **Asistente local en estación de trabajo con GPU de 32 GB**: el archivo de 26,8 GB (DMix-IQ2_XXS) usa 25,9 GiB a 32K de contexto o 27,0 GiB a 128K, dejando entre 4,8 y 5,9 GiB libres en una RTX 5090. Se desplegaría con `llama-server -c 32768` y permitiría conversaciones multi-turno con contexto largo sin salir de la máquina, idóneo para entornos con requisitos de privacidad.
- **Análisis de imágenes en local con Mac**: con el archivo de 30,7 GB y el `mmproj`, un Mac de 48 GB puede consultar capturas de pantalla, diagramas o gráficos mediante el endpoint de `llama-server`; el coste extra por imagen es de 2,5 GiB de memoria GPU, lo que encaja en un Mac de 48 GB que reserva 32 GiB a la GPU siempre que se mantenga en 32K de contexto.
- **Evaluación y generación de código con `llama.cpp` como backend**: el repositorio está pensado para ejecutarse en `llama-server` y exponer una API compatible con OpenAI; se puede integrar en un pipeline de CI/CD o en un editor para autocompletar y responder consultas técnicas sin depender de nubes externas, con la fidelidad del archivo de 41,4 GB (KL 0,046, el más cercano al original) en GPU de 48 GB o Mac de 64 GB.
- **Razonamiento matemático y resolución de problemas**: en el archivo de 41,4 GB el GSM8K (200 prompts, evaluado por los autores del repo GGUF) da 0,975, frente a 0,960 del modelo original, por lo que la cuantización prácticamente no degrada el razonamiento aritmético. Se usaría en tareas de resolución paso a paso en entornos educativos o de análisis financiero.
- **Procesamiento de documentos largos con contexto de 128K**: la tabla de consumo indica que el archivo de 26,8 GB usa 27,0 GiB a 128K y deja 4,8 GiB libres en una GPU de 32 GB; el archivo de 41,4 GB usa 40,3 GiB a 128K en una GPU de 48 GB. Es adecuado para resumir informes extensos, contratos o transcripciones en una sola pasada.
- **Atención al cliente en local con seguimiento de instrucciones**: el modelo original obtiene 0,905 en IFEval y el archivo de 36,3 GB mantiene 0,880 (el test no encuentra diferencia clara); el archivo de 30,7 GB (0,870) queda cerca de esa diferencia de -0,035. Se usaría en un chatbot de soporte con plantilla de chat Jinja y contexto de 32K, en un servidor dedicado con GPU de 32 o 40 GB.
- **Despliegue en Apple Silicon para desarrollo y prototipado**: un Mac de 64 GB con el archivo de 41,4 GB tiene una huella de 38,3–39,4 GiB de memoria GPU y permite trabajar con el modelo completo; un Mac de 48 GB con el archivo de 30,7 GB alcanzaba aproximadamente 22 tokens por segundo (medición del autor en un M5 Pro con la versión anterior).
- **Generación de código y texto en un portátil con GPU de 24 GB**: el archivo de 26,8 GB puede residir parcialmente en RAM del sistema (expertos en RAM, según la tabla), por lo que es viable con 32 GB de RAM del sistema más una GPU de 24 GB, siempre que la latencia no sea crítica.

## Benchmarks y rendimiento

La model card solo aporta la evaluación de los archivos GGUF frente al modelo original en GSM8K (n=200) e IFEval (n=200), además de la divergencia KL. Original: GSM8K 0,960; IFEval 0,905.

| Archivo | KL div. | GSM8K | IFEval | GPU memoria (32K / 128K) |
|---|---|---|---|---|
| 26,8 GB (DMix-IQ2_XXS) | 0,127 | 0,950 | 0,865 | 25,9 / 27,0 GiB de 31,8 (RTX 5090) |
| 30,7 GB (DMix-Q2_K) | 0,092 | 0,965 | 0,870 | 29,2 / 30,3 GiB de 31,8 |
| 36,3 GB (DMix-IQ3_XXS) | 0,059 | 0,960 | 0,880 | 34,1 / 35,3 GiB de 40 (A100 40 GB) |
| 41,4 GB (DMix-Q3_K_S) | 0,0460 | 0,975 | 0,900 | 39,1 / 40,3 GiB de 48 (RTX 6000 Ada, L40S, A6000) |
| Original (MXFP4) | 0 | 0,960 | 0,905 | — |

Notas: en GSM8K el autor declara que no se encontró diferencia significativa en ningún archivo. En IFEval, la pérdida del archivo de 26,8 GB sí es detectable; el 30,7 GB muestra una diferencia de -0,035 con intervalo de confianza del 95% de -0,075 a +0,005. Frente a Unsloth, el archivo de 26,8 GB tiene un KL un 24% inferior al de UD-IQ2_XXS a igual tamaño (0,127 frente a 0,168); el de 41,4 GB tiene KL 0,0460 frente a 0,0537 de UD-IQ3_XXS y necesita 0,32 GB menos de memoria GPU. El rendimiento aproximado en Mac: ~22 tokens/s generando en un M5 Pro de 48 GB con el archivo de 30,7 GB (versión anterior). No se aportan datos de MMLU, HumanEval ni otros benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- **GPU NVIDIA de 32 GB (RTX 5090)**: archivo de 26,8 GB con 25,9 GiB (32K) o 27,0 GiB (128K) de memoria GPU; deja 4,8–5,9 GiB libres. Con imagen se necesita añadir 2,5 GiB: 28,4/29,5 GiB, todavía caben. El archivo de 30,7 GB solo es viable si la GPU se dedica en exclusiva al modelo (29,2/30,3 GiB de 31,8 GiB) y se emplea sin imagen.
- **GPU NVIDIA de 40 GB (A100 40 GB)**: archivo de 36,3 GB con 34,1/35,3 GiB; con imagen 36,6/37,8 GiB.
- **GPU NVIDIA de 48 GB o superior (RTX 6000 Ada, RTX PRO 6000, L40S, A6000)**: archivo de 41,4 GB con 39,1/40,3 GiB; con imagen 41,6/42,8 GiB (estimación a partir del añadido de 2,5 GiB). No se mide en una GPU de 32 GB.
- **GPU de 24 GB con 32 GB o más de RAM del sistema**: archivo de 26,8 GB con parte de los expertos en RAM del sistema; memoria GPU no medida.
- **Mac de 48 GB (Apple Silicon)**: archivo de 30,7 GB ocupa unos 28,3/29,5 GiB de los 32 o 36 GiB reservados a GPU; con imagen 30,8/32,0 GiB (ajustado, conviene quedarse en 32K de contexto o usar `--no-mmproj`). El archivo de 26,8 GB ocupa unos 25,0/26,2 GiB. El de 36,3 GB requiere unos 33,3/34,5 GiB, más de lo que un Mac de 48 GB da por defecto a la GPU.
- **Mac de 64 GB o superior**: archivo de 41,4 GB ocupa unos 38,3/39,4 GiB.
- **Proyector multimodal**: `mmproj-...-Q8_0.gguf`, 1,8 GB, se comparte entre los cuatro archivos; añade 2,5 GiB de ocupación GPU con entrada de imagen.
- **Opciones de despliegue**: llama.cpp (build b13445 o superior; el autor midió con b13448), `llama-server` con `--jinja` y `-c 32768`, y la aplicación de Ollama; compatibilidad declarada con endpoints estándar (`endpoints_compatible`).
- **Latencia y throughput**: ~22 tokens/s generando en un M5 Pro de 48 GB con el archivo de 30,7 GB (versión anterior del archivo). No hay latencia media medida para GPU NVIDIA. En un Mac de 48 GB con 32 GiB asignados a GPU, la entrada de imagen con el archivo de 30,7 GB exige 32K de contexto o `--no-mmproj`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (este repo, GGUF) | 95,2B | 6,7B | 128K | mistral-5-ecosystem-open-weight-license | GGUF: 26,8/30,7/36,3/41,4 GB; proyector Q8_0 1,8 GB |
| Unsloth UD-IQ2_XXS (mismo base) | 95,2B | 6,7B | 128K | idem | GGUF 26,8 GB; KL 0,168 frente a 0,127 del archivo DMix del mismo tamaño |
| Unsloth UD-IQ3_XXS (mismo base) | 95,2B | 6,7B | 128K | idem | GGUF 41,4 GB; KL 0,0537 y 0,32 GB más de GPU que el DMix de 41,4 GB (KL 0,0460) |
| Modelo original MXFP4 (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95,2B | 6,7B | 128K | mistral-5-ecosystem-open-weight-license | safetensors en Hugging Face; ~58 GB (según la model card) |

No se dispone de otros modelos comparables de la misma categoría (MoE ~95B con ~7B activos, multimodal) en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: el modelo base se distribuye bajo la licencia "mistral-5-ecosystem-open-weight-license" (licencia "other" con LICENSE.md adjunto). Es necesario revisar ese archivo antes de cualquier uso comercial, ya que no se indica en el resumen si permite uso comercial, restricciones de atribución o de redistribución.
- **Riesgo de alucinación**: no hay datos de benchmarks de alucinación en la información disponible; como cualquier modelo de lenguaje de 95B, puede generar contenido plausible pero incorrecto, especialmente en consultas factuales.
- **Pérdida de calidad en cuantizaciones bajas**: el archivo de 26,8 GB muestra una caída detectable en IFEval (0,865 frente a 0,905 del original) y un KL de 0,127; el de 30,7 GB, con KL 0,092, tiene una diferencia de IFEval de -0,035 (IC 95%: -0,075 a +0,005) que el autor describe como cercana a ser detectable. El archivo de 41,4 GB es el más fiel (KL 0,046, IFEval 0,900).
- **Memoria GPU ajustada**: con el archivo de 30,7 GB en una GPU de 32 GB no queda margen para otras aplicaciones en la tarjeta (29,2/30,3 GiB de 31,8 GiB a 32K/128K), y la entrada de imagen (2,5 GiB extra) no cabe (31,7/32,8 GiB). En un Mac de 48 GB con el archivo de 30,7 GB y 32 GiB asignados a GPU, la entrada de imagen va muy justa (30,8/32,0 GiB): hay que quedarse en 32K o usar `--no-mmproj`.
- **Contexto**: aunque el modelo base tiene contexto de 128K, los consumos medidos se sitúan en 32K y 128K; no se documenta la calidad de atención a lo largo de todo el ventana ni su degradación con cuantizaciones agresivas.
- **Idiomas**: no se detalla la lista de idiomas soportados, por lo que no se puede asegurar el rendimiento en castellano. La conversación multilingüe no está documentada en la información disponible.
- **Entrada de imagen**: requiere usar el archivo `mmproj` de 1,8 GB y lanzar `llama-server` con `--jinja`; sin él, el repo se comporta como solo texto. No se documenta la resolución máxima de imagen ni el número de tokens visuales por imagen.
- **Hardware**: el archivo de 41,4 GB no cabe en GPU de 32 GB ni en Mac de 48 GB con la asignación de GPU por defecto (necesita 38,3–39,4 GiB). El de 36,3 GB tampoco cabe en Mac de 48 GB por defecto (33,3–34,5 GiB).
- **Dependencia de versión de llama.cpp**: requiere mainline llama.cpp build b13445 o superior; versiones anteriores no cargarán los archivos.
- **Evaluaciones**: los benchmarks (GSM8K, IFEval) provienen del propio autor del repo GGUF, con 200 prompts cada uno, no del informe de Mistral; no hay datos de MMLU, HumanEval ni evaluaciones independientes en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-30.7GB-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: LICENSE.md incluido en el repositorio (enlace relativo en la model card)
- Proyecto llama.cpp: no se proporciona enlace directo en la información disponible
- Paper, blog o demo: no disponible en la información proporcionada
