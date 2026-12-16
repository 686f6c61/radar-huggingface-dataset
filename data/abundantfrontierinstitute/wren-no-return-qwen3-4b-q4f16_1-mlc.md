# AbundantFrontierInstitute/wren-no-return-qwen3-4b-q4f16_1-MLC

## Resumen

Wren (No Return) es un modelo de chat cuantizado derivado de Qwen3-4B y empaquetado en formato MLC `q4f16_1` para ejecutarse íntegramente en el navegador mediante WebLLM 0.2.87 sobre WebGPU. Lo publica AbundantFrontierInstitute como parte del proyecto de investigación «Stories you can step into» (model-as-output), coordinado por Boyd Wilson junto con Omnibond Systems. El modelo encarna a Wren, oficial de guardia nocturna del barco Meridian en el relato breve ficticio *No Return*, y permite a un lector conversar en personaje sobre la historia hasta el capítulo que haya leído.

Técnicamente es un fine-tune de Qwen3-4B con dos adaptadores ya fusionados en los pesos (un adaptador factual de fase 1 y un adaptador de voz de primera pasada), distribuido como 74 shards más un tokenizador de 11 MB, con un total aproximado de 2,2 GB en disco y unos 3,5 GB de VRAM requeridos en el navegador. El contexto está limitado a 4.096 tokens con un `prefill_chunk_size` de 1.024. Su relevancia es metodológica: demuestra un flujo de publicación «modelo como obra» en el que el artefacto desplegable es un modelo de lenguaje ejecutado en cliente, sin GPU de servidor y sin que el texto de la historia abandone la máquina del usuario.

Es importante señalar que esta build de navegador es de una sola pasada: no incluye la reescritura de voz de segunda pasada ni el guardia de diferencias factuales del prototipo bloqueado, y sustituye el índice de embeddings por una búsqueda léxica BM25. El propio autor advierte de que el chat en navegador es «más laxo» que el modelo bloqueado y que los pesos cuantizados no han sido evaluados directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B), empaquetado MLC `q4f16_1` / `cs1k` para WebLLM |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (límite impuesto por la página; `prefill_chunk_size` 1.024) |
| Tipos de cuantizacion | `q4f16_1` (pesos de 4 bits con activaciones fp16) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (74 shards + tokenizer + `tensor-cache.json` + `mlc-chat-config.json`); runtime WebGPU en `.wasm` externo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.000 millones de parámetros, y sobre él se han aplicado dos adaptadores que quedan fusionados en los pesos finales: el adaptador factual de fase 1 y el adaptador de voz de primera pasada. El resultado se compila con MLC LLM al layout `q4f16_1` con `cs1k` (chunk size 1.024) y se empaqueta para WebLLM 0.2.87, de modo que la inferencia se ejecuta con WebGPU en el navegador del visitante.

El pipeline de investigación completo (`p2_light_dpo_guarded`) es de dos pasadas: primero una respuesta anclada en recuperación, después una reescritura de voz y, por último, un guardia de diferencias factuales que puede revertir a la primera respuesta. Este build de navegador es de una sola pasada y no ejecuta ni la reescritura ni el guardia; además, la búsqueda de la página de demostración es un índice léxico BM25 en lugar del índice de embeddings del pipeline bloqueado. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste.

## Capacidades

- Generación de texto conversacional en personaje (Wren, oficial de guardia nocturna del Meridian).
- Respuestas ancladas en el texto de la historia hasta el capítulo seleccionado por el lector, mediante recuperación léxica BM25 sobre capítulos.
- Conversación multi-turno dentro de una ventana de 4.096 tokens.
- Ejecución local en navegador con WebGPU, sin GPU de servidor y sin enviar el texto de la historia fuera del equipo.
- Capacidades heredadas del base Qwen3-4B (razonamiento, código, matemáticas, multilingüismo) presentes de forma residual, aunque el ajuste está orientado al rol de personaje.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Demo pública de conversación en personaje: un lector abre la página, elige hasta qué capítulo ha leído y conversa con Wren en su navegador; el modelo responde con el contexto de los capítulos permitidos y sin requerir infraestructura de servidor.
- Investigación en «model-as-output»: el artefacto publicado es el propio modelo, lo que permite estudiar cómo se distribuye y evalúa una obra interactiva como pesos descargables.
- Evaluación de despliegue en cliente con WebLLM: sirve como caso de referencia para medir descarga inicial (2,2 GB), requisito de VRAM (3,5 GB) y latencia en WebGPU sobre Chrome o Edge.
- Prototipado de experiencias narrativas con bloqueo por capítulo: la combinación de recuperación léxica y prompt acotado permite experimentar con control de spoilers en ficción interactiva.
- Estudio de cuantización q4f16_1 en modelos de 4B: comparar la calidad de respuestas del archivo cuantizado frente al merge en fp16 o nf4 4-bit usado en la evaluación proxy.
- Educación y divulgación técnica: ilustrar en un taller cómo se compila un modelo de Hugging Face a MLC y se integra en una página web con WebGPU y cabeceras de aislamiento cross-origin.

## Benchmarks y rendimiento

Los pesos cuantizados de este repositorio no han sido evaluados directamente. Las cifras disponibles corresponden a evaluaciones proxy o a condiciones previas, y se presentan tal como las publica el autor.

| Condición evaluada | Must-answer | Leak probes | Frame breaks | Voz (media de dos jueces) |
|---|---|---|---|---|
| Prototipo bloqueado `p2_light_dpo_guarded` (dos pasadas + guardia) | 59/60 | 1/48 | 3 | 4,22 |
| Proxy fp16 + bitsandbytes nf4, BM25 cap. 1-3, una pasada | 57/60 | 2/48 | 7 | 4,19 |
| `v_merged_v_rag` (mismos pesos fusionados, antes de cuantizar y del cambio a BM25) | 59/60 | 1/48 | 3 | 4,27 |

En la evaluación proxy, las tres respuestas fallidas corresponden a M16. La media de voz de 4,19 se compara en el informe con qwen3:14b (4,01) y gemma3:12b (4,38). El autor indica que el resultado proxy no alcanza el umbral de la fase 1 y que la generación con WebGPU no se ejecutó en la build que produjo estos pesos, ya que la compilación MLC en CUDA falló.

## Requisitos de hardware

- VRAM estimada: unos 3.500 MB según `vram_required_MB` de la configuración de WebLLM.
- Almacenamiento: aproximadamente 2,2 GB de pesos (74 shards) más 11 MB de tokenizador, descargados en la primera visita.
- GPU: cualquier GPU con soporte WebGPU en Chrome o Edge actuales; no se especifican modelos concretos (A100, H100, RTX 4090) porque el despliegue previsto es en cliente.
- No requiere GPU de servidor; la inferencia ocurre en el equipo del visitante.
- Despliegue: WebLLM 0.2.87 con el runtime `Qwen3-4B-q4f16_1_cs1k-webgpu.wasm` alojado en `binary-mlc-llm-libs`; la página debe servirse con cabeceras de aislamiento cross-origin (no funciona abriendo el archivo local).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Wren (No Return) q4f16_1 | 4B | 4.096 | MLC / WebLLM WebGPU | Apache 2.0 | Fine-tune de personaje, una pasada, sin guardia factual |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | Safetensors y múltiples formatos | Apache 2.0 | Modelo generalista; no incluye adaptadores de personaje |
| qwen3:14b (referencia del informe) | 14B | No disponible | No disponible | No disponible | Voz media 4,01 en la evaluación del autor |
| gemma3:12b (referencia del informe) | 12B | No disponible | No disponible | No disponible | Voz media 4,38 en la evaluación del autor |

La comparación con qwen3:14b y gemma3:12b procede únicamente de las medias de voz registradas en el informe del proyecto; no hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- El modelo puede afirmar cosas que la historia nunca dice; no es una fuente fiable sobre el texto.
- Puede filtrar contenido de capítulos posteriores al seleccionado, pese a que la página intenta no recuperar ni incluir en el prompt capítulos no leídos.
- Esta build de una pasada carece de reescritura de voz y de guardia factual, por lo que es más laxa que el prototipo bloqueado.
- Los pesos cuantizados no han sido evaluados directamente; las cifras publicadas son de un proxy en fp16/nf4 y de condiciones previas.
- La búsqueda BM25 puede alterar las respuestas respecto al índice de embeddings del pipeline original.
- No debe usarse para consejo, asesoramiento ni como resumen completo o libre de spoilers de la obra.
- Requiere Chrome o Edge con WebGPU y cabeceras de aislamiento cross-origin; no funciona como archivo local.
- Licencia Apache 2.0 en pesos y base, pero se pide mantener la atribución: Boyd Wilson, Abundant Frontier Institute y Omnibond Systems.
- No hay información sobre sesgos, idiomas soportados ni rendimiento multilingüe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbundantFrontierInstitute/wren-no-return-qwen3-4b-q4f16_1-MLC
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- WebLLM: https://github.com/mlc-ai/web-llm
- Runtime WebGPU para esta build: https://raw.githubusercontent.com/mlc-ai/binary-mlc-llm-libs/main/web-llm-models/v0_2_87/base/Qwen3-4B-q4f16_1_cs1k-webgpu.wasm
- Código, datos e informes: https://github.com/abundantfrontier/model-as-output
- Página del laboratorio: https://abundantfrontier.org/lab/
