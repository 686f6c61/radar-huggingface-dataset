# kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF

## Resumen

LFM2-24B-A2B-ROCmFPX-GGUF es una cuantización en formato GGUF del modelo LFM2-24B-A2B de Liquid AI, publicada por el usuario kingjones777. Se trata de una mezcla de expertos (MoE) de 23.843.661.440 parámetros totales y aproximadamente 2B parámetros activos, con 40 capas, dimensión oculta de 2048 y 64 expertos, orientada a generación de texto en inglés. El modelo base pertenece a la familia LFM2 (Liquid Foundation Model 2) de Liquid AI.

La particularidad de esta ficha es que no emplea los tipos de cuantización estándar de llama.cpp, sino los formatos ROCmFP4 y ROCmFPX definidos en el fork charlie12345/ROCmFPX, diseñados específicamente para GPUs AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo). El autor publica cuatro variantes (desde 12,54 GiB a 4,52 bpw hasta 23,26 GiB a 8,38 bpw) y reporta métricas de rendimiento medidas en un Ryzen AI Max+ 395 con 128 GB de memoria, con velocidades de generación de hasta 101,76 tok/s y procesamiento de prompt de hasta 2193,3 tok/s.

Es relevante ahora porque las cuantizaciones ROCmFP4/ROCmFPX no son cargables por el llama.cpp estándar (devuelve `invalid ggml type`), y porque el ecosistema de inferencia local sobre APUs AMD Strix Halo está creciendo con motores específicos como Super Roc. La ficha sirve para evaluar si esta build encaja en un despliegue local sobre hardware AMD con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 40 capas, hidden 2048, 64 expertos |
| Parametros totales | 23.843.661.440 (23,84B) |
| Parametros activos | ~2B (A2B) |
| Longitud de contexto | 128.000 tokens (contexto cargado en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0_ROCMFP4_COHERENT, ftype 102), ROCmFPX (Q6_0_ROCMFPX_AGENT ftype 114, Q8_0_ROCMFPX ftype 111, Q8_0_ROCMFPX_AGENT ftype 115) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (license: other, heredada del modelo base) |
| Formato de pesos | GGUF (cuantizaciones ROCmFP4/ROCmFPX, no compatibles con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base LFM2-24B-A2B es una arquitectura de mezcla de expertos con 40 capas, dimensión oculta de 2048 y 64 expertos, de los cuales se activan aproximadamente 2B parámetros por token. La build publicada es una cuantización derivada de un GGUF BF16 de `LiquidAI/LFM2-24B-A2B-GGUF`, descrito por el autor como fuente sin pérdida y no una recuantización de una build de menor precisión. La embedding está atada (tied), por lo que los GGUFs no contienen un `output.weight` separado; el autor audita que `token_embd` queda en Q6_K en la build de 4 bits y en Q8_0 en las builds de 6 y 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card proporcionada se centra exclusivamente en la cuantización. Tampoco hay tensores MTP, EAGLE ni nextn, por lo que no hay decodificación especulativa disponible ni longitud de aceptación que reportar. Las cuantizaciones `AGENT` (6 y 8 bits) mantienen más tensores en mayor precisión para coherencia en tool calling, aunque el autor advierte explícitamente que no se ha evaluado el uso de herramientas.

## Capacidades

- Generación de texto conversacional en inglés (pipeline: text-generation, tag conversational).
- Razonamiento y matemáticas básicas: el autor verifica 17x23 = 391, capital de Japón = Tokio y días de 2024 = 366 en las cuatro cuantizaciones (3/3 correctas).
- Generación de código: se reporta una velocidad media de 105,7 tok/s en dos prompts de código.
- Modo thinking: desactivado por defecto en el comando de ejemplo, activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling: el autor mide 7/8 en llamadas requeridas y 5/8 en modo automático, pero advierte que no ha realizado una evaluación formal de tool calling.
- Soporte de contexto largo: el autor carga 128.000 tokens de contexto en las mediciones.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: [en]`).
- No se mencionan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Inferencia local sobre Ryzen AI Max+ 395 (Strix Halo): la build Q4_0_ROCMFP4_COHERENT ocupa 12,54 GiB y ofrece 95,24 tok/s de decodificación, lo que permite ejecutar un MoE de ~24B en una APU con memoria unificada de 128 GB sin depender de una GPU dedicada.
- Asistente conversacional con contexto largo: con 128.000 tokens de contexto cargados y caché de prompt (4815 de 4854 tokens reutilizados en el segundo turno), es adecuado para sesiones multi-turno con documentos extensos en inglés.
- Enrutamiento de tool calls en agentes locales: las builds `AGENT` (Q6_0_ROCMFPX_AGENT y Q8_0_ROCMFPX_AGENT) están diseñadas para mantener coherencia en llamadas a herramientas, aunque el autor no ha publicado evaluación formal; se usarían en flujos de agente con un número moderado de herramientas.
- Generación de código asistida en local: con 105,7 tok/s en prompts de código y soporte de tool calling, encaja en editores o pipelines de CI/CD que requieran un modelo local sin salida a la nube.
- Experimentación con cuantizaciones ROCmFP4/ROCmFPX: sirve como referencia para evaluar el fork charlie12345/ROCmFPX y el motor Super Roc en hardware AMD gfx1151 antes de adoptarlos en producción.
- Despliegue vía Lemonade: el autor documenta la integración con Lemonade (`lemonade pull LFM2-24B-A2B-ROCmFPX`), lo que facilita probar el modelo en entornos de escritorio AMD con un flujo de instalación reproducible.
- Evaluación comparativa de fidelidad vs. velocidad: las cuatro variantes permiten elegir entre 4,52 bpw (más rápida, 95,24 tok/s) y 8,38 bpw (mayor fidelidad, 66,53 tok/s) según la restricción de memoria y latencia del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia medidas en un Ryzen AI Max+ 395 (gfx1151, ROCm), Super Roc 0.20.1, una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 14 s |
| Prompt tok/s (p1k) | 2193,3 |
| Prompt tok/s (p8k) | 1721,0 |
| Generacion tok/s (p1k) | 101,76 |
| Generacion tok/s (p8k) | 84,63 |
| Generacion de codigo tok/s | 105,7 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 5/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 4815 / 4854 |
| Contexto cargado | 128.000 tokens |
| Drafter | off |

Rendimiento por cuantización (mediana de 3, `-ngl 999 -c 4096 -fa on -fit off`, máquina en reposo):

| Fichero | ftype | Tamano | bpw | Decode (tok/s) |
|---|---|---|---|---|
| Q4_0_ROCMFP4_COHERENT | 102 | 12,54 GiB | 4,52 | 95,24 |
| Q6_0_ROCMFPX_AGENT | 114 | 20,47 GiB | 7,37 | 67,51 |
| Q8_0_ROCMFPX | 111 | 22,92 GiB | 8,26 | 67,37 |
| Q8_0_ROCMFPX_AGENT | 115 | 23,26 GiB | 8,38 | 66,53 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: entre 12,54 GiB (Q4_0_ROCMFP4_COHERENT) y 23,26 GiB (Q8_0_ROCMFPX_AGENT) según la variante elegida.
- GPU recomendadas: AMD gfx1151 (Ryzen AI Max+ 395 / Strix Halo) es el objetivo principal y el único con velocidades publicadas.
- Compatibilidad con otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas.
- GPUs NVIDIA: no se menciona soporte; los tipos ROCmFP4/ROCmFPX son específicos de ROCm y el llama.cpp estándar no los carga.
- Cabe en GPU de consumo: sí, en APUs AMD con memoria unificada (Ryzen AI Max+ 395 con 128 GB). No hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), Lemonade (integrado con Super Roc), fork charlie12345/ROCmFPX de llama.cpp. El llama.cpp estándar falla con `invalid ggml type`.
- Latencia y throughput: 101,76 tok/s de generación a 1k de contexto, 84,63 tok/s a 8k; prompt processing de 2193,3 tok/s a 1k y 1721,0 tok/s a 8k; carga en 14 s.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad (según el autor).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de la cuantización frente a alternativas, por lo que la comparativa se limita a características estructurales conocidas de la información disponible:

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| LFM2-24B-A2B-ROCmFPX-GGUF (esta ficha) | 23,84B totales, ~2B activos (MoE) | 128k (cargado en mediciones) | lfm1.0 | GGUF ROCmFP4/ROCmFPX, solo Super Roc / fork ROCmFPX |
| LiquidAI/LFM2-24B-A2B (modelo base) | 23,84B totales, ~2B activos (MoE) | no disponible en la información | lfm1.0 | Pesos originales de Liquid AI |
| LiquidAI/LFM2-24B-A2B-GGUF (BF16) | 23,84B totales, ~2B activos (MoE) | no disponible en la información | lfm1.0 | GGUF BF16, compatible con llama.cpp estándar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~24B con ~2B activos) en la información proporcionada.

## Limitaciones y advertencias

- El llama.cpp estándar no puede cargar estos ficheros: devuelve `invalid ggml type`. Es obligatorio usar el fork charlie12345/ROCmFPX o Super Roc.
- Los comandos "Use this model" autogenerados por Hugging Face no son válidos para estas cuantizaciones.
- Licencia lfm1.0 heredada del modelo base; es responsabilidad del usuario revisar las restricciones de uso comercial de dicha licencia.
- El modelo solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- No se ha ejecutado ninguna prueba de perplejidad ni comparación A/B de calidad frente al BF16 de origen, por lo que la fidelidad de las cuantizaciones no está cuantificada.
- No se ha realizado evaluación formal de tool calling, pese a que las builds `AGENT` se nombran para enrutamiento de herramientas.
- No se ha probado contexto largo más allá de la carga de 128.000 tokens; no hay métricas de calidad en ventanas largas.
- No hay decodificación especulativa disponible (sin tensores MTP/EAGLE/nextn).
- La build de 4 bits no tiene variante `AGENT`; el autor no la ha creado manualmente para no publicarla bajo un nombre que implique que es estándar.
- Las velocidades publicadas corresponden exclusivamente a un Ryzen AI Max+ 395 con 128 GB; para otras GPUs AMD solo hay build de vista previa sin métricas.
- Riesgo de alucinación: no se reportan datos específicos; aplican los riesgos habituales de un modelo de 24B en inglés sin evaluación publicada de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-24B-A2B
- GGUF BF16 de origen: https://huggingface.co/LiquidAI/LFM2-24B-A2B-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
