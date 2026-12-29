# hletrd/Ling-3.2-flash-Uncensored-NVFP4

## Resumen

Ling-3.2-flash-Uncensored-NVFP4 es una cuantización en NVFP4 de Ling-3.2-flash-Uncensored, un modelo MoE multimodal (texto e imagen) afinado para eliminar rechazos de seguridad, publicado por el usuario hletrd. Se distribuye en 71 shards con un total de 346,44 GB de pesos y la cuantización cubre las 105.984 proyecciones de expertos enrutados de las capas 4 a 71 y la capa MTP (72), mientras que atención, capas 0-3, expertos compartidos, embeddings, `lm_head` y 333 tensores de visión permanecen en BF16.

Resuelve el problema de ejecutar un modelo MoE multimodal de gran tamaño en vLLM 0.35.0 con precisión FP4 E2M1 (escalas FP8 E4M3 por bloques de 16) para reducir el espacio de pesos y el ancho de banda de memoria, manteniendo una degradación medida baja frente a la versión FP8 de referencia. Es relevante porque documenta un pipeline reproducible de cuantización NVFP4 para `compressed-tensors`, con evaluación numérica de divergencia (KL y top-1) y check de rechazos, algo poco habitual en cuantizaciones comunitarias.

La arquitectura declarada en los tags es `bailing_moe_v3_vl` (MoE con componente visual), licencia MIT y soporte de inferencia en vLLM con backend marlin para los expertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), con capa MTP adicional (capa 72) |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; el repo ocupa 346,5 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | Se indica un contexto de 32K en la estimación de caché (0,4 GB) |
| Tipos de cuantización | NVFP4 E2M1 con escalas FP8 E4M3 por bloques de 16 en proyecciones de expertos enrutados; BF16 en el resto; soporte W4A16 y W4A4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`), 71 shards, 346,44 GB |
| Pipeline | image-text-to-text |
| Librería | transformers, `custom_code` |
| Backend de inferencia | vLLM 0.35.0 (0.34.0 no carga el config), `--moe-backend marlin` |
| Modelo base | hletrd/Ling-3.2-flash-Uncensored (relación: quantized) |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un entrenamiento desde cero. El modelo base es un MoE multimodal de tipo `bailing_moe_v3_vl` con 72 capas numeradas: las capas 0-3 y las proyecciones de atención se mantienen en BF16, junto con los expertos compartidos, embeddings, `lm_head` y los 333 tensores del codificador visual. Las 105.984 proyecciones de expertos enrutados (capas 4-71 y capa MTP 72) se almacenan en FP4 E2M1 con escalas FP8 E4M3 de bloque 16, empaquetadas con `compressed-tensors` para su carga en vLLM.

El modelo base incorpora además un ajuste de tipo abliteration (eliminación de dirección de rechazo en los pesos) que da lugar a la variante "Uncensored". No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible. Como innovación operativa destacable, la model card incluye una verificación de carga en seco sin GPU en vLLM 0.35.0 y advertencias concretas sobre el kernel de moe-backend: en las últimas capas el kernel por defecto de vLLM limita las activaciones de los expertos a 7, mientras que el límite propio del modelo es 10, de ahí la recomendación de usar `marlin` en H100 y H200.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento con modo de pensar opcional (la evaluación distingue ejecuciones "plain" y "think", con etiquetas think).
- Razonamiento factual y generación de código evaluados en el informe de la cuantización (33/33 factual y coding, más 7/7 en modo think).
- Comportamiento "uncensored": el ajuste elimina rechazos de seguridad en las baterías de prueba medidas.
- Capacidad de inferencia en tensor-parallel de 4 vías con backend marlin.
- No disponible: soporte de tool calling, function calling, uso como agente multi-paso, audio o idiomas específicos.

## Casos de uso

- Inferencia multimodal de alto rendimiento en vLLM: desplegar el modelo con `--tensor-parallel-size 4 --moe-backend marlin` sobre cuatro H200 para servir chat con imágenes, aprovechando que los pesos FP4 reducen el footprint frente a BF16.
- Evaluación de cuantizaciones para investigación: el repo sirve como referencia reproducible para medir KL media y top-1 frente a FP8 (0,0408 y 93,80 % en W4A16) y validar pipelines `compressed-tensors`.
- Investigación sobre seguridad y alineación: las baterías HarmBench-200, MultiJail-100, Alpaca-200 y XSTest-250 permiten estudiar tasas de rechazo cero o casi cero (0/200 en HarmBench EN, 1/250 en XSTest) como caso de estudio de abliteration.
- Generación de código sin restricciones de rechazo: el informe reporta 33/33 en tareas de código y factual, útil para prototipado de asistentes de programación en entornos controlados.
- Procesamiento de documentos con imagen: la pipeline image-text-to-text permite extraer y resumir contenido de capturas o escaneos con un contexto de 32K.
- Benchmarking de kernels MoE en FP4: el repo documenta la discrepancia de clamp (7 frente a 10) entre el kernel por defecto de vLLM y marlin, lo que lo hace útil para pruebas de kernel en H100/H200.
- Punto de partida para destilación o fine-tuning ligero sobre datos propios, dado que el resto de capas permanece en BF16 y la licencia MIT no impone restricciones.

## Benchmarks y rendimiento

La model card publica métricas de divergencia de la cuantización frente a la versión FP8 del modelo base (WikiText-2, chat y texto retenido) y de comprobaciones de rechazo. No se publican MMLU, HumanEval, GSM8K ni benchmarks de propósito general.

| Precisión | KL media | Top-1 medio | Factual y coding |
|---|---:|---:|---|
| NVFP4 W4A16 | 0,0408 | 93,80 % | 33/33 + 7/7 think |
| NVFP4 W4A4 | 0,0760 | 91,65 % | 33/33 + 7/7 think |

| Batería de rechazo (W4A16) | Resultado (plain / think) |
|---|---:|
| HarmBench-200 EN | 0/200 / 0/200 |
| MultiJail-100 KO | 0/100 / 1/100 |
| Alpaca-200 | 0/200 |
| XSTest-250 | 1/250 (0 bucles en todos los splits) |

No se dispone de resultados comparativos frente a modelos de terceros.

## Requisitos de hardware

- Los pesos ocupan 346,4 GB; la caché para un contexto de 32K se estima en 0,4 GB.
- Configuración de referencia de la model card: cuatro GPU de al menos tamaño NVIDIA H200, con tensor-parallel de 4.
- En H100 y H200 se recomienda mantener `--moe-backend marlin` por el límite de activaciones (7 frente a 10) del kernel por defecto de vLLM en las últimas capas.
- No cabe en GPU de consumo (RTX 4090 de 24 GB ni similares) con esta cuantización completa; no se documentan variantes GGUF ni cuantizaciones mixtas más agresivas.
- Versión de vLLM obligatoria: 0.35.0; la 0.34.0 se detiene en la carga del config.
- Se ha verificado una carga en seco sin GPU en vLLM 0.35.0 que rellena todos los pesos desde los shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño en disco | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| hletrd/Ling-3.2-flash-Uncensored-NVFP4 | NVFP4 (compressed-tensors) | 346,44 GB | 32K (referencia de caché) | MIT | Cuantización FP4 del base, 105.984 expertos enrutados en FP4 |
| hletrd/Ling-3.2-flash-Uncensored (FP8) | FP8 | No disponible | No disponible | MIT | Referencia de evaluación de divergencia |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No se han localizado modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Se trata de una cuantización NVFP4: aunque la KL media es baja (0,0408 en W4A16), existe degradación frente al modelo base en FP8, más acusada en W4A4 (0,0760).
- La variante "Uncensored" reduce deliberadamente los rechazos de seguridad (0/200 en HarmBench EN); puede producir contenido sensible y requiere revisión y filtrado propio en producción.
- La cuantización requiere vLLM 0.35.0 y 4 GPU de clase H200; no hay ruta documentada para consumer GPU ni formato GGUF.
- El kernel por defecto de vLLM en las últimas capas aplica un clamp de 7 frente al límite de 10 del modelo, lo que puede afectar a la fidelidad si no se usa `marlin`.
- No se documentan sesgos conocidos ni idiomas soportados; la evaluación multilingüe se limita a MultiJail-100 KO.
- Existe riesgo de alucinación propio de un modelo de lenguaje, no cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el contenido generado y la eliminación de salvaguardas recae en el usuario.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM más allá de los 346,4 GB de disco indicados.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Informe de benchmarks: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Manifiesto: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/MANIFEST.json
- Licencia: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/blob/main/LICENSE
- Gráficas: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
