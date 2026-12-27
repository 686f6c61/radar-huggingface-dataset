# kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF

## Resumen

LFM2-8B-A1B-ROCmFPX-GGUF es un repositorio de cuantizaciones GGUF del modelo LFM2-8B-A1B de LiquidAI, publicado por el usuario kingjones777. El modelo base es un transformer MoE (mixture of experts) de 8.339.930.560 parámetros totales con 24 capas, dimensión oculta de 2048 y 32 expertos, del que se activan aproximadamente 1.000 millones de parámetros por token. Está orientado a generación de texto en inglés y dispone de modo de razonamiento con etiquetas think activable por petición.

La particularidad del repositorio es el formato de cuantización: emplea los tipos ROCmFP4 (4,5 bits por peso) y ROCmFPX (6,5 u 8,25 bits por peso), diseñados específicamente para GPU AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Strix Halo). Se ofrecen cuatro ficheros con tamaños entre 4,41 GiB y 8,13 GiB, cuantizados a partir del GGUF BF16 de unsloth/LFM2-8B-A1B, no de una recuantización de una build de menor precisión.

El interés actual del repositorio reside en que permite ejecutar un MoE de 8B (1B activo) con ventana de contexto de 128.000 tokens en hardware AMD Strix Halo con memoria unificada, mediante el motor Super Roc, con cifras medidas de 160,35 tok/s de generación y 3.750 tok/s de procesamiento de prompt. No obstante, estos ficheros GGUF no cargan en llama.cpp estándar, lo que limita su portabilidad a entornos con los parches ROCmFPX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 24 capas, dimensión oculta 2048, 32 expertos |
| Parámetros totales | 8.339.930.560 (~8,34B) |
| Parámetros activos | ~1B (denominación A1B del modelo nominal) |
| Longitud de contexto | 128.000 tokens (contexto cargado en las pruebas publicadas) |
| Tipos de cuantización | ROCmFP4 4-bit (4,54 bpw), ROCmFPX 6/8-bit mixto (7,35 bpw), ROCmFPX 8-bit (8,26 y 8,38 bpw); routers en FP32; embeddings en Q6_K o Q8_0 según fichero |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (etiquetada como "other" con `license_name: lfm1.0`) |
| Formato de pesos | GGUF (llama.cpp/ggml con tipos propietarios ROCmFP4 y ROCmFPX) |

Detalle de los ficheros publicados:

| Fichero | Cuantización | bpw promedio | Tamaño | Aplicación recomendada |
|---|---|---:|---:|---|
| `LFM2-8B-A1B-Q4_0_ROCMFP4_COHERENT.gguf` | 4-bit | 4,54 | 4,73 GB (4,41 GiB) | El más pequeño; mejor ajuste en Strix Halo de 128 GB |
| `LFM2-8B-A1B-Q6_0_ROCMFPX_AGENT.gguf` | Mixto 6/8-bit | 7,35 | 7,66 GB (7,14 GiB) | Enrutamiento agente/tool calls a 6 bits |
| `LFM2-8B-A1B-Q8_0_ROCMFPX.gguf` | 8-bit | 8,26 | 8,61 GB (8,02 GiB) | Máxima fidelidad, enrutamiento estándar |
| `LFM2-8B-A1B-Q8_0_ROCMFPX_AGENT.gguf` | 8-bit | 8,38 | 8,73 GB (8,13 GiB) | Máxima fidelidad con enrutamiento agente |

## Arquitectura y entrenamiento

El modelo base LFM2-8B-A1B de LiquidAI emplea una arquitectura MoE con 24 capas, dimensión oculta de 2048 y 32 expertos, con aproximadamente 1.000 millones de parámetros activos por token sobre un total de 8.339.930.560 parámetros. La model card del repositorio de cuantización menciona capas recurrentes (recurrent layers), lo que apunta a una arquitectura híbrida con componentes recurrentes además de atención, aunque no se detalla la proporción exacta ni el mecanismo concreto en la información disponible. Los routers de expertos se mantienen en FP32 en todos los ficheros.

Las cuantizaciones se generaron a partir del GGUF BF16 de `unsloth/LFM2-8B-A1B`, descrito en la model card como fuente sin pérdida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento: esos datos no aparecen en la documentación proporcionada. Tampoco se habilita decodificación especulativa: la model card indica explícitamente que no hay tensores MTP, EAGLE ni nextn, por lo que no hay aceptación especulativa que medir. Las variantes AGENT aplican recetas de cuantización específicas que conservan mayor precisión en las capas implicadas en el enrutamiento de herramientas.

## Capacidades

- Generación de texto conversacional de varios turnos en inglés.
- Razonamiento aritmético y de conocimiento factual básico (verificado en la model card: 17×23 = 391, capital de Japón = Tokio, días de 2024 = 366).
- Modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking` (en los comandos de ejemplo se desactiva con `--think off`).
- Generación de código, con throughput específico medido (165,9 tok/s de media en dos prompts de código).
- Tool calling / function calling: la model card reporta 7/8 llamadas a herramientas correctas tanto en modo `required` como `auto`.
- Soporte de contexto largo: la prueba se realizó con 128.000 tokens cargados y caché de prompt funcional (turno 2 con 4.833 de 4.853 tokens en caché).
- Enrutamiento orientado a agentes en las variantes `_AGENT`, con mayor retención de precisión en las capas relevantes.
- Multilingüe: no disponible; solo se declara inglés.

## Casos de uso

- Atención al cliente automatizada: con 128.000 tokens de ventana de contexto, el modelo puede gestionar conversaciones multi-turno con historiales largos y documentación de soporte adjunta sin truncar el contexto, y con `presence-penalty` configurable para evitar repeticiones.
- Generación de código en pipelines locales de CI/CD: con soporte de tool calling y 165,9 tok/s de generación en Strix Halo, puede integrarse como asistente de código en flujos de desarrollo con verificación de herramientas.
- Agentes autónomos de múltiples pasos: las variantes `_AGENT` de 6 y 8 bits retienen mayor precisión en las capas de enrutamiento, lo que las hace adecuadas para agentes que deciden entre herramientas; la model card verifica 7/8 aciertos en llamadas obligatorias y automáticas.
- Asistente de razonamiento con modo thinking: activando las etiquetas think por petición, el modelo puede usarse para tareas de análisis que requieren pasos intermedios, como resolución de problemas matemáticos o planificación.
- Despliegue en hardware de escritorio AMD: gracias al formato ROCmFP4, el fichero de 4,41 GiB cabe íntegramente en la memoria unificada de un Ryzen AI Max+ 395 de 128 GB, permitiendo inferencia local de un MoE de 8B sin GPU NVIDIA.
- Servidor local de inferencia para aplicaciones de desarrollo: el motor Super Roc permite levantar un endpoint compatible con OpenAI (`--served-model-name`) con carga del modelo en ~1 segundo, adecuado para prototipar aplicaciones en máquinas AMD.
- Procesamiento de documentos largos en inglés: la combinación de contexto de 128.000 tokens y caché de prompt reduce el coste de reanálisis en tareas como resumen o extracción de información sobre corpus extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de rendimiento medido en un Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.1, una petición simultánea, fecha 2026-11-23):

| Métrica | Valor |
|---|---:|
| Tiempo de carga (s) | 1 |
| Prompt tok/s (p1k) | 3.750,0 |
| Prompt tok/s (p8k) | 2.886,6 |
| Generación tok/s (p1k) | 160,35 |
| Generación tok/s (p8k) | 134,17 |
| Generación de código tok/s | 165,9 (media de dos prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Caché de prompt turno 2 | 4.833 / 4.853 tokens |
| Contexto cargado | 128.000 tokens |
| Drafter | off |

Rendimiento de decodificación por cuantización (mediana de 3 ejecuciones, con warm-up descartado, `-ngl 999 -c 4096 -fa on -fit off` en Ryzen AI Max+ 395):

| Fichero | ftype | Tamaño | bpw | Decode (tok/s) | Ejecuciones |
|---|---|---:|---:|---:|---|
| `Q4_0_ROCMFP4_COHERENT` | 102 | 4,41 GiB | 4,54 | 146,61 | 150,64 / 146,32 / 146,61 |
| `Q6_0_ROCMFPX_AGENT` | 114 | 7,14 GiB | 7,35 | 104,09 | 104,09 / 104,34 / 103,95 |
| `Q8_0_ROCMFPX` | 111 | 8,02 GiB | 8,26 | 102,97 | 103,77 / 102,91 / 102,97 |
| `Q8_0_ROCMFPX_AGENT` | 115 | 8,13 GiB | 8,37 | 104,31 | 104,31 / 103,87 / 104,78 |

Corrección verificada: 3/3 respuestas correctas en cada cuantización (17×23 = 391, capital de Japón = Tokio, días en 2024 = 366, con max_tokens 1024).

## Requisitos de hardware

- VRAM/memoria necesaria para inferencia: entre 4,41 GiB (Q4 ROCmFP4) y 8,13 GiB (Q8 ROCmFPX AGENT) de pesos, más memoria para el contexto KV hasta 128.000 tokens; en memoria unificada (Strix Halo) se comparte entre CPU y GPU.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo). El repositorio está cuantizado y optimizado para ese chip.
- Otras GPU AMD soportadas en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1 de Super Roc; sin velocidades publicadas para esos chips.
- GPU NVIDIA: no disponible por diseño del formato; los tipos ROCmFP4/ROCmFPX son específicos de AMD y llama.cpp estándar no los carga (error `invalid ggml type`).
- Si la GPU tiene menos memoria que el modelo, Super Roc mantiene algunas capas en memoria de sistema, con menor velocidad.
- Opciones de despliegue: motor Super Roc (CLI `superroc serve`), integración con Lemonade (`llama.cpp.rocm_bin=/opt/superroc/lemonade`), y builds ROCmFPX en los toolboxes de Strix Halo de kyuz0.
- llama.cpp estándar: NO compatible sin los parches ROCmFPX.
- Latencia/throughput medidos en Strix Halo: 3.750 tok/s de prompt a 1k, 2.886,6 tok/s a 8k; 160,35 tok/s de generación a 1k, 134,17 tok/s a 8k; 146,61 tok/s de decode en la cuantización Q4.
- Decodificación especulativa: no disponible (sin tensores MTP/EAGLE/nextn).

## Comparativa con modelos similares

No hay datos de benchmarks académicos que permitan comparar el rendimiento del modelo con alternativas. La siguiente tabla compara únicamente características estructurales y de disponibilidad de las cuantizaciones frente al GGUF BF16 de origen:

| Aspecto | Este repositorio (ROCmFP4/FPX) | GGUF BF16 de unsloth | llama.cpp estándar (GGUF Q4/Q8) |
|---|---|---|---|
| Precisión | 4,54 a 8,38 bpw | 16 bits | 4 a 8 bits |
| Tamaño aproximado | 4,41 a 8,13 GiB | 16,7 GB (según el Hub) | 4,5 a 8,5 GiB (estimado) |
| Hardware objetivo | AMD Strix Halo / ROCm | Cualquiera con llama.cpp | CPU, GPU NVIDIA y AMD genéricas |
| Compatibilidad con llama.cpp estándar | No (error `invalid ggml type`) | Sí | Sí |
| Licencia | lfm1.0 | lfm1.0 | lfm1.0 |
| Decodificación especulativa | No | No | No |

Alternativas de cuantización estándar del mismo modelo base (GGUF de la comunidad) no están documentadas en la información proporcionada. Modelos comparables por tamaño o arquitectura: no disponible.

## Limitaciones y advertencias

- Restricción crítica de compatibilidad: los ficheros no cargan en llama.cpp estándar; los tipos ROCmFP4 y ROCmFPX solo existen en la fork de charlie12345/ROCmFPX. Los comandos "Use this model" autogenerados por Hugging Face no funcionan.
- Licencia `lfm1.0` (etiquetada como "other"): no se detallan en la documentación proporcionada las condiciones de uso comercial; es necesario revisar el texto de la licencia antes de uso en producción.
- Solo inglés: no se declara soporte multilingüe.
- Riesgo de alucinación: no se documenta ningún análisis de tasas de alucinación; el modelo es de 8B con 1B activo, por lo que la precisión factual puede ser inferior a modelos más grandes en tareas abiertas.
- Sin datos de alineamiento: no se indica si el modelo base recibió RLHF, DPO u otras técnicas de alineamiento, lo que impide anticipar sesgos o seguridad conversacional.
- Dependencia de un ecosistema menor (Super Roc, fork ROCmFPX): soporte y mantenimiento no equivalentes a los de llama.cpp oficial; las velocidades publicadas solo aplican a Strix Halo.
- Rendimiento de otras GPU AMD (RDNA 3, RDNA 4) en preview: sin velocidades publicadas, comportamiento no validado.
- Sin decodificación especulativa ni tensor de salida temprana: no se puede acelerar con MTP/EAGLE.
- El repositorio de Hugging Face muestra 783 descargas y 0 likes; es un artefacto de una comunidad pequeña, no una distribución oficial de LiquidAI.
- El tamaño del repo (29,7 GB) incluye los cuatro ficheros, no un único artefacto; hay que seleccionar uno concreto para el despliegue.
- Contexto máximo de 128.000 tokens: verificado con el fichero Q4 en Super Roc; no se reportan pruebas de calidad a esa longitud (solo latencia y caché).

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2-8B-A1B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Fuente BF16 utilizada para la cuantización: https://huggingface.co/unsloth/LFM2-8B-A1B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build preview AMD (RDNA 3/4): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Issue de reportes de compatibilidad en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Toolboxes de Strix Halo de kyuz0: https://github.com/kyuz0
