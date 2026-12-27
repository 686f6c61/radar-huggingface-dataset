# florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt

## Resumen

Hy4-flash Hybrid Q5_K/Q4_K Basalt es una cuantización híbrida de precisión mixta del modelo multimodal `tencent/Hy4-flash`, publicada por el usuario `florian862-art` para su uso con el motor de inferencia Basalt (v0.6.3 o superior). El modelo original es un transformer de mezcla de expertos (MoE) con capacidades de visión y texto, desarrollado por Tencent, y esta variante redistribuye la profundidad de cuantización en dos tramos: las 25 capas inferiores en Q5_K y las 16 superiores en Q4_K-Q5_K.

El paquete pesa 159,7 GiB en disco y requiere entre 91,0 y 98,2 GiB de RAM cargada (más unos 7,2 GiB de VRAM), lo que lo sitúa como una opción equilibrada entre el pack de mayor fidelidad (Q6_K/NVFP4) y el compacto (Q4_K/Q3_K). Destaca por ofrecer una divergencia KL media de 0,14435 frente a 0,209 del pack NVFP4 de referencia, es decir, un 30,9 % inferior, y por funcionar en GPUs RTX 30/40/50 sin dependencia de hardware NVFP4.

La relevancia actual radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en estaciones de trabajo con 128-192 GB de RAM y GPUs consumer de gama alta, usando cuantizaciones K-quant soportadas nativamente por Basalt, algo que las alternativas NVFP4 restringen a GPUs Blackwell.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Híbrida por capas: Q5_K (25 capas) y Q4_K-Q5_K (16 capas); componente Engram en F8_E4M3_RAW sin pérdida |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | Basalt (paquete nativo del motor Basalt); cuantización derivada del checkpoint BF16 original |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada de imagen y texto, según los tags del repositorio y el pipeline `image-text-to-text`. El checkpoint original está distribuido en 148 shards en BF16. Esta variante no entrena el modelo, sino que aplica cuantización determinista y sin calibración directamente desde esos pesos BF16, redistribuyendo la precisión por capas: las 25 capas inferiores en Q5_K y las 16 superiores en Q4_K-Q5_K. Además, mantiene un componente Engram de 59,0 GiB en F8_E4M3_RAW sin pérdida, mapeado en memoria desde SSD NVMe y sin ocupar RAM.

La innovación técnica más destacable de este pack es la estrategia de precisión mixta por profundidad, que reduce el tamaño en disco un 5,8 % respecto al pack Q6_K/NVFP4 (159,7 GiB frente a 169,6 GiB) y libera 37 slots de expertos extra en VRAM (242 frente a 205). En el entrenamiento del modelo original no se dispone de información sobre número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (pipeline image-text-to-text).
- Comprensión de imágenes combinada con instrucciones en texto.
- Capacidades de mezcla de expertos con enrutamiento dinámico (MoE).
- Soporte multilingüe limitado a inglés y chino.
- Ejecución en GPUs RTX 30/40/50 mediante el motor Basalt con soporte CUDA para Q5_K en down-projection.
- Modo multi-GPU con `--gpu-mode split` y `--parallel N` para reparto de expertos.
- No se dispone de información sobre tool calling, uso de agentes o modos de razonamiento extendido en la documentación proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir imágenes de producto o capturas de pantalla junto a texto gracias a su pipeline image-text-to-text, y gestionar conversaciones en inglés o chino en un entorno de estación de trabajo con 128 GB de RAM.
- Análisis de documentos con imágenes: extracción y descripción de contenido visual en flujos de trabajo internos usando el motor Basalt y la cuantización Q5_K, que mantiene una divergencia KL de 0,14435 frente al modelo BF16.
- Despliegue en estaciones de trabajo con RTX 3090/4090: el pack funciona sin hardware NVFP4, lo que permite ejecutar un MoE multimodal grande en GPUs Ampere o Ada con 128-192 GB de RAM de sistema.
- Inferencia distribuida en dos GPUs: gracias al soporte `--gpu-mode split` con balanceo dinámico por enrutamiento, se puede dividir el modelo entre dos GPUs para repartir los 242 slots de expertos en VRAM.
- Prototipado de aplicaciones de visión en inglés/chino: para equipos que necesiten un modelo multimodal MoE con licencia Tencent Hy, este pack ofrece una alternativa más ligera que el Q6_K/NVFP4 con pérdida de calidad medida y controlada.
- Evaluación de cuantizaciones: el pack incluye datos de KLD y Top-1 (88,86 %) medidos con `basalt-bench`, lo que lo hace útil como referencia reproducible para comparar estrategias de cuantización híbrida.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del autor con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 25.500 filas, con una perplejidad base de 18,4162:

| Pack | Tamano en disco | RAM cargada | KLD medio (100 ch) | KLD p99 | Top-1 |
|---|---|---|---|---|---|
| 25L-Q6_K / 16L-NVFP4 | 169,6 GiB | 100,0 GiB (107,2 total) | 0,13973 | 2,4752 | 89,29 % |
| 25L-Q5_K / 16L-Q4_K-Q5_K (este pack) | 159,7 GiB | 91,0 GiB (98,2 total) | 0,14435 | 2,4083 | 88,86 % |
| Basalt Hy4-flash-NVFP4 | 147,8 GiB | 77,8 GiB (85,4 total) | 0,209 | ~3,21 | 86,14 % |
| 25L-Q4_K / 16L-Q3_K (compacto) | 139,7 GiB | 71,0 GiB (78,2 total) | 0,23735 | 3,7949 | 85,08 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM del sistema: 91,0 GiB cargados (98,2 GiB en total), recomendado 128-192 GB; el componente Engram de 59,0 GiB se mapea desde SSD NVMe sin ocupar RAM.
- VRAM: aproximadamente 7,2 GiB adicionales en GPU; el pack ocupa 242 slots de expertos en VRAM frente a 205 del Q6_K/NVFP4.
- GPUs compatibles: RTX 30/40/50 (Ampere, Ada y Blackwell) sin dependencia de hardware NVFP4; también estaciones de trabajo NVIDIA con 128 GB o más de RAM.
- No cabe en GPUs consumer de gama media por el requisito de RAM del sistema; para 96 GB de RAM existe el pack compacto Q4_K/Q3_K (78,2 GiB totales) y para 64 GB con spill a NVMe.
- Opciones de despliegue: motor Basalt v0.6.3 o superior con soporte oficial upstream para este pack; multi-GPU con `--gpu-mode split` y `--parallel N`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / pack | Tamano en disco | RAM cargada | KLD medio | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-flash Hybrid Q5_K/Q4_K (este pack) | 159,7 GiB | 91,0 GiB (98,2 total) | 0,14435 | 88,86 % | Tencent Hy v1.0 | Basalt v0.6.3+ |
| Hy4-flash Hybrid Q6_K/NVFP4 | 169,6 GiB | 100,0 GiB (107,2 total) | 0,13973 | 89,29 % | Tencent Hy v1.0 | Basalt stock, requiere NVFP4 |
| Hy4-flash-NVFP4 (Basalt stock) | 147,8 GiB | 77,8 GiB (85,4 total) | 0,209 | 86,14 % | Tencent Hy v1.0 | Basalt stock (Blackwell) |
| Hy4-flash Hybrid Q4_K/Q3_K (compacto) | 139,7 GiB | 71,0 GiB (78,2 total) | 0,23735 | 85,08 % | Tencent Hy v1.0 | Basalt v0.6.3+ |

## Limitaciones y advertencias

- Sesgos conocidos: no se ha documentado información sobre sesgos del modelo base ni de esta cuantización.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización introduce pérdida adicional medida por KLD (0,14435 frente a ~0 del BF16), con p99 de 2,4083, lo que implica colas de error en casos extremos.
- Limitaciones de idioma: solo inglés y chino; no hay soporte declarado para castellano.
- Restricciones de licencia: Tencent Hy License v1.0, licencia "other" con condiciones propias; revisar el texto antes de uso comercial.
- Caveats de producción: el pack requiere Basalt v0.6.3 o superior y no es compatible con motores como llama.cpp, vLLM u Ollama; el componente Engram necesita SSD NVMe accesible en tiempo de ejecución; el requisito de 128 GB de RAM lo excluye de máquinas de consumo convencionales.
- No se dispone de información sobre longitud de contexto, parámetros totales/activos ni datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Informe de precisión: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- Pack Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack Q4_K/Q3_K compacto: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Pack STQ de Hy4-flash: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Pack STQ de Hy4.1-flash: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Pack NVFP4 de Basalt: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Pull requests relevantes: https://github.com/jesdga95/basalt/pull/1239 , https://github.com/jesdga95/basalt/pull/938 , https://github.com/jesdga95/basalt/pull/1225 , https://github.com/jesdga95/basalt/pull/955
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
