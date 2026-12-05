# ahrazzle/silinemotron35-30b-v2

## Resumen

SiliNemotron-3.5 30B-A3B v2 es una cuantización empaquetada del modelo `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, publicada por el usuario ahrazzle. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado y archivado en un formato binario propietario denominado `.slqw v5` (single-file, con códecs de compresión por bloques). El objetivo declarado es ejecutar un modelo híbrido de 30B parámetros totales con 3B activos dentro de un envelope de 8 GiB de VRAM y 31 GiB de RAM de host, algo que con pesos BF16 sería imposible en hardware de consumo.

El modelo base es un transformer híbrido con 23 capas Mamba-2, 23 capas MoE con activación ReLU^2 y 6 capas de atención GQA, con 52 capas totales, dimensión oculta de 2688 y vocabulario de 131072 tokens. La arquitectura MoE emplea 128 expertos con top-6 activos. El empaquetado se realizó en una GPU en la nube, pero las comprobaciones de dequantización zero-shot se hicieron en CPU; el ajuste real a 8 GiB de VRAM, el throughput de decodificación y el comportamiento de la caché KV están explícitamente sin verificar según la model card.

La relevancia de esta ficha es doble: por un lado documenta un intento de comprimir un modelo grande para hardware modesto; por otro, es un caso de estudio de las advertencias que acompañan a las cuantizaciones agresivas no validadas en runtime. La licencia heredada es OpenMDW-1.1, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 23 capas Mamba-2 + 23 capas MoE (ReLU^2) + 6 capas GQA; 52 capas totales |
| Parametros totales | 30B (modelo base); 3B activos por token |
| Parametros activos | 3B (MoE con 128 expertos, top-6) |
| Longitud de contexto | 65536 tokens (objetivo de runtime, no verificado en Stage-2) |
| Tipos de cuantizacion | Códecs `.slqw v5`: `D4_SHIFT256_H64` (2.125 bpw), `D4_4D4STAR_H64` (1.5625 bpw), `E8_H64` (4.125 bpw), `MXFP8_G32` (8.25 bpw), `FP32_RAW` |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (heredada del modelo base NVIDIA) |
| Formato de pesos | Archivo binario único `.slqw` (8.2218 GiB), librería `custom-cuda`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas de espacio de estados (Mamba-2) con capas de mezcla de expertos (MoE) y un pequeño bloque de atención con query grouping (GQA). La geometría declarada en la cabecera del archivo es de 52 capas, dimensión oculta 2688 y vocabulario de 131072 tokens. La MoE utiliza 128 expertos con activación ReLU^2 y top-6 por token, lo que explica los 3B parámetros activos sobre 30B totales. La model card menciona 270 tensores `mtp` (multi-token prediction) que fueron eliminados durante el empaquetado, lo que convierte este checkpoint en text-only y desactiva cabeceras auxiliares del modelo original.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no hay datos sobre número de tokens, composición del dataset, ni si hubo RLHF o DPO. La innovación técnica de esta publicación no está en el entrenamiento sino en el empaquetado: un archivo binario único con cabecera verificable (CRC-32 y SHA-256), códecs de cuantización por bloques con tasas de 1.5625 a 8.25 bits por peso, y verificaciones de SQNR zero-shot sobre tensores muestreados. Los resultados de SQNR son modestos: mínimo de 9.9361 dB en un tensor `D4_SHIFT256_H64`, media de 15.2314 dB para tensores cuantizados (sin contar `FP32_RAW`) y 36.1736 dB en media global, con cero valores no finitos.

## Capacidades

- Generación de texto: es la única modalidad soportada; el checkpoint es explícitamente text-only.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Nemotron 3.5 Lightning, no verificadas en esta cuantización.
- Generación de código: presumiblemente heredada del modelo base, sin benchmarks publicados para esta versión.
- Tool calling / function calling: no documentado en la información disponible.
- Agentes y razonamiento multi-paso: no documentado; los tensores `mtp` fueron eliminados, lo que puede afectar a decodificación especulativa multi-token.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno).
- Modo thinking: no documentado en la model card.
- Visión, audio o vídeo: no soportado (modalidad text-only declarada).

## Casos de uso

- Experimentación con cuantización extrema en hardware de consumo: el caso de uso más realista es evaluar si un modelo de 30B con 3B activos puede ejecutarse en 8 GiB de VRAM; útil para investigadores que estudian el compromiso entre tasa de bits y calidad.
- Investigación sobre códecs de compresión de pesos: los códecs `D4_SHIFT256_H64`, `E8_H64` y `D4_4D4STAR_H64` son objeto de estudio en sí mismos; el archivo permite reproducir las verificaciones de SQNR y comparar con otras técnicas de cuantización.
- Despliegue en estaciones de trabajo con GPU Ampere de 8 GiB: si la evaluación de Stage-3 confirma el ajuste, permitiría servir generación de texto en GPUs como RTX 3060 Ti o RTX 3070, algo inviable con el modelo en BF16.
- Prototipado de pipelines de generación de texto en entornos con RAM de host abundante (31 GiB) y VRAM limitada: el modelo puede cargarse en CPU y descargar capas a GPU según disponibilidad.
- Auditoría de licencias y cumplimiento: el repositorio incluye el texto completo de OpenMDW-1.1 y el aviso de copyright de NVIDIA, útil como referencia para redistribuciones de pesos derivados.
- Reproducibilidad de verificaciones criptográficas: el archivo `SHA256SUMS` y los receipts permiten validar la integridad del binario en pipelines de CI, un caso poco común en modelos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta métricas de fidelidad de cuantización (SQNR, RMSE, error absoluto máximo) sobre tensores muestreados, no benchmarks de tareas:

| Codec | Tensor | SQNR (dB) | RMSE | Max Abs Err |
|---|---|---|---|---|
| `E8_H64` | `backbone.layers.3.mixer.gate.weight` | 17.8878 | 0.007685 | 0.046387 |
| `FP32_RAW` | `backbone.layers.4.norm.weight` | 99.0000 | 0.000000 | 0.000000 |
| `D4_SHIFT256_H64` | `backbone.layers.3.mixer.experts.100.down_proj.weight` | 9.9361 | 0.005857 | 0.030273 |
| `E8_H64` | `backbone.layers.6.mixer.gate.weight` | 17.8704 | 0.006494 | 0.035645 |

La perplejidad de lenguaje causal completa, la recuperación LoRA con K=1 y la ejecución en GPU Ampere de 8 GiB figuran como `NOT_RUN_IN_STAGE2`.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GiB (objetivo declarado del empaquetado, no verificado en runtime).
- RAM de host: 31 GiB (envelope declarado junto a la VRAM).
- GPU recomendadas: no hay recomendaciones oficiales; el target declarado es hardware Ampere de 8 GiB (RTX 3060 Ti, RTX 3070, RTX 3070 Ti, A2000, etc.).
- ¿Cabe en GPU de consumo? Sí según el diseño del archivo, pero el ajuste real está sin verificar.
- Opciones de despliegue: la librería es `custom-cuda`, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI. Requiere un runtime propio para descomprimir los códecs `.slqw v5`.
- Latencia y throughput: no disponibles; la model card indica que el throughput de decodificación y el comportamiento de la caché KV están pendientes de evaluación en Stage-3.
- Perfil energético: no registrado (telemetría NVML ausente), marcado como `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| SiliNemotron-3.5 30B-A3B v2 | 30B totales / 3B activos | 65536 (no verificado) | OpenMDW-1.1 | `.slqw` custom | Cuantización no validada en runtime |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B (BF16) | 30B totales / 3B activos | no disponible en la información | OpenMDW-1.1 | safetensors | Modelo base oficial |
| Alternativas de 30B en 8 GiB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Cuantización no validada en runtime: el ajuste a 8 GiB de VRAM, el throughput, la caché KV y la precisión end-to-end en tareas figuran como `NOT_RUN_IN_STAGE2`; no hay garantía de que el modelo funcione en el hardware objetivo.
- Calidad de cuantización modesta: SQNR mínimo de 9.9361 dB en tensores `D4_SHIFT256_H64` y media de 15.2314 dB en tensores cuantizados; la degradación de calidad frente al BF16 original es probable aunque no se haya medido en perplejidad.
- Modalidad text-only: los 270 tensores `mtp` fueron eliminados, por lo que no se soportan entradas de imagen, vídeo o audio ni las cabeceras auxiliares del modelo original.
- Formato propietario: el archivo `.slqw v5` no es compatible con safetensors, GGUF ni con los runtimes estándar (vLLM, llama.cpp, Ollama, TGI); requiere un runtime `custom-cuda` específico.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Riesgo de alucinación: no evaluado en esta cuantización; debe asumirse el del modelo base, sin datos publicados.
- Sesgos: no documentados en la información disponible.
- Licencia: OpenMDW-1.1 heredada de NVIDIA; el uso comercial está sujeto a los términos del modelo base, que deben consultarse en el enlace de licencia incluido en el repositorio.
- Madurez del repositorio: 0 descargas y 0 likes, publicado por un autor individual sin validación de la comunidad; tratar como experimento, no como artefacto de producción.
- Telemetría energética ausente: no se pueden hacer afirmaciones sobre eficiencia energética.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/silinemotron35-30b-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia upstream (OpenMDW-1.1): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/blob/a9904d24bcc1d289a1950fa9d2b978c47cf903b9/LICENSE
- Commit fijado del modelo base: a9904d24bcc1d289a1950fa9d2b978c47cf903b9
- Receipt de verificación SQNR: `stage2_sqnr_receipt.json` (SHA-256 `ccf52af7c16840621685e0051bf248b3b914d49f278137da522d1f291a754023`), incluido en el repositorio
- Archivo `SHA256SUMS` y `NOTICE_UPSTREAM_LICENSE.txt`: incluidos en el repositorio
