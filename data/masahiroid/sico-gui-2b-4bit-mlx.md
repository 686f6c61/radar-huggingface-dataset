# masahiroid/Sico-GUI-2B-4bit-mlx

## Resumen

Sico-GUI-2B-4bit-mlx es una conversión no oficial a 4 bits (group size 64) del modelo microsoft/Sico-GUI-2B, realizada por el usuario masahiroid mediante la librería MLX de Apple. El modelo original es un modelo multimodal de tipo image-text-to-text de 2,21 mil millones de parámetros (1.881.825.088 parámetros reales en safetensors), orientado a tareas de comprensión de interfaces gráficas (GUI) y conversación multimodal. Esta versión cuantizada está pensada específicamente para Macs con Apple Silicon de 16 GB de memoria unificada, de los cuales unos 8 GB quedan utilizables por la GPU.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de comprensión de GUI en hardware de consumo Apple, algo que el modelo en precisión completa no permite con comodidad. El repositorio ocupa 1,1 GB y emplea el formato safetensors con la librería mlx. La licencia es MIT, heredada del modelo base. Los idiomas declarados son inglés y japonés. El modelo fue creado el 5 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

Se trata de una conversión de pesos, no de un modelo entrenado desde cero: el autor declara explícitamente que todo el crédito corresponde a los autores originales de microsoft/Sico-GUI-2B. La model card incluye un proceso de auditoría de seguridad con la herramienta model-audit-lite, que verifica ausencia de pesos en formato pickle, código empaquetado, checksums SHA-256, plantilla de chat idéntica al modelo fuente y sondas de seguridad en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia qwen3_5, segun tags); detalles completos no disponibles |
| Parametros totales | 1.881.825.088 (aprox. 2,21B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base microsoft/Sico-GUI-2B más allá de su naturaleza multimodal image-text-to-text y de la etiqueta qwen3_5 en el repositorio, que sugiere una base derivada de la familia Qwen 3.5. No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni el codificador visual empleado. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Respecto al proceso de conversión, el autor indica que se trata de una cuantización a 4 bits con group size 64 realizada con MLX para Apple Silicon, calibrada para Macs de 16 GB. La model card menciona que la plantilla de chat es idéntica a la del modelo fuente y que se ejecutaron sondas de seguridad en japonés sobre el modelo convertido. No se aportan detalles sobre posibles pérdidas de calidad derivadas de la cuantización ni sobre técnicas de decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), orientada a interpretación de interfaces gráficas.
- Procesamiento de instrucciones y preguntas en formato chat mediante plantilla compatible con el modelo base.
- Ejecución local en Apple Silicon mediante mlx-lm, con generación token a token.
- Capacidades de razonamiento y código: no documentadas explícitamente en la información disponible.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión avanzada o audio: no disponible en la información proporcionada más allá de la entrada de imagen.

## Casos de uso

- Automatización de pruebas de interfaz en macOS: el modelo puede recibir capturas de pantalla de aplicaciones y responder preguntas sobre elementos visibles, lo que permite validar flujos de UI en pipelines de QA ejecutados en un Mac de 16 GB sin depender de servicios en la nube.
- Asistente local de navegación GUI para usuarios japoneses: al soportar japonés e inglés, puede interpretar capturas de pantalla de aplicaciones y guiar al usuario paso a paso en la resolución de tareas, con la ventaja de que los datos no salen del dispositivo.
- Prototipado de agentes de escritorio: integrado en un script que capture la pantalla y consulte al modelo, sirve para experimentar con bucles percepción-acción sobre interfaces antes de invertir en infraestructura mayor.
- Transcripción y descripción de capturas para documentación técnica: el modelo puede generar descripciones textuales de pantallas de aplicaciones para manuales o tickets de soporte, aprovechando su naturaleza image-text-to-text.
- Evaluación de modelos multimodales en hardware de consumo: investigadores pueden comparar el comportamiento de la versión 4-bit frente al modelo original en precisión completa para estudiar el impacto de la cuantización en tareas de comprensión visual.
- Chat multimodal ligero en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con MLX, es adecuado para escenarios donde no se permite enviar imágenes a APIs externas, como entornos sanitarios o legales con datos sensibles.
- Educación y demos interactivas: su tamaño reducido y licencia MIT permiten distribuirlo en talleres o cursos para ilustrar el funcionamiento de modelos multimodales cuantizados en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor indica que está dimensionado para Macs de 16 GB, con unos 8 GB utilizables por la GPU; el repositorio pesa 1,1 GB en disco.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con al menos 16 GB de memoria unificada. No está pensado para GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en Macs de 16 GB; no aplica a GPUs discretas convencionales por el uso de MLX.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `mlx_lm.load`/`generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/Sico-GUI-2B-4bit-mlx | 1,88B (4-bit) | no disponible | safetensors MLX | MIT | Hugging Face, 0 descargas |
| microsoft/Sico-GUI-2B (base) | 2,21B | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de comprensión de GUI en la documentación proporcionada; la comparación principal posible es con el modelo base en precisión completa, del que esta versión es una conversión directa.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no es el desarrollador original y no garantiza paridad de comportamiento con microsoft/Sico-GUI-2B.
- La cuantización a 4 bits con group size 64 puede degradar la precisión en tareas de razonamiento o percepción visual fina; no se documenta la magnitud de esa pérdida.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje y multimodal, especialmente al describir elementos de interfaz que no estén claramente visibles.
- Sesgos: no se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento no puede descartarse su presencia.
- Licencia MIT: permite uso comercial, pero al derivar de un modelo de Microsoft conviene revisar los términos del modelo base y de cualquier componente de terceros.
- Despliegue restringido a Apple Silicon con MLX; no es portable directamente a CUDA sin reconversión.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación en producción.
- La fecha de creación (diciembre de 2026) y la ausencia de benchmarks impiden evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/masahiroid/Sico-GUI-2B-4bit-mlx
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Herramienta de auditoría model-audit-lite: https://github.com/masahiroid/model-audit-lite
- Documentación de MLX: https://github.com/ml-explore/mlx
- Documentación de mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
