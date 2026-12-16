# Denovarix/Radha-DNX-1-Medium

## Resumen

Radha (DNX-1 Medium) es una variante de publicación del modelo openai/gpt-oss-20b, distribuida por el usuario Denovarix. Según la model card, los pesos son idénticos archivo por archivo a los del modelo base; la única diferencia es la plantilla de chat (`chat_template.jinja`), en la que se coloca primero la raíz en las instrucciones de sistema, se renombra la identidad a Radha y se fija el nivel de razonamiento en alto por defecto.

El modelo se distribuye en formato transformers con pesos safetensors cuantizados a 8 bits en formato mxfp4, lo que reduce el tamaño del repositorio a 13,8 GB. Se etiqueta como compatible con endpoints y declara soporte para inglés, hindi y bengalí, aunque al compartir pesos con el modelo base no hay evidencia en la información disponible de que se haya realizado un ajuste específico para esos idiomas.

Su relevancia es limitada: no aporta mejoras de arquitectura ni de entrenamiento respecto al modelo base, sino una personalización de la plantilla conversacional. Resulta útil únicamente para quienes quieran una identidad y configuración de razonamiento predefinidas sin modificar el prompt manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de openai/gpt-oss-20b (detalles de arquitectura del base no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit, mxfp4 |
| Idiomas soportados | Inglés (en), hindi (hi), bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers); existe variante GGUF en Denovarix/Radha-DNX-1-Medium-GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada: no se detallan el tipo de transformer, el número de capas, la dimensión de atención ni si emplea mecanismos como atención lineal o mezcla de expertos. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card indica explícitamente que los pesos son idénticos a los de openai/gpt-oss-20b y que la única modificación es la plantilla de chat: la raíz se sitúa primero en las instrucciones de desarrollador, la línea de identidad nombra a Radha y el razonamiento se configura en nivel alto por defecto. No se documenta ningún proceso de ajuste fino adicional sobre esos pesos.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base.
- Modo de razonamiento configurable, fijado en nivel alto por defecto mediante la plantilla de chat.
- Identidad personalizada como Radha definida en las instrucciones de sistema.
- Soporte declarado de inglés, hindi y bengalí (sin evidencia de ajuste específico en la información disponible).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional con identidad fija: la plantilla de chat ya define el nombre Radha y el razonamiento alto, por lo que puede desplegarse como chatbot sin configurar manualmente el system prompt.
- Evaluación comparativa de plantillas de chat: al compartir pesos con gpt-oss-20b, permite medir el efecto de cambiar el orden de las instrucciones de sistema y el nivel de razonamiento sin variar el modelo.
- Despliegue en endpoints compatibles: la etiqueta endpoints_compatible facilita su uso en infraestructuras que sirven modelos en formato transformers.
- Inferencia cuantizada en 8 bits mxfp4: el formato de pesos reduce el tamaño del repositorio a 13,8 GB, adecuado para entornos con memoria limitada respecto a la versión sin cuantizar.
- Uso en entornos de habla hindi o bengalí: el etiquetado multilingüe permite probar conversaciones en esos idiomas, aunque sin garantía de calidad específica.
- Distribución en GGUF: la variante Denovarix/Radha-DNX-1-Medium-GGUF permite ejecución en herramientas de inferencia local compatibles con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 13,8 GB en cuantización 8-bit mxfp4, pero no se debe inferir de él el requisito exacto de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); variante GGUF disponible para herramientas compatibles con ese formato. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Denovarix/Radha-DNX-1-Medium | No disponible | No disponible | Apache 2.0 | Hugging Face (transformers y GGUF) | Pesos idénticos a gpt-oss-20b; solo cambia la plantilla de chat |
| openai/gpt-oss-20b | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face | Modelo base del que derivan los pesos |
| Denovarix/Radha-DNX-1-Medium-GGUF | No disponible | No disponible | Apache 2.0 | Hugging Face | Misma variante en formato GGUF |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos son idénticos a openai/gpt-oss-20b: no hay mejora de calidad, seguridad ni rendimiento respecto al modelo base.
- La única modificación es la plantilla de chat; cualquier limitación del modelo base se hereda sin cambios.
- El soporte de hindi y bengalí está declarado en las etiquetas, pero no se documenta ningún entrenamiento o ajuste específico para esos idiomas.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad en la documentación proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su fiabilidad en producción.
- El recuento de parámetros no está verificado; no se debe asumir el tamaño del modelo a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denovarix/Radha-DNX-1-Medium
- Variante GGUF y model card completa: https://huggingface.co/Denovarix/Radha-DNX-1-Medium-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Código: https://github.com/Denovarix/radha
