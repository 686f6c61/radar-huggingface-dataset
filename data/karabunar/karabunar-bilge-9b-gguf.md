# karabunar/karabunar-Bilge-9B-GGUF

## Resumen

karabunar-Bilge-9B-GGUF es una colección de cuantizaciones en formato GGUF del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM. El trabajo de conversión y cuantización lo ha realizado el usuario independiente karabunar mediante `llama.cpp`, y no constituye una publicación oficial de TÜBİTAK. El modelo cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y está orientado a generación de texto en turco e inglés.

El modelo base es un modelo de tipo "base", es decir, entrenado para completar texto y no ajustado para conversación (no es un modelo chat). La relevancia de esta publicación radica en que permite ejecutar un modelo de 9B parámetros en hardware de consumo mediante cuantizaciones Q4_K_M y Q5_K_M, con tamaños de 5,15 GiB y 6,00 GiB respectivamente, manteniendo compatibilidad con el ecosistema llama.cpp y servidores compatibles con la API de OpenAI.

La ficha se centra en los datos disponibles de la model card y de los metadatos del Hub; no se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni evaluación de calidad de las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3` en los tags, sin confirmación en la model card) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (sin imatrix) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | other / see-license-file (archivo LICENSE en el repo; términos adicionales en NOTICE y TRADEMARK.md) |
| Formato de pesos | GGUF (origen: safetensors BF16) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base BILGEM-AI/Bilge-9B-base. Los tags del repositorio incluyen `qwen3`, lo que sugiere una arquitectura basada en Qwen3, pero la model card no lo confirma explícitamente. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización sí está documentado: los pesos originales en safetensors BF16 se convirtieron con `convert_hf_to_gguf.py --outtype bf16` y posteriormente se cuantizaron con `llama-quantize` usando el commit `a48159c` de llama.cpp. Se ofrecen dos métodos: Q4_K_M, orientado a velocidad y bajo consumo de VRAM, y Q5_K_M, orientado a mayor fidelidad. No se utilizó imatrix. El modelo es de tipo base, por lo que está pensado para completar texto y no para mantener conversaciones.

## Capacidades

- Generación de texto por completado (modelo base, no chat).
- Soporte bilingüe: turco e inglés.
- Ejecución local mediante llama.cpp y servidores compatibles con la API de OpenAI (`/v1/completions`).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de etiquetas think.

## Casos de uso

- Completado de texto en turco e inglés: el modelo está diseñado para tareas de continuación de texto; por ejemplo, generar borradores o completar frases a partir de un prompt en turco o inglés usando `llama-completion`.
- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M (5,15 GiB) y Q5_K_M (6,00 GiB), puede ejecutarse en GPUs con 8-12 GB de VRAM para prototipos y experimentos.
- Servidor compatible con OpenAI para integración en aplicaciones existentes: mediante `llama-server` se expone un endpoint `/v1/completions` que permite conectar el modelo a clientes que ya hablan el protocolo de OpenAI.
- Investigación y evaluación de modelos en turco: al ser un modelo base bilingüe, resulta adecuado para estudiar el comportamiento de modelos de 9B en turco y comparar cuantizaciones.
- Generación de texto en entornos con recursos limitados: la cuantización Q4_K_M prioriza velocidad y bajo consumo de VRAM, útil para pruebas de rendimiento y despliegues con restricciones de memoria.
- Benchmarking de infraestructura de inferencia: la model card incluye mediciones con `llama-bench`, por lo que el modelo sirve como referencia para medir throughput en distintos equipos.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad (no de calidad) realizadas con `llama-bench -ngl 99 -p 512 -n 128 -r 3`:

| Modelo | Tamano (GiB) | pp (token/s) | tg (token/s) |
|---|---:|---:|---:|
| karabunar-Bilge-9B-Q4_K_M.gguf | 5,15 | 2575,3 ± 8,4 | 67,3 ± 0,1 |
| karabunar-Bilge-9B-Q5_K_M.gguf | 6,00 | 2442,6 ± 4,4 | 59,5 ± 0,1 |

`pp` corresponde al procesamiento del prompt y `tg` a la generación de tokens. La propia model card advierte de que esta tabla mide solo velocidad y que la pérdida de calidad no fue evaluada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,15 GiB para Q4_K_M y 6,00 GiB para Q5_K_M, según el tamaño de los archivos GGUF.
- GPU recomendadas: no se especifican en la model card; por tamaño, caben en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q4_K_M y Q5_K_M en GPUs de 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), y cualquier runtime compatible con GGUF; el repo está marcado como `endpoints_compatible`.
- Latencia y throughput estimados: según la model card, 2575,3 token/s de procesamiento de prompt y 67,3 token/s de generación para Q4_K_M; 2442,6 token/s de prompt y 59,5 token/s de generación para Q5_K_M, medidos con `llama-bench -ngl 99 -p 512 -n 128 -r 3`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo base ni de comparativas publicadas en la información proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~9B en GGUF, aunque sin datos de calidad verificados:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| karabunar-Bilge-9B-GGUF | ~9B | no disponible | other (see-license-file) | GGUF | Cuantización no oficial de Bilge-9B-base; turco/inglés |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | other (see-license-file) | safetensors BF16 | Modelo base original de TÜBİTAK BİLGEM |
| Alternativas de ~9B en GGUF | no disponible | no disponible | variable | GGUF | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para conversación ni instrucciones; usarlo como chat produce resultados deficientes.
- La cuantización puede degradar la calidad respecto al modelo original en BF16; la model card indica que la pérdida de calidad no fue evaluada.
- No es una publicación oficial de TÜBİTAK BİLGEM y no ha sido respaldada ni probada por TÜBİTAK; es un trabajo independiente.
- La licencia es "other" con archivo LICENSE propio, además de NOTICE y TRADEMARK.md; es necesario revisar los términos antes de cualquier uso comercial.
- Solo se documentan turco e inglés; el rendimiento en otros idiomas no está verificado.
- No se dispone de información sobre sesgos, riesgo de alucinación ni evaluación de seguridad.
- No se documenta la longitud de contexto real del modelo; el ejemplo de uso emplea 8192 tokens, pero no se confirma como máximo.
- Los datos de rendimiento de la model card miden solo velocidad, no calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karabunar/karabunar-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia de Bilge: https://bilge.gov.tr/license
