# florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt

## Resumen

Hy4-flash Hybrid Q6_K/NVFP4 para Basalt es una cuantización híbrida del modelo multimodal Hy4-flash de Tencent, publicada por el usuario florian862-art y pensada para ejecutarse en equipos con 192 GB de RAM y GPUs NVIDIA Blackwell. El pack combina capas en Q6_K y capas en NVFP4 para reducir el espacio en memoria sin perder calidad de forma significativa frente a una cuantización uniforme.

El modelo base es un transformer MoE multimodal con entrada de imagen y texto (pipeline image-text-to-text) y soporte para inglés y chino. La cuantización se construye directamente desde el checkpoint BF16 oficial de Tencent mediante redondeo determinista y sin datos de calibración, y es compatible con versiones estándar del motor Basalt sin necesidad de parches.

Su relevancia actual radica en que permite desplegar un modelo MoE multimodal de gran tamaño en estaciones de trabajo con 192 GB de RAM, reduciendo la KLD media un 33,1 % respecto al pack NVFP4 de referencia y elevando el Top-1 un 3,15 puntos porcentuales, con un ahorro de 14 GiB de RAM y una velocidad entre un 20 % y un 25 % mayor que la cuantización completa a 41 capas en Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); cuantizacion hibrida por capas: 25 capas Q6_K y 16 capas NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, NVFP4, Q8_0, BF16 y F8_E4M3_RAW (formato .basalt v2) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License v1.0 (etiqueta `other`, `tencent-hy-license`) |
| Formato de pesos | `.basalt` v2 (libreria `basalt`); tamano del repo 182,1 GB |

## Arquitectura y entrenamiento

El modelo base Hy4-flash, desarrollado por Tencent, es un transformer MoE con capacidades multimodales de entrada de imagen y texto. El pack cuantizado conserva la estructura de 41 capas del modelo original, pero aplica un esquema híbrido de precisión: 25 capas en Q6_K (las comprendidas en los bloques L01–08 y L17–33, seleccionadas mediante un barrido de sensibilidad de 5 bloques) y las 16 restantes en NVFP4. Un componente Engram de 59,0 GiB en F8_E4M3_RAW se mantiene mapeado en memoria (`mmap`) sobre SSD NVMe, por lo que no consume RAM.

La cuantización se realizó de forma determinista y no calibrada directamente desde el checkpoint BF16 oficial de Tencent, sin datos de calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base completo está documentado en el repositorio de Basalt, incluida una referencia al informe de precisión de Hy4-flash.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Procesamiento de conversaciones con imagen de entrada (pipeline image-text-to-text).
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución en motor Basalt con soporte multi-GPU (`--gpu-mode split` con equilibrio dinámico ponderado por enrutamiento y `--parallel N`).
- Compatibilidad con kernels CUDA/AVX2 de la pila STQ-Trellis de Basalt.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Análisis de documentos con imagen en estaciones de trabajo: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con instrucciones en inglés o chino, aprovechando el pipeline image-text-to-text para extraer y resumir información.
- Asistencia técnica bilingüe inglés-chino: adecuado para equipos que gestionan documentación y consultas en ambos idiomas sin necesidad de modelos separados.
- Procesamiento de imagen en entornos con memoria limitada a 192 GB: el pack híbrido permite ejecutar un MoE multimodal grande donde una cuantización completa en Q6_K (184 GiB) resultaría demasiado ajustada.
- Despliegue en configuraciones multi-GPU con Basalt: el soporte de `--gpu-mode split` y `--parallel N` permite distribuir la carga entre varias GPUs NVIDIA Blackwell con equilibrio dinámico.
- Evaluación de calidad de cuantización: útil como referencia para comparar KLD y Top-1 frente a otros packs (Q5_K/Q4_K, NVFP4 de Basalt o Q4_K/Q3_K) en pipelines de validación de cuantizaciones.
- Prototipado de aplicaciones multimodales en investigación: la compatibilidad con Basalt estándar y el formato `.basalt` v2 facilitan la integración en entornos experimentales sin parches del motor.
- Servicio de inferencia con caché en disco: el componente Engram de 59 GiB mapeado en NVMe permite reducir el consumo de RAM en servidores con almacenamiento rápido.

## Benchmarks y rendimiento

Los datos disponibles proceden de `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` sobre 25.500 filas con una perplejidad base de 18,4162.

| Pack | Tamano en disco | RAM cargada (+ ~7,2 GiB GPU) | KLD 100-ch ↓ | p99 KLD ↓ | Top-1 ↑ |
|---|---|---|---|---|---|
| 25L-Q6_K / 16L-NVFP4 (este pack) | 169,6 GiB | 100,0 GiB (107,2 total) | 0,13973 | 2,4752 | 89,29 % |
| 25L-Q5_K / 16L-Q4_K-Q5_K | 159,7 GiB | 91,0 GiB (98,2 total) | 0,14435 | 2,4083 | 88,86 % |
| Hy4-flash-NVFP4 (Basalt) | 147,8 GiB | 77,8 GiB (85,4 total) | 0,209 | ~3,21 | 86,14 % |
| 25L-Q4_K / 16L-Q3_K (compacto) | 139,7 GiB | 71,0 GiB (78,2 total) | 0,23735 | 3,7949 | 85,08 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM recomendada: 192 GB; con 128 GB el pack queda muy ajustado.
- RAM cargada: 100,0 GiB más aproximadamente 7,2 GiB en GPU (107,2 GiB en total).
- Almacenamiento: 169,6 GiB en disco para los pesos; el componente Engram de 59,0 GiB puede residir en SSD NVMe mediante `mmap`.
- GPU: recomendadas NVIDIA Blackwell; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- No cabe en GPUs de consumo convencionales por el requisito de RAM y VRAM combinado.
- Opciones de despliegue: motor Basalt en versiones estándar (sin parches), con soporte multi-GPU mediante `--gpu-mode split` y `--parallel N`.
- Rendimiento relativo: aproximadamente un 20–25 % más rápido que la cuantización completa de 41 capas en Q6_K, según el autor.
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | RAM cargada | KLD 100-ch | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4-flash Hybrid Q6_K/NVFP4 (este pack) | 169,6 GiB | 100,0 GiB | 0,13973 | 89,29 % | Tencent Hy License v1.0 | Hugging Face, compatible con Basalt estándar |
| Hy4-flash Hybrid Q5_K/Q4_K | 159,7 GiB | 91,0 GiB | 0,14435 | 88,86 % | Tencent Hy License v1.0 | Hugging Face, Basalt > v0.6.2 |
| Hy4-flash-NVFP4 (Basalt) | 147,8 GiB | 77,8 GiB | 0,209 | 86,14 % | Tencent Hy License v1.0 | Hugging Face, pack oficial de Basalt |
| Hy4-flash Hybrid Q4_K/Q3_K | 139,7 GiB | 71,0 GiB | 0,23735 | 85,08 % | Tencent Hy License v1.0 | Hugging Face, compatible con Basalt estándar |

## Limitaciones y advertencias

- La licencia Tencent Hy v1.0 es de tipo `other`; es necesario revisar sus términos antes de cualquier uso comercial.
- El modelo solo soporta inglés y chino; no se ha documentado cobertura de otros idiomas.
- Al ser una cuantización, introduce pérdida de calidad frente al checkpoint BF16 original; la KLD media es de 0,13973 y el p99 de 2,4752.
- El requisito de 192 GB de RAM limita su despliegue a estaciones de trabajo o servidores; con 128 GB el margen es mínimo.
- La cuantización se generó sin datos de calibración, lo que puede afectar de forma desigual a capas no incluidas en la selección de sensibilidad.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en contextos largos.
- El pack depende del motor Basalt y del formato `.basalt` v2; no es directamente utilizable en otros runtimes como llama.cpp, vLLM u Ollama.
- El componente Engram requiere almacenamiento NVMe para el mapeo en memoria; sin él, el consumo de RAM aumenta.
- El autor recomienda packs más recientes (Hy4.1-flash STQ y Hy4-flash STQ 4.000 bpw) con mejor relación calidad/tamano; este pack se mantiene por compatibilidad con versiones estándar de Basalt.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4-flash
- Modelo base cuantizado (Basalt): https://huggingface.co/jesdga/Hy4-flash-Basalt
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md
- Informe de precisión Hy4-flash: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md
- Pack alternativo Hy4.1-flash STQ: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Pack alternativo Hy4-flash STQ: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Pack alternativo Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack alternativo Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Pull requests del autor en Basalt: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Ko-fi del autor: https://ko-fi.com/florian862art
