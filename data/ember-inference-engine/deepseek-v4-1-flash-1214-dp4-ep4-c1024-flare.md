# ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE es un paquete precompilado de grafos CUDA firmados para el modelo DeepSeek-V4.1-Flash, distribuido por ember-inference-engine. No es un modelo entrenado desde cero, sino un empaquetado de inferencia optimizado sobre los pesos del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, orientado a despliegues sobre 4 GPU NVIDIA RTX PRO 6000 Blackwell (SM120a) en estaciones de trabajo PCIe sin NVLink.

El paquete resuelve un problema de ingeniería concreto: servir un modelo MoE (Mixture of Experts) con atención MLA (Multi-head Latent Attention) y decodificación especulativa sobre hardware Blackwell mediante el runtime Rust Ember v0.4.1, sin depender de Python, PyTorch ni NCCL. Integra una configuración dual de catálogos (DP4-EP4 + CP4) con hasta C=1024 peticiones concurrentes, 285 grafos CUDA firmados y una política de precisión mixta que combina NVFP4, MXFP8 y BF16 según el subsistema.

Su relevancia actual radica en que demuestra la viabilidad de escalar modelos MoE grandes en clústeres PCIe de 4 tarjetas (sin interconexión NVLink) alcanzando 18.554,6 tok/s a C=1024 y 600 W por tarjeta, con gestión de KV cache híbrida en GDDR7 y memoria host NUMA. El repositorio ocupa 1,2 TB (512,85 GiB lógicos en el paquete).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención MLA (Multi-head Latent Attention), decodificación especulativa y EPLB (elastic shadow) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible explícita; se documentan pruebas NIAH de 32k a 256k tokens |
| Tipos de cuantizacion | NVFP4, W4A8_MX, MXFP8 (dispatch/combine), W4A4-MX prefill, MXFP4, BF16 (atención, DMA y LM head) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y artefacto del paquete); Apache-2.0 (runtime Ember y scripts de exportación) |
| Formato de pesos | safetensors (185 archivos, 512,853 GiB lógicos) junto con grafos CUDA serializados (314,6 MB, 285 grafos) |

## Arquitectura y entrenamiento

El paquete parte del checkpoint MIT deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522). El modelo base sigue una arquitectura MoE con atención MLA; el empaquetado añade la orquestación dual DP4-EP4 + CP4 para servir hasta 1024 peticiones concurrentes, con un catálogo estrecho TP4 para baja concurrencia (≤32). Se emplean 285 grafos CUDA firmados con 11.668 funciones y 6.746 módulos.

La distribución de precisión es granular por subsistema: los pesos MoE en decodificación usan el checkpoint nativo NVFP4 / W4A8_MX con ajuste M64 para SM120a; el dispatch y combine EP usan MXFP8; la atención MLA y la LM head permanecen en BF16 (logits FP32). El prefill MoE usa W4A4-MX / MXFP4 con DMA BF16 sin pérdida. El sistema incluye además una capa de EPLB "Elastic Shadow" con CSF no uniforme k4 que reparte 640 slots de flota (160 por rango, media K=4) sobre 34 capas activas con max_layer_k=14, y un mecanismo de corrección de sesgo del router. Según el autor, el 15,9%–23,9% de las comunicaciones se desvían a rutas remotas y se reducen los envíos por PCIe un 8,3%–12,8%.

## Capacidades

- Generación de texto en modo multi-turno y alto nivel de concurrencia.
- Razonamiento de código: se reportan pruebas de "Multi-Turn Coding Ladder" con miles de turnos y cero fallos.
- Soporte de tool calling y JSON: 32/32 en las pruebas de "wide tools+JSON" según el autor.
- Tareas agénticas multi-paso: 35/36 en el bloque Agentic documentado.
- Capacidades de visión: pipeline image-text-to-text y 2/2 en pruebas de visión.
- Matemáticas: 57/58 (98,3%) en GSM8K con pesos BF16 en atención.
- Contexto largo: pruebas NIAH de 32k a 256k tokens con 8/8 aciertos en prefill en frío.
- Decodificación especulativa con aislamiento de errores por carril.
- KV cache híbrida: ~40,3M tokens calientes en GDDR7 + ~139,7M en host NUMA VMM (~180,0M tokens vivos totales).
- Ritmo de prefill en frío de 49,3–49,8k tok/s a 128k–256k, TTFT de 5,09 s a 256k.
- Offload de tablas Engram (~183,11 GiB) con opción de NVMe.

## Casos de uso

- Servicio de chat de alta concurrencia: la configuración C=1024 permite atender hasta 1024 sesiones simultáneas con 14.670–18.554 tok/s según el perfil de 325 W o 600 W por tarjeta, adecuado para gateways de API con SLA sostenido.
- Asistentes de programación multi-turno: la "Multi-Turn Coding Ladder" documenta miles de turnos con cero fallos y soporte de tool calling, válido para IDE copilot o agentes de refactorización en pipelines.
- Agentes autónomos con tool calling y JSON estricto: 32/32 en pruebas de herramientas amplias y 35/36 en agentic, apto para orquestación de acciones sobre APIs externas.
- Análisis de documentos largos: la ventana efectiva verificada por NIAH hasta 256k con prefill de ~5 s a 256k permite resumir o consultar informes extensos y bases de código grandes.
- RAG de alta escala: los ~180M de tokens KV vivos (GDDR7 + host NUMA) hacen viable mantener contextos concurrentes de múltiples usuarios sin purgas agresivas.
- Atención multimodal image-text-to-text: soporte de visión verificado 2/2 para tareas de descripción o consulta sobre imágenes.
- Evaluación comparativa de motores: el paquete firmado (SHA-256 y package_id verificados) sirve como referencia reproducible para medir rendimiento entre motores de inferencia en Blackwell PCIe.

## Benchmarks y rendimiento

Los datos publicados por el autor, medidos sobre 4× NVIDIA RTX PRO 6000 Blackwell Workstation Edition con PCIe Gen4 ×16, driver 615.71.09 y CUDA 13.4:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Multi-Turn Coding Ladder @ 325 W | C=1 / C=16 / C=64 / C=256 / C=1024 | 582,5 / 1.974,7 / 4.392,2 / 9.606,9 / 14.670,7 tok/s |
| Multi-Turn Coding Ladder @ 600 W | C=1 / C=64 / C=256 / C=1024 | 595,2 / 5.313,0 / 11.968,7 / 18.554,6 tok/s |
| lil-bench @ 325 W | C=1 (0 / 64k / 128k) | 366,8 / 343,6 / 315,5 tok/s |
| lil-bench @ 325 W | C=32 (0 / 64k / 128k) | 2.330 / 2.250 / 2.247 tok/s |
| Prefill en frío | 128k–256k | 49.329 tok/s (128k), 5,09 s TTFT a 256k |
| Paridad de logits vs v0.4.0 | 58/58 | mediana 3e-6, máximo 1,2e-4 |
| GSM8K | BF16 atención | 57/58 (98,3%) |
| Agentic | — | 35/36 |
| wide tools+JSON | — | 32/32 |
| visión | — | 2/2 |
| NIAH 32k–256k | prefill frío | 8/8 (100%) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: ~83,9 GiB por rango (4 rangos) para pesos, 285 grafos CUDA, activaciones y buffers; aproximadamente 335,6 GiB totales en el clúster.
- RAM host: ≥512 GiB para Engram completo en RAM más Host-NUMA VMM; ≥256 GiB si se usa offload NVMe de Engram.
- GPU validadas por el autor: 4× NVIDIA RTX PRO 6000 Blackwell Workstation Edition (SM120a) con PCIe Gen4 o Gen5 ×16 sin NVLink. No está soportado en GPUs consumer (RTX 4090/5090) por tamaño de memoria y arquitectura SM120a.
- Opciones de despliegue: exclusivamente runtime Ember v0.4.1+ (Rust, solo libcuda.so.1, sin Python ni PyTorch ni NCCL). No es compatible con motores estándar como vLLM, llama.cpp, Ollama o TGI.
- Latencia observada: TTFT de 5,09 s a 256k en prefill frío; 0,42–2,79 ms de consolidación en modo Narrow TP4; 0,00 ms de widen.
- Throughput: 14.670,7 tok/s a C=1024 @ 325 W/card y 18.554,6 tok/s a C=1024 @ 600 W/card.
- Se requiere Ember v0.4.1 o superior; no funciona con upstream Flare sin ese runtime.

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash (Ember package) | Alternativa: paquete Ember v0.4.0 | Alternativa: inferencia estándar del modelo base DeepSeek-V4.1-Flash-1214 |
|---|---|---|---|
| Formato | Grafos CUDA firmados + safetensors | Grafos CUDA v0.4.0 | Pesos safetensors sin empaquetar |
| Hardware objetivo | 4× RTX PRO 6000 Blackwell SM120a PCIe | 4× RTX PRO 6000 Blackwell SM120a PCIe | GPUs genéricas (no especificado) |
| Concurrencia máxima | C=1024 | No disponible | No disponible |
| KV viva | ~180M tokens | No disponible | No disponible |
| Licencia | MIT (pesos) / Apache-2.0 (runtime) | MIT / Apache-2.0 | MIT |
| Runtime | Ember v0.4.1+ | Ember v0.4.0 | No disponible |

No se han detallado modelos comparables externos (por ejemplo, otros MoE de tamaño similar) en la información suministrada. Las diferencias reportadas frente a v0.4.0 se resumen en paridad de logits 58/58, reducción del 18,10% de rutas remotas en un soak de 11,5 horas y delta de solo 1,96 GiB en la actualización por deduplicación Xet (99,62%).

## Limitaciones y advertencias

- Compatibilidad estricta: requiere Ember v0.4.1+ y hardware SM120a (Blackwell RTX PRO 6000); no funciona en GPUs Ampere, Hopper o consumer, ni en motores estándar (vLLM, TGI, llama.cpp).
- Acoplamiento a PCIe: el paquete está optimizado para 4 GPU PCIe sin NVLink; los benchmarks se midieron con Gen4 ×16, y el autor declara que Gen5 duplica el ancho de banda teórico pero no ofrece cifras Gen5.
- Tamaño de despliegue: 1,2 TB de repositorio y ~335,6 GiB de VRAM en el clúster, con requisitos de RAM de 256–512 GiB según el modo de Engram, muy por encima de configuraciones domésticas.
- Idiomas oficiales no especificados: la model card no declara el listado de idiomas soportados, lo que impide garantizar calidad multilingüe fuera del inglés.
- Riesgo de alucinación: no hay documentación de mitigaciones más allá de la paridad de logits frente a v0.4.0; no se detallan evaluaciones de veracidad.
- Precisión mixta agresiva: la decodificación MoE en NVFP4/W4A8 y el prefill en W4A4 pueden degradar tareas de razonamiento sensibles a cuantización; las pruebas de veracidad y tool calling se reportan en conteos absolutos pequeños (32/32, 35/36, 2/2) sin intervalos de confianza.
- EPLB con routing no uniforme: la distribución k4 y el bias corrector del router introducen un comportamiento dependiente de la carga (18% de comunicaciones desviadas), lo que puede afectar la reproducibilidad de latencias.
- Algunos modos experimentales (MXFP4 combine, W4A4 verify/draft) están explícitamente desactivados, con lo que el rendimiento real puede variar según la configuración.
- Licencia MIT en pesos y Apache-2.0 en el runtime implica obligaciones de atribución en productos derivados; no se documentan cláusulas adicionales (aceptación de términos, uso prohibido, etc.).
- Número de descargas muy bajo (172 al cierre) y solo 2 likes sugieren validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ember-inference-engine/DeepSeek-V4.1-Flash-1214-DP4-EP4-C1024-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Ember: https://github.com/ember-inference-engine/ember/releases/tag/v0.4.1
- Benchmarks: https://github.com/ember-inference-engine/ember/blob/v0.4.1/BENCHMARKS.md
- Banner de Ember: https://raw.githubusercontent.com/ember-inference-engine/ember/v0.4.1/docs/assets/ember-banner.webp
