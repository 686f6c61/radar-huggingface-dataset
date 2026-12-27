# A3Pz0/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-MTP-basalt

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-MTP-basalt es un empaquetado ("basalt pack") de cuantizaciones GGUF mixtas en precisión publicadas por el usuario A3Pz0, derivado de la familia Swift 1.5 de UkisAI. El modelo subyacente, Swift Flash Next, es un derivado de Qwen3.8-Flash-Next con post-entrenamiento orientado a eficiencia de razonamiento: según la model card, reduce un 63,4 % los tokens de pensamiento y consigue una aceleración de 1,8x con una pérdida de precisión inferior al 1 % respecto al modelo base en el nivel xhigh.

La arquitectura es un transformer híbrido con mezcla de expertos (MoE): incluye 36 capas de atención lineal del tipo Gated DeltaNet, cuyas 108 matrices de pesos se almacenan en Q8_0 dentro del perfil por defecto G8. La pipeline declarada es `image-text-to-text`, con un proyector de visión BF16 separado de 0,91 GB.

Es relevante ahora porque los ficheros publicados son cuantizaciones de entre 66,55 GB y 84,42 GB por tier, pensados para máquinas de 128 GB de memoria, y porque documentan métricas de divergencia KL (KLD) frente al BF16 en varios conjuntos, algo poco habitual en publicaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 36 capas de atención lineal Gated DeltaNet |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones de KLD se hicieron a 512 tokens; se reportan resultados a 2K, 8K y 32K en la comparación G8) |
| Tipos de cuantizacion | IQ3_S_G8, IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 (experimental) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (dos shards por tier), proyector de visión mmproj BF16 aparte |
| Tamano por tier | 66,55 GB (Q2_0) a 84,42 GB (IQ3_S_G8) |
| Libreria | gguf / llama.cpp |
| Pipeline | image-text-to-text |
| Modelo base | ukisai/Swift-Qwen3.8-Flash-Next y ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de expertos derivado de Qwen3.8-Flash-Next. La model card confirma explícitamente 36 capas de atención lineal Gated DeltaNet, cada una con 108 matrices de pesos que en el tier G8 se cuantizan a Q8_0 mientras el resto de tensores queda idéntico al tier IQ3_S. El empaquetado combina relleno de precisión GSQ específico de Swift con perfiles de asignación por tensor GSQ-RCO reutilizados de ISTA.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO. La única referencia al proceso de post-entrenamiento indica que está orientado a trazas de razonamiento más cortas y a tareas de código, agentes y horizontes largos. Los perfiles de cuantización se obtuvieron mediante relleno asistido por información ("informed refinement") y se midieron con 100 fragmentos a 512 tokens de contexto; los conjuntos de alemán, francés, español y chino usan 25 fragmentos cada uno. Las tags incluyen dos identificadores de arXiv (2604.18556 y 2605.00649) cuyo contenido no se ha proporcionado.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (63,4 % menos tokens de pensamiento que el base).
- Razonamiento matemático (evaluado sobre texto de GSM8K) y generación de código (evaluado sobre CodeParrot).
- Capacidad de visión declarada mediante pipeline `image-text-to-text` y proyector BF16 separado; no se han publicado métricas de calidad en tareas visuales.
- Soporte multilingüe parcial documentado en las evaluaciones: inglés, alemán, francés, español y chino.
- Razonamiento agéntico y de horizonte largo, según el objetivo declarado del post-entrenamiento.
- Tokens eficientes: la reducción de trazas de razonamiento está cuantificada con una aceleración de 1,8x y pérdida de precisión inferior al 1 % en xhigh.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Inferencia local en máquinas de 128 GB: el tier G8 (84,42 GB) es el fichero por defecto del motor Swift en acceso anticipado y está pensado para equipos con 128 GB de memoria.
- Despliegue con llama.cpp en servidores de gran memoria: los dos shards por tier se descargan en el mismo directorio y llama.cpp localiza el segundo automáticamente, lo que simplifica entornos sin vLLM.
- Evaluación de razonamiento en producción con coste de tokens controlado: la reducción del 63,4 % de tokens de pensamiento abarata pipelines de razonamiento largo donde el tiempo y el consumo de contexto son el cuello de botella.
- Procesamiento de documentos con componente visual: el proyector `mmproj-Swift-Qwen3.8-Flash-Next-BF16.gguf` (0,91 GB) habilita entrada de imagen y texto mediante la pipeline image-text-to-text.
- Tareas de código y matemáticas en entornos moderados: las cuantizaciones IQ2_XS (68,15 GB) e IQ3_XXS (75,97 GB) acercan el modelo a máquinas de 96 GB con KLD de 0,341275 y 0,240139 respectivamente.
- Aplicaciones multilingües en inglés, alemán, francés, español y chino: la model card reporta KLD específico por idioma para validar la fidelidad de la cuantización castellanohablante.
- Auditoría de cuantizaciones en investigación: los ficheros de recuperación exacta permiten reconstruir byte a byte los GGUF originales sin cuantizar y comparar distribuciones de tokens.

## Benchmarks y rendimiento

Divergencia KL (KLD) frente a Swift Flash Next BF16; menor es mejor. 100 fragmentos a 512 tokens de contexto salvo en los idiomas, que usan 25 fragmentos.

| Conjunto | IQ3_S | IQ3_XXS | IQ2_XS | Q2_0 (exp.) |
|---|---:|---:|---:|---:|
| Prosa inglesa | 0,062556 | 0,116077 | 0,188117 | 0,234242 |
| Muestra inglesa nueva | 0,067801 | — | 0,186271 | 0,236228 |
| Código CodeParrot | 0,069016 | 0,118707 | 0,174294 | 0,235256 |
| Matemáticas GSM8K | 0,054960 | 0,086821 | 0,120991 | 0,149809 |
| Alemán | 0,063634 | 0,109100 | 0,166814 | 0,219444 |
| Francés | 0,076760 | 0,133624 | 0,213379 | 0,300467 |
| Español* | no disponible | no disponible | no disponible | no disponible |

\* El español figura entre los conjuntos evaluados de la model card, pero los valores concretos no aparecen en la información extraída.

Divergencia media de desarrollo (global): IQ3_S 0,144674; IQ3_XXS 0,240139; IQ2_XS 0,341275; Q2_0 0,424350.

Comparación específica del tier G8 frente a IQ3_S (misma métrica, textos y motor, 2026-11-16):

| Contexto | G8 | IQ3_S |
|---|---:|---:|
| wikitext-2, 2K | 0,0933 | 0,0942 |
| wikitext-2, 32K | 0,1075 | 0,1061 |
| Textos de referencia, 2K | 0,0169 | 0,0173 |
| Textos de referencia, 8K | 0,0164 | 0,0167 |
| Textos de referencia, 32K | 0,0273 | 0,0278 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K en exactitud) en la información disponible; los datos anteriores miden únicamente fidelidad de cuantización.

## Requisitos de hardware

- VRAM/memoria necesaria: entre 66,55 GB (Q2_0) y 84,42 GB (IQ3_S_G8), sin contar la caché de contexto en tiempo de ejecución. El proyector de visión añade 0,91 GB.
- El tier por defecto, G8, está orientado a máquinas de 128 GB de memoria.
- Mínimo práctico: 96 GB para IQ2_XS y IQ3_XXS; por debajo de 80 GB solo cabe Q2_0, que es experimental y presenta la mayor divergencia (KLD global 0,424350).
- GPU recomendadas: no disponible. Por tamaño, requiere solución multi-GPU (por ejemplo, dos o más aceleradores de 80 GB) o memoria unificada de 128 GB; no cabe en ninguna GPU de consumo individual.
- RTX 4090 (24 GB) no puede alojar ninguna de las cuantizaciones, ni siquiera Q2_0.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y de shards divididos) y el motor Swift en acceso anticipado (por invitación, con G8 como fichero por defecto). vLLM, Ollama y TGI no aparecen mencionados.
- Latencia y throughput: no disponible. La model card indica una aceleración de 1,8x del modelo Swift 1.5 frente al base atribuida a la reducción de tokens de pensamiento, no a la cuantización.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next GSQ-RCO (este empaquetado) | GGUF (2 shards) | 66,55–84,42 GB | no disponible | swift-open-license-1.0 | KLD documentado por tier y por idioma |
| ukisai/Swift-Qwen3.8-Flash-Next (BF16) | BF16 | no disponible | no disponible | swift-open-license-1.0 | Modelo de referencia; benchmarks de capacidad en su model card |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF | GGUF estándar | no disponible | no disponible | swift-open-license-1.0 | Cuantizaciones estándar sin los perfiles GSQ-RCO |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado. Las trazas de razonamiento más cortas reducen el coste, pero la model card no reporta métricas de exactitud que permitan acotar el impacto en fiabilidad.
- Idiomas: los valores de KLD de español y chino se mencionan como evaluados, pero no se publican en los datos disponibles; el francés es el idioma con mayor divergencia de los informados (0,076760 en IQ3_S, 0,300467 en Q2_0).
- Las cifras de "63,4 % menos tokens de pensamiento" y "1,8x" corresponden al modelo Swift 1.5 frente al base, no a una mejora inducida por estas cuantizaciones.
- La evaluación de visión no está cubierta: todas las mediciones son de inferencia de texto.
- Licencia `swift-open-license-1.0`, etiquetada como `other`: hay que revisar el enlace de licencia antes de cualquier uso comercial o empresarial; la model card remite a una sección de licenciamiento enterprise.
- Q2_0 es experimental y su KLD global (0,424350) es casi tres veces el de IQ3_S; no se recomienda para producción.
- El tier G8 no tiene protocolo de desarrollo propio en la tabla: sus cifras provienen de una comparación a 2K/8K/32K con otro protocolo, por lo que no son directamente comparables con las filas de la tabla de KLD.
- El repositorio de este empaquetado (A3Pz0/...) no incluye el proyector de visión ni los ficheros de recuperación exacta; hay que descargarlos del repositorio de UkisAI.
- Requisito de hardware elevado: no cabe en GPU de consumo; el despliegue exige 128 GB de memoria o configuración multi-GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/A3Pz0/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-MTP-basalt
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- GGUFs estándar: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- GGUFs GSQ-RCO de origen: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF/blob/main/LICENSE
- Sumas SHA256: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Web de UkisAI: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
- Motor Swift en acceso anticipado: https://github.com/UkisAI-EarlyAccess/swift.cpp-early-access
- Referencia arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Referencia arXiv 2605.00649: https://arxiv.org/abs/2605.00649
