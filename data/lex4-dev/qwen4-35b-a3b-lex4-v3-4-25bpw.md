# Lex4-dev/Qwen4-35B-A3B-LEX4-v3-4.25bpw

## Resumen

Qwen4-35B-A3B-LEX4-v3-4.25bpw es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B (familia Qwen, licencia Apache-2.0), publicada por Lex4-dev. No es un modelo nuevo entrenado desde cero, sino un códec de pesos propietario denominado `.lex4` v3 (variante `trellis_l14_v3`) que comprime las 40 capas MoE del tronco a una media de 4,25 bits por peso, manteniendo el resto de componentes (atención, capas densas, tabla PLE, visión, vocabulario y módulo MTP) en BF16 sin tocar.

El objetivo es claro: hacer que un modelo MoE de 24.611.007.123 parámetros reales (etiquetado comercialmente como 35B-A3B) quepa íntegramente en la RAM unificada de un único NVIDIA DGX Spark de 128 GB (Blackwell GB10, SM121a), con el checkpoint completo ocupando 66,36 GB en disco. Esto permite servir el modelo con vLLM y un plugin específico para SM121a, con decodificación especulativa MTP nativa y caché KV en FP8 o NVFP4.

La relevancia actual reside en que demuestra que la cuantización extrema por capas MoE con preservación de fidelidad de distribución (KL sobre los 248.320 logits del vocabulario completo) puede mantener una degradación de perplejidad inferior al 0,4 % frente al BF16 de referencia, habilitando despliegues de modelos grandes en hardware de borde o de un solo nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con módulo MTP para decodificación especulativa; códec de pesos Trellis-L14 v3 |
| Parametros totales | 24.611.007.123 (dato real de safetensors) |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B; la model card indica E=256, top-8, pero no se publica el recuento activo exacto) |
| Longitud de contexto | Hasta 300.000 tokens configurados en el ejemplo de servicio |
| Tipos de cuantizacion | `.lex4` v3 a 4,25 bpw medio en capas MoE (tiers 3,0–5,0 bpw); resto en BF16; KV cache FP8 o NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (códec `.lex4`, librería `trellis`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas de mezcla de expertos en el tronco, configuración E=256 expertos, dimensión oculta H=2048, intermedia I=512 y enrutamiento top-8. Incluye una tabla PLE (N-gram) en BF16 de 40,96 GB, componentes densos de atención y visión en BF16 (8,26 GB) y un módulo MTP (Multi-Token Prediction) que se usa para decodificación especulativa. La cuantización LEX4 sustituye únicamente los 64,42 GB de expertos del tronco en BF16 por 17,14 GB en formato `.lex4`, dejando intactos el resto de tensores.

El proceso de cuantización es un códec convexo de distorsión de tasa (rate-distortion) con retícula Trellis-L14, optimizado para minimizar la KL forward y reverse sobre la distribución completa de logits frente al BF16 de referencia. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) en la documentación proporcionada. La innovación técnica destacable es la preservación de la fidelidad de distribución a 4,25 bpw con un acuerdo top-1 del 94,39 % y top-5 del 99,85 % sobre cinco dominios, además del soporte nativo de decodificación especulativa MTP y caché KV en FP8/NVFP4 en hardware SM121a.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), con soporte de entrada de imágenes según el pipeline declarado.
- Generación de código: la evaluación KL reporta 10,09 mnat en dominio Code con 97,58 % de acuerdo top-1 frente a BF16.
- Razonamiento matemático: 12,55 mnat en Math con 97,56 % top-1.
- Tool calling y function calling: el ejemplo de servicio habilita `--enable-auto-tool-choice` con parser `qwen4`.
- Razonamiento multi-paso y modo de razonamiento: parser `qwen4` para etiquetas think.
- Decodificación especulativa MTP con 3 tokens especulativos por iteración.
- Soporte de contexto largo: hasta 300K tokens con caché KV FP8 o NVFP4.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en un único DGX Spark: el checkpoint de 66,36 GB cabe en 128 GB de RAM unificada, permitiendo servir el modelo con vLLM y el plugin SM121a sin GPU dedicada adicional. Adecuado para laboratorios con hardware de borde Blackwell.
- Asistente de código en producción: con 97,58 % de acuerdo top-1 en dominio Code y tool calling habilitado, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y comprobaciones de formato (el benchmark reporta 4/4 tareas de coding incluyendo `gofmt` en Go).
- Análisis de documentos largos: la ventana de 300K tokens y la caché KV FP8 (2,17M tokens de margen) permiten procesar contratos, informes o bases de código extensas en una sola pasada.
- Razonamiento matemático asistido: 97,56 % de acuerdo top-1 en Math lo hace apto para tutores o validadores de soluciones paso a paso.
- Agentes multi-paso con herramientas: el soporte de tool calling y decodificación especulativa MTP reduce latencia en bucles de agente; el benchmark reporta 406,1 tok/s agregados con concurrencia C8.
- Atención al cliente multimodal: al aceptar image-text-to-text, puede gestionar conversaciones con capturas o documentos adjuntos manteniendo contexto largo.
- Evaluación de fidelidad de cuantizaciones: sirve como referencia para estudiar el impacto de códecs de 4,25 bpw sobre modelos MoE, con métricas KL completas publicadas.

## Benchmarks y rendimiento

Divergencia KL completa (FP64) frente a BF16 gold sobre 248.320 logits de vocabulario:

| Dataset | Tokens | Forward KL (mnat) | Reverse KL (mnat) | Top-1 | Top-5 | ΔPPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Code | 16.376 | 10,09 | 9,90 | 97,58 % | 99,96 % | +0,28 % |
| Math | 16.376 | 12,55 | 12,91 | 97,56 % | 99,95 % | −0,30 % |
| Prose | 16.376 | 23,40 | 23,73 | 94,23 % | 99,85 % | +0,36 % |
| Chat / Tools | 16.376 | 25,89 | 26,09 | 93,78 % | 99,87 % | −0,26 % |
| WikiText-2 | 32.752 | 44,83 | 44,82 | 91,60 % | 99,73 % | −0,10 % |
| Global | 98.256 | 26,93 | 27,04 | 94,39 % | 99,85 % | −0,02 % |

SparkModelBench (7 lanes, 1× DGX Spark, TP=1):

| Pilar | Puntuación | Resultado medido |
|---|---:|---|
| SparkIndex compuesto | 93,5 / 100,0 | #1 de 32 en 1× DGX Spark |
| RigMark Quality | 21,7 / 25,0 | 10/12 tareas, 15/15 puertas de decodificación |
| Distribution Fidelity & Needles | 20,0 / 20,0 | 24/24 needles 2-hop (16K–128K); NLL 0,91888 global |
| SparkGLM Staggered C4 | 20,0 / 20,0 | 18,56 s mediana; 1,20 s hueco máximo |
| RigMark Prefill | 14,8 / 15,0 | 6.828 tok/s (8K) a 6.428 tok/s (262K) en frío |
| RigMark Decode | 9,7 / 12,0 | 158,97 tok/s código; 91,29 prosa; 277,42 estructurado |
| RigMark Concurrency | 7,3 / 8,0 | 406,1 tok/s agregados en C8 (pico 416,1) |

## Requisitos de hardware

- VRAM/RAM: 66,36 GB de checkpoint en disco; requiere 128 GB de RAM unificada para residencia completa en un DGX Spark (Blackwell GB10, SM121a).
- GPU recomendadas: NVIDIA DGX Spark (GB10) como plataforma objetivo oficial. No se documenta soporte para A100, H100 ni RTX 4090 con este códec y plugin.
- GPU de consumo: no disponible; el plugin es específico para SM121a y el ejemplo de servicio usa `--gpus all` sobre DGX Spark.
- Despliegue: vLLM (`vllm/vllm-openai:qwen4-arm64-cu132`) con plugin Lex4 v3 SM121a (`mma_v16`); no se mencionan llama.cpp, Ollama ni TGI.
- Caché KV: 2,17M tokens FP8 (7,22× a 300K) o 3,38M tokens NVFP4 (11,28× a 300K).
- Throughput medido: prefill 6.428–7.088 tok/s; decode 91,29–277,42 tok/s según dominio; concurrencia hasta 406,1 tok/s agregados en C8.
- Latencia: 18,56 s de mediana en Staggered C4; 0,09 s de replay en caliente para prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-LEX4-v3-4.25bpw | 24.611.007.123 reales | 300K | Apache-2.0 | `.lex4` safetensors, vLLM + plugin SM121a |
| Qwen/Qwen4-35B-A3B (BF16 base) | No disponible | No disponible | Apache-2.0 | Safetensors BF16, vLLM estándar |
| Otras cuantizaciones del mismo base | No disponible | No disponible | Apache-2.0 | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Cuantización a 4,25 bpw: aunque la KL global es baja (26,93 mnat), dominios como WikiText-2 y Chat/Tools muestran mayor divergencia (44,83 y 25,89 mnat) y menor acuerdo top-1 (91,60 % y 93,78 %).
- Dependencia de hardware: el plugin y el códec están optimizados para SM121a (DGX Spark); no hay evidencia de funcionamiento en A100, H100 o GPUs de consumo.
- Dependencia de software: requiere contenedor específico, plugin Lex4 y variables de entorno concretas; no es un checkpoint estándar de vLLM.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación: inherente al modelo base; la cuantización no lo corrige y puede amplificarlo en dominios con mayor divergencia.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el código del plugin Lex4 y el contenedor deben verificarse por separado en sus repositorios.
- El tamaño real de parámetros (24,6B) difiere de la denominación comercial 35B-A3B; conviene validar requisitos de memoria con el dato real.

## Enlaces

- Hugging Face: https://huggingface.co/Lex4-dev/Qwen4-35B-A3B-LEX4-v3-4.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Lex4: https://github.com/lex4-dev/lex4
- Sitio Lex4: https://lex4.dev
- SparkModelBench: https://enntity.github.io/sparkmodelbench/?model=Qwen4-35B-A3B
- PR SparkModelBench #51: https://github.com/Enntity/sparkmodelbench/pull/51
