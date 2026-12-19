# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF es una cuantización GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models y cuantizado por IsValorum dentro de su serie APEX. Se trata de un modelo de 27.854.794.240 parámetros (aproximadamente 30B según la nomenclatura) con capacidad de entrada imagen-texto, publicado bajo licencia Apache 2.0.

La particularidad de esta variante es doble: por un lado, emplea una cuantización selectiva por tensor ("surgical tensor quantization") con mezcla de precisiones Q4_K, Q6_K y Q8_0 para reducir el peso del repositorio a 15,3 GB; por otro, es una versión "abliterated" (sin censura), derivada de un proceso de ablación sobre el modelo base que elimina los mecanismos de rechazo. Incluye además ajustes de estilo conversacional mediante un LoRA denominado "atomic-chat-lora".

Su relevancia práctica radica en que permite ejecutar un modelo multimodal de ~30B en hardware de consumo mediante llama.cpp, con una huella de tan solo 9,17 GiB en la variante PicoPlus, manteniendo la ventana de contexto y las capacidades de visión del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); número de capas no disponible |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q4_K, Q6_K, Q8_0 (variante PicoPlus, 9,17 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal del modelo base Muse-Glimmer-1.5-30B de meta-models, con 52 bloques de atención (blk.0 a blk.51 según el mapa de tensores auditado). La cuantización APEX de IsValorum aplica precisiones diferenciadas por componente: `output.weight` en Q6_K, `token_embd.weight` en Q4_K, y las proyecciones de atención (`attn_gate`, `attn_k`, `attn_output`) en Q4_K y Q8_0. Este esquema selectivo busca preservar la calidad de las capas más sensibles mientras reduce el tamaño total.

El proceso de "abliteration" modifica los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, produciendo un modelo sin censura. Sobre esa base se aplica un LoRA conversacional ("atomic-chat-lora") que ajusta el estilo de diálogo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y diálogo sobre contenido gráfico.
- Modo conversacional ajustado mediante LoRA ("atomic-chat-lora").
- Comportamiento sin censura (abliterated): responde a solicitudes que el modelo base rechazaría.
- Compatible con endpoints y con llama.cpp en CUDA, Vulkan y CPU.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Asistente visual local en escritorio: el modelo puede analizar capturas de pantalla o imágenes del usuario y mantener conversaciones multi-turno sobre ellas, ejecutándose íntegramente en un PC con GPU de consumo gracias a sus 9,17 GiB.
- Automatización de atención al cliente con entrada de imágenes: permite gestionar consultas donde el cliente adjunta fotos de productos o errores, combinando comprensión visual y diálogo.
- Análisis de documentos escaneados: extracción y resumen de información a partir de imágenes de facturas, formularios o páginas de PDF renderizadas.
- Generación de descripciones y metadatos para catálogos: etiquetado automático de productos a partir de fotografías en pipelines de comercio electrónico.
- Agente local integrado en V-Agent: el autor proporciona un agente de escritorio Windows con siete servidores MCP (archivos, comandos, búsqueda web, navegador, descargas) que puede cargar este GGUF para flujos agénticos con herramientas reales.
- Experimentación en investigación sobre alineamiento y seguridad: la variante abliterated sirve como referencia para estudiar el efecto de la ablación de la dirección de rechazo en modelos multimodales.
- Prototipado de aplicaciones de visión sin dependencia de API: al ser Apache 2.0 y ejecutable en local, permite iterar sin costes de inferencia ni envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,17 GiB de pesos en la variante PicoPlus, más overhead de contexto y caché KV; se recomienda al menos 12 GB de VRAM para contexto moderado.
- Variantes más pesadas de la misma familia: MicroPlus (9,91 GiB), NanoPlus (11,39 GiB) y MiniPlus (13,66 GiB).
- GPU recomendadas: RTX 4090 (24 GB) ejecuta la variante PicoPlus con holgura; RTX 4080/4070 Ti (16 GB) también son suficientes. GPUs de 12 GB como la RTX 3060 pueden ejecutarla con contexto reducido.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 12 GB o más.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan y CPU), V-Agent (agente de escritorio del autor), y cualquier runtime compatible con GGUF; compatibilidad con vLLM, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus Abliterated (este) | ~27,85B | No disponible | Apache 2.0 | GGUF (9,17 GiB) | Multimodal, sin censura, LoRA conversacional |
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus (base) | ~27,85B | No disponible | Apache 2.0 | GGUF (9,17 GiB) | Misma cuantización sin ablación |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus Abliterated | ~27,85B | No disponible | Apache 2.0 | GGUF (13,66 GiB) | Mayor precisión, mayor huella |
| Muse-Glimmer-1.5-30B (modelo base de meta-models) | ~27,85B | No disponible | No disponible | No disponible | Original sin cuantizar |

No se dispone de información sobre modelos de terceros comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La ablación elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o sesgado sin filtros, lo que exige controles externos en producción.
- Riesgo de alucinación: como todo LLM, puede inventar datos, especialmente en tareas visuales con imágenes ambiguas o de baja calidad.
- La cuantización Q4_K en embeddings y proyecciones de atención introduce pérdida de precisión frente al modelo base en FP16/BF16; la variante PicoPlus es la más agresiva de la familia.
- Idioma y contexto: no hay datos publicados sobre idiomas soportados ni longitud de contexto; conviene validar ambos antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base de meta-models podría tener condiciones adicionales no reflejadas en esta ficha.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado, sin evidencia comunitaria de calidad.
- El proceso de ablación puede degradar capacidades de razonamiento y coherencia en tareas sensibles; se recomienda evaluar frente a la variante base antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante base PicoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF
- Variante MiniPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante MicroPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- V-Agent (agente de escritorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Soporte al autor: https://ko-fi.com/isvalorum
