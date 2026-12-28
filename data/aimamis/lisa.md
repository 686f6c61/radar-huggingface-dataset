# AiMamis/Lisa

## Resumen
Lisa es un adaptador LoRA de generación de imágenes texto-a-imagen publicado por el usuario AiMamis en Hugging Face. No es un modelo base completo: se trata de un LoRA que se aplica sobre krea/Krea-2-Turbo, un modelo de difusión de la familia Krea-2 en su variante Turbo orientada a baja latencia.

El adaptador se distribuye en formato diffusers con alrededor de 0,5 GB de tamaño de repositorio y licencia OpenRAIL++. Su propósito es incorporar un concepto o estilo concreto, activado mediante la palabra disparadora `lida`, dentro del ecosistema de pipelines de diffusers compatibles con el modelo base.

Es relevante ahora porque permite añadir personalización estilística o de personaje sobre un modelo Turbo sin reentrenar el modelo completo, lo que reduce los requisitos de GPU y facilita el despliegue en entornos de inferencia rápida.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusión texto-a-imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; el prompt de disparo es `lida`) |
| Licencia | OpenRAIL++ |
| Formato de pesos | safetensors (formato diffusers; no confirmado explícitamente en la información) |

## Arquitectura y entrenamiento
Lisa es un adaptador LoRA, es decir, una serie de matrices de bajo rango que se inyectan en las capas del modelo base `krea/Krea-2-Turbo` para modular su comportamiento sin modificar los pesos originales. La model card no detalla el rango del LoRA, las capas objetivo ni la configuración de entrenamiento.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de pasos, la composición del dataset ni sobre el uso de técnicas como RLHF o DPO, que en cualquier caso no se aplican de forma habitual en adaptadores de difusión. Tampoco se documenta ninguna innovación técnica específica más allá de la propia naturaleza LoRA y de su integración con la plantilla `diffusion-lora` de diffusers.

## Capacidades
- Generación de imágenes texto-a-imagen mediante pipelines de diffusers.
- Personalización de conceptos o estilos activada por la palabra disparadora `lida`.
- Compatibilidad con el modelo base krea/Krea-2-Turbo, de la familia Turbo, orientada a inferencia con pocos pasos.
- Integración con la plantilla `template:diffusion-lora` de Hugging Face y con el widget de generación de imágenes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think): no aplican a este tipo de adaptador.
- No se documentan capacidades multilingües ni de seguimiento de instrucciones complejas.

## Casos de uso
- Generación de arte conceptual: aplicar el LoRA sobre Krea-2-Turbo para producir variaciones consistentes de un concepto o estilo identificado por `lida`, adecuado para fases de exploración visual rápida.
- Prototipado de personajes: usar el disparador `lida` para mantener coherencia visual en avatares o ilustraciones de un personaje concreto en múltiples prompts.
- Ilustración para contenidos digitales: generar imágenes de cabecera, portadas o banners con un estilo personalizado integrando el LoRA en un pipeline de diffusers automatizado.
- Creación de assets para videojuegos o aplicaciones: producir variantes de un asset visual con estilo controlado y baja latencia gracias al modelo base Turbo.
- Experimentación en investigación: servir como ejemplo reproducible de entrenamiento y uso de LoRA sobre modelos de difusión Turbo para estudiar personalización visual.
- Flujos de diseño iterativo: combinar el adaptador con otros LoRA o con técnicas de control (según compatibilidad no documentada) para refinar propuestas visuales en ciclos rápidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el LoRA ocupa unos 0,5 GB en disco; la VRAM real depende del modelo base Krea-2-Turbo, cuyos requisitos no están documentados en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del modelo base y de la cuantización empleada.
- Opciones de despliegue: pipelines de diffusers (según la librería declarada), con posibilidad de cuantización del modelo base (no documentada para este adaptador).
- Latencia y throughput: no disponibles; en parte determinados por la naturaleza Turbo del modelo base.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lisa (AiMamis) | LoRA sobre Krea-2-Turbo | no disponible | no disponible | OpenRAIL++ | Hugging Face, 0 descargas, 0 likes |
| krea/Krea-2-Turbo | Modelo base de difusión Turbo | no disponible | no disponible | no disponible en la información | Hugging Face, referenciado como base |
| Otros LoRA de diffusers | Adaptadores LoRA | no disponible | no disponible | variable | Hugging Face |

No se dispone de información suficiente para establecer comparativas cuantitativas con alternativas concretas.

## Limitaciones y advertencias
- La model card es mínima: solo documenta la palabra disparadora `lida`, la licencia y el modelo base; no incluye detalles de entrenamiento, rango ni capas objetivo.
- El modelo tiene 0 descargas y 0 likes, y el repositorio se creó y actualizó en un margen de menos de un minuto el 28 de diciembre de 2026; no hay evidencia de validación por la comunidad.
- Riesgo de alucinación visual y de artefactos propio de los modelos de difusión; la calidad dependerá del prompt, del scheduler y de los parámetros de muestreo, no documentados.
- Sesgos desconocidos: no hay información sobre la distribución del dataset de entrenamiento ni sobre sesgos de género, etnia o culturales.
- La licencia OpenRAIL++ impone restricciones de uso (uso responsable y prohibición de determinados fines); conviene revisar sus cláusulas antes de un uso comercial.
- Sin documentación sobre compatibilidad con otras herramientas (ControlNet, IP-Adapter, etc.) ni sobre si requiere ajustes específicos de peso para combinarse con otros LoRA.
- No se declara el formato exacto de los pesos ni los archivos incluidos, solo que el repositorio usa diffusers.

## Enlaces
- Hugging Face: https://huggingface.co/AiMamis/Lisa
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Archivos del repositorio: https://huggingface.co/AiMamis/Lisa/tree/main
