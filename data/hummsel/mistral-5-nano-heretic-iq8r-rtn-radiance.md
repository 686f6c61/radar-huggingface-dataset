# hummsel/mistral-5-nano-heretic-iq8r-rtn-radiance

## Resumen

`hummsel/mistral-5-nano-heretic-iq8r-rtn-radiance` es un contenedor Radiance RAD2 cuantizado en formato IQ8R-RTN derivado del checkpoint `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, que a su vez parte del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura declarada `mistrallarge5`, orientado a inferencia sobre GPUs AMD mediante el runtime Radiance.

El contenedor pesa 59.214.630.912 bytes (aproximadamente 55,15 GiB) e incluye el encoder de visión Pixtral y una cabeza de borrador MTP (multi-token prediction) para decodificación especulativa. La cuantización aplica IQ8R-RTN al tronco, int8 a la cabeza MTP y al LM head, y mantiene los expertos enrutados en MXFP4 nativo. El contexto declarado alcanza 1.048.576 tokens.

Es relevante porque muestra el ecosistema de cuantización y empaquetado que se está formando alrededor de modelos MoE multimodales de gran tamaño: en lugar de distribuir pesos en safetensors o GGUF, este repositorio usa un formato propietario (RAD2) pensado para un runtime concreto (Radiance 2.11.0+), lo que condiciona por completo su despliegue. No se ha re-evaluado este contenedor concreto, por lo que no hay benchmarks propios publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistrallarge5` (transformer MoE multimodal con encoder de vision Pixtral y cabeza MTP) |
| Parametros totales | 95B (segun el nombre del checkpoint base) |
| Parametros activos | 7B (segun el nombre del checkpoint base) |
| Longitud de contexto | 1.048.576 tokens (declarada) |
| Tipos de cuantizacion | IQ8R-RTN en el tronco, int8 en MTP y LM head, MXFP4 nativo en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (pesos) y Apache 2.0 (herramientas Radiance) |
| Formato de pesos | RAD2 (contenedor `.rad`), no GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es `mistrallarge5`, un transformer Mixture-of-Experts multimodal con 95B parámetros totales y aproximadamente 7B activos por token, según la nomenclatura del checkpoint base. Incluye un encoder de visión Pixtral para entrada image-text-to-text y una cabeza de borrador MTP que habilita decodificación especulativa multi-token, lo que en modelos MoE de este tamaño reduce la latencia de generación al predecir varios tokens por paso de verificación.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es un checkpoint "Heretic", etiqueta que en este ecosistema indica una variante con salvaguardas reducidas o eliminadas respecto al modelo original; no se detalla el procedimiento exacto de ablación. La conversión al contenedor RAD2 se realizó con Radiance 2.11.0+ usando la receta `data/recipes/nemochonk-nano-iq8r-head.recipe`, y no se ha re-evaluado tras la cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text gracias al encoder Pixtral incluido en el contenedor.
- Decodificación especulativa mediante la cabeza MTP incluida, orientada a reducir latencia en inferencia.
- Modo de razonamiento configurable: la model card original recomienda `reasoning_effort` con valores `low`, `high` o `max`.
- Ventana de contexto muy larga (1.048.576 tokens declarados), adecuada para documentos extensos y conversaciones multi-turno.
- Variante "uncensored": las salvaguardas del modelo original están reducidas o eliminadas según la etiqueta `heretic`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas soportados.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de 1.048.576 tokens permite procesar informes, expedientes o manuales técnicos completos junto con sus figuras y diagramas en una sola pasada, sin fragmentación.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o fotos de producto adjuntas, manteniendo el historial completo dentro de la ventana de contexto.
- Procesamiento de documentación técnica y planos: la combinación de encoder Pixtral y contexto largo permite extraer especificaciones de planos, esquemas eléctricos o diagramas de arquitectura junto al texto asociado.
- Generación asistida de código con contexto de repositorio: con 1M de tokens de contexto es viable incluir varios ficheros fuente y documentación en el prompt; requiere confirmar soporte de tool calling antes de integrarlo en pipelines de CI/CD.
- Investigación sobre modelos sin salvaguardas: la variante Heretic es útil para estudiar el impacto de las salvaguardas en el comportamiento del modelo y para experimentos de alineación, siempre en entornos controlados.
- Evaluación de cuantización IQ8R-RTN sobre MoE: este contenedor sirve para medir la degradación de calidad de la cuantización IQ8R-RTN frente al checkpoint nativo en tareas multimodales, comparando salidas con el original.
- Despliegue en infraestructura AMD: la configuración de referencia usa TP=2 sobre dos AMD Radeon AI PRO R9700, lo que lo convierte en un caso de prueba para servir modelos MoE de 95B en GPUs AMD con Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados enlazados desde el repositorio Heretic original corresponden al checkpoint nativo y que este contenedor RAD2/IQ8R-RTN no ha sido re-evaluado tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor ocupa 55,15 GiB en disco; en inferencia con IQ8R-RTN más cabezas int8 y expertos MXFP4 se necesita espacio adicional para caché KV y activaciones, por lo que se requiere un entorno multi-GPU.
- GPU recomendadas: la configuración de referencia del autor usa TP=2 sobre dos AMD Radeon AI PRO R9700. No se documentan configuraciones para NVIDIA (A100, H100) en la información disponible.
- ¿Cabe en GPU de consumo? No con los datos disponibles; 55,15 GiB de pesos superan la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: exclusivamente Radiance con soporte de `mistrallarge5` (Radiance 2.11.0+). La model card indica que el fichero no está pensado para vLLM ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hummsel/mistral-5-nano-heretic-iq8r-rtn-radiance | 95B totales / 7B activos | 1.048.576 | RAD2 (IQ8R-RTN) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, solo runtime Radiance |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B totales / 7B activos | no disponible | checkpoint nativo | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF | 95B totales / 7B activos | no disponible | GGUF | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | checkpoint nativo | no disponible | Hugging Face |

Las tres alternativas comparten el mismo modelo base; la diferencia principal es el formato de distribución y el nivel de cuantización. La versión GGUF es la opción compatible con llama.cpp y Ollama, mientras que este contenedor RAD2 solo funciona con Radiance. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Formato propietario: el fichero `.rad` solo es utilizable con Radiance con soporte de `mistrallarge5`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Sin re-evaluación: la cuantización IQ8R-RTN no ha sido validada con benchmarks por el autor; la calidad real respecto al checkpoint nativo es desconocida.
- Variante "uncensored": las salvaguardas reducidas o eliminadas implican riesgo elevado de generar contenido dañino, sesgado o inapropiado; no es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos MoE de este tamaño con contexto muy largo tienden a degradar la precisión en posiciones intermedias del contexto.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con condiciones específicas que deben revisarse en `LICENSE.md` antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Descargas y likes: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Hardware: requiere configuración multi-GPU; no hay datos de latencia ni throughput publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hummsel/mistral-5-nano-heretic-iq8r-rtn-radiance
- Checkpoint Heretic original: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base subyacente: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Evaluación original y releases GGUF: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Conversión Radiance: StillDeadcode/radiance (referenciado en la model card, sin URL directa disponible)
