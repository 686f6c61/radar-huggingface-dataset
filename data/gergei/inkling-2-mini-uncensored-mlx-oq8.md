# gergei/Inkling-2-Mini-Uncensored-MLX-oQ8

## Resumen

Inkling-2-Mini-Uncensored-MLX-oQ8 es una conversión cuantizada para Apple Silicon del modelo multimodal Inkling-2-Mini-Uncensored, una variante "abliterated" (con los mecanismos de rechazo eliminados) del Inkling-2-Mini de Thinking Machines. La publica el usuario gergei bajo la marca VeriSafe.Live, un servicio que se dedica a afinar, cuantizar y servir modelos de pesos abiertos. El modelo resuelve el problema de ejecutar un MoE multimodal de 26.400 millones de parámetros en memoria unificada de Mac, manteniendo entrada de texto e imagen y una ventana de contexto de 1.048.576 tokens.

La arquitectura es un transformer con mezcla de expertos (MoE) y capas "looped": 24 capas base con un bloque de capas 6 a 17 que se recorre tres veces, lo que da 48 visitas de capa por token. Tiene 26,4B parámetros totales y 3,4B activos (hasta 5,4B efectivos por token con los tres pases del bucle). Incluye una torre de visión ViT de 23 capas y un borrador MTP (DSpark) para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, muestra una técnica de cuantización mixta poco habitual (tronco en 8 bits afín, expertos conservados en su precisión nativa NVFP4/MXFP8, visión en BF16); por otro, es un ejemplo de modelo sin alineación de seguridad, lo que exige advertencias claras para cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con capas looped (clase `Inkling2LoopForConditionalGeneration`, tag `inkling2_loop`) |
| Parametros totales | 26.388.646.400 (26,4B) |
| Parametros activos | 3,4B por token (5,4B efectivos con los tres pases del bucle, según la model card del modelo base) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oMLX oQ8: 8 bits afín (grupo 64) en el tronco; expertos NVFP4 nativos en capas 0-19 y MXFP8 nativos en capas 20-23; visión y MTP en bfloat16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4 shards de pesos + `mtp.safetensors`), 17,47 GiB / 18,76 GB en disco |
| Capas | 24 capas base; capas 6-17 se recorren 3 veces (48 visitas de capa por token) |
| Dimension oculta | 2304; 24 cabezas de atención / 8 cabezas KV |
| Expertos | 128 expertos enrutados por capa, top-8, sin experto compartido |
| Atencion | 20 capas de ventana deslizante (ventana 1.024) y 4 capas de atención global |
| Vision | ViT de 23 capas, dimensión oculta 1024, patch size 20 |
| Runtime | oMLX 0.8.1+ (probado en 0.8.2) |
| Tensores | 1.090 en los shards principales (422 de visión, BF16) más el borrador DSpark en `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con una innovación estructural: un bloque de capas recurrentes ("looped"). De las 24 capas, las capas 6 a 17 se ejecutan tres veces, de modo que cada token atraviesa 48 visitas de capa aunque el modelo solo tenga 24 capas físicas. Cada capa enruta a 8 de 128 expertos (sin experto compartido), lo que mantiene el coste de cómputo por token bajo (3,4B activos, 5,4B efectivos) pese a los 26,4B totales. La atención combina 20 capas de ventana deslizante de 1.024 tokens con 4 capas de atención global, un patrón habitual para abaratar el coste en contextos largos.

La torre de visión es un ViT de 23 capas con dimensión 1024 y parches de 20 píxeles, que procesa imágenes y las proyecta al espacio del modelo de lenguaje. El modelo incluye además un borrador MTP (DSpark) para decodificación especulativa, empaquetado en `mtp.safetensors` y conservado en bfloat16 en esta conversión.

Sobre el entrenamiento no hay datos en la información disponible: la model card de esta conversión no detalla número de tokens, composición del dataset ni si hubo RLHF o DPO. La variante "Uncensored" proviene de una abliteración sobre Inkling-2-Mini, técnica que elimina direcciones de activación asociadas al rechazo sin reentrenar. La cuantización de esta release es mixta: el tronco BF16 se convierte a 8 bits afín (grupo 64), pero los expertos enrutados se mantienen en su precisión nativa (NVFP4 en capas 0-19, MXFP8 en 20-23) y la visión y el MTP quedan en BF16, de modo que nada se recuantiza por debajo de su precisión de origen.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Entrada de imagen y texto (image-text-to-text): descripción, análisis y respuesta a preguntas sobre imágenes.
- Comprensión de contexto muy largo: hasta 1.048.576 tokens, útil para documentos extensos o conversaciones prolongadas.
- Decodificación especulativa mediante el borrador MTP DSpark incluido, que acelera la generación en oMLX.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible para esta variante.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según la model card; no se documentan otros idiomas.
- Sin mecanismos de rechazo: responde a solicitudes que el modelo original declinaría (abliterated).

## Casos de uso

- Investigación de interpretabilidad y mecanismos de rechazo: el modelo permite estudiar qué direcciones de activación codifican la negativa a responder, comparando sus respuestas con las de Inkling-2-Mini original en el mismo prompt.
- Red-teaming y evaluación de robustez: sirve como modelo "sin guardrails" contra el que probar clasificadores de seguridad, filtros de moderación y detectores de contenido dañino antes de desplegarlos.
- Análisis de documentos largos en local: con 1.048.576 tokens de contexto y ejecución en memoria unificada de Mac, permite resumir o extraer información de contratos, informes o corpus completos sin enviar datos a la nube.
- Procesamiento de imágenes con privacidad: la torre de visión permite describir capturas, diagramas o documentos escaneados íntegramente en el dispositivo, adecuado para entornos donde no se pueden subir imágenes a servicios externos.
- Prototipado rápido en Apple Silicon: un desarrollador puede validar prompts, flujos multimodales y estrategias de decodificación especulativa en un Mac antes de migrar a infraestructura GPU.
- Estudio de arquitecturas looped y MoE: investigadores pueden medir el efecto de los tres pases del bucle y del enrutamiento top-8 sobre calidad y latencia, usando esta release como banco de pruebas reproducible.
- Generación creativa sin restricciones de tono: escritura de ficción o guiones que aborden temas sensibles, siempre que el operador añada su propia capa de moderación si el contenido se publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 17,47 GiB (18,76 GB) en disco; en ejecución se necesita al menos esa cantidad de memoria unificada, por lo que se recomienda un Mac con 24 GB o más (32 GB para margen con contexto largo y caché KV).
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, preferiblemente Pro, Max o Ultra). No está pensado para GPU NVIDIA o AMD: el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no aplica a tarjetas gráficas discretas por el formato MLX.
- Despliegue: runtime oMLX 0.8.1+ (probado en 0.8.2), disponible en el repositorio github.com/jundot/omlx. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa con el borrador DSpark debería reducirlos frente a generación autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-oQ8 (esta ficha) | 26,4B | 3,4B (5,4B efectivos) | 1.048.576 | Texto + imagen | Apache-2.0 | MLX oQ8 |
| OpenUncensored/Inkling-2-Mini-Uncensored | 26,4B | 3,4B | 1.048.576 | Texto + imagen | Apache-2.0 | safetensors (BF16, presumiblemente) |
| thinkingmachines/Inkling-2-Mini | 26,4B | 3,4B | 1.048.576 | Texto + imagen | Apache-2.0 | safetensors |

Las tres variantes comparten arquitectura y tamaño; la diferencia está en la alineación de seguridad (la original mantiene rechazos, la Uncensored los elimina) y en el formato (esta release está cuantizada para MLX). No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas ni con modelos de otras familias.

## Limitaciones y advertencias

- Ausencia de alineación de seguridad: la abliteración elimina los rechazos, por lo que el modelo cumplirá solicitudes dañinas, ilegales o poco éticas que el original declinaría. No tiene guardrails integrados.
- No apto para producción sin capas propias: la model card exige añadir moderación, filtrado y prevención de abuso antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede inventar datos, especialmente en contextos muy largos.
- Idioma: solo inglés documentado; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y exige cumplir la ley aplicable.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon con oMLX; no hay soporte para CUDA, ROCm ni CPU genérica en esta release.
- Precisión de los expertos: los expertos NVFP4 y MXFP8 conservan su cuantización de origen, lo que puede introducir degradación frente a una versión BF16 completa; no se aportan métricas de la pérdida.
- Contexto de 1M tokens: la ventana es amplia, pero la memoria necesaria para la caché KV crece con el contexto y puede agotar equipos de 24 GB.
- Sesgos: no se documentan evaluaciones de sesgo; al eliminar la alineación, es probable que afloren sesgos del corpus de entrenamiento sin filtro.

## Enlaces

- Hugging Face: https://huggingface.co/gergei/Inkling-2-Mini-Uncensored-MLX-oQ8
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime oMLX: https://github.com/jundot/omlx
- VeriSafe.Live: https://verisafe.live
