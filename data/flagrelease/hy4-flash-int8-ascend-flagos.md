# FlagRelease/Hy4-flash-INT8-ascend-FlagOS

## Resumen

Hy4-flash-INT8-ascend-FlagOS es una distribución cuantizada a 8 bits del modelo multimodal Hy4 Flash de Tencent Hunyuan, empaquetada por la comunidad FlagRelease sobre la pila de software unificada FlagOS. El modelo original es un transformer híbrido de aproximadamente 220.000 millones de parámetros totales —de los cuales unos 64.000 millones corresponden a parámetros Engram— con activación de aproximadamente 12.000 millones por token, lo que lo sitúa en la categoría de modelos MoE de gran escala con coste de inferencia contenido.

Este repositorio concreto contiene los pesos en formato W8A8 (8 bits en pesos y activaciones) adaptados para ejecutarse sobre 16 NPU Ascend 910C en un único host, mediante SGLang con extensiones FlagGems, FlagTree y el backend de comunicación HCCL. La adaptación cross-chip forma parte del esfuerzo Day 0 de FlagOS, que cubre nueve fabricantes de aceleradores.

La relevancia de esta ficha radica en que permite desplegar un modelo de 220B con contexto de hasta 1 millón de tokens (aunque la configuración integrada limita la API a 65.536 tokens) sobre hardware no-NVIDIA, con licencia Apache 2.0. El modelo está orientado a deep search, procesamiento de documentos, generación de presentaciones y Computer Use en entornos de oficina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con hybrid attention, Latent MoE y Engram |
| Parámetros totales | 220.251.201.958 (≈220B, incluye ≈64B Engram) |
| Parámetros activos | ≈12B por token |
| Longitud de contexto | 1.000.000 tokens nativo; 65.536 tokens en la API integrada de esta imagen |
| Tipos de cuantización | INT8 W8A8 (compressed-tensors), checkpoint sin MTP |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit) |

## Arquitectura y entrenamiento

Hy4 Flash emplea una arquitectura híbrida que combina atención híbrida (con atención dispersa tipo paged Sparse Flash Attention y ventana deslizante), Latent MoE para el enrutamiento de expertos y un mecanismo Engram que actúa como memoria o tabla de consulta distribuida entre ranks. El resultado es una huella de KV Cache de aproximadamente una sexta parte de la del modelo Hy4, lo que hace viable el contexto de 1M tokens en despliegues reales. La activación de solo ≈12B parámetros por token mantiene el coste computacional por token muy por debajo de lo que sugiere el tamaño total.

El modelo acepta de forma nativa entradas de texto e imagen y produce texto. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La adaptación a Ascend incluye optimizaciones de FlagOS 2.2 que, según la model card, reportan hasta un 35,9% más de throughput de salida y hasta un 29,1% menos de latencia hasta el primer token en H100 frente a la pila nativa de NVIDIA. La imagen integrada ejecuta prefill en modo eager y replay de grafo para decode, con paralelismo de datos de atención en 16 ranks y paralelismo de expertos AscendOps en 16 ranks; por defecto desactiva prefix caching y multi-token prediction.

## Capacidades

- Generación de texto y razonamiento multimodal con entradas de imagen y texto.
- Procesamiento de documentos y deep search sobre contextos largos (hasta 1M tokens en el modelo base).
- Generación de presentaciones (PPT) y tareas de oficina automatizadas.
- Computer Use: interacción con interfaces gráficas y flujos de escritorio.
- Razonamiento matemático y científico de alto nivel (Math-500 ≈96, GPQA Diamond ≈90-92 según la model card).
- Comprensión visual evaluada en benchmarks multimodales (mmbench ≈92,6, mmstar ≈80,9).
- Capacidades multilingües limitadas a chino e inglés.
- Soporte de API compatible con OpenAI para texto e imagen en el despliegue integrado.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Deep search documental: el modelo puede ingerir corpus extensos y responder consultas complejas aprovechando su ventana de contexto de hasta 1M tokens (limitada a 65.536 en esta imagen), adecuado para investigación y análisis de expedientes.
- Procesamiento automatizado de documentos: extracción, resumen y clasificación de contratos, informes o facturas con entrada de imagen directa, sin necesidad de un OCR separado.
- Generación de presentaciones: creación de borradores de PPT a partir de documentos fuente, aprovechando la combinación de comprensión de texto e imagen.
- Automatización de oficina con Computer Use: agentes que operan aplicaciones de escritorio para tareas repetitivas, con el modelo como planificador de acciones.
- Asistencia matemática y científica: resolución de problemas de nivel competición (Math-500 ≈96) para herramientas educativas o de validación.
- Despliegue soberano sobre hardware no-NVIDIA: organizaciones con infraestructura Ascend 910C pueden servir un modelo de 220B con licencia Apache 2.0 sin depender de GPUs NVIDIA, usando la imagen Docker de FlagOS.
- Atención al cliente multimodal en chino e inglés: conversaciones multi-turno con soporte de imágenes, dentro del límite de 65.536 tokens de la API integrada.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa FlagOS sobre Moore Threads frente a pila nativa NVIDIA):

| Benchmark | Hy4-flash-Nvidia-Origin | Hy4-flash-Mthreads-FlagOS |
|---|---|---|
| Math-500 | 96 | 96,6 |
| GPQA Diamond | 92,42 | 89,9 |
| mmbench | 92,6 | En evaluación |
| mmstar | 80,93 | En evaluación |

Además, la model card indica una puntuación de 42,1 en el benchmark interno WorkIndex de Tencent Hunyuan, frente a 39,7 de Hy4 Preview. No se han publicado en la información disponible resultados de HumanEval, GSM8K, MMLU ni otros benchmarks estándar de código o conocimiento general.

## Requisitos de hardware

- VRAM/NPU: el checkpoint INT8 ocupa 288,6 GB en repositorio; el despliegue de referencia usa 16 NPU Ascend 910C en un único host.
- GPU/NPU recomendadas: Ascend 910C ×16 (configuración validada). La model card menciona también adaptación a NVIDIA H100 y otros ocho fabricantes vía FlagOS, pero sin especificar el número de GPUs para este checkpoint INT8 concreto.
- GPU de consumo: no cabe en GPUs de consumo; el tamaño de pesos (≈220B en INT8) excede ampliamente la VRAM de cualquier tarjeta consumer.
- Opciones de despliegue: imagen Docker de FlagOS con SGLang (commit c808dcac9007), FlagGems-sglang 0.1.0, FlagTree 0.7.1+ascend3.5, CANN 9.1, torch-npu 2.10.0. API compatible con OpenAI bajo el nombre de modelo `Hy4-flash-W8A8`.
- Latencia y throughput: la model card reporta hasta +35,9% de throughput de salida y −29,1% de TTFT en H100 con FlagOS frente a la pila nativa; no se aportan valores absolutos de tokens por segundo para la configuración Ascend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware de referencia |
|---|---|---|---|---|
| Hy4 Flash (este checkpoint, INT8 Ascend) | ≈220B totales / ≈12B activos | 1M nativo; 65.536 en API integrada | Apache 2.0 | 16× Ascend 910C |
| Hy4 Preview | no disponible | no disponible | no disponible | no disponible |
| Hy4 | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes sobre modelos comparables de la misma categoría (MoE multimodal de ≈200B) para establecer una comparativa rigurosa de rendimiento, contexto y disponibilidad. Los únicos puntos de referencia internos son Hy4 Preview (WorkIndex 39,7 frente a 42,1) y la variante nativa NVIDIA de Hy4 Flash.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Contexto efectivo limitado: aunque el modelo base soporta 1M tokens, la API integrada de esta imagen restringe a 65.536 tokens totales (entrada más salida).
- Configuración por defecto: prefix caching y multi-token prediction (MTP) desactivados, lo que puede reducir el throughput en cargas con prompts repetidos.
- Hardware muy específico: la imagen está validada únicamente sobre 16 Ascend 910C con CANN 9.1 y driver 25.5.0; no es portable a otros entornos sin recompilación.
- Riesgo de alucinación: no se documentan tasas de alucinación ni evaluaciones de fidelidad; en tareas de deep search y documentos conviene verificar las salidas.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue depende de componentes FlagOS y CANN cuyas licencias deben revisarse por separado.
- Madurez: repositorio con 53 descargas y 0 likes; la variante FlagOS sobre Moore Threads muestra una caída de 2,5 puntos en GPQA Diamond frente a la pila nativa, lo que sugiere posibles degradaciones según el backend.
- No se documenta soporte de tool calling ni de agentes multi-paso más allá de las capacidades de Computer Use mencionadas.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Hy4-flash-INT8-ascend-FlagOS
- Modelo base Hy4 Flash de Tencent Hunyuan: no disponible en la información proporcionada
- Pila FlagOS: no disponible en la información proporcionada
- Imagen Docker: harbor.baai.ac.cn/flagrelease-public/hy4-flash-ascend001-gems0.0-tree0.7.1-cxnone-pluginnone-vllmnone-sglang0.5.20-sglangfl0.1.0-cp312-ptnpu210-cann91-a64-25.5.0:202611191400
- Descarga vía ModelScope: `modelscope download --model FlagRelease/Hy4-flash-INT8-ascend-FlagOS`
