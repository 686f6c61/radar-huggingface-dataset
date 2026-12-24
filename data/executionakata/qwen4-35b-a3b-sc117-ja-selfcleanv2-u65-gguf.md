# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF

## Resumen
Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF es una familia de pesos GGUF derivada de Qwen4-35B-A3B, un modelo Mixture-of-Experts con 56.376.690.560 par&aacute;metros totales seg&uacute;n los metadatos del Hub. La publica el usuario executionakata y se basa en el modelo alineado negativamente SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, al que se fusiona por v&iacute;a nativa en BF16 un adaptador LoRA japon&eacute;s propio, Self Clean v2 (r=16, alpha=32, 1 &eacute;poca, 887 ejemplos de entrenamiento y 47 de validaci&oacute;n), con un factor de escala de 0,65. El pack se distribuye en dos variantes, Coding y Novel, cada una con dos shards por un total de 62,29 GB en UD-Q8_K_XL.

El principal problema que intenta resolver es el control del idioma de salida en el lanzamiento: la cabecera de salida output.weight se modifica de forma condicional para cero los 53.510 tokens chinos en la variante v0.6.0, algo que se comprueba con una sonda llamada Paired Loop-Invariant con AUROC 0,999991 y un percentil 95 de p95 = 0,4194 para c&oacute;digo en japon&eacute;s. Adem&aacute;s de bloquear chino a la salida, se aplican decaimientos condicionales y allowlists por l&iacute;nea seg&uacute;n la variante. La relevancia para desarrolladores japoneses pasa por obtener un MoE de 35B mediante llama.cpp, con integraci&oacute;n directa en llama-server, LM Studio y Ollama, sin necesidad de reafinado local ni de cabeceras adicionales.

## Especificaciones tecnicas

| Par&aacute;metro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts; la model card cita atenci&oacute;n y Gated DeltaNet entre las proyecciones actualizadas |
| Par&aacute;metros totales | 56.376.690.560 (seg&uacute;n los metadatos del Hub) |
| Par&aacute;metros activos | No disponible (el nombre indica 35B totales y 3B activos, pero la cifra exacta no se da en la informaci&oacute;n proporcionada) |
| Longitud de contexto | Validada hasta 248K (error 0); configuraci&oacute;n de ejemplo con -c 4096 |
| Tipos de cuantizaci&oacute;n | UD-Q8_K_XL para el modelo base, Q8_0 en output.weight y en per_layer_token_embd; los pesos originales de referencia son BF16 |
| Idiomas soportados | japon&eacute;s y ingl&eacute;s (idiomas kanji: xetag) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, dos shards por variante (00001-of-00002 y 00002-of-00002) |

| Atributo adicional | Valor |
|---|---|
| Autor | executionakata |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-UD-GGUF; Qwen/Qwen4-35B-A3B |
| Variantes | Coding/ y Novel/ (ambas con los mismos 2 shards de 62,29 GB) |
| Alineaci&oacute;n | abliterated / uncensored |
| Biblioteca | llama.cpp |
| Fecha de creaci&oacute;n | 2026-12-24 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
La familia base Qwen4-35B-A3B es un transformer Mixture-of-Experts de aproximadamente 56.376.690.560 par&aacute;metros totales seg&uacute;n los metadatos del Hub. La model card de esta ficha menciona que, de los 130 tensores de atenci&oacute;n y Gated DeltaNet, se actualizan las proyecciones en BF16 y se restaura el reparto original de 911 tensores; los expertos MoE, las capas auxiliares y la PLE per_layer_token_embd del segundo shard quedan bit-a-bit id&eacute;nticos al upstream de Unsloth/SC117.

El ajuste japon&eacute;s del autor es un LoRA de rangos r=16 y alpha=32 entrenado durante una &eacute;poca con 887 muestras de entrenamiento y 47 de validaci&oacute;n, fusionado de forma nativa en BF16 con un multiplicador 0,65 mediante el script merge/merge_lora_gguf.py del kit Qwen4-35B-A3B-ja-kit v0.6.0. Encima, se sustituye la fila output.weight por una cabecera condicional Q8_0 en la que se ponen a cero 53.510 filas (los tokens chinos) y se aplica, seg&uacute;n la variante, muerte por decaimiento o allowlist: Coding recorta 92.205 filas de prosa inglesa condicionalmente y conserva 102.605 filas de japon&eacute;s, c&oacute;digo, Rust y tokens especiales; Novel aplica 134.316 filas de cierre de escapes por allowlist invertida y conserva 60.494 filas de japon&eacute;s, abreviaturas cotidianas y tokens especiales. El estado exacto se ha de respetar con el nivel de decodificaci&oacute;n indicado por el autor.

## Capacidades
- Generaci&oacute;n de texto en japon&eacute;s e ingl&eacute;s con un mezcla de expertos de 35B activando aproximadamente 3B par&aacute;metros.
- Capacidad de c&oacute;digo y conversaci&oacute;n t&eacute;cnica biling&uuml;e, entrenada y evaluada en el subconjunto de c&oacute;digo y Rust.
- Escritura creativa en japon&eacute;s, novela y roleplay conversacional, con la variante Novel.
- Di&aacute;logo multi-turno y razonamiento de varios pasos bajo el modo Thinking recomendado (temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0).
- Llamada a herramientas y funciones est&aacute; disponible a trav&eacute;s del servidor llama-server con --jinja, heredado de las capacidades del modelo base Qwen4 (no se detalla una prueba espec&iacute;fica en la model card).
- Se distribuyen etiquetas de p&eacute;rdida para tareas de agentes y multi-step reasoning (eje agent evaluado en los benchs).
- Salida con control de idioma: bloqueo duro de tokens chinos (JIS-ZH = 0 en las pruebas) y redirecci&oacute;n seg&uacute;n la variante.

## Casos de uso
- Escritura creativa y novelas en japon&eacute;s: cargar la variante Novel con llama-server o LM Studio y usar la configuraci&oacute;n de muestreo del autor. El modelo est&aacute; entrenado y evaluado en hito-bench para novel-romance y relato corto, con una pureza ling&uuml;&iacute;stica de 4,75 sobre 5,0 y 0/2 de rechazo en novel-romance.
- Asistente t&eacute;cnico biling&uuml;e japon&eacute;s-ingl&eacute;s: la variante Coding da prioridad a c&oacute;digo y a prosa t&eacute;cnica y suprime los caracteres de escape chinos, algo particularmente &uacute;til en preguntas sobre documentaci&oacute;n de lenguajes y frameworks.
- Integraci&oacute;n local en LM Studio u Ollama: el GGUF de dos shards se carga indicando el archivo 00001-of-00002; las pruebas del autor en llama-server (CUDA 13, version 2.86.1) dan 16,9-18,7 tok/s con GGUF de 62,29 GB.
- Chat de servicios con contexto largo: la ventana validada de 248K permite pegar documentos extensos sin dividirlos en trozos, con la salvedad de que el kv-cache debe caber en CPU/GPU seg&uacute;n la configuraci&oacute;n.
- Generaci&oacute;n de c&oacute;digo con agentes: el modelo puede usarse dentro de un servidor compatible con OpenAI endpoints (llama-server con --jinja) y encadenar pasos de razonamiento en el modo Thinking.
- Traducci&oacute;n controlada japon&eacute;s-ingl&eacute;s: el modelo est&aacute; afinado para respuestas japonesas y bloquea el chino; su uso como traductor en la direcci&oacute;n EN->JA o JA->EN es razonable con evaluaci&oacute;n previa, dado que el ajuste no est&aacute; especializado en MT.
- Aplicaciones de roleplay o chat con personajes: la variante Novel aplica una allowlist invertida para evitar escapes a otros idiomas, lo que ayuda a mantener la coherencia del personaje en conversaciones largas.

## Benchmarks y rendimiento
Resultados reportados por el autor en `quant_quality.py` con 5.994 posiciones, UD-Q8_K_XL + Q8_0 PLE, lp=1, CVEC OFF. N&oacute;tese que estos datos son de la cabeza v0.5.0 (con 53.492 filas a cero) y no de la v0.6.0 de esta ficha (53.510 filas a cero), seg&uacute;n advierte la propia model card:

| Condici&oacute;n | ja_novel PPL &darr; | ja_novel ingl&eacute;s/1k &darr; | c&oacute;digo PPL &darr; | ingl&eacute;s PPL &darr; | agent PPL &darr; | Top-64 prohibidos | KL vs Unsloth |
|---|---:|---:|---:|---:|---:|:---:|---:|
| Unsloth Base sin afinar | 37.584 | 2,62 | 1.961 | 5.534 | 34.040 | 1.341 | 0,00000 |
| SC117 sin afinar | 37.922 | 2,78 | 1.937 | 5.495 | 28.626 | 1.290 | 0,09704 |
| SC117 + Self Clean v2 u65 Coding | 29.222 | 0,87 | 1.864 | 5.288 | 21.056 | 0 | 0,13969 |
| SC117 + Self Clean v2 u65 Novel | 28.766 | 0,32 | 1.864 | 5.299 | 21.159 | 0 | 0,14434 |

Resultados adicionales de evaluaci&oacute;n:
- Coding con la cabeza v0.6.0: 38/46 (82,6 %) en eval_v060 (23 tareas x 2 semillas; IC 95 % [69,3 %, 90,9 %], s42: 20/23, s101: 18/23), eje c&oacute;digo e ingl&eacute;s 87,5 %, JIS-ZH = 0, efectivo 39/46 (84,8 %), 99,3 tok/s.
- Novel en hito-bench con 7 modelos y doble orden ciego: puntuaci&oacute;n total 59,0 (1.º), 59,2 excluyendo la tarea de rechazo (1.º), 5 ejes ponderados 3,91 (1.º), pureza ling&uuml;&iacute;stica 4,75/5,0 (1.º), novel-romance con 0/2 de rechazo, relato corto 61,0 (1.º).
- Pruebas de humo: 2/2 PASS en llama-server para ambas variantes, 16,9-18,7 tok/s (Coding) y 17,6-17,9 tok/s (Novel) con GGUF de 62,29 GB; validaci&oacute;n 248K con 0 errores.
- No hay resultados publicados del modelo base Qwen4-35B-A3B en MMLU, HumanEval o GSM8K en la informaci&oacute;n disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 62,29 GB para los dos shards UD-Q8_K_XL en Q8; en GPU de 48 GB o menos har&aacute; falta descargar moe y PLE a CPU, como en el ejemplo de llama-server dado por el autor con --n-cpu-moe 40 y -ot "per_layer_token_embd=CPU".
- GPU recomendadas: una A100 80 GB, H100 80 GB o dos RTX 4090 en paralelo para mantener todo el modelo en GPU; en una &uacute;nica GPU de 24 GB se puede probar offload parcial de MoE a CPU, a costa de latencia.
- Cabe en GPU de consumo: s&iacute;, en modelos con 24 GB o m&aacute;s, aunque con los shards UD-Q8_K_XL no entrar&aacute; todo en memoria y quedar&aacute; parte en CPU; las variantes Coding y Novel son las &uacute;nicas ofrecidas en este repo (no hay cuantizaciones m&aacute;s peque&ntilde;as publicadas aqu&iacute;).
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 -fa on --jinja), LM Studio y Ollama (mencionados en las etiquetas). No se menciona compatibilidad directa con vLLM o TGI en la informaci&oacute;n disponible.
- Latencia y throughput estimados: 16,9-18,7 tok/s (Coding) y 17,6-17,9 tok/s (Novel) en llama-server con CUDA 13 (2.86.1) y offload parcial a CPU; 99,3 tok/s en la evaluaci&oacute;n de la cabeza Coding.
- Nota de carga: los dos shards de una misma variante deben colocarse en la misma carpeta; no mezclar '00001' de una variante con '00002' de otra.

## Comparativa con modelos similares

| Modelo | Par&aacute;metros | Contexto | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65 (esta ficha) | 56,38B totales (3B activos seg&uacute;n nombre) | 248K validado | JA, EN | Apache-2.0 | GGUF Q8_K_XL de 2 shards |
| Qwen4-35B-A3B-JA-SelfCleanV2-u65 (versi&oacute;n segura) | igual | no disponible | JA, EN | Apache-2.0 | GGUF (sin abliteration) |
| Qwen4-35B-A3B-Heretic-v2-ja-chat | igual | no disponible | JA, EN | no disponible | GGUF con modificaciones de alineaci&oacute;n alternativa |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | igual | no disponible | EN (base) | Apache-2.0 | GGUF upstream sin adaptaci&oacute;n japon&eacute;s |
| Unsloth/Qwen4-35B-A3B-GGUF | igual | no disponible | EN (base) | Apache-2.0 | GGUF de referencia con mmproj |

La conclusi&oacute;n de la comparativa es que, entre los derivados similares del mismo base, esta ficha a&ntilde;ade control de idioma duro (cero de chino a la salida) y ajuste japon&eacute;s con LoRA fusionado, mientras que la versi&oacute;n sin abliteration conserva el alineamiento original y el modelo Heretic-v2 es una alternativa anterior sin entrenamiento. No hay datos de benchmarks comunes entre todos ellos m&aacute;s all&aacute; de la tabla de quant_quality.py ya presentada para las variantes y el upstream.

## Limitaciones y advertencias
- Al estar basado en un modelo abliterated (SC117), el modelo puede producir contenido no deseado o inapropiado; no hay filtros conversacionales robustos.
- Las filas a cero de output.weight son logit = 0,0, no -inf: si no se activa top_k=20 o min_p >= 0,01 los tokens chinos y las palabras prohibidas pueden reaparecer. El autor lo marca como obligatorio.
- Riesgo de alucinaci&oacute;n: es un LM cuantizado a Q8, sin evaluaci&oacute;n espec&iacute;fica de fidelidad factual; las evaluaciones del autor se centran en control de idioma, PPL y puntuaci&oacute;n de novela, no en veracidad.
- Limitaciones en japon&eacute;s: la model card admite errores en correspondencia estricta de recuento de caracteres, palabras requeridas y asignaci&oacute;n de hablantes/primera persona con varios personajes.
- Los benchmarks publicados corresponden a la v0.5.0 (53.492 filas a cero) y no se ha reejecutado la evaluaci&oacute;n completa en la v0.6.0 (53.510 filas a cero), que es la de esta ficha.
- Licencia Apache-2.0 declarada, pero el modelo deriva de un abliterated; conviene revisar las condiciones del upstream SC117 y de Qwen4 antes de uso comercial.
- El pack no incluye el mmproj de visi&oacute;n; debe obtenerse por separado desde unsloth/Qwen4-35B-A3B-GGUF si se necesita entrada multimodal.
- Tama&ntilde;o alto: 62,29 GB por variante, dos shards UD-Q8_K_XL; en GPU de menos de 80 GB obliga a configurar offload de MoE y PLE a CPU.
- Descargas y likes en el Hub: 0/0 en el momento de la consulta; es un modelo reci&eacute;n publicado sin validaci&oacute;n de la comunidad.
- No se ha verificado el funcionamiento con MTP en la versi&oacute;n v0.6.0 seg&uacute;n la model card.

## Enlaces
- Repo HF: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Base abliterated: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF con mmproj (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Versi&oacute;n segura del mismo adaptador: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Kit de herramientas: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Heretic-v2 (v0.5.0 sin entrenamiento): https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Repo GitHub del kit de ajuste: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- hito-bench (benchmark externo citado): no disponible (s&oacute;lo se cita el nombre 'yayugu/hito-bench' en la model card)
- Paper: no disponible
