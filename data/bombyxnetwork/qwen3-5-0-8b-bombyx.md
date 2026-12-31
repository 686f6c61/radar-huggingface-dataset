# BombyxNetwork/Qwen3.5-0.8B-bombyx

## Resumen

Qwen3.5-0.8B-bombyx es una versión cuantizada y empaquetada del modelo Qwen/Qwen3.5-0.8B (revisión upstream `2fc06364715b967f1860aea9cf38778875588b17`), publicada por BombyxNetwork el 28 de diciembre de 2026. Su objetivo es ofrecer una variante de 0,8 B parámetros lista para ejecución en móvil y edge, con cuantización int7 calibrada mediante SmoothQuant y un formato binario compacto propio (`.bxm`) orientado a Metal en dispositivos Apple.

El modelo conserva los 752.393.024 parámetros del modelo base (24 capas, según la model card) y aplica escalas de migración SmoothQuant (`alpha = 0.30`, `alpha_down = 0.50`) sobre 162 proyecciones lineales, plegadas en pesos `bfloat16` estándar de Hugging Face sin coste en tiempo de ejecución. Además del empaquetado móvil, el repositorio incluye los safetensors en bf16 y las escalas de calibración.

La relevancia de esta ficha radica en que el autor publica métricas de precisión y rendimiento medidas en hardware concreto (iPhone 14 Pro con A16 y Apple M4 Max), algo poco habitual en cuantizaciones de terceros, y mantiene compatibilidad con la versión v1 ya distribuida en aplicaciones móviles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (tipo `qwen3_5_text`), 24 capas según la model card; detalles de atención no disponibles |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens de entrada; 512 tokens máximos de salida (límites de la pasarela) |
| Tipos de cuantización | int7 con SmoothQuant (perfil `w8a8-int7-pouw-all`, 150 capas lineales int7); pesos bf16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), `.bxm` (formato binario móvil de Bombyx), `smoothquant-0.8b.scales.safetensors` |

## Arquitectura y entrenamiento

No se ha publicado información sobre el entrenamiento del modelo base Qwen/Qwen3.5-0.8B en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí documenta el autor es el proceso de cuantización: se aplican escalas de migración SmoothQuant offline sobre 162 proyecciones lineales repartidas en las 24 capas, con hiperparámetros `alpha = 0.30` y `alpha_down = 0.50`. Estas escalas se pliegan en los pesos `bfloat16` estándar y se empaquetan en el binario `.bxm` de 964,7 MiB, de modo que la inferencia no añade sobrecoste de escalado en tiempo de ejecución.

El perfil de kernel empleado es `pouw-int7-all-profile4` (`w8a8-int7-pouw-all`) con 150 capas lineales en int7, y el modelo incluye lógica de Proof-of-Useful-Work (PoUW) con minado sobre la fase de prefill (`m >= 74`) en int7 bit-exacto. Se publican también las sumas SHA-256 de todos los artefactos y un `manifest.v2.json` con el hash de los pesos, lo que permite verificación de integridad en despliegues.

## Capacidades

- Generación de texto en modo conversacional y de continuación (pipeline `text-generation`), heredada del modelo base Qwen3.5-0.8B.
- Cumplimiento de formato JSON: la model card reporta `json_valid` de 0,9800 en su evaluación de 800 tareas, lo que lo hace apto para salidas estructuradas.
- Ejecución de Proof-of-Useful-Work (PoUW) en int7 bit-exacto durante el prefill, con minado habilitado para `m >= 74`.
- Ejecución en Metal con un único command buffer, orientada a Apple Silicon y dispositivos móviles.
- Compatibilidad de tokenizador verificada por hash (`tokenizer.json`, SHA-256 `5f9e4d49...`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Inferencia local en aplicaciones iOS: el paquete `.bxm` de 964,7 MiB se carga en 1,12 s en un iPhone 14 Pro con 1.023 MiB de memoria pico y genera entre 28,4 y 32,3 tok/s, lo que permite asistentes de texto sin conexión.
- Autocompletado y resúmenes en el dispositivo: con 8.192 tokens de entrada y hasta 512 de salida por petición, el modelo cubre tareas de transformación de texto de longitud media sin salir del terminal.
- Generación de salidas JSON estrictas: el 0,9800 de `json_valid` medido en el banco de 800 tareas de M1 lo hace adecuado para extracción de campos y relleno de formularios en clientes móviles.
- Segmentación de lotes en el gateway de Bombyx: los límites publicados (64 líneas por lote, 8.192 tokens de entrada) permiten procesar colas de documentos cortos con facturación de 0,001 BOMX/1k tokens de entrada y 0,004 BOMX/1k de salida.
- Procesamiento en escritorio Apple Silicon: sobre M4 Max el modelo carga en menos de 0,4 s con ~1,0 GiB de memoria pico y 153,3–176,8 tok/s, viable para servidores de inferencia ligeros por lotes.
- Integración de Proof-of-Useful-Work en nodos móviles: el minado bit-exacto int7 sobre el prefill permite que la inferencia realizada por el usuario contribuya a la red Bombyx sin pasos adicionales.
- Migración sin interrupción de aplicaciones móviles v0.1.0/v0.1.1: el repositorio conserva el paquete v1 (`qwen3.5-0.8b.bxm`) y su `manifest.json`, de modo que instalaciones existentes siguen verificando mientras los nuevos clientes adoptan la v2.

## Benchmarks y rendimiento

Precisión medida por el autor en su banco "Bombyx M1 800-Task Full Eval":

| Variante | Macro (800 tareas) | `field_f1` | `json_valid` | KL de calibración (2.048 tok) | Coincidencia top-1 frente a BF16 |
|---|---:|---:|---:|---:|---:|
| Upstream BF16 | 0,0552 | 0,0095 | 0,9750 | 0,0000 | 100,00 % |
| int7 ingenuo (`v1`) | 0,0663 | 0,0762 | 0,9525 | 0,1922 | 53,37 % |
| SmoothQuant int7 (`v2`) | 0,0732 (+0,69 pp) | 0,1095 (+3,33 pp) | 0,9800 (+2,75 pp) | 0,0730 (−62,0 %) | 59,81 % |

Rendimiento medido en Metal:

| Dispositivo | Runtime | Tiempo de carga | Memoria pico | Velocidad de decodificación | Minado en prefill |
|---|---|---:|---:|---|---|
| iPhone 14 Pro (A16) | Bombyx Metal (un command buffer) | 1,12 s | 1.023 MiB | 28,4–32,3 tok/s | int7 PoUW bit-exacto (estado térmico nominal) |
| Apple M4 Max | Bombyx Metal | < 0,4 s | ~1,0 GiB | 153,3–176,8 tok/s | int7 PoUW bit-exacto |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros.

## Requisitos de hardware

- Memoria pico de inferencia: 1.023 MiB en iPhone 14 Pro con el paquete `.bxm` v2; ~1,0 GiB en Apple M4 Max. La memoria se deriva del binario de 964,7 MiB más buffers de runtime.
- El `model.safetensors` en bf16 ocupa 1.435,1 MiB, por lo que ejecutar la variante bf16 sin empaquetar requiere del orden de 1,5–2 GiB (estimación por tamaño de archivo; no medida por el autor).
- GPU soportadas explícitamente: Apple Silicon con Metal (medido en A16 del iPhone 14 Pro y M4 Max). No se documenta soporte CUDA ni ROCm.
- Encaje en GPU de consumo: sí, en equipos Apple con Metal y memoria unificada; no hay datos para GPU NVIDIA/AMD.
- Runtimes: Bombyx Metal (librería `bombyx`), con compatibilidad de artefactos para las apps móviles Bombyx v0.1.0 y v0.1.1. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 28,4–32,3 tok/s en A16 y 153,3–176,8 tok/s en M4 Max; tiempos de carga de 1,12 s y menos de 0,4 s respectivamente.
- Límites de servicio del gateway: 8.192 tokens de entrada, 512 de salida, 64 líneas por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión medida frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-bombyx v2 (int7 SmoothQuant) | 752.393.024 | 8.192 entrada / 512 salida | 59,81 % top-1; KL 0,0730; `json_valid` 0,9800 | Apache-2.0 | Hub de Hugging Face (formato `.bxm` y safetensors) |
| Qwen3.5-0.8B-bombyx v1 (int7 ingenuo) | 752.393.024 | no disponible en la información consultada | 53,37 % top-1; KL 0,1922; `json_valid` 0,9525 | Apache-2.0 | Conservado en el mismo repositorio |
| Qwen/Qwen3.5-0.8B (bf16) | 752.393.024 | no disponible en la información consultada | Referencia (100,00 % top-1) | Apache-2.0 | Hub de Hugging Face |
| Otras cuantizaciones int4/int8 de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluación publicada indica una coincidencia top-1 de solo el 59,81 % frente al modelo BF16 y un `field_f1` de 0,1095; la degradación respecto al original es sustancial y conviene validar tareas específicas antes de sustituirlo.
- El banco de evaluación ("Bombyx M1 800-Task Full Eval") es un conjunto propio del autor, no un benchmark estándar de la comunidad, y no se detalla su composición; los resultados no son directamente comparables con MMLU, HumanEval o GSM8K.
- El modelo está empaquetado en el formato propietario `.bxm`, por lo que la ejecución móvil depende de la librería `bombyx`; fuera de su ecosistema solo está disponible la variante safetensors en bf16.
- No se documentan idiomas soportados ni evaluación multilingüe; no debe asumirse cobertura de idiomas distinta a la del modelo base, que tampoco se detalla aquí.
- Los límites de la pasarela (8.192 tokens de entrada y 512 de salida) restringen contextos largos, aun si la arquitectura base admitiera más.
- El minado PoUW durante el prefill es una capacidad dependiente de la infraestructura de Bombyx (kernel `pouw-int7-all-profile4`), y las velocidades publicadas se midieron en estado térmico nominal; en uso sostenido en móvil cabe esperar reducción por thermal throttling.
- Riesgo de alucinación y sesgos del modelo base no cuantificados en la documentación disponible; con 0,8 B parámetros, la fiabilidad en razonamiento complejo es limitada.
- Licencia Apache-2.0, que permite uso comercial y modificación siempre que se mantengan los avisos de atribución y el archivo de licencia; no se documentan restricciones adicionales del autor de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BombyxNetwork/Qwen3.5-0.8B-bombyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio con checksums y manifiestos: https://huggingface.co/BombyxNetwork/Qwen3.5-0.8B-bombyx/tree/main (incluye `SHA256SUMS.txt`, `manifest.json` y `manifest.v2.json`)
- Paper, blog, repositorio de código y demo: no disponibles en la información consultada
