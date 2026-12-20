# Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw

## Resumen

Qwen4-35B-A3B-exl3-HQ-5.00bpw es una cuantizacion de 5,00 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B, realizada por Honkware con su metodo HonkQuant y empaquetada en el formato EXL3 de ExLlamaV3. El modelo base es un MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, capaz de procesar texto e imagenes; esta version cuantizada reduce el peso en VRAM de 64,7 GiB (BF16) a 20,4 GiB manteniendo una fidelidad muy cercana al original.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en una GPU de consumo de gama alta o en una GPU profesional de 24 GB, con perdida de calidad medida y documentada (KL media de 0,0294 frente a la referencia BF16 y PPL identica de 7,58). Incluye decodificacion especulativa MTP-1, atencion lineal GDN y cuantizacion selectiva por grupos de modulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion completa y atencion lineal GDN |
| Parametros totales | 35B (modelo base); 11.726.216.832 parametros en los pesos del repo cuantizado |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (HonkQuant v1), 5,00 bpw de media; capas a 4,80 bpw, lm_head 8,01 bpw, PLE NG8, vision 6,0 bpw, embeddings BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (segun la del modelo base Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, que combina capas de atencion completa con capas de atencion lineal GDN (Gated Delta Network) y expertos compartidos mas expertos enrutados. Esta cuantizacion conserva la estructura completa y aplica precision diferenciada por grupo de modulos: atencion completa, atencion lineal GDN, expertos compartidos y lm_head se mantienen a 8,00 bpw, mientras que los 30.720 tensores de expertos enrutados se cuantizan entre 4,0 y 6,0 bpw (media 4,61 bpw). Los embeddings permanecen en BF16 y el modulo de vision se cuantiza a 6,0 bpw.

El proceso de cuantizacion emplea Hessians de afinidad Empirical-Bayes para MoE y un reajuste de escalas en FP32 con dos Hessians. La evaluacion de fidelidad se realizo con el script oficial `exllamav3/eval/qbench.py` sobre `wikitext-2-raw-v1` (32 secuencias de 2.048 tokens, con un suelo de ruido BF16 de 0,0149) y con `eval2k` sobre 98.256 tokens. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`): el modelo acepta imagenes junto con texto.
- Mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Decodificacion especulativa MTP-1 (multi-token prediction) soportada nativamente en TabbyAPI.
- Atencion lineal GDN para secuencias largas con menor coste de memoria KV.
- Cuantizacion de KV cache configurable (Q6_6 y Q4_4 documentadas en los benchmarks).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con 20,4 GiB de VRAM, el modelo puede ejecutarse en una RTX 4090 o en una GPU profesional de 24 GB para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta en ingles o chino.
- Analisis de documentos con imagen y texto: el pipeline `image-text-to-text` permite combinar capturas, graficos o diagramas con preguntas en texto, util en flujos de revision de informes tecnicos.
- Servidor HTTP compatible con OpenAI mediante TabbyAPI: integracion directa en aplicaciones existentes que consumen la API de chat completions, aprovechando la decodificacion especulativa MTP-1 para reducir latencia.
- Despliegue en entornos con VRAM limitada: la cuantizacion a 5,00 bpw permite servir un MoE de 35B en una unica GPU de 24 GB, algo inviable con el modelo en BF16 (64,7 GiB) o FP8 (37,0 GiB).
- Evaluacion de calidad de cuantizaciones: los datos de KL y PPL publicados permiten comparar esta variante con la cuantizacion de 3,20 bpw (14,6 GiB) para elegir el punto de equilibrio entre VRAM y fidelidad.
- Prototipado de agentes con contexto largo: la atencion lineal GDN y la cuantizacion de KV cache (Q6_6 o Q4_4) reducen el coste de memoria en conversaciones multi-turno extensas.
- Investigacion en modelos MoE multilingues: el soporte de ingles y chino y la arquitectura MoE con expertos enrutados cuantizados a precision variable lo hacen adecuado para experimentos de eficiencia de inferencia.

## Benchmarks y rendimiento

| Variante | VRAM | Mean KL (↓) | p99 KL (↓) | PPL (↓) | Top-1 (↑) |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 64,7 GiB | - | - | 7,58 | 100,0% |
| Official FP8 | 37,0 GiB | 0,0241 | 0,2664 | 7,59 | 97,9% |
| HonkQuant 5,00 (este repo) | 20,4 GiB | 0,0294 | 0,3315 | 7,58 | 97,8% |
| HonkQuant 3,20 | 14,6 GiB | 0,0881 | 1,0914 | 7,61 | 96,3% |

| Metrica | BF16 | Official FP8 | HonkQuant 5,00 | HonkQuant 3,20 |
|---|---:|---:|---:|---:|
| qbench Median KLD (wiki2) | - | 0,0079 | 0,0095 | 0,0276 |
| qbench p90 KLD (wiki2) | - | 0,0531 | 0,0655 | 0,1865 |
| qbench PPL delta (wiki2) | - | +0,01% | +0,01% | +0,30% |
| eval2k Mean KL (98K tok) | - | 0,0072 | 0,0082 | 0,0256 |
| KV Q6_6 Mean KL | - | 0,0059 | 0,0067 | 0,0162 |
| KV Q4_4 Mean KL | - | 0,0080 | 0,0084 | 0,0175 |
| MTP-1 Coding (acc/4) | - | - | 2,71 | 2,86 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores miden fidelidad de la cuantizacion respecto al modelo base, no rendimiento de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,4 GiB para la variante de 5,00 bpw; 14,6 GiB para la variante de 3,20 bpw del mismo autor.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para la variante de 5,00 bpw; A6000 (48 GB), A100 (40/80 GB), H100 (80 GB) y L40S (48 GB) con margen amplio para contexto largo y KV cache.
- Cabe en GPU de consumo: si, en GPU de 24 GB con la cuantizacion de 5,00 bpw; la variante de 3,20 bpw puede caber en GPU de 16 GB.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI y MTP-1 nativo), text-generation-webui con loader ExLlamaV3, API Python directa de ExLlamaV3 (>= 1.7.0). No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El repo cita un resultado de MTP-1 Coding de 2,71 (acc/4) para esta variante, pero sin unidades de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | safetensors BF16 | 64,7 GiB | apache-2.0 |
| Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | safetensors FP8 | 37,0 GiB | apache-2.0 |
| HonkQuant 5,00 (este repo) | 35B totales / 3B activos | no disponible | EXL3 (exllamav3) | 20,4 GiB | apache-2.0 |
| HonkQuant 3,20 | 35B totales / 3B activos | no disponible | EXL3 (exllamav3) | 14,6 GiB | apache-2.0 |

No se dispone de informacion sobre modelos comparables de otros fabricantes con las mismas caracteristicas (MoE multimodal de 35B con 3B activos) en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo base publicadas por Qwen y por Honkware.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles y chino, es previsible un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta cuantizacion; la perdida de fidelidad frente a BF16 (Mean KL 0,0294, p99 KL 0,3315) es pequena pero no nula, y puede afectar a tareas sensibles a la precision.
- Limitaciones de idioma: solo se declaran en y zh; el rendimiento en castellano no esta documentado.
- Limitaciones de contexto: la longitud de contexto del modelo base no aparece en la informacion disponible; la atencion lineal GDN ayuda a escalar, pero no se aportan cifras.
- Restricciones de licencia: apache-2.0, segun la licencia del modelo base Qwen/Qwen4-35B-A3B; la cuantizacion no anade restricciones adicionales. Es necesario verificar los terminos del modelo base antes de uso comercial.
- Compatibilidad de despliegue: el formato EXL3 solo funciona con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no es portable a llama.cpp, Ollama, vLLM ni TGI.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; conviene validar la calidad en el caso de uso concreto antes de desplegarlo.
- La cuantizacion de KV cache (Q4_4) introduce una degradacion adicional medible (Mean KL 0,0084 frente a 0,0067 con Q6_6).
- El modelo base es multimodal, pero el repo no documenta el comportamiento de la torre de vision cuantizada a 6,0 bpw ni su impacto en tareas de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante de 3,20 bpw: https://huggingface.co/Honkware/Qwen4-35B-A3B-exl3-HQ-3.20bpw
- Coleccion HonkQuant: https://huggingface.co/collections/Honkware/honkquant-6b27a76180608db659ac8d97
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- HonkQuant: https://github.com/Honkware/honkquant
