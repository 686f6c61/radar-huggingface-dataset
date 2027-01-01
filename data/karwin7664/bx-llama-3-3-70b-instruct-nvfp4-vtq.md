# karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ

## Resumen
BX-Llama-3.3-70B-Instruct-NVFP4-VTQ (BlackwellXceed-Dense) es una conversión cuantizada del modelo Llama-3.3-70B-Instruct de Meta, distribuida por el usuario karwin7664 y adaptada al formato nativo NVFP4 (FP4 E2M1) para GPUs Blackwell. El problema que resuelve es reducir la huella de memoria del modelo original (70.000 millones de parámetros) hasta los 36,97 GiB en su variante completa y 27,95 GiB en la variante híbrida Win32G, permitiendo su despliegue en GPUs de consumo como la RTX 5090 de 32 GB.

El paquete incluye además un borrador (*drafter*) para decodificación especulativa basado en Llama-3.2-1B-Instruct también cuantizado en NVFP4 (671 MiB), y está pensado para ejecutarse con el ecosistema propietario CUDAXceed/BlackwellXceed-Dense, no con motores estándar como llama.cpp o vLLM. Su relevancia radica en la combinación de cuantización agresiva a 4 bits con verificación de integridad en hardware físico y un mecanismo de decodificación especulativa que acelera la generación.

La arquitectura subyacente es la de Llama-3.3-70B-Instruct (transformer denso), aunque la información disponible no desglosa parámetros activos, contexto nativo ni composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama-3.3-70B-Instruct) |
| Parametros totales | ~70B (modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1), VTQ 1.0 (vector/lattice, sin calibración), Win32G híbrido (NVFP4 en atención/cabeza + VTQ_T3 en FFN) |
| Idiomas soportados | No disponibles en la ficha (el modelo base soporta multitud de idiomas según Meta) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (variante nativa BlackwellXceed-Dense, no GGUF estándar) |

## Arquitectura y entrenamiento
El modelo deriva directamente de `unsloth/Llama-3.3-70B-Instruct`, del que hereda la arquitectura transformer densa de 70.000 millones de parámetros. La conversión la realiza el cuantizador VTQ 1.0 (vector/lattice, sin calibración) desarrollado por el mismo autor, generando pesos GGUF en formato NVFP4 E2M1 (4 bits por elemento). Existen dos variantes: una NVFP4 completo de 36,97 GiB y una híbrida Win32G de 27,95 GiB que mantiene NVFP4 en las capas de atención y cabeza de salida, y aplica VTQ_T3 en las capas FFN para reducir aún más la memoria.

No se documentan en la información proporcionada los datos de entrenamiento (tokens, composición del dataset, etapas de RLHF/DPO) del modelo base ni del proceso de cuantización; los detalles de arquitectura interna del runtime CUDAXceed (gestión de memoria, kernels por arquitectura sm_61..sm_121a) se describen únicamente en el repositorio externo. Tambiémn se incluye un drafter NVFP4 basado en Llama-3.2-1B-Instruct para decodificación especulativa, con verificación sin pérdida según el autor.

## Capacidades
- Generación de texto en inglés y coreano verificado en hardware real; otros idiomas del modelo base no confirmados en la ficha.
- Razonamiento y generación de código (el modelo base Llama-3.3-Instruct es de propósito general; no se detallan capacidades específicas de tool calling en la información proporcionada).
- Decodificación especulativa con drafter Llama-3.2-1B-Instruct en NVFP4 (E[τ] declarado de 4,86 en código y 6,89 en estructurados en la prueba "sparkDash").
- Ejecución en GPUs Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) con kernels nativos; compatibilidad de "bridge" NVFP4→FP8 en Ada (RTX 40, L40S) y Hopper (H100, H200, GH200).
- No se documentan capacidades de visión, audio ni modo de pensamiento extendido (thinking) en la información disponible.

## Casos de uso
- Despliegue de un modelo de 70B en una única RTX 5090 de 32 GB: la variante Win32G (27,95 GiB) cabe en VRAM completa, permitiendo inferencia local de un modelo de nivel Llama-3.3 sin la clásica necesidad de memory offload o GPU de 80 GB.
- Aceleración de generación con decodificación especulativa: el drafter Llama-3.2-1B en NVFP4 permite generar múltiples tokens por paso con verificación exacta, útil en aplicaciones de chat de baja latencia.
- Investigación de cuantización a 4 bits en GPUs Blackwell: permite medir pérdida de calidad frente al modelo original y comparar estrategias NVFP4 vs Win32G en tareas de código y estructurados.
- Servicios de generación de código para equipos con hardware propio NVIDIA: el modelo base Llama-3.3-Instruct es conocido por su rendimiento en programación; el formato GGUF nativo permite integrarlo con los motores CUDAXceed/BlackwellXceed sin necesidad de re-cuantizar.
- Prototipado de pipelines de búsqueda generativa o resumenes de documentación extensa en servidores con GPUs Hopper/Ada mediante los forks compatibles (HopperXceed-Dense, AdaXceed-Dense) que aplican el puente NVFP4→FP8.
- Auditoría de trazabilidad de modelos: el paquete incluye `SHA256SUMS.txt` y verificación de extremo a extremo en GPU física, lo cual es útil en entornos donde se requiere comprobar la integridad del checkpoint cuantizado.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Únicamente incluye una tabla de rendimiento de sistema donde la configuración "Win32G NVFP4-VTQ + Companion" en una RTX 5090 de 32 GB arroja un E[τ] (tokens especulativos aceptados por paso) de 4,86 en código y 6,89 en salida estructurada, sin cifras de throughput absoluto.

| Configuracion | Hardware | Metrica | Valor |
|---|---|---|---|
| Win32G NVFP4-VTQ + Companion | RTX 5090 32GB | E[τ] (Code, sparkDash) | 4,86 |
| Win32G NVFP4-VTQ + Companion | RTX 5090 32GB | E[τ] (Struct, sparkDash-KO) | 6,89 |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Variante NVFP4 completa (36,97 GiB): recomendada para RTX PRO 6000 de 96 GB, B200 o configuraciones de 32 GB con memoria híbrida vía PCIe; no cabe en una GPU de consumo de 24 GB.
- Variante Win32G híbrida (27,95 GiB): cabe íntegramente en una RTX 5090 de 32 GB, con el drafter de 671 MiB añadido.
- GPUs compatibles documentadas: Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50 Series, DGX Spark, sm_100a/103a/120a/121a); mediante forks compatibles, Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Hopper (H100 SXM5/PCIe/NVL, H200, GH200) con puente NVFP4→FP8.
- Configuración verificada: 1× RTX 5090 32 GB con "100% Full-VRAM" (modelo + companion).
- Opciones de despliegue: motores CUDAXceed / BlackwellXceed-Dense (y forks AdaXceed/HopperXceed); no se documenta soporte en vLLM, llama.cpp, Ollama o TGI, ya que el GGUF es de formato propietario "blackwellxceed-dense".
- Latencia y throughput: no se han publicado cifras absolutas; el único dato de aceleración es el E[τ] de la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-NVFP4-VTQ (este) | ~70B | NVFP4 / VTQ / Win32G | No disponible | llama3.3 | CUDAXceed (BlackwellXceed-Dense) |
| Llama-3.3-70B-Instruct (original de Meta / unsloth) | 70B | FP8 / BF16 | 128K (según Meta; no verificado en la ficha) | llama3.3 | llama.cpp, vLLM, TGI, Ollama |
| Llama-3.1-70B-Instruct | 70B | BF16 / FP8 / GGUF | 128K (según Meta) | llama3.1 | llama.cpp, vLLM, TGI |
| Qwen2.5-72B-Instruct | 72B | BF16 / GPTQ / AWQ / GGUF | 128K (según Qwen) | Apache 2.0 | llama.cpp, vLLM, TGI |

Nota: los datos de contexto y licencias de los modelos originales provienen de sus hojas técnicas respectivas y no aparecen en la información de esta ficha; se incluyen solo como referencia categórica.

## Limitaciones y advertencias
- El checkpoint depende íntegramente del ecosistema CUDAXceed/BlackwellXceed-Dense; no es convertible ni ejecutable directamente en llama.cpp, Ollama, vLLM o TGI estándar, lo que limita su portabilidad.
- La licencia llama3.3 impone las restricciones de la licencia de Llama 3.3 de Meta, que incluye cláusulas de uso aceptable y umbrales de usuarios para uso comercial (700 millones de usuarios mensuales); revisar antes de desplegar en producción.
- Los datos de contexto, idiomas y composición de entrenamiento no están documentados en la ficha; las cifras del modelo base deben consultarse en la fuente original.
- El cuantizador VTQ 1.0 es "sin calibración" y de desarrollo independiente: no hay evaluación publicada de degradación de calidad (por ejemplo, caída en MMLU o HumanEval) frente al modelo BF16.
- El E[τ] de la decodificación especulativa proviene de pruebas internas con conjuntos "sparkDash" y "sparkDash-KO" propios, sin réplica independiente; los resultados pueden no generalizar a otras tareas.
- Las variantes para Ada y Hopper aplican un puente NVFP4→FP8, por lo que su comportamiento cuantitativo difiere del nativo Blackwell y no está verificado en la información disponible.
- Advertencia de seguridad de cadena de suministro: el repo incluye enlaces externos, plantillas de despliegue en la nube y texto multilingüe; conviene revisar el código y las sumas de verificación antes de ejecutar en infraestructura propia.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-NVFP4-VTQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Setup interactivo / simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor: https://x.com/CudaXceed
