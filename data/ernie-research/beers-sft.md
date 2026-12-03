# ernie-research/Beers-SFT

## Resumen

Beers-SFT es un modelo multimodal de aproximadamente 4.974 millones de parámetros (4B) desarrollado por ernie-research, construido sobre la base de Qwen3-VL 4B y entrenado mediante el pipeline Beers / Cheers V2. Integra en un único modelo cuatro capacidades diferenciadas: generación de imágenes a partir de texto, edición de imágenes guiada por instrucciones, comprensión de imágenes y generación de texto conversacional. El checkpoint publicado corresponde a la fase de ajuste supervisado (SFT) del pipeline.

La propuesta técnica más destacable es que la generación de imágenes opera en espacio de píxeles mediante difusión con flow matching y actualizaciones de Euler, sin necesidad de un VAE separado. Esto simplifica el despliegue (un único modelo, sin componentes auxiliares de codificación latente) y lo diferencia de la mayoría de modelos de difusión, que trabajan en espacio latente. La resolución de salida se controla mediante una rejilla: la imagen resultante mide `alto × 16` por `ancho × 16` píxeles, de modo que la configuración por defecto (128 × 128 de rejilla) produce imágenes de 2048 × 2048.

El modelo se distribuye con licencia Apache 2.0 en formato safetensors fragmentado, con pesos en `bfloat16` por defecto, y requiere `trust_remote_code=True` porque el repositorio incluye una implementación de modelo personalizada. Es relevante para equipos que quieran unificar generación y comprensión de imágenes en un solo artefacto desplegable, aunque su adopción temprana (30 descargas, 6 likes en el momento de la consulta) indica que aún no cuenta con un ecosistema amplio de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3-VL 4B; generación de imagen por difusión en espacio de píxeles con flow matching |
| Parametros totales | 4.974.494.177 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentado (`custom_code` en transformers) |

## Arquitectura y entrenamiento

Beers-SFT parte de Qwen3-VL 4B como columna vertebral vision-language y se ajusta mediante el pipeline Beers / Cheers V2. La rama de generación de imágenes utiliza difusión en espacio de píxeles con flow matching y actualizaciones de Euler, sin VAE separado, lo que implica que el propio modelo procesa y produce píxeles directamente. La inferencia expone parámetros específicos de este esquema: número de pasos (`num_steps`, 75 en los ejemplos), `shift` (3.0 en texto-a-imagen, 6.0 en edición), `cfg_scale` (guía sin clasificador de texto), `image_cfg_scale` (guía por imagen de referencia en edición), `kappa` (0.35 en los ejemplos) y `ssg_scale` (guía espacial de muestreo, desactivada con valor 1.0). El checkpoint publicado es el resultado de ajuste supervisado (SFT); no se detalla en la información disponible si hubo fases posteriores de RLHF o DPO.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre la estrategia de alineación. La model card tampoco documenta innovaciones adicionales como decodificación especulativa o atención lineal. El tamaño del repositorio (9,9 GB) es coherente con pesos en bfloat16 de un modelo de ~4B parámetros junto con el código personalizado.

## Capacidades

- Generación de imágenes texto-a-imagen con control de resolución mediante rejilla (`alto × 16` por `ancho × 16`), pasos de difusión, `shift`, `cfg_scale`, prompt negativo y semilla.
- Edición de imágenes guiada por instrucciones, con guía separada para texto (`cfg_scale`) y para la imagen de referencia (`image_cfg_scale`).
- Comprensión de imágenes: respuesta a preguntas sobre una imagen de entrada (`model.understand`), con control de `max_new_tokens` y muestreo.
- Generación de texto causal (`text` mode) y generación de texto conversacional en un turno usuario-asistente (`chat` mode).
- Interfaz compatible con Hugging Face Transformers mediante `AutoModel.from_pretrained` con `trust_remote_code=True`.
- Soporte de prompt negativo en generación y edición de imágenes.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Generación de imágenes bajo demanda en aplicaciones creativas: el modelo produce imágenes de hasta 2048 × 2048 con la configuración por defecto y permite fijar semilla para reproducibilidad, lo que facilita la integración en herramientas de diseño y prototipado.
- Edición fotográfica asistida por instrucciones: dado un par imagen + texto ("cambia el cielo a un atardecer rosa suave"), el modelo devuelve la imagen editada, con control independiente de la fidelidad al texto y a la referencia mediante `cfg_scale` e `image_cfg_scale`.
- Descripción y análisis de imágenes: el modo `understand` permite responder preguntas sobre contenido visual, útil para etiquetado automático, accesibilidad (descripciones alternativas) o moderación asistida.
- Unificación de pipelines multimodales: al combinar generación, edición, comprensión y texto en un único checkpoint, se reduce el número de servicios desplegados y la complejidad operativa frente a soluciones que encadenan un modelo de difusión con un VLM separado.
- Prototipado rápido de productos multimodales: la interfaz estándar de Transformers y el script `run.py` incluido permiten validar flujos de generación y edición con pocas líneas de código antes de invertir en infraestructura.
- Generación de texto y chat en el mismo artefacto: los modos `text` y `chat` permiten cubrir tareas de continuación y conversación simple sin añadir otro modelo al despliegue.
- Experimentación en investigación: al ser un checkpoint SFT con licencia Apache 2.0 y código personalizado incluido, es adecuado como base para ajuste fino o para estudiar difusión en espacio de píxeles sin VAE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~4,97B parámetros en bfloat16, los pesos ocupan aproximadamente 9,9 GB, por lo que se necesita margen adicional para activaciones, el proceso de difusión y el código personalizado.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de pesos, se requiere al menos una GPU con más de 10 GB de memoria libre; una A100 o H100 ofrece holgura para lotes y resoluciones altas.
- GPU de consumo: no confirmado en la información disponible. Una RTX 4090 (24 GB) debería poder alojar los pesos en bfloat16, pero no se documenta rendimiento ni compatibilidad probada.
- Opciones de despliegue: carga vía `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True, torch_dtype=torch.bfloat16, device_map="auto")` y script CLI `run.py` incluido. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ejemplos usan 75 pasos de difusión para generación y edición, lo que condiciona el tiempo de inferencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beers-SFT | ~4,97B | no disponible | Texto-a-imagen, edición, comprensión, texto/chat | Apache 2.0 | Hugging Face (30 descargas) |
| Qwen3-VL 4B | ~4B (no confirmado en la fuente) | no disponible | Comprensión vision-language | no disponible en la fuente | Hugging Face |
| Modelos de difusión en espacio latente (p. ej. familia Stable Diffusion) | no disponible en la fuente | no aplica | Texto-a-imagen y edición | no disponible en la fuente | Amplia |

La comparación cuantitativa con alternativas no está disponible: la información proporcionada no incluye resultados de benchmarks ni especificaciones detalladas de los modelos de referencia. La diferencia cualitativa principal de Beers-SFT frente a modelos de difusión convencionales es la ausencia de VAE y el trabajo en espacio de píxeles, junto con la integración de comprensión y generación en un solo checkpoint.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones publicadas que permitan estimar la fiabilidad en comprensión de imágenes o generación de texto.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con entradas largas.
- Requiere `trust_remote_code=True` y ejecución de código personalizado incluido en el repositorio; solo debe cargarse desde fuentes de confianza.
- La generación de imágenes exige ajuste manual de varios hiperparámetros (`steps`, `shift`, `cfg_scale`, `kappa`, `ssg_scale`) y el uso de rejillas pares; no hay guía publicada sobre valores óptimos más allá de los ejemplos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías, limitaciones de responsabilidad ni condiciones adicionales del autor.
- Adopción muy temprana (30 descargas, 6 likes): ausencia de validación comunitaria y de informes independientes de calidad.
- No se documenta soporte para tool calling ni flujos de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ernie-research/Beers-SFT
- Repositorio del proyecto en GitHub: https://github.com/ernie-research/Beers
- Paper referenciado (arXiv:2612.03216): https://arxiv.org/abs/2612.03216
