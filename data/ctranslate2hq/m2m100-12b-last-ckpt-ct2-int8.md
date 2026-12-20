# CTranslate2HQ/m2m100-12B-last-ckpt-ct2-int8

## Resumen

M2M100 12B (last checkpoint) en formato CTranslate2 es una conversión cuantizada a int8 del modelo multilingüe de traducción `facebook/m2m100-12B-last-ckpt`, publicada por el perfil CTranslate2HQ. El modelo original es un transformer encoder-decoder de 12.000 millones de parámetros entrenado por Meta AI para traducción automática directa entre 100 idiomas, sin necesidad de pasar por el inglés como idioma pivote.

Esta versión aplica cuantización int8 mediante las herramientas de CTranslate2 (versión 4.9.4) y se distribuye exclusivamente en el formato propio de esa librería, con un tamaño de repositorio de 11,8 GB. El interés práctico reside en que reduce de forma sustancial los requisitos de memoria respecto al checkpoint original en fp32 y permite ejecutar inferencia en CPU con un rendimiento razonable, manteniendo una calidad medida de BLEU 24,45 y chrF 53,21 en FLORES-200 devtest (en-uk, primeras 400 frases, decodificación greedy).

La licencia MIT del modelo base se mantiene en la conversión. El repositorio no registra descargas ni valoraciones en el momento de la consulta, por lo que se trata de una conversión reciente y poco difundida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) |
| Parámetros totales | 12.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 |
| Idiomas soportados | multilingüe (modelo base M2M100, 100 idiomas) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (binario propio de la librería); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `facebook/m2m100-12B-last-ckpt` es un transformer encoder-decoder de tipo seq2seq diseñado para traducción multilingüe directa. La arquitectura M2M100 emplea un vocabulario compartido entre idiomas y un mecanismo de identificación del idioma destino mediante tokens de prefijo (por ejemplo, `__uk__` para ucraniano), lo que permite traducir entre cualquier par de los idiomas cubiertos sin recurrir a una traducción intermedia al inglés.

La conversión a CTranslate2 no modifica la arquitectura: se limita a aplicar cuantización int8 a los pesos y a empaquetarlos en el formato de la librería. El proceso se documenta con el comando `ct2-transformers-converter` con `--quantization int8` y se realizó con CTranslate2 4.9.4 y transformers 5.10.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO, ya que la model card de esta conversión remite a la del modelo base.

## Capacidades

- Traducción automática multilingüe directa entre pares de idiomas del conjunto cubierto por M2M100 (100 idiomas).
- Control explícito del idioma destino mediante tokens de prefijo (`__xx__`), lo que permite fijar la dirección de traducción en cada petición.
- Traducción por lotes (`translate_batch`) con parámetros de decodificación configurables: `beam_size`, `max_decoding_length`.
- Inferencia en CPU o GPU mediante selección automática de dispositivo (`device="auto"`, `compute_type="auto"`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos entre idiomas en un paso de build, ejecutándose en CPU gracias a la cuantización int8 y a la integración con CTranslate2.
- Localización de contenido web a gran escala: el soporte de traducción por lotes (`translate_batch`) permite procesar miles de segmentos en una sola pasada, fijando el idioma destino con tokens de prefijo por cada lote.
- Traducción de atención al cliente en tiempo real: la inferencia en CPU con CTranslate2 reduce la latencia y el coste de infraestructura frente a despliegues en GPU, adecuado para volúmenes moderados de mensajes multi-turno.
- Traducción de artículos académicos o informes entre idiomas minoritarios: M2M100 cubre 100 idiomas y evita el pivote por inglés, lo que es relevante para pares poco habituales.
- Generación de subtítulos y transcripciones multilingües: integrable en un pipeline posterior a un sistema ASR para traducir segmentos con `max_decoding_length` acotado.
- Servicio de traducción on-premise: al ejecutarse en CPU con CTranslate2, puede desplegarse en entornos sin GPU, útil en organizaciones con requisitos de soberanía de datos.
- Evaluación comparativa de calidad de traducción: el modelo sirve como referencia de 12B parámetros para medir BLEU y chrF en conjuntos como FLORES-200.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| FLORES-200 devtest, en-uk | Primeras 400 frases, decodificación greedy, CPU (auto) | BLEU 24,45 |
| FLORES-200 devtest, en-uk | Primeras 400 frases, decodificación greedy, CPU (auto) | chrF 53,21 |

No se han publicado en la información disponible resultados de otros benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,8 GB en int8; en GPU se requiere aproximadamente esa cifra de memoria más overhead de activaciones y KV cache, por lo que se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para ejecución en GPU; también es viable en GPU de 16 GB con lotes pequeños.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y en tarjetas de 16 GB con `beam_size` reducido; en tarjetas de 8-12 GB no cabe el modelo completo en int8.
- Opciones de despliegue: CTranslate2 (librería nativa del formato), con soporte de inferencia en CPU y GPU; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no consumen el formato CTranslate2.
- Latencia y throughput: no se han publicado cifras específicas; la evaluación reportada se ejecutó en CPU con `device="auto"` y `compute_type="auto"`, sin detallar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CTranslate2HQ/m2m100-12B-last-ckpt-ct2-int8 | 12B | no disponible | multilingüe (100 idiomas, base M2M100) | MIT | CTranslate2 int8 |
| facebook/m2m100-12B-last-ckpt | 12B | no disponible | multilingüe (100 idiomas) | MIT | PyTorch/safetensors |
| facebook/nllb-200-distilled-600M | 600M | no disponible | 200 idiomas | CC-BY-NC-4.0 | PyTorch/safetensors |
| facebook/m2m100_418M | 418M | no disponible | 100 idiomas | MIT | PyTorch/safetensors |

La comparación con NLLB-200 distilled 600M y m2m100_418M se basa en datos generales de esos modelos, no en benchmarks publicados en la información disponible de esta ficha. La principal diferencia de esta conversión frente al checkpoint original es el formato (CTranslate2 int8) y el menor requisito de memoria; frente a alternativas más pequeñas, ofrece mayor capacidad pero requiere más recursos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una conversión, hereda los sesgos del modelo base M2M100.
- Riesgo de alucinación: en traducción automática se manifiesta como omisiones, repeticiones o traducciones inventadas, especialmente en pares de idiomas de bajos recursos.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto; el ejemplo de uso fija `max_decoding_length=256`, lo que sugiere secuencias de salida acotadas.
- Restricciones de licencia: licencia MIT, que permite uso comercial; no obstante, la model card remite a los términos del modelo base, por lo que conviene verificar la licencia original de `facebook/m2m100-12B-last-ckpt`.
- Caveat de producción: el formato CTranslate2 no es compatible con los servidores de inferencia más comunes (vLLM, TGI, Ollama, llama.cpp), lo que limita las opciones de despliegue a la propia librería CTranslate2 o a servidores que la integren.
- La cuantización int8 introduce una pérdida de calidad frente al modelo en fp32/fp16; el único dato de calidad disponible es la evaluación en FLORES-200 en-uk.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CTranslate2HQ/m2m100-12B-last-ckpt-ct2-int8
- Modelo base: https://huggingface.co/facebook/m2m100-12B-last-ckpt
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
