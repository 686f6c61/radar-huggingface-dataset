# erick489/hexakey-atlas

## Resumen

HexaKey Atlas es un modelo de lenguaje conversacional en portugués brasileño publicado por el usuario erick489 en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM2.5-1.2B-Instruct, orientado a la mejora de frases en portugués de Brasil, y distribuido exclusivamente en formato GGUF con cuantización Q4_K_M. El repositorio ocupa 1,5 GB, aunque el archivo GGUF principal pesa 697,04 MiB (730.901.184 bytes).

El modelo cuenta con 1.170.340.608 parámetros según los metadatos del Hub y está etiquetado con los tags `gguf`, `q4_k_m`, `hexakey`, `conversational` y `endpoints_compatible`. La licencia declarada es la LFM Open License v1.0, heredada del modelo base de Liquid AI. Con 284 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, de reciente creación (diciembre de 2026) y con documentación muy limitada.

Su relevancia radica en ser un ejemplo de adaptación ligera de un modelo pequeño (1,2B) a una tarea concreta de edición o mejora de texto en portugués brasileño, empaquetado en GGUF para su uso en entornos con recursos limitados mediante llama.cpp u Ollama. No obstante, la ausencia de benchmarks, de detalles de entrenamiento y de una model card extensa limita seriamente su evaluación rigurosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parámetros totales | 1.170.340.608 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | portugués (pt) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (archivo `hexakey-atlas-q4_k_m.gguf`, 697,04 MiB) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. El modelo deriva de LiquidAI/LFM2.5-1.2B-Instruct, por lo que hereda la arquitectura de dicho modelo base, pero la model card de HexaKey Atlas no describe capas, mecanismos de atención ni configuración de contexto.

En cuanto al entrenamiento, la model card indica únicamente que se trata de un ajuste fino del HexaKey orientado a la mejora de frases en portugués brasileño. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni técnicas de optimización como LoRA o QLoRA. Tampoco se documenta el proceso de cuantización más allá de indicar el formato Q4_K_M y el hash SHA-256 del archivo resultante (`3c24374ee9c947e64703310b1c21adb2425b85b215e0ead3a5da83eaaad5377c`).

## Capacidades

- Generación de texto conversacional en portugués brasileño, según el tag `conversational` y el pipeline declarado.
- Mejora o reescritura de frases en portugués de Brasil, que es el propósito declarado del ajuste fino.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades heredadas del modelo base LiquidAI/LFM2.5-1.2B-Instruct: no disponibles en la documentación proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués según el campo `language: pt`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Mejora de frases en portugués brasileño: el modelo está ajustado específicamente para reescribir o pulir frases en portugués de Brasil, por lo que puede integrarse en editores de texto o herramientas de corrección estilística para hablantes de esa variante.
- Asistencia a la redacción en portugués: útil como asistente conversacional ligero para redactar correos, publicaciones o textos breves en portugués brasileño, gracias a su tamaño reducido (1,2B) que permite ejecución local.
- Despliegue en entornos con recursos limitados: al estar en GGUF Q4_K_M (697 MiB), puede ejecutarse en CPU o en GPU de gama baja mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos o aplicaciones de escritorio.
- Filtrado o normalización de texto en portugués: puede emplearse en pipelines de preprocesamiento para reescribir o estandarizar frases antes de pasarlas a otro sistema.
- Chatbots de nicho en portugués: como modelo conversacional pequeño, puede servir de base para asistentes locales en portugués brasileño con requisitos de privacidad (ejecución offline).
- Experimentación e investigación: útil como caso de estudio de fine-tuning ligero sobre modelos de 1,2B y de cuantización Q4_K_M para evaluar el impacto en calidad de tareas de edición de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para el archivo Q4_K_M (697,04 MiB), más overhead de contexto y runtime; en torno a 1-1,5 GB en total según la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para un modelo de 1,2B.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaKey Atlas | 1,17B | no disponible | sin benchmarks | LFM Open License v1.0 | GGUF Q4_K_M en Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | no disponible en esta ficha | LFM Open License v1.0 | Hugging Face (modelo base) |
| Alternativas de 1-2B en portugués | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas. El único punto de comparación claro es el modelo base LiquidAI/LFM2.5-1.2B-Instruct, del que HexaKey Atlas es un ajuste fino; se desconoce si el ajuste mejora o degrada el rendimiento general del modelo base.

## Limitaciones y advertencias

- Documentación muy escasa: no hay detalles de arquitectura, entrenamiento, contexto ni benchmarks, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación: inherente a los modelos de 1,2B y agravado por la falta de datos de evaluación.
- Idioma: el modelo está orientado únicamente al portugués (pt), presumiblemente brasileño; no hay evidencia de soporte para otros idiomas.
- Contexto: se desconoce la longitud máxima de contexto, lo que supone un riesgo en producción si se asumen ventanas largas.
- Licencia: LFM Open License v1.0 (license: other); es necesario revisar los términos aplicables al modelo base de Liquid AI antes de cualquier uso comercial, ya que la model card remite explícitamente a dichos términos.
- Modelo de nicho: 284 descargas y 0 likes; sin comunidad ni mantenimiento documentado, lo que reduce la fiabilidad para uso en producción.
- Cuantización Q4_K_M: introduce pérdida de precisión respecto al modelo base; no se han publicado comparativas de calidad antes y después de la cuantización.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero un modelo entrenado principalmente en portugués brasileño puede reflejar sesgos culturales y lingüísticos de esa variante.

## Enlaces

- Hugging Face: https://huggingface.co/erick489/hexakey-atlas
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
