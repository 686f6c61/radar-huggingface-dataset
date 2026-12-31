# kataguru/Agnes-3.1-Flash-QuantWise-v5-GGUF

## Resumen

Agnes 3.1 Flash QuantWise v5 GGUF es una cuantización en formato GGUF del modelo Agnes 3.1 Flash, desarrollado por Agnes AI y empaquetada por el usuario kataguru. Se trata de un modelo MoE disperso de aproximadamente 42B de parámetros totales con unos 4.4B activos por token, al que se añaden una tabla Engram de n-gramas de 20B en memoria de sistema, un módulo MTP de 0.9B y un codificador de visión de 0.45B. El modelo base está orientado a codificación, razonamiento agéntico y multimodalidad, con una ventana de contexto de 1M tokens y licencia Apache-2.0.

La relevancia de esta release reside en el método de cuantización QuantWise 5.0, que aplica una versión mejorada de Q8_0 (denominada Q8_0 v2) ponderada por Hessiano a las 311 capas siempre activas del backbone, manteniendo en F32 los pesos críticos de enrutamiento e hiperconexión. Según el autor, esto reduce el error cuadrático medio de Hessiano un 16,73% respecto al Q8_0 estándar sin aumentar el tamaño del archivo. Se distribuyen tres niveles (Good, Medium y Small) en archivos GGUF únicos, además de dos proyectores de visión (mmproj) en Q8_0 v2 y BF16.

El diseño híbrido de atención (36 capas de delta-attention de memoria constante y 12 capas GQA globales con 2 cabezas KV y head_dim 256) permite una caché KV muy compacta de 12,75 MiB por cada 1K tokens en Q8_0. Combinado con el alojamiento de la tabla Engram en RAM del sistema, el autor reporta velocidades de 150-162 tok/s en GPU de escritorio de 16, 24 y 32 GB, lo que sitúa al modelo en un rango de hardware accesible para un MoE de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (delta-attention lineal + GQA global, capas Engram, MTP, vision encoder) |
| Parametros totales | 63.175.741.952 (pesos completos segun metadatos del Hub); ~42B en el modelo base segun la model card |
| Parametros activos | ~4.4B por token (MoE disperso, 256 expertos por capa) |
| Longitud de contexto | 1M tokens (soportada por el modelo base); KV Q8_0 de 12,75 MiB por 1K tokens |
| Tipos de cuantizacion | Q8_0 v2 (backbone), IQ4_NL, IQ3_S, IQ2_S, IQ1_M, MXFP4 (expertos y Engram), F32 (routing e hiperconexion), BF16 (mmproj) |
| Idiomas soportados | No disponible (la model card menciona ingles y finlandes en pruebas de screening) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo unico), mmproj GGUF para vision |

## Arquitectura y entrenamiento

Agnes 3.1 Flash es un transformer MoE disperso con 48 capas híbridas que combinan 36 capas de delta-attention lineal de memoria constante (estado fijo de ~75 MiB) y 12 capas de atención GQA global con 2 cabezas KV y head_dim 256. El bloque MoE cuenta con 256 expertos por capa y una tabla Engram de n-gramas de 20B que reside en memoria RAM del host (10,1-10,7 GiB) y se consulta con latencia prácticamente nula según el autor. Se añaden un módulo MTP (multi-token prediction) de 0,9B y un codificador de visión de 0,45B.

La cuantización QuantWise 5.0 (paper en Zenodo, DOI 10.5281/zenodo.25823124) sustituye el Q8_0 estándar de llama.cpp, que según el autor descarta la matriz de importancia (imatrix) en `quantize_q8_0`, por una variante Q8_0 v2 ponderada por Hessiano con imatrix multilingüe de 80 chunks (FI+EN+Code+CoT) y coseno mínimo de 0,999938. Los pesos de enrutamiento (`ffn_gate_inp`), hiperconexión (`hc_*`, `output_hc_*`) e `indexer.proj` se conservan en F32, y la precisión de los expertos SwiGLU se prioriza en el orden DOWN > UP con protección especial para las capas L0 y L47. No se ha detallado en la información disponible el número de tokens de entrenamiento ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento complejo (modelo base orientado a agentes y multi-step reasoning).
- Generación de código y tareas de ingeniería de software (73,45 en DeepSWE 1.1 según el autor).
- Razonamiento matemático y científico (85,86 en GPQA-Diamond, 23,80 en HLE-Diamond según el autor).
- Capacidades de visión a través del proyector mmproj: transcripción OCR de texto en imágenes, con paridad caracter a caracter entre Q8_0 v2 y BF16.
- Predicción multi-token (MTP) que puede acelerar la decodificación en llama.cpp.
- Memoria de contexto extensa (hasta 1M tokens con caché KV Q8_0).
- Soporte de etiquetas think (mencionadas en los tags del repositorio).
- Compatibilidad con endpoints y herramientas estándar (tag endpoints_compatible, llama.cpp, LM Studio).
- Capacidades multilingües parcialmente verificadas en inglés y finlandés según el screening del autor; no hay lista oficial de idiomas.

## Casos de uso

- Asistencia de programación en IDE: integrado en un flujo tipo Continue o similar, el modelo puede completar y revisar código con 1M tokens de contexto, lo que permite cargar repositorios grandes completos y mantener conversaciones largas sin truncar.
- Agentes de software con tool calling: la model card indica orientación a agentes y multi-step reasoning; con contexto de 128K-1M y velocidad de 150+ tok/s, es adecuado para bucles de razonamiento con llamadas a herramientas en pipelines de automatización.
- Análisis de documentos técnicos largos: la caché KV compacta (12,75 MiB por 1K tokens) permite procesar libros, manuales o expedientes extensos en hardware de 24-32 GB, con coste de memoria manejable.
- Procesamiento OCR y extracción de información de imágenes: el proyector mmproj Q8_0 v2 transcribe texto de imágenes en ~88 ms con paridad respecto a BF16, útil en pipelines de digitalización documental.
- Atención al cliente técnica multilingüe: aunque la lista oficial de idiomas no está publicada, el screening en inglés y finlandés sugiere uso en soporte técnico; la ventana de 1M permite conservar historiales completos de conversaciones.
- Investigación en memoria a largo plazo de LM: la arquitectura Engram de n-gramas externa a la VRAM es un caso de estudio interesante para experimentos académicos sobre tablas de conocimiento explícitas.
- Despliegue en hardware de consumo: las tiers Small y Medium caben en GPUs de 16 y 24 GB (RTX 4060 Ti, 4080, 3090, 4090, 5060 Ti, 5070 Ti) con velocidades de 150-162 tok/s, lo que abre el uso en prototipos locales de agentes sobre Mac de unificada memoria de 32-48 GB.
- Evaluación de cuantizaciones (búsqueda): el propio repositorio incluye métricas de PPL y comparativas H-MSE que sirven para validar el impacto de la cuantización en un MoE híbrido con Engram.

## Benchmarks y rendimiento

Resultados de calidad y velocidad reportados por el autor en la model card (no verificados de forma independiente):

| Tier | PPL (no vista) | Velocidad llama.cpp | Backbone | Expertos enrutados y Engram |
|---|---:|---:|---|---|
| Good | 3,1814 ± 0,096 | 162,2 tok/s (832,9 pp) | 311/311 Q8_0 v2 + F32 HC/Router | Down=IQ4_NL, Gate/Up=IQ3_S, L0/1/46/47=IQ4_NL, Engram=IQ4_NL |
| Medium | 3,2206 ± 0,098 | 150,3 tok/s (783,7 pp) | 311/311 Q8_0 v2 + F32 HC/Router | Down=IQ3_S, Gate/Up=IQ2_S, L0/47=IQ3_S, Engram=IQ4_NL |
| Small | 3,5831 ± 0,114 | 156,6 tok/s (584,7 pp) | 311/311 Q8_0 v2 + F32 HC/Router | Down=IQ2_S, Gate/Up=IQ1_M, L0/47=IQ2_S, Engram=MXFP4 |
| mmproj-Q8_0-v2 | Paridad 100% en OCR | 88 ms/imagen | 83/83 Q8_0 v2 (-15,88% H-MSE) | Equivale a BF16 en transcripción, -32% VRAM |
| mmproj-BF16 | Referencia | 87 ms/imagen | BF16 sin cuantizar | Proyector de visión en precisión completa |

Benchmarks del modelo base reportados por Agnes AI (extraídos de la model card del GGUF, no verificados):

| Benchmark | Valor |
|---|---:|
| DeepSWE 1.1 | 73,45 |
| GPQA-Diamond | 85,86 |
| HLE-Diamond | 23,80 |
| MMMU-Pro | 74,05 |

## Requisitos de hardware

- Tamaños de archivo: Good 33,06 GiB; Medium 28,69 GiB; Small 24,27 GiB; mmproj Q8_0 v2 586 MiB; mmproj BF16 861 MiB.
- VRAM de GPU: Good 22,32 GiB (+ 10,73 GiB de RAM para Engram); Medium 17,95 GiB (+ 10,73 GiB de RAM); Small 14,13 GiB (+ 10,13 GiB de RAM).
- Contexto disponible por tier (caché KV Q8_0): Good en 24 GB ~0,8 GiB (32K-64K) y en 32 GB ~8,7 GiB (512K o más); Medium en 24 GB ~5,0 GiB (256K-384K) y en 32 GB ~13,0 GiB (1M); Small en 16 GB ~1,0 GiB (64K) y en 24 GB ~8,8 GiB (512K o más).
- GPU recomendadas: RTX 5090 32 GB (tier Good), RTX 3090/4090 24 GB (tier Medium), RTX 4060 Ti/4080/5060 Ti/5070 Ti 16 GB (tier Small).
- Apple Silicon: Mac de 36-64 GB con memoria unificada según el tier.
- Opciones de despliegue: llama.cpp b13709+ sin modificar (incluido llama-mtmd-cli para visión) y LM Studio; archivo GGUF único sin sharding.
- Recomendación del autor: cargar la tabla Engram en CPU con `-ot "per_layer_token_embd\.weight=CPU"` para liberar VRAM.
- Latencia y throughput medidos: 150-162 tok/s de generación, con procesamiento de prompt entre 584 y 833 pp para los tres tiers. Latencia del proyector de visión en torno a 88 ms por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes 3.1 Flash QuantWise v5 GGUF | ~42B totales / ~4,4B activos + 20B Engram | 1M tokens | PPL 3,18-3,58; 150-162 tok/s en 16-32 GB | Apache-2.0 | Hugging Face (kataguru) |
| Agnes-AI/Agnes-3.1-Flash (modelo base) | ~42B / ~4,4B activos + 20B Engram | 1M tokens | DeepSWE 1.1: 73,45; GPQA: 85,86; MMMU-Pro: 74,05 | Apache-2.0 (según tags del modelo cuantizado) | Hugging Face (Agnes-AI) |

No disponible información sobre otros modelos comparables en la búsqueda realizada. La model card no referencia alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks y métricas de PPL y velocidad son reportados por el autor del empaquetado y por Agnes AI; no consta verificación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la release es nueva y con poca validación por parte de la comunidad.
- El modelo base no está descrito con detalle de datos de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO); no se puede verificar su sesgo.
- La model card admite que la cuantización requiere llama.cpp b13709+ y `-ot` específico para Engram; versiones anteriores pueden fallar o degradar el rendimiento.
- Los tiers Small y Medium reducen de forma significativa la precisión de los expertos (IQ1_M, IQ2_S) y la tabla Engram (MXFP4 en Small); el autor reporta PPL 3,58 en Small, frente a 3,18 en Good.
- El contexto máximo de 1M tokens solo es alcanzable en hardware de 32 GB o más; con 16-24 GB y tier Small el contexto práctico baja a 64K o 256K-384K.
- La lista oficial de idiomas no está publicada; solo hay evidencia anecdótica de inglés y finlandés.
- Aunque la licencia es Apache-2.0, el uso comercial debe ajustarse a los términos del modelo base Agnes-AI/Agnes-3.1-Flash y a las condiciones de la cuantización (no consta texto adicional al respecto).
- El proyector mmproj Q8_0 v2 tiene un coseno mínimo de 0,999968 respecto a BF16; la diferencia es numéricamente pequeña pero no exacta, lo que podría afectar a tareas de visión de alta precisión.
- El modelo no está marcado como seguro para producción: no hay informes de evaluación de seguridad, adversarial robustness ni benchmarks de sesgo.

## Enlaces

- [Hugging Face: kataguru/Agnes-3.1-Flash-QuantWise-v5-GGUF](https://huggingface.co/kataguru/Agnes-3.1-Flash-QuantWise-v5-GGUF)
- [Modelo base: Agnes-AI/Agnes-3.1-Flash](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash)
- [Paper QuantWise 5.0 en Zenodo (DOI 10.5281/zenodo.25823124)](https://zenodo.org/record/25823124)
- [Referencia al issue de llama.cpp #36379 sobre descarte de imatrix](https://github.com/ggerganov/llama.cpp/issues/36379)
