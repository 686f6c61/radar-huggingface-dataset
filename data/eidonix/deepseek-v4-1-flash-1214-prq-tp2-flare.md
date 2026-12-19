# eidonix/DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE es un paquete de ejecución precompilado (formato Flare) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario eidonix. No es un modelo base nuevo, sino una cuantización PRQ (probablemente *post-training quantization* con receta de mezcla de precisión) empaquetada junto con kernels compilados, grafos CUDA capturados y metadatos firmados para su despliegue en paralelo de tensores (TP2) sobre hardware Blackwell de NVIDIA.

El modelo subyacente es multimodal (texto e imagen) con arquitectura MoE enrutada, decodificación especulativa DSpark MTP-5 y una ventana de contexto de 1.048.576 tokens. El repo publica dos revisiones: `gb202`, para dos RTX PRO 6000 Blackwell (96 GB, SM120), y `gb10`, para dos nodos NVIDIA DGX Spark (SM121, memoria unificada de 121 GiB). Ambas usan recetas de cuantización distintas para ajustarse al presupuesto de memoria de cada plataforma.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de contexto de un millón de tokens en hardware de escritorio o de borde (dos RTX PRO 6000 o dos DGX Spark) sin recompilar el runtime, algo que los formatos convencionales (Transformers, vLLM, SGLang, llama.cpp) no pueden cargar. El coste es una dependencia fuerte del runtime Flare v0.7.4 y requisitos de almacenamiento y RAM muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE enrutada (variante DeepSeek V4.1), multimodal texto + vision, con MTP-5 (multi-token prediction) para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | PRQ con mezcla de precision (receta `v4_10w13_24w2_tail`, 2,4521 bpw en `gb202`; receta `hybrid_20bo_20oo_80u`, 2,7708 bpw en `gb10`); MXFP8 para vision; FP4 Tensor Core en prefill (`nrv2_prefill_a4`) en `gb10` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Flare (paquete propietario con pesos PRQ, kernels compilados y grafos CUDA; fichero `model.safetensors` dentro del paquete). No compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas MoE enrutadas (el autor denomina *routed MoE recipe* a la receta de cuantización por unidad experta, con `44` unidades en `gb202` y `80` unidades en `gb10`). El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, del que no se aportan detalles de entrenamiento en la información disponible: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO.

Las innovaciones técnicas destacables del paquete son: decodificación especulativa DSpark MTP-5 (con `47` grafos MTP-only en `gb10` y la posibilidad de desactivarla con `--mtp-draft-tokens=0`), tablas de embeddings Engram (188,8 GiB en RAM de host en `gb202`; con caché de filas de 1 GiB y prefetch en NVMe local en `gb10`), prefill en bloques de 4.096 tokens, y cuantización PRQ con recetas específicas por plataforma que reducen el peso por rango a 77,59 GiB (`gb202`) y 87,67 GiB (`gb10`).

## Capacidades

- Generación de texto y razonamiento con modo *thinking* (etiquetas think).
- Entrada de imagen con cuantización MXFP8: en `gb202` admite hasta 1.024 tokens por imagen; en `gb10` se verificó OCR con resultado 5/5.
- Tool calling mediante el formato `dsml`.
- Decodificación especulativa MTP-5 para acelerar la generación.
- Ventana de contexto de 1.048.576 tokens, con pools de KV de 5,43M tokens (`gb202`, MTP-5) y 8,39M–8,75M tokens (`gb10`, con `reserve=6G`).
- Concurrencia: hasta 16 peticiones simultáneas en `gb202`; 2–4 en `gb10` según el catálogo de grafos exportado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos largos y repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros técnicos, expedientes o bases de código enteras en una sola pasada sin técnicas de recuperación fragmentada.
- Atención al cliente con historial extenso: el pool de KV de 5,43M–8,75M tokens permite mantener muchas conversaciones multi-turno simultáneas (hasta 16 en `gb202`) con contexto muy largo por sesión.
- Procesamiento de documentos escaneados con OCR: la entrada de imagen MXFP8 (verificada 5/5 en `gb10`) permite extraer texto de facturas, formularios y PDFs escaneados y continuar el razonamiento sobre el contenido extraído.
- Agentes autónomos con tool calling: el soporte de `dsml` y el modo de razonamiento permiten encadenar llamadas a herramientas en flujos multi-paso, con la decodificación especulativa MTP-5 reduciendo la latencia por paso.
- Despliegue en borde o en oficina sin cloud: las dos plataformas objetivo (2× RTX PRO 6000 o 2× DGX Spark) son hardware adquirible por equipos pequeños, lo que permite servir el modelo on-premise con datos sensibles sin salir de la red local.
- Generación de código asistida en IDE o CI: el contexto de un millón de tokens y el tool calling permiten indexar un monorepo completo y responder consultas de refactorización o revisión con el historial del proyecto en contexto.
- Investigación sobre cuantización extrema: el paquete publica métricas de fidelidad (KL `confirm64` de 0,08684 en `gb202` y 0,06794 en `gb10`, con top-1 del 90,94 % y 91,94 %) que sirven como referencia para estudiar el impacto de recetas PRQ por debajo de 3 bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los únicos datos de rendimiento publicados son métricas internas de cuantización y de servicio:

| Metrica | `gb202` (2× RTX PRO 6000) | `gb10` (2× DGX Spark) |
|---|---|---|
| Receta MoE enrutada | `v4_10w13_24w2_tail` (44 unidades) | `hybrid_20bo_20oo_80u` (80 unidades) |
| Bits por peso | 2,4521 bpw | 2,7708 bpw |
| Peso por rango | 77,59 GiB | 87,67 GiB |
| KL `confirm64` (held-out) | 0,08684 | 0,06794 |
| Top-1 | 90,94 % | 91,94 % |
| Pool de KV utilizable | 5,43M tokens (MTP-5) | 8,39M–8,75M tokens (`reserve=6G`) |
| Throughput por stream | no disponible | 36–40 tok/s con concurrencia 2; 24–28 tok/s con concurrencia 4 (~108 tok/s agregado) |
| Tamano de descarga | ~366 GiB | ~385 GiB |

## Requisitos de hardware

- **`gb202` (2× RTX PRO 6000 Blackwell, 96 GB, SM120):** requiere topología PCIe P2P operativa (`iommu=pt`, Resizable BAR y PCIe relaxed ordering). Driver NVIDIA 595.99.02+ (CUDA 13.2). RAM de host ≥ 256 GiB obligatoria (320+ GiB recomendada) porque las tablas Engram ocupan 188,8 GiB y se observaron ~241 GiB en servicio. Almacenamiento: ~366 GiB de descarga y ≥ 450 GiB libres en NVMe local; no servir desde NFS.
- **`gb10` (2× DGX Spark, GB10, SM121, 121,69 GiB de memoria unificada por nodo):** enlace dual-rail 200GbE ConnectX-7 RoCE. Configurar `[memory] reserve = "6G"` (~102,65 GiB/nodo cargados, 7,0–7,3 GiB de KV, ~5,4–5,6 GiB de RAM de sistema libre, 0 MiB de swap). Almacenamiento: ~385 GiB por nodo en NVMe local, ≥ 450 GiB libres recomendados.
- **GPU de consumo:** no cabe en GPU de consumo convencional (RTX 4090, 5090, etc.); el mínimo son dos aceleradores de 96 GB o dos nodos DGX Spark.
- **Opciones de despliegue:** exclusivamente el runtime Flare v0.7.4 sin modificar (imagen Docker `ghcr.io/local-inference-lab/flare@sha256:4a43375c...` en `gb202`; binario arm64 `flare-linux-arm64.tgz` con SHA-256 `0a2f42bc...` en `gb10`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- **Latencia y throughput:** en `gb10`, 36–40 tok/s por stream con concurrencia 2 y 24–28 tok/s por stream con concurrencia 4 (~108 tok/s agregados). En `gb202` no se publican cifras de throughput.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas concretas (no se especifican parámetros totales ni resultados de benchmarks del modelo base). La única comparación posible es entre las dos revisiones del propio paquete:

| Caracteristica | `gb202` | `gb10` |
|---|---|---|
| Hardware objetivo | 2× RTX PRO 6000 Blackwell (96 GB) | 2× DGX Spark (121 GiB unificada) |
| Bits por peso | 2,4521 bpw | 2,7708 bpw |
| KL `confirm64` | 0,08684 | 0,06794 |
| Top-1 | 90,94 % | 91,94 % |
| Pool de KV | 5,43M tokens | 8,39M–8,75M tokens |
| Concurrencia maxima | 16 | 2–4 |
| Throughput publicado | no disponible | 36–40 tok/s/stream (conc. 2) |
| Tamano de descarga | ~366 GiB | ~385 GiB |

## Limitaciones y advertencias

- **Formato propietario y dependencia de runtime:** solo funciona con Flare v0.7.4 sin modificar; no es portable a vLLM, SGLang, llama.cpp ni Transformers. Cualquier cambio de versión del runtime o del driver puede romper la compatibilidad.
- **Requisitos de memoria muy altos:** la RAM de host de 256+ GiB en `gb202` (por las tablas Engram de 188,8 GiB) es un cuello de botella que descarta la mayoría de estaciones de trabajo.
- **Cuantización agresiva:** 2,45–2,77 bits por peso implican pérdida de fidelidad medible (KL de 0,068–0,087 y top-1 de ~91 % frente al modelo original); el impacto en tareas de razonamiento largo o código no está evaluado con benchmarks públicos.
- **Riesgo de alucinación:** no disponible en la información proporcionada, pero es esperable en un modelo cuantizado a menos de 3 bits sin evaluación publicada.
- **Idiomas:** no se documenta el soporte multilingüe; no se puede asumir calidad en castellano.
- **Licencia MIT:** permite uso comercial, pero conviene verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, ya que la información disponible no la detalla.
- **Verificación de publisher:** el propio autor advierte de verificar la clave del publisher `eidonix` antes de aceptar la licencia y detener la ejecución si Flare informa de una clave de desarrollo o falla la verificación.
- **Almacenamiento:** no servir desde NFS; se requieren ~450 GiB libres en NVMe local por plataforma.
- **Concurrencia limitada en `gb10`:** solo 2–4 peticiones simultáneas, lo que restringe su uso como servicio multi-cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Script de arranque para `gb202`: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE/resolve/main/try-tp2.sh
- Script de arranque para `gb10`: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE/resolve/main/try-gb10-tp2.sh
- Imagen Docker de Flare v0.7.4: `ghcr.io/local-inference-lab/flare@sha256:4a43375c7258f30a1c641ca9c19c5e15cc1811b78efdae05a0657ef5b4d7d3fe`
- Referencia arXiv citada en los tags: arxiv:2612.11878 (no verificable en la información disponible)
