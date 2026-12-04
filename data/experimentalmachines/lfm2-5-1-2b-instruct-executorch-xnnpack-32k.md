# experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch-XNNPACK-32k

## Resumen

LFM2.5-1.2B-Instruct-ExecuTorch-XNNPACK-32k es una exportación del modelo LiquidAI/LFM2.5-1.2B-Instruct realizada por el usuario experimentalmachines, empaquetada en formato ExecuTorch para inferencia en dispositivo (on-device), principalmente en Android. El modelo base es un transformer de 1.200 millones de parámetros desarrollado por Liquid AI, y esta variante concreta está cuantizada con GPTQ en esquema 8da4w (activaciones de 8 bits, pesos de 4 bits) para ejecutarse sobre el backend XNNPACK en CPU ARM64.

La relevancia de esta ficha no está en el modelo base, sino en el formato de despliegue: los ficheros `.pte` permiten ejecutar un LLM de 1,2B parámetros en teléfonos sin GPU dedicada, con ventanas de contexto fijas que van de 2.048 a 32.768 tokens. El fichero de 32k ocupa solo 0,83 GB, lo que lo hace viable en dispositivos con presupuesto de memoria ajustado.

El repositorio incluye además variantes para aceleradores NPU de MediaTek (NeuroPilot) en las plataformas MT6989 (Dimensity 9300) y MT6991 (Dimensity 9400), aunque estas últimas solo han sido verificadas estructuralmente, no ejecutadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5 de Liquid AI); exportado a ExecuTorch con backend XNNPACK |
| Parámetros totales | 1.200 millones (1,2B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Fija por fichero: 2.048, 4.096, 8.192, 16.384 o 32.768 tokens (variante XNNPACK); 512 a 8.192 en variantes NPU MediaTek |
| Tipos de cuantización | GPTQ 8da4w (activaciones 8 bits, pesos 4 bits); variantes NPU: a16w4kv8 y a16w8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (licencia propia de Liquid AI, marcada como "other") |
| Formato de pesos | ExecuTorch `.pte` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-1.2B-Instruct de Liquid AI, un transformer de 1,2B parámetros ajustado para instrucciones. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La innovación técnica de esta exportación reside en el pipeline de compilación: el modelo se cuantiza con GPTQ a 8da4w y se exporta a ExecuTorch 1.4.0, generando ficheros `.pte` autónomos con la ventana de contexto fijada en tiempo de compilación. El runtime reserva la totalidad de la caché KV al cargar el modelo, por lo que la ventana no es configurable en ejecución y debe elegirse el fichero con la ventana más grande que el dispositivo pueda sostener. Las variantes NPU emplean el runner de MediaTek NeuroPilot con cuantización específica por plataforma (a16w4kv8 para MT6989, a16w8 para MT6991) y están divididas en cuatro chunks por fichero.

## Capacidades

- Generación de texto e instrucciones en inglés (los smoke tests documentados responden "Paris" a preguntas de completado).
- Inferencia on-device en CPU ARM64 mediante XNNPACK, sin necesidad de GPU.
- Ejecución en aceleradores NPU MediaTek Dimensity 9300 y 9400 (variantes específicas, verificadas solo estructuralmente).
- Compatibilidad con cualquier runtime ExecuTorch 1.4.0 para las variantes CPU y GPU Vulkan.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de texto offline en Android: el fichero de 2k (0,80 GB) permite ejecutar un LLM de 1,2B parámetros en un teléfono de gama media sin conexión, útil para autocompletado, resúmenes cortos o respuestas a preguntas simples.
- Procesamiento de documentos largos en dispositivo: la variante de 32k (0,83 GB) admite contextos de hasta 32.768 tokens, adecuada para resumir informes o extraer datos de contratos sin enviar el texto a la nube.
- Privacidad por diseño: al ejecutarse íntegramente en el dispositivo, el modelo es apto para aplicaciones que manejan datos personales o sanitarios donde no se permite la salida de datos a servidores externos.
- Prototipado de aplicaciones móviles con ExecuTorch: los ficheros `.pte` se integran directamente en la app openweights y en cualquier runtime ExecuTorch 1.4.0, lo que facilita validar flujos de inferencia local antes de pasar a producción.
- Aceleración en dispositivos MediaTek de gama alta: las variantes NeuroPilot para Dimensity 9300 y 9400 descargan el cómputo a la NPU, reduciendo consumo energético en tareas de dictado o traducción en tiempo real.
- Evaluación comparativa de backends: el repositorio ofrece el mismo modelo en CPU (XNNPACK) y NPU (NeuroPilot), lo que permite medir latencia y consumo entre ambos caminos de ejecución en un mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta un smoke test cualitativo ("Paris") superado en las variantes XNNPACK, y una verificación estructural (sin ejecución) en las variantes NPU.

## Requisitos de hardware

- VRAM/RAM estimada: 0,80 GB para la variante 2k, 0,81 GB para 16k y 0,83 GB para 32k en XNNPACK; 0,13 a 0,20 GB por chunk en MT6989 y 0,27 a 0,41 GB por chunk en MT6991.
- El presupuesto de referencia de la model card es de 5 GB (`fits_phone_budget` en cada `config.json`), que incluye el peso del modelo más la caché KV completa reservada al cargar.
- GPU recomendadas: no aplica; el backend XNNPACK es CPU ARM64. Existen ficheros para GPU Vulkan ejecutables en cualquier runtime ExecuTorch 1.4.0.
- Cabe en GPU de consumo: no aplica para esta exportación; está pensada para SoC móviles.
- Opciones de despliegue: ExecuTorch 1.4.0 (CPU vía XNNPACK, GPU vía Vulkan), app openweights para Android, runner de MediaTek NeuroPilot para las variantes NPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-ExecuTorch-XNNPACK-32k | 1,2B | 2k a 32k (fijo por fichero) | ExecuTorch `.pte` | lfm1.0 | Hugging Face, 693 descargas |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1,2B | no disponible | safetensors | lfm1.0 | Hugging Face |
| Alternativas on-device de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento que permitan comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La ventana de contexto está fijada en el fichero `.pte` y no puede modificarse en tiempo de ejecución; es necesario elegir la variante adecuada antes del despliegue.
- El runtime reserva toda la caché KV al cargar, por lo que un fichero con ventana excesiva puede agotar la memoria del dispositivo aunque el peso del modelo sea pequeño.
- El smoke test documentado indica que la plantilla de chat no se renderizó correctamente con el prompt de completado; conviene validar el formato de prompt antes de usar el modelo en producción.
- Las variantes NPU solo han sido verificadas estructuralmente, sin ejecución en hardware real, según la model card.
- Licencia lfm1.0: es una licencia propia de Liquid AI marcada como "other"; es imprescindible revisar sus términos antes de un uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, pero inherentes a un modelo de 1,2B parámetros.
- Idiomas soportados no especificados; el único comportamiento verificado es en inglés.
- El repositorio ocupa 17,4 GB por la multiplicidad de variantes; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-1.2B-Instruct-ExecuTorch-XNNPACK-32k
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- App openweights: https://github.com/alpharomercoma/openweights
