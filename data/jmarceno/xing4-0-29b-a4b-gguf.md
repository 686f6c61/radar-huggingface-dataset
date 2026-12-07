# jmarceno/Xing4.0-29B-A4B-GGUF

## Resumen

Xing4.0-29B-A4B-GGUF es una cuantización dinámica de tipo GGUF del modelo Xing4.0-29B-A4B, publicado por el desarrollador jmarceno. El modelo original procede de China Telecom / TeleAI y se distribuye bajo licencia Apache-2.0. Se trata de un transformer con arquitectura MoE (mezcla de expertos) de 64 expertos, atención MLA (Multi-head Latent Attention) absorbida, conexiones mHC y un bloque MTP (Multi-Token Prediction). El modelo cuenta con 31.215.031.088 parámetros totales según los safetensors del modelo base, aunque la nomenclatura "29B-A4B" sugiere aproximadamente 4 mil millones de parámetros activos por token.

La relevancia de esta publicación no reside en el modelo en sí, sino en el artefacto: el autor original solo distribuye una cuantización IQ4_NL de 20,1 GB y no publica la imatrix (matriz de importancia) utilizada para generarla. Como una imatrix no se puede recuperar a partir de un GGUF cuantizado, jmarceno la regeneró desde el modelo BF16 original y construyó una cuantización más pequeña de 12,04 GiB a 3,31 BPW, publicando además la imatrix y la receta exacta de cuantización para que el proceso sea reproducible y reajustable.

El resultado es un artefacto un 36 % más pequeño que el original a cambio de un incremento del 19,9 % en perplejidad (13,7041 frente a 11,4322 en WikiText-2 raw). Requiere un fork específico de llama.cpp, ya que la arquitectura xing4_0 aún no está fusionada en el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (Multi-head Latent Attention), conexiones mHC, 64 expertos y bloque MTP |
| Parametros totales | 31.215.031.088 (modelo base) |
| Parametros activos | Aproximadamente 4B (según nomenclatura A4B; no confirmado en la información disponible) |
| Longitud de contexto | 131.072 tokens en la configuración recomendada; máximo nativo de 262.144 tokens |
| Tipos de cuantizacion | GGUF dinámico: IQ4_XS (4,50 bpw), IQ2_XXS (2,06 bpw), Q8_0 (8,5 bpw), Q6_K (6,56 bpw), IQ4_NL, BF16/F32 para tensores protegidos por el motor |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura xing4_0 combina atención MLA absorbida con una mezcla de 64 expertos y conexiones mHC, además de un bloque MTP para predicción multi-token. La atención MLA absorbida utiliza dimensiones K=576 y V=512, donde V es una vista de K. El modelo base se distribuye en BF16 con un tamaño aproximado de 62 GB. La model card de esta cuantización no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en los datos proporcionados.

La innovación técnica destacable de esta publicación es el proceso de cuantización reproducible. El autor generó una imatrix desde el modelo BF16 con 592 entradas, usando 820 chunks de 512 tokens (aproximadamente 420.000 tokens) sobre un corpus de calibración mixto en inglés, chino y código, compuesto por WikiText-2 raw, un árbol de código fuente y extractos de Wikipedia en chino (12,8 MB en total). La receta asigna más bits a la proyección down de los expertos (IQ4_XS) que a gate y up (IQ2_XXS), porque la salida de down alimenta el flujo residual sin atenuación. Los tensores de atención MLA, el FFN denso de los bloques 0-1 y los embeddings de tokens se mantienen en Q8_0, mientras que la capa de salida usa Q6_K.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento complejo con modo de pensamiento activable mediante el parámetro `enable_thinking` en la plantilla de chat.
- Generación de código, con una temperatura de muestreo recomendada de 0,8 para tareas de programación y agentes.
- Tareas generales y de razonamiento con muestreo recomendado de temperatura 1,0, top_p 0,95 y repetition_penalty 1,05.
- Soporte de plantilla Jinja para chat (`--jinja`), lo que permite integración con servidores compatibles con la API de OpenAI.
- Capacidad de predicción multi-token gracias al bloque MTP de la arquitectura.
- No se dispone de información sobre soporte de tool calling, function calling, visión, audio u otras capacidades especiales en la documentación proporcionada.

## Casos de uso

- Razonamiento y análisis en chino e inglés: el modelo puede procesar documentos largos y mantener coherencia en conversaciones multi-turno gracias a su ventana de contexto de hasta 131.072 tokens en la configuración recomendada, adecuada para análisis de contratos, informes técnicos o corpus extensos.
- Generación de código en producción: con temperatura 0,8 y plantilla Jinja, puede integrarse en pipelines de revisión de código o generación de tests, siempre que se despliegue con el fork de llama.cpp que soporta la arquitectura xing4_0.
- Asistente conversacional bilingüe: su soporte nativo de chino e inglés lo hace adecuado para atención al cliente en entornos que requieran ambos idiomas, con la ventaja de un artefacto de solo 12,04 GiB que cabe en hardware de gama media.
- Despliegue en hardware limitado: la cuantización de 3,31 BPW permite ejecutar un modelo MoE de 31B parámetros totales en configuraciones de 2× RTX 3060 (24 GB de VRAM combinada), algo inviable con el artefacto original de 20,1 GB en esas mismas GPUs.
- Investigación en cuantización: la publicación de la imatrix y la receta exacta permite a investigadores reproducir el proceso, experimentar con asignaciones de bits alternativas por familia de tensores y medir el impacto en perplejidad.
- Procesamiento de documentación técnica en chino: con contexto largo y calibración que incluye Wikipedia en chino, puede emplearse para resumir o extraer información de manuales y documentación técnica en ese idioma.
- Servicio de inferencia con llama-server: el autor reporta 52,9 t/s de generación a través de llama-server, lo que permite servir el modelo como API compatible con endpoints de OpenAI en entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

| Artefacto | Tamano | BPW | Perplejidad (WikiText-2 raw) |
|---|---:|---:|---:|
| IQ4_NL upstream | 20,1 GB | 4,57 | 11,4322 ± 0,509 |
| Esta cuantización | 12,04 GiB | 3,31 | 13,7041 ± 0,625 |

Mediciones de velocidad en 2× RTX 3060 (CUDA, todas las capas descargadas en GPU):

| Métrica | Valor |
|---|---|
| pp512 (prefill) | 1100,6 t/s |
| tg128 (generación) | 65,9 t/s |
| Generación vía llama-server | 52,9 t/s |
| Tiempo de preprocesado PPL por chunk de 512 tokens | 2,70 s (frente a 7,46 s del IQ4_NL upstream) |

El autor indica que la cuantización es aproximadamente 2,8 veces más rápida que el IQ4_NL upstream en el preprocesado de perplejidad. La perplejidad se midió sobre un corpus únicamente en inglés (WikiText-2 raw), lo que el propio autor señala como una limitación dado que el modelo está centrado en chino. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con KV cache en q8_0/q8_0 y 2× 12 GB, el autor reporta 5,2 GiB libres en la GPU de visualización con 65.536 tokens de contexto, 4,5 GiB libres con 131.072 tokens y 3,1 GiB libres con 262.144 tokens (aunque solo ~305 MiB libres en la segunda GPU, lo que resulta ajustado para prefills largos).
- GPU recomendadas: 2× RTX 3060 (12 GB cada una) es la configuración medida por el autor. No se dispone de datos para A100, H100 u otras GPU en la información proporcionada.
- Cabe en GPU de consumo: sí, en 2× RTX 3060 con todas las capas descargadas. No se dispone de datos sobre su viabilidad en una única GPU de consumo.
- Opciones de despliegue: llama.cpp mediante el fork jmarceno/llama.cpp-xing4 (rama `xing4_0-port`), que incluye dequantización en kernel de q8_0/q4_0 para KV en FlashAttention y soporte de fusión MoE de 64 expertos. El binario de shuxiaoqiong/llama.cpp (rama `xing4_0-port`) también carga el archivo, pero convierte todo el KV cache a f16 en cada paso de atención, lo que lo hace más lento. Soporte upstream pendiente del PR ggml-org/llama.cpp#29012.
- Latencia y throughput: pp512 de 1100,6 t/s y tg128 de 65,9 t/s en 2× RTX 3060; 52,9 t/s de generación vía llama-server.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad (WikiText-2 raw) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B (IQ4_NL upstream) | 31,2B totales | no disponible | 11,4322 ± 0,509 | Apache-2.0 | GGUF en Hugging Face |
| Xing4.0-29B-A4B (esta cuantización) | 31,2B totales | 131.072 (262.144 nativo) | 13,7041 ± 0,625 | Apache-2.0 | GGUF en Hugging Face |
| Otros modelos MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- La perplejidad se midió exclusivamente sobre WikiText-2 raw, un corpus en inglés, mientras que el modelo está centrado en chino; los resultados pueden no reflejar el rendimiento real en el idioma principal.
- La cuantización incrementa la perplejidad un 19,9 % respecto al IQ4_NL upstream (13,7041 frente a 11,4322), lo que puede degradar tareas sensibles a la precisión como razonamiento matemático o generación de código.
- La arquitectura xing4_0 no está fusionada en llama.cpp upstream; requiere un fork específico (jmarceno/llama.cpp-xing4, rama `xing4_0-port`), lo que limita la portabilidad y el soporte a largo plazo.
- El binario de shuxiaoqiong/llama.cpp carga el archivo pero convierte el KV cache completo a f16 en cada paso de atención, lo que reduce el rendimiento y aumenta el uso de memoria.
- El contexto máximo nativo de 262.144 tokens deja solo ~305 MiB libres en la segunda GPU de una configuración de 2× 12 GB, lo que resulta ajustado para prefills largos.
- Solo se declaran los idiomas chino e inglés; no hay información sobre calidad en castellano u otros idiomas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia más allá de Apache-2.0.
- La licencia Apache-2.0 permite uso comercial, pero el requisito de un fork no oficial de llama.cpp puede complicar el mantenimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmarceno/Xing4.0-29B-A4B-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Fork de llama.cpp recomendado: https://github.com/jmarceno/llama.cpp-xing4 (rama `xing4_0-port`)
- Fork alternativo: https://github.com/shuxiaoqiong/llama.cpp/tree/xing4_0-port
- PR de soporte upstream: https://github.com/ggml-org/llama.cpp/pull/29012
- PR de fusión MoE top-k: https://github.com/ggml-org/llama.cpp/pull/28432
