# maxexcloo/matilda-quokka-1-40b-radiance

## Resumen

Matilda Quokka 1 40B Radiance (IQ8R) es una conversión de formato del modelo base Matilda-Quokka-1-40B de Maincode, publicada por el usuario maxexcloo. No se trata de un nuevo entrenamiento, sino de un empaquetado del modelo original en el formato de contenedor Radiance, con el tronco cuantizado a IQ8R (mediante redondeo al más cercano) y el relay de Quokka mantenido en f32. Según la model card, el modelo subyacente corresponde al modelo de texto de Qwen3.5 con el relay de Quokka, descrito como un mapa afín del flujo residual tras la capa 43.

La relevancia de esta publicación es fundamentalmente de infraestructura: permite ejecutar un modelo de 40B parámetros en GPUs de consumo profesional mediante cuantización de 8 bits y paralelismo tensorial. El autor reporta pruebas en dos R9700 con tp 2, ocupando unos 25 GiB por tarjeta, con decodificación de aproximadamente 30 tokens por segundo y soporte de chat con y sin modo thinking y de llamadas a herramientas.

El repositorio ocupa 40,7 GB y contiene un único archivo de pesos en formato Radiance. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de texto de Qwen3.5 con relay de Quokka, mapa afín del flujo residual tras la capa 43) |
| Parametros totales | 40B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según el comando de ejemplo de la model card) |
| Tipos de cuantizacion | IQ8R (tronco en 8 bits por redondeo al más cercano, relay en f32); receta w8a8 con formato fwht128 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance (`.rad`) |

## Arquitectura y entrenamiento

El modelo base es Matilda-Quokka-1-40B de Maincode, construido sobre el modelo de texto de Qwen3.5 e incorporando el denominado relay de Quokka: un mapa afín aplicado al flujo residual después de la capa 43. La model card no detalla el número de capas total, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; todos esos datos deben considerarse no disponibles en la información proporcionada.

La conversión a Radiance se realizó desde la versión bf16 del modelo base mediante la receta `matilda-quokka-1-40b-iq8r.recipe`, con los parámetros `quantization_config.quant_method=w8a8` y `quantization_config.fmt=fwht128`. El autor indica que dos conversiones independientes produjeron resultados idénticos byte a byte, lo que sugiere un proceso determinista. El tronco se cuantiza a IQ8R y el relay se conserva en f32 para preservar la precisión de esa transformación residual. Es necesario un build de Radiance con soporte de Quokka (PR #1393); versiones anteriores omiten el relay.

## Capacidades

- Generación de texto conversacional multi-turno, con modo thinking activable y desactivable.
- Soporte de llamadas a herramientas (tool calls), verificado por el autor en las pruebas realizadas.
- Contexto largo de hasta 262.144 tokens según el ejemplo de despliegue.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento y código: no verificados explícitamente en la model card, aunque el modelo base deriva de Qwen3.5.
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 262.144 tokens, lo que permite mantener historiales largos de cliente y documentación de referencia en la misma ventana sin truncado agresivo.
- Asistentes con herramientas en producción: al soportar tool calls, puede integrarse en flujos donde el modelo decide invocar APIs externas, consultar bases de datos o ejecutar acciones, con el modo thinking desactivable para reducir latencia en rutas críticas.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto, es adecuado para resumir, extraer información estructurada o responder preguntas sobre contratos, informes o codebases completos en una sola pasada.
- Despliegue en infraestructura de gama profesional: la cuantización IQ8R permite servir el modelo en dos R9700 con 25 GiB por tarjeta, lo que lo hace viable en clústeres pequeños sin GPUs de centro de datos.
- Razonamiento multi-paso con modo thinking: para tareas de análisis, planificación o resolución de problemas donde se requiere una cadena de razonamiento explícita antes de la respuesta final, activando el modo thinking.
- Experimentación en investigación sobre formatos de cuantización: al ser una conversión reproducible byte a byte con receta publicada, sirve como referencia para estudiar el impacto de IQ8R y del tratamiento en f32 del relay de Quokka frente al bf16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es empírico: aproximadamente 30 tokens por segundo en decodificación sobre dos R9700 con tp 2 y caché KV en i8.

## Requisitos de hardware

- VRAM estimada: unos 25 GiB por tarjeta en configuración tp 2 (dos GPUs), según las pruebas del autor. El archivo de pesos ocupa 37,9 GiB en disco.
- GPUs recomendadas: el autor probó con dos AMD R9700. No se han publicado pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el tamaño del archivo (37,9 GiB) y los 25 GiB por tarjeta reportados indican que no cabe en una RTX 4090 de 24 GB en configuración tp 2; no hay datos sobre si cabe en una sola GPU de 48 GB o superior.
- Opciones de despliegue: Radiance (motor nativo del formato), con soporte de Quokka requerido (PR #1393). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 30 tokens/s de decodificación en dos R9700 con tp 2, caché KV en i8 y longitud máxima de 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Matilda Quokka 1 40B Radiance (IQ8R) | 40B | 262.144 | Radiance (`.rad`) | Apache-2.0 | Conversión cuantizada del modelo base; requiere Radiance con soporte Quokka |
| Maincode/Matilda-Quokka-1-40B | 40B | no disponible | bf16 | Apache-2.0 | Modelo base original; mayor huella de memoria |
| Qwen3.5 (modelo de texto) | no disponible | no disponible | no disponible | no disponible | Componente subyacente según la model card |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5 y de un fine-tune de Maincode, hereda los sesgos de ambos, que no se documentan.
- Riesgo de alucinación: no evaluado en la model card; aplican las advertencias habituales de modelos de lenguaje de 40B.
- Dependencia de versión del motor: un build de Radiance anterior al PR #1393 omite silenciosamente el relay de Quokka, lo que degrada el comportamiento del modelo sin aviso. Es un riesgo operativo relevante en producción.
- Compatibilidad de formatos: el formato `.rad` no es compatible con los ecosistemas habituales (GGUF, safetensors, vLLM, llama.cpp); el despliegue queda restringido a Radiance.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Maincode y de Qwen3.5.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/maxexcloo/matilda-quokka-1-40b-radiance
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte Quokka: https://codeberg.org/StillDeadcode/radiance/pulls/1393
