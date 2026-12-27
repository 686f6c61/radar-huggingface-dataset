# florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt

## Resumen

Hy4-flash Hybrid Q4_K-Q3_K Basalt es una cuantización híbrida del modelo multimodal tencent/Hy4-flash, publicada por el usuario florian862-art en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidades de entrada imagen-texto y salida de texto, diseñado para ejecutarse localmente en estaciones de trabajo con GPU NVIDIA de las series RTX 30, 40 y 50.

El paquete aplica cuantización mixta: capas Q4_K en 25 bloques y Q3_K en 16 bloques, lo que reduce el tamaño en disco a 139,7 GiB y el uso de RAM a unos 71,0 GiB (78,2 GiB totales contando aproximadamente 7,2 GiB de GPU). El objetivo es hacer viable la inferencia del modelo base en equipos con 64-96 GiB de RAM sin requerir hardware Blackwell ni formato NVFP4, manteniendo compatibilidad total con el motor Basalt sin parches.

El modelo es relevante porque demuestra una vía práctica de despliegue de un MoE multimodal de gran tamaño en hardware de consumo y estaciones de trabajo, con métricas de calidad documentadas (KLD, Top-1) frente a alternativas como NVFP4 o cuantizaciones Q5_K/Q6_K del mismo modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer (detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el pack documenta pruebas con prompt de 16.384 tokens) |
| Tipos de cuantización | Híbrida: Q4_K (25 bloques) + Q3_K (16 bloques), con componentes Q8_0, BF16 y F8_E4M3_RAW sin pérdida |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | Formato nativo de Basalt (Q4_K, Q3_K, Q8_0, BF16, F8_E4M3_RAW) |
| Tamaño en disco | 139,7 GiB |
| RAM cargada | 71,0 GiB (+ ~7,2 GiB de GPU; 78,2 GiB totales) |
| Biblioteca | basalt |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash emplea una arquitectura MoE multimodal que procesa entradas de imagen y texto para generar texto. La model card del pack cuantizado no detalla el número total de parámetros, los parámetros activos por token, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos corresponden a la ficha del modelo base original y no están disponibles en la información proporcionada.

La innovación destacable de este pack es el esquema de cuantización híbrido diseñado específicamente para el motor Basalt: se construye directamente desde el checkpoint oficial BF16 de Tencent (148 shards) con redondeo determinista y sin datos de calibración. El componente Engram F8_E4M3_RAW (59,0 GiB) se mantiene sin pérdida y se mapea en memoria desde NVMe SSD, ocupando 0 GiB de RAM. El pack incluye cuantización mixta por bloques (25L-Q4_K / 16L-Q3_K) y ha sido validado con el benchmark `basalt-bench --kld 100 --kld-t 1` sobre 25.500 filas con una perplejidad base de 18,4162.

## Capacidades

- Generación de texto y razonamiento a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprensión multimodal: análisis de imágenes combinadas con instrucciones textuales.
- Soporte multilingüe limitado a inglés (en) y chino (zh).
- Compatibilidad nativa con el motor Basalt en GPUs NVIDIA RTX 30, 40 y 50.
- Ejecución con decodificación por expertos con caché en VRAM (hasta 305 slots de expertos en configuración de 2× 16 GB, con tasa de acierto de caché del 80,5-85,3 %).
- Procesamiento de prompts largos: métrica documentada de 1.842 tok/s en prefill de 16.384 tokens.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente multimodal local para análisis de documentos escaneados e imágenes: el modelo acepta imagen y texto, lo que permite extraer información de capturas, diagramas o fotos sin enviar datos a la nube, usando 71 GiB de RAM en una estación de trabajo.
- Atención al cliente en inglés o chino con contexto largo: la métrica de prefill de 1.842 tok/s en 16.384 tokens lo hace apto para conversaciones con historial extenso o documentos adjuntos.
- Prototipado e investigación de arquitecturas MoE multimodales: el pack permite estudiar el comportamiento de un MoE grande cuantizado en hardware de consumo con métricas de calidad reproducibles (KLD 100 canales, Top-1).
- Evaluación comparativa de cuantizaciones en producción: sirve como referencia para medir el compromiso tamaño-calidad frente a NVFP4 (147,8 GiB) o Q5_K/Q4_K (159,7 GiB) dentro del mismo modelo base.
- Flujos de generación aumentada con recuperación (RAG) multimodal: indexación de imágenes y documentos en inglés o chino con un modelo desplegado on-premise en 96 GB de RAM sin fuga a SSD.
- Inferencia en clúster doméstico de dos GPUs de 16 GB: con `--gpu-mode split` y `--peer-exclusive`, el pack documenta 123,9 tok/s en modo estructurado y 72,4 tok/s en modo conversacional, adecuado para tareas por lotes moderadas.
- Cumplimiento normativo y datos sensibles: al ejecutarse localmente con licencia Tencent Hy v1.0, permite procesar contenido restringido sin transferencia externa (sujeto a las restricciones de la licencia).

## Benchmarks y rendimiento

| Pack | Disco | RAM cargada (+ GPU) | KLD 100 canales ↓ | p99 KLD ↓ | Top-1 ↑ |
|---|---|---|---|---|---|
| 25L-Q4_K / 16L-Q3_K (este pack) | 139,7 GiB | 71,0 GiB (78,2 tot.) | no disponible | no disponible | no disponible |
| 25L-Q5_K / 16L-Q4_K-Q5_K | 159,7 GiB | 91,0 GiB (98,2 tot.) | 0,14435 | 2,4083 | 88,86 % |
| 25L-Q6_K / 16L-NVFP4 | 169,6 GiB | 100,0 GiB (107,2 tot.) | 0,13973 | 2,4752 | 89,29 % |
| Basalt Hy4-flash-NVFP4 | 147,8 GiB | 77,8 GiB (85,4 tot.) | 0,209 | ~3,21 | 86,14 % |

Métricas de rendimiento del pack documentadas en la model card: 123,9 tok/s en modo estructurado y 72,4 tok/s en modo conversacional con 2× 16 GB de VRAM y 305 slots de expertos (80,5-85,3 % de acierto de caché); 1.842 tok/s en prefill de 16.384 tokens. Los valores de KLD y Top-1 específicos de este pack híbrido no aparecen en la información proporcionada; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,2 GiB en GPU en configuración híbrida con el componente Engram en SSD, según la model card; con 2× 16 GB se documentan 305 slots de expertos en caché.
- RAM recomendada: 96 GB (0 % de derrame a SSD) o 64 GB (derrame reducido en NVMe con una GPU, o residencia casi completa en dos GPUs con `--peer-exclusive`).
- GPU compatibles: RTX 30-series (Ampere, p. ej. 3090), RTX 40-series (Ada, p. ej. 4090) y RTX 50-series (Blackwell). No requiere hardware NVFP4.
- Configuración con 2× 16 GB: rendimiento documentado de 123,9 tok/s estructurado y 72,4 tok/s conversacional.
- Motor de despliegue: Basalt nativo (versión stock, sin parches); compatible con `--gpu-mode split` y `--parallel N` para multi-GPU.
- Almacenamiento: 139,7 GiB en disco más el componente Engram de 59,0 GiB mapeado desde SSD, por lo que se recomienda NVMe para minimizar la latencia de lectura.
- Latencia y throughput en configuraciones distintas a 2× 16 GB: no disponibles.

## Comparativa con modelos similares

| Modelo / pack | Tamaño | RAM cargada | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash Hybrid Q4_K-Q3_K (este) | 139,7 GiB | 71,0 GiB | MoE multimodal cuantizado híbrido | Tencent Hy v1.0 | Hugging Face (99.399 descargas) |
| Hy4-flash Hybrid Q5_K-Q4_K | 159,7 GiB | 91,0 GiB | MoE multimodal cuantizado híbrido | Tencent Hy v1.0 | Hugging Face |
| Hy4-flash Hybrid Q6_K-NVFP4 | 169,6 GiB | 100,0 GiB | MoE multimodal cuantizado + NVFP4 | Tencent Hy v1.0 | Hugging Face (requiere Blackwell) |
| Hy4-flash Basalt NVFP4 | 147,8 GiB | 77,8 GiB | MoE multimodal cuantizado NVFP4 | Tencent Hy v1.0 | Hugging Face (Blackwell) |
| Hy4-flash STQ 4,000 bpw v2 | 79,6 GiB activos | no disponible | MoE multimodal STQ | Tencent Hy v1.0 | Hugging Face |

El pack Q4_K-Q3_K se posiciona como la variante más ligera de la familia híbrida: 10 GiB menos que la variante NVFP4 de Basalt y 20 GiB menos que Q5_K-Q4_K, a cambio de prescindir de hardware Blackwell. Los datos de KLD para este pack concreto no están detallados en la información aportada, por lo que la comparación cuantitativa de calidad frente a los otros packs no puede cerrarse con cifras.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Licencia Tencent Hy v1.0: es una licencia de tipo "other" con posibles restricciones de uso comercial; debe revisarse el texto completo antes de desplegar en producción.
- Alucinación: como cualquier modelo generativo, no se documentan tasas de alucinación específicas; la cuantización Q3_K en 16 bloques introduce pérdida adicional frente al BF16 original.
- Calidad tras cuantización: los valores de KLD y Top-1 de este pack no están publicados en la información disponible, lo que impide cuantificar su degradación frente a las variantes Q5_K/Q6_K.
- Requisitos de memoria elevados: 71 GiB de RAM y 7,2 GiB de GPU implican que no cabe en una GPU de consumo de 24 GB con el modelo completo en VRAM; se depende del mapeo de Engram en SSD, con latencia ligada al almacenamiento NVMe.
- Compatibilidad: está atado al motor Basalt; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Componente no incluido en el cálculo de RAM: el Engram F8_E4M3_RAW de 59,0 GiB se mapea desde disco y su ausencia o degradación del NVMe afectaría al rendimiento.
- Sesgos y contexto máximo: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación del modelo en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- Perfil del autor: https://huggingface.co/florian862-art
- Pack Hy4.1-flash STQ: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Pack Hy4-flash STQ: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Pack híbrido Q5_K-Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack híbrido Q6_K-NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack Basalt NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
