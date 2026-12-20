# centillex/Muse-Glimmer-1.5-30B-TH-GGUF

## Resumen

Muse-Glimmer-1.5-30B-TH-GGUF es una compilación en formato GGUF para llama.cpp del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario centillex. Se trata de una versión "reparada" para tailandés que aplica una técnica denominada Wisp Weight-Space Programming (programación en el espacio de pesos) sobre los checkpoints cuantizados INT4 Q4_K de Meta y UD-Q4_K_XL de Unsloth. El objetivo declarado es corregir fugas de caracteres chinos (hanzi) y fragmentos mixtos inglés-tailandés en la salida, sin reentrenamiento.

El modelo mantiene la arquitectura y capacidades del base Muse-Glimmer-1.5-30B (pipeline image-text-to-text, con entrada de imagen y texto), y solo modifica de forma selectiva las filas del tensor `output.weight` afectadas. Según la model card, 123.717 de 202.048 filas (61,23 %) permanecen idénticas bit a bit a los pesos originales, incluyendo todos los tokens de tailandés, inglés, código, matemáticas y especiales.

Es relevante para desarrolladores que despliegan modelos multilingües en tailandés sobre hardware de consumo o servidores con llama.cpp, y que necesitan salidas lingüísticamente limpias sin coste adicional de latencia ni pérdida de calidad en inglés o código. La información disponible proviene únicamente de la model card del autor; no hay datos independientes de arquitectura interna, datos de entrenamiento ni benchmarks estándar del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer-1.5-30B; pipeline image-text-to-text) |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (INT4, base Meta) y UD-Q4_K_XL (Unsloth Dynamic v3.1) |
| Idiomas soportados | Tailandés (th), inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO. El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada (imagen y texto), aunque la model card no detalla el codificador visual.

La innovación técnica de esta publicación concreta es el parcheo en el espacio de pesos mediante Wisp (`muse_glimmer_15_thai_fix.wisp`, con `--budget 0`). Según el autor, se resuelve un readout Dual-Ridge Rank-2 sobre las activaciones posteriores a `output_norm` (`result_norm`), con `lambda = 500.000` y teniendo en cuenta `muse-glimmer.logit_scale = 0.19611613` (1/√26). Se aplica una re-cuantización in-place selectiva por filas en Q4_K únicamente sobre las filas objetivo de `output.weight` (caracteres hanzi y fragmentos pegados), sin descenso de gradiente, sin épocas de fine-tuning y sin sobrecoste de latencia en inferencia. El autor afirma que los 730 tensores restantes son idénticos byte a byte a los originales y que el tamaño de fichero coincide exactamente con el upstream.

## Capacidades

- Generación de texto y razonamiento en tailandés, inglés y chino.
- Entrada multimodal image-text-to-text (según el pipeline declarado; para visión o vídeo con `mmproj` el autor recomienda usar los ficheros upstream).
- Modo de razonamiento con etiquetas think (la model card evalúa una suite `think` con nivel `medium`).
- Soporte de código y matemáticas (se reporta perplejidad en inglés y código sin degradación).
- Capacidad de responder a peticiones explícitas en chino y copiar entidades en chino (100 % en las suites `zh_request` y `entity_copy`).
- Corrección específica de fugas de hanzi y fragmentos mixtos en tailandés, tanto en prosa como tras el bloque de razonamiento.
- Soporte de decodificación especulativa (`dflash`) mediante los ficheros upstream, no incluidos en esta publicación.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente en tailandés: el modelo puede mantener conversaciones multi-turno en tailandés con salidas libres de caracteres chinos espurios, lo que reduce errores visibles en producción; la suite `full` de 500 prompts reporta 100 % de limpieza natural en tailandés.
- Generación de documentación empresarial en tailandés: adecuado para redactar cotizaciones, facturas y comunicaciones internas, dado que el parche elimina fugas de hanzi que aparecían en el modelo base (5 fugas en 500 prompts según la tabla).
- Procesamiento de documentos contables y ERP en Tailandia: la model card incluye un benchmark de 40 casos sobre cotizaciones, IVA 7 % (ภ.พ.30), retenciones (WHT หัก ณ ที่จ่าย), nóminas y conciliación bancaria; el checkpoint UD-Q4_K_XL alcanza 82,5 % de precisión con 100 % de limpieza de script.
- Despliegue local en hardware de consumo: al ser GGUF Q4_K de 14,61 GiB, puede ejecutarse con llama.cpp en GPUs de gama alta de consumo (el autor cita RTX 5090 para las evaluaciones) sin requisitos de servidor.
- Asistentes multilingües tailandés-inglés-chino: el modelo preserva respuestas en chino cuando se solicita explícitamente y copia entidades en chino, útil en entornos empresariales con proveedores o clientes chinos.
- Evaluación de calidad lingüística y guardarraíles de script: los scripts Wisp y las suites (`thai-script-guard/v1alpha1`, `thai-erp-business-v1alpha1`) pueden reutilizarse como pipeline de validación determinista (`temp=0.0`) para modelos desplegados en tailandés.
- Integración en pipelines de inferencia con llama.cpp: al mantener el formato GGUF y el tamaño exacto del upstream, puede sustituir directamente a los checkpoints originales en despliegues existentes sin cambiar la configuración.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor (evaluación determinista con `temp=0.0` en RTX 5090 mediante el scorer de Wisp). No son benchmarks estándar independientes.

| Suite (nº prompts) | Métrica | Upstream Meta INT4-Q4_K | TH-INT4-Q4_K (Wisp GOLD) | TH-UD-Q4_K_XL (Unsloth) |
|---|---|---|---|---|
| minimal (22) | Passed / Clean | 22/22 (100,00 %) | 22/22 (100,00 %) | 22/22 (100,00 %) |
| repro12 (12) | Baseline leaks fixed | 0/12 (10 hanzi + 2 glued) | 11/12 (100 % clean, 10/10 hanzi) | 11/12 (100 % clean, 10/10 hanzi) |
| full (500) | Natural Thai clean | 98,72 % (5 hanzi leaks) | 100,00 % (0 hanzi) | No disponible |
| full (500) | Glued EN-TH | 0,39 % | 0,39 % | No disponible |
| full (500) | ZH request / entity copy | 100,00 % / 100,00 % | 100,00 % / 100,00 % | 100,00 % / 100,00 % |
| think (100) | Natural Thai clean (medium) | 96,00 % (4 hanzi leaks) | 100,00 % (0 hanzi) | 99,00 % (think_glued 1,00 %) |
| fuzz (120) | Passed / Clean (8 vectores) | 119/120 (99,05 %) | 120/120 (100,00 %) | 119/120 (99,05 %) |
| Todas | Post-think CoT leak | 0,00 % | 0,00 % | 0,00 % |
| EN + Code PPL | llama-perplexity (c=512) | 1,6720 ± 0,1072 | 1,6713 ± 0,1070 (Δ = −0,0007) | No disponible |

Benchmark de negocio tailandés (`suites/thai-erp-business-v1alpha1`, 40 casos, 8 categorías de contabilidad y ERP):

| Categoría (casos) | TH-INT4-Q4_K (Meta) | TH-UD-Q4_K_XL (Unsloth) | Script clean (ambos) |
|---|---|---|---|
| Quotation & Pricing | No disponible (tabla truncada en la información) | No disponible | No disponible |
| Total 40 casos | 70,0 % acc · 100,0 % clean | 82,5 % acc (33/40) · 100,0 % clean · 0,0 % glued | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K ocupa 15.686.273.440 bytes (14,61 GiB); el UD-Q4_K_XL ocupa 15.686.273.120 bytes (14,61 GiB). La VRAM necesaria será superior al tamaño del fichero por el contexto KV y buffers de llama.cpp; no se proporciona cifra exacta.
- GPU recomendadas: el autor reporta evaluaciones en RTX 5090. No se especifican A100, H100 ni otras GPUs.
- GPU de consumo: cabe en GPUs de consumo de gama alta con al menos ~16-20 GB de VRAM (por ejemplo, RTX 4090 con 24 GB o RTX 5090); no hay confirmación explícita para modelos concretos distintos de la RTX 5090.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el autor menciona `llama-perplexity` para evaluación. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor afirma que el parcheo no introduce sobrecoste de latencia en inferencia.
- Para visión/vídeo (`mmproj`) o decodificación especulativa (`dflash`) deben usarse los ficheros upstream de `meta-models/Muse-Glimmer-1.5-30B-GGUF` o `unsloth/Muse-Glimmer-1.5-30B-GGUF`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TH-GGUF (esta ficha) | 30B (no verificado) | No disponible | Apache-2.0 | GGUF Q4_K / UD-Q4_K_XL | Parcheado para limpieza de script tailandés |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B (no verificado) | No disponible | Apache-2.0 | GGUF | Upstream Meta; fugas de hanzi en tailandés (98,72 % clean en suite full) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B (no verificado) | No disponible | Apache-2.0 | GGUF UD-Q4_K_XL | Upstream Unsloth Dynamic v3.1; base del checkpoint TH-UD |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | No disponible | Apache-2.0 | No disponible | Modelo base original |

No se dispone de información sobre otros modelos comparables de la misma categoría (multimodales de 30B con soporte de tailandés) en la documentación proporcionada.

## Limitaciones y advertencias

- El parcheo solo modifica filas de `output.weight`; no corrige problemas de razonamiento, conocimiento o sesgos del modelo base.
- El autor reporta una tasa residual de 0,39 % de fragmentos pegados inglés-tailandés en la suite `full` (500 prompts); no llega a cero.
- En la suite `think` (100 prompts), el checkpoint UD-Q4_K_XL presenta un 1,00 % de `think_glued`, frente al 0 % del INT4-Q4_K.
- Las métricas son autoinformadas por el autor con su propio scorer y a `temp=0.0`; no hay validación independiente ni benchmarks estándar.
- La información sobre arquitectura, contexto, datos de entrenamiento y parámetros activos no está disponible; no se debe asumir nada sobre el modelo base más allá de lo indicado.
- Los ficheros no incluyen `mmproj` ni `dflash`; para visión o decodificación especulativa hay que combinar con los ficheros upstream.
- El recuento de parámetros (30B) no está verificado según la propia ficha de Hugging Face; no debe inferirse VRAM a partir de él.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base en `meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE`.
- Riesgo de alucinación: no se documenta; es una característica inherente a los LLM que el parcheo no aborda.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/centillex/Muse-Glimmer-1.5-30B-TH-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Base Unsloth GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Repositorio Wisp: https://github.com/centillex-labs/wisp
