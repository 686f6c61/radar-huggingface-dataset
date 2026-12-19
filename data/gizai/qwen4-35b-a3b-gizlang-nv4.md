# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos por token, arquitectura MoE) publicado por el usuario gizai en Hugging Face. El modelo base es propiedad de Qwen y se distribuye bajo licencia Apache-2.0; esta variante lo empaqueta en el formato propietario gizstack, con cuantizacion FP4 en la rama principal y ramas alternativas en cb3 (3 bits con codebook) y FP8.

La relevancia de esta ficha es doble: por un lado, ofrece una via de despliegue local de un modelo MoE multimodal de 35B en GPUs de consumo (desde 8 GB de VRAM en portatiles hasta 32 GB o multi-GPU), con decodificacion especulativa incluida (DFlash 2 y MTP nativo de Qwen4) y soporte de vision, video, tool calling y APIs compatibles con OpenAI, Anthropic y MCP. Por otro, introduce una advertencia importante: no es un checkpoint estandar y no se carga con vLLM, Transformers ni llama.cpp, sino exclusivamente mediante el runtime `giz serve` de GizStack.

El paquete pesa 34,15 GB en la rama `fp4` y requiere al menos 32 GB de RAM de sistema. La model card reporta velocidades de 114,5 tok/s en un portatil con 8 GB hasta 439,1 tok/s en una RTX 5090 en solitario y 9.170 tok/s con 32 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, con vision-language y decodificacion especulativa |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) por token |
| Longitud de contexto | Hasta 262K en H100 (segun model card); 77K con NIAH en cache caliente |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3), cb3 (3 bits con codebook), FP8 E4M3; KV seleccionable en 16, 8, 4, 2 y nv4 |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos); el binario `@giz/llm` es closed-source con licencia gratuita de GizStack Inference |
| Formato de pesos | gizstack safetensors (no compatible con vLLM, Transformers ni llama.cpp); `quant_method: gizstack` en config.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. Esta variante anade capacidades multimodales (image-text-to-text) con entradas de imagen y video multi-frame bajo demanda, y soporte de decodificacion especulativa mediante dos drafters incluidos en el paquete: DFlash 2 (396 MB) y el MTP nativo de Qwen4 (503 MB), ademas de modo autoregresivo puro (`--drafts 0`) y drafting por recall de contexto.

La cuantizacion es el eje tecnico de esta publicacion. La rama `fp4` (main, 34,15 GB) usa valores E2M1 con escalas de bloque E4M3 en el orden de carriles propio de gizstack y una escala por fila; la rama `cb3` (20,3 GB) usa expertos de 3 bits con codebook, backbone FP4, cabeza F8 y n-gramas Q2_0 (6,4 GB); la rama `fp8` (49,79 GB) usa lineales y cabeza en FP8 E4M3. Las tres ramas comparten el drafter DFlash 2, el modulo MTP, los n-gramas Q4_0 y el modulo visual, y solo difieren en `model.safetensors` y `mtp/model.safetensors`.

La model card no proporciona datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. Si se menciona una innovacion destacable: el `--script-guard`, activado por defecto, que reduce las fugas de caracteres chinos entre scripts (de 6/11 a 0/11 en Radeon 8060S con NVFP4) sin coste de velocidad, preservando el modo thinking, kanji, hanja entre parentesis y codigo.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con contexto largo (hasta 262K en H100).
- Capacidades multimodales de vision e imagen: entradas image-text-to-text con imagenes y video multi-frame bajo demanda.
- Soporte multilingue: ingles, chino, coreano, japones y otros idiomas (etiqueta `multilingual`).
- Tool calling y function calling, con endpoints compatibles con OpenAI y Anthropic (incluido Claude Code).
- Soporte de agentes y razonamiento multi-paso mediante MCP (Model Context Protocol) y APIs compatibles.
- Modo thinking (etiquetas think) preservado durante el `--script-guard`.
- Decodificacion especulativa con DFlash 2 y MTP nativo, mas modo autoregresivo puro.
- Cache de prefijo compartida en RAM y disco con reutilizacion de KV paged.
- Gestion automatica de VRAM/RAM entre CUDA, ROCm/HIP, Metal, CPU y multi-GPU.
- Liberacion instantanea de VRAM (sleep/unload) y monitorizacion local en `/monitor`.
- Cero telemetria y ejecucion verificable offline.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo gestiona conversaciones multi-turno en ingles, chino, coreano y japones con contexto de hasta 262K tokens, y su cache de prefijo reutilizable reduce la latencia en dialogos largos repetitivos.
- Generacion de codigo en produccion con tool calling: los endpoints compatibles con OpenAI y Anthropic permiten integrarlo en pipelines de CI/CD y agentes de codigo que invocan funciones externas mediante MCP.
- Analisis de documentos con imagenes y video: la entrada image-text-to-text y multi-frame permite procesar capturas, diagramas o fotogramas de video en flujos de extraccion de informacion y resumen.
- Despliegue local en portatiles y estaciones de trabajo: con la rama `cb3` (20,3 GB) o `fp4` (34,15 GB) y 32 GB de RAM de sistema, se puede servir el modelo en GPUs de 8 a 32 GB sin conversion previa.
- Asistentes de programacion integrados en IDE: la compatibilidad con Claude Code y las APIs Anthropic/OpenAI permite sustituir el backend de asistentes existentes por un modelo local sin telemetria.
- Investigacion con modelos MoE cuantizados: el paquete permite comparar FP4, cb3 y FP8 sobre el mismo modelo base con decodificacion especulativa activada o desactivada, y medir impacto de cuantizacion en calidad y throughput.
- Servicio de inferencia de alta concurrencia: en una RTX 5090 con 32 slots y KV en 8 bits, la model card reporta 9.170 tok/s agregados a 32 peticiones concurrentes, adecuado para entornos de prototipado con muchos usuarios.
- Filtrado de codigo y texto con proteccion de scripts: el `--script-guard` evita fugas de caracteres chinos en respuestas en otros idiomas, util en pipelines de generacion de codigo y documentacion tecnica.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Solo se reportan metricas de rendimiento de inferencia de GizBench:

| Metrica | Valor |
|---|---|
| Throughput en portatil 8 GB (RTX 4060 Laptop) | 114,5 tok/s |
| Throughput en RTX 5090 (solo) | 439,1 tok/s |
| Throughput en RTX 5090 (32x concurrencia) | 9.170 tok/s |
| NIAH 77K con cache caliente | 251 ms |
| Contexto maximo en H100 | 262K |
| Reduccion de fugas de scripts con `--script-guard` | 6/11 a 0/11 (Radeon 8060S, NVFP4) |

No se han publicado resultados de benchmarks de calidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- RAM de sistema: minimo 32 GB segun la model card; la rama `cb3` requiere 16-24 GB de RAM.
- VRAM estimada: 16-32 GB+ para `fp4` (34,15 GB de descarga); 12-16 GB para `cb3` (20,3 GB); 48-96 GB para `fp8` (49,79 GB).
- GPUs recomendadas: RTX 5090 (32 GB) con `--slots 64 --kv 8`; RTX 4090 (24 GB) con `--slots 4 --kv 8`; RTX 4070 Ti SUPER o 5080 (16 GB) con `--slots 32 --kv 4`; RTX 4060 Laptop (8 GB) como caso minimo.
- GPUs de datacenter: H100/H200, RTX PRO 6000 y L40S para la rama `fp8`; multi-GPU soportado.
- Aceleradores alternativos: AMD ROCm/HIP (Radeon 8060S), Apple Silicon Metal, CPU y DGX Spark (ARM64).
- Despliegue: exclusivamente mediante `giz serve` de GizStack (binario `@giz/llm`, closed-source). No es compatible con vLLM, Transformers ni llama.cpp.
- Latencia y throughput: ver tabla de benchmarks; el NIAH 77K en cache caliente es de 251 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (esta ficha) | 35B totales / 3B activos | Hasta 262K (H100) | Apache-2.0 (pesos); runtime closed-source | Solo GizStack `giz serve` |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible en la informacion | Apache-2.0 | Hugging Face, formatos estandar |
| Alternativas MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de la misma categoria no esta disponible en la informacion proporcionada. El unico comparable directo identificado es el modelo base Qwen/Qwen4-35B-A3B, del que esta ficha es una cuantizacion empaquetada.

## Limitaciones y advertencias

- No es un checkpoint estandar: vLLM, Transformers y llama.cpp no lo cargan; requiere el runtime `giz serve` de GizStack, cuyo binario `@giz/llm` es closed-source bajo la GizStack Inference Free License.
- La licencia Apache-2.0 aplica a los pesos; el uso del binario de inferencia tiene su propia licencia gratuita que debe revisarse para uso comercial.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- Sesgos conocidos no documentados en la model card.
- El `--script-guard` mitiga fugas de caracteres chinos, pero solo se han reportado resultados en una configuracion concreta (Radeon 8060S, NVFP4); su eficacia en otras combinaciones no esta verificada.
- La cuantizacion FP4 y cb3 puede degradar la calidad frente al modelo base en tareas sensibles; no se aportan datos de evaluacion.
- Requiere 32 GB de RAM de sistema como minimo para la rama principal, lo que excluye equipos con menos memoria aunque tengan GPU adecuada.
- El contexto maximo de 262K solo se reporta en H100; en GPUs de consumo el contexto efectivo depende de la configuracion de KV y de la VRAM disponible.
- El modelo esta etiquetado como multimodal, pero no se detallan limitaciones de resolucion de imagen ni de numero de frames de video.
- La fecha de creacion del repositorio (2026-12-07) y el modelo base Qwen4 son posteriores al conocimiento disponible; los datos proceden exclusivamente de la model card y los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Rama fp4 (main): https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/fp4
- Rama cb3: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/cb3
- Rama fp8: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4/tree/fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de formatos GizStack: https://gizstack.com/docs/platform/llm-formats
- GizStack Inference: https://gizstack.com/inference
- Repositorio Gizlang: https://github.com/gizai/gizlang
- GizBench: https://bench.gizstack.com/models/qwen4-35b-a3b
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Releases de Gizlang: https://github.com/gizai/gizlang/releases/latest
- Paquetes GizStack: https://gizstack.com/packages
- Demo en video: https://youtu.be/SxB13uQ-HUg
