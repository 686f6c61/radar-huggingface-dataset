# issoufzousko07/Universal_Vision_Agent_Llama_3.2_3.6B

## Resumen

Universal Vision Agent Llama 3.2 3.6B es un modelo vision-language (VLM) desarrollado por Universal IA Research que combina el codificador visual `google/siglip2-so400m-patch16-512` con el modelo de lenguaje `issoufzousko07/Universal_Agent_Llama_3.2_3B` siguiendo la arquitectura estándar `Idefics3ForConditionalGeneration`. El resultado es un modelo de 3,64B de parámetros (nombre 3.6B) orientado a tareas de grounding visual, automatización de interfaces gráficas (GUI agents) y uso de ordenador (computer-use).

El modelo procesa imágenes en resolución nativa de 512×512 con patch_size=16, aplica Pixel-Shuffle con scale_factor=2 (256 tokens por tuile) y decodificación dinámica AnyRes hasta 1024 px. Se distribuye en formato safetensors BF16 y en versiones cuantizadas GGUF con archivos mmproj separados para entornos locales o móviles (Edge).

Es relevante para desarrolladores que necesitan capacidades de vision-agent y computer-use en un tamaño reducido (3,64B), con soporte de tool calling, agentes multi-paso y anclaje de MCP (Model Context Protocol), todo bajo licencia Llama 3.2 y con idiomas inglés y francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Idefics3ForConditionalGeneration (SigLIP2 vision encoder + Llama 3.2 3B language model), Pixel-Shuffle scale_factor=2, AnyRes dynamic tiling hasta 1024px |
| Parametros totales | 3,64B (etiqueta de usa: 3.64B en model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M (GGUF), Q8_0 (GGUF), mmproj Q8_0 y F16 |
| Idiomas soportados | en, fr |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón Idefics3: un codificador visual SigLIP2 `so400m-patch16-512` (resolución base 512×512, patch_size=16) conectado mediante un conector Pixel-Shuffle de 14,15M de parámetros (scale_factor=2, 256 tokens por tuile) al modelo de lenguaje Universal Agent Llama 3.2 3B. Se emplea decodificación dinámica AnyRes hasta 1024 px para adaptar el número de tuiles al tamaño de la imagen.

El pipeline de entrenamiento tiene tres fases. La fase 1 es de alineación del conector (solo se entrenan los 14,15M del Pixel-Shuffle) sobre capturas de pantalla, OCR y documentos (`the_cauldron`, `pixmo-docs`). La fase 2 es SFT multimodal con GUI grounding y replay del 25%: se enseñan clicks visuales `gui_click(x, y)` y `gui_fill(x, y, text)` sobre una discretización de coordenadas `0..1000`, con datasets `wave-ui`, `DocVQA`, `ChartQA`, `AI2D` y replay de Web/MCP (`WebWorldData`, `AgentWorldModel-1K`) para mitigar el olvido catastrófico. La fase 3 es Online GRPO visual con recompensa geométrica exacta sobre bounding boxes (G=4, KL β=0,04).

## Capacidades

- Image-text-to-text: descripción de imágenes, VQA, OCR y comprensión de documentos.
- GUI grounding: generación de coordenadas de clic y relleno de campos en formato `gui_click(x, y)` y `gui_fill(x, y, text)` sobre grilla 0..1000.
- Computer-use y automatización de interfaz gráfica basada en capturas de pantalla.
- Tool calling / function calling y soporte de agentes multi-paso.
- Integración con MCP (Model Context Protocol) indicada en la model card.
- Comprensión de documentos, tablas y gráficos (entrenado con DocVQA, ChartQA, AI2D).
- Multilingüe limitado a inglés y francés.
- Capacidad de reasoning reforzada mediante GRPO con recompensa geométrica en bounding boxes.
- Pensamiento de tipo "thinking": no disponible explícitamente en la card.

## Casos de uso

- Automatización de escritorio (computer-use): dado un objetivo textual, el modelo recibe una captura de pantalla y devuelve coordenadas `gui_click`/`gui_fill` para operar apps de escritorio; su entrenamiento específico en coordenadas 0..1000 lo hace adecuado para RPA visual.
- Agentes RPA para formularios web: el modelo rellena campos identificando controles UI por su imagen y genera las acciones de relleno, integrándose con un orquestador MCP.
- Extracción de documentos (OCR + VQA): el modelo responde preguntas sobre documentos y facturas mediante SFT sobre DocVQA y pixmo-docs, útil en pipelines de digitalización.
- Comprensión de gráficos y tablas: ChartQA y AI2D en el entrenamiento permiten responder preguntas sobre gráficos embebidos en informes.
- Asistente visual multi-turno para soporte: con soporte conversacional y de tool calling, se puede usar para diagnóstico guiado por capturas.
- Integración en entornos Edge/móviles: los GGUF Q4_K_M con mmproj Q8_0 permiten despliegue local sin GPU de datacenter.
- Evaluación de agentes de navegación: el replay de WebWorldData y AgentWorldModel-1K lo hace apto para validar políticas de navegación web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, no confirmada en la card): BF16 completo requiriría en torno a ~7-8 GB para los pesos; Q8_0 aproximadamente ~4-5 GB; Q4_K_M aproximadamente ~2-3 GB. Los cálculos son estimaciones para 3,64B de parámetros y no provienen de la model card.
- GPU recomendadas: RTX 4090, RTX 3090, L4, A10G, A100 o H100. En BF16 entra con holgura en GPU consumer de 12-16 GB.
- Cabe en GPU consumer: sí, en Q8_0 y Q4_K_M en tarjetas de 8-12 GB; BF16 en tarjetas de 12-16 GB como mínimo.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText`, sin `trust_remote_code`), llama.cpp y Ollama mediante los GGUF y mmproj, vLLM y TGI potencialmente compatibles al ser Idefics3 estándar (no confirmado en la card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal Vision Agent Llama 3.2 3.6B | 3,64B | no disponible | SigLIP2 512px, AnyRes 1024px | llama3.2 | safetensors + GGUF |
| Idefics3-8B-Llama3 | ~8B | no disponible | SigLIP patch14 | llama3 | safetensors + GGUF |
| Qwen2.5-VL 3B | ~3B | no disponible | vision nativa | Apache 2.0 / no confirmado | safetensors + GGUF |
| SmolVLM 2B | ~2B | no disponible | SigLIP | Apache 2.0 | safetensors + GGUF |

Nota: las cifras de contexto y licencias de los comparables no proceden de la información proporcionada para esta ficha; verificar antes de usar.

## Limitaciones y advertencias

- El repositorio es de reciente creación con 0 descargas y 0 likes; no hay validación externa publicada.
- Tamaño del repo 276,3 GB: muy superior al esperado para 3,64B, por lo que existen posibles ficheros redundantes o múltiples checkpoints, y el repositorio requiere espacio de almacenamiento elevado.
- No se han publicado benchmarks; el rendimiento real en VQA, grounding o agentes no está medido de forma independiente.
- Contexto máximo no declarado; el impacto de capturas grandes (múltiples tuiles AnyRes) sobre el presupuesto de tokens no está documentado.
- Idiomas limitados a inglés y francés; no hay soporte declarado para español.
- La licencia Llama 3.2 impone restricciones: obligaciones de aceptación, atribución y política de uso aceptable de Llama; verificar condiciones para uso comercial.
- Sesgos y riesgo de alucinación presentes, como en cualquier VLM de tamaño medio; no hay estudios de sesgo publicados.
- El "recuento de parámetros sin verificar" advertido por la plataforma: el tamaño real de los pesos tampoco está verificado, por lo que las estimaciones de VRAM son orientativas.
- Posibles errores de grounding en interfaces muy densas o con elementos pequeños, dado el patch de 16 px y el límite de tuiles.

## Enlaces

- Hugging Face: https://huggingface.co/issoufzousko07/Universal_Vision_Agent_Llama_3.2_3.6B
- Modelo base (LLM): https://huggingface.co/issoufzousko07/Universal_Agent_Llama_3.2_3B
- Modelo base (visión): https://huggingface.co/google/siglip2-so400m-patch16-512
