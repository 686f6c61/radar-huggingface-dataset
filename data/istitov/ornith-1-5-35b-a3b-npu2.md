# istitov/Ornith-1.5-35B-A3B-NPU2

## Resumen

Ornith-1.5-35B-A3B-NPU2 es una conversión comunitaria no oficial del modelo ornith-ai/Ornith-1.5-35B-A3B, un modelo de mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos, construido sobre la arquitectura Qwen3.6-35B-A3B. El autor de la conversión, istitov, ha reempaquetado los pesos originales en el formato Q4NX propietario de FastFlowLM para que el modelo pueda ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI 300 y posteriores, algo que el modelo original no permite en ese hardware.

El modelo base, desarrollado por ornith-ai, se describe como un fine-tune orientado a tareas de programación y flujo agéntico, con capacidades multimodales (texto e imagen). Esta conversión no entrena nada nuevo: solo recuantiza y reempaqueta los pesos para que encajen en los kernels de la familia qwen3.6-moe de FastFlowLM. No es un GGUF y no funciona en Transformers, llama.cpp ni Ollama.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con capacidades multimodales y agénticas en un portátil con NPU AMD, sin GPU dedicada, con un consumo de memoria de aproximadamente 20,6 GB y una velocidad de decodificación de 16,5 a 17,6 tokens por segundo en un Ryzen AI 9 HX 370.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3.6-35B-A3B; transformer con atención estándar |
| Parámetros totales | 35B |
| Parámetros activos | Aproximadamente 3B |
| Longitud de contexto | Probado con 8.192 tokens; contexto predeterminado del registro 32.768; no se probaron contextos mayores |
| Tipos de cuantización | Q4NX (formato propio de FastFlowLM, cuantización de 4 bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Q4NX (no GGUF; no compatible con Transformers, llama.cpp ni Ollama) |
| Tamaño de descarga | 22,1 GB |
| Memoria en ejecución | Aproximadamente 20,6 GB |
| Hardware objetivo | NPU AMD XDNA 2 (Ryzen AI 300 y posteriores) |
| Runtime | FastFlowLM 1.0.14 y 1.0.15 (probado en Linux) |
| Pipeline | image-text-to-text (multimodal texto e imagen) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, con un diseño de tensores idéntico al de Qwen3.6-35B-A3B. Según la model card del autor original, ornith-ai desarrolló Ornith-1.0 sobre Qwen3.5 y Gemma 4 mediante preentrenamiento continuado, mid-training y post-training, y Ornith-1.5 extiende el bucle de auto-mejora de ese modelo. La familia está orientada a programación y trabajo agéntico.

Esta conversión concreta no entrena ni modifica los pesos: solo los recuantiza a Q4NX y los reempaqueta para los kernels de FastFlowLM. Se eliminó el bloque MTP (multi-token prediction) del modelo fuente, ya que los kernels de FastFlowLM para esta familia no lo utilizan. La plantilla de chat es la propia de FastFlowLM para esta familia, no la del GGUF de ornith-ai; la diferencia principal es que la plantilla de ornith-ai conserva el razonamiento de turnos anteriores en el historial de conversación, mientras que la de FastFlowLM lo omite. El registro de FastFlowLM marca el modelo como modelo de razonamiento (thinking) con posibilidad de desactivarlo.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable.
- Capacidades multimodales: entrada de texto e imagen (pipeline image-text-to-text).
- Programación y tareas agénticas, según el enfoque declarado por ornith-ai para la familia Ornith.
- Razonamiento multi-paso y flujos agénticos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución en NPU AMD XDNA 2 mediante FastFlowLM, sin GPU dedicada.

## Casos de uso

- Asistencia de programación en portátil: el modelo puede generar y revisar código directamente en la NPU de un Ryzen AI, sin GPU dedicada, gracias a sus 3B parámetros activos y al consumo de memoria de unos 20,6 GB. Adecuado para desarrolladores que trabajan en entornos con recursos limitados.
- Agentes autónomos de resolución de incidencias: con un rendimiento reportado de SWE-bench Verified de 79 (cifra del autor original, medida antes de la conversión), el modelo es apto para tareas de reparación de código y flujos agénticos multi-paso ejecutados localmente.
- Procesamiento de documentación con imágenes: al aceptar entradas de texto e imagen, puede extraer información de capturas, diagramas o documentación escaneada y responder preguntas sobre ellos en local.
- Prototipado y evaluación de fine-tunes en NPU: sirve como banco de pruebas para desarrolladores que quieran validar el comportamiento de un fine-tune de Qwen3.6-35B-A3B en hardware AMD antes de desplegarlo en infraestructura mayor.
- Asistente conversacional multi-turno: con contexto probado de 8.192 tokens y contexto de registro de 32.768, puede mantener conversaciones con historial moderado, útil para atención técnica interna o soporte a desarrolladores.
- Inferencia privada sin conexión: al ejecutarse íntegramente en la NPU local, permite procesar código y datos sensibles sin enviarlos a servicios en la nube, un requisito habitual en entornos regulados.
- Servicio local vía API: mediante `flm serve`, el modelo se expone como endpoint local con el nombre `ornith-1.5-35b-a3b-npu2:local`, integrable en herramientas de desarrollo o pipelines internos.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| SWE-bench Verified | 79 | Cifra de ornith-ai para Ornith-1.5-35B-A3B, medida antes de la conversión, con contextos largos y muestreo propio |
| SWE-bench Verified (Qwen3.6-35B-A3B) | 73,4 | Referencia comparativa aportada por ornith-ai |
| Decodificación | 16,5–17,6 tokens/s | Ryzen AI 9 HX 370, FastFlowLM |
| Prefill | 2–3 s hasta el primer token | Prompts de aproximadamente 30 tokens; prompts más largos no medidos |

No se han publicado en la información disponible resultados de benchmarks propios de esta conversión Q4NX; las cifras de SWE-bench corresponden al modelo original sin cuantizar.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria (Ryzen AI 300 y posteriores). No funciona en GPU ni CPU convencionales.
- Memoria en ejecución: aproximadamente 20,6 GB (huella del registro de FastFlowLM para el modelo original).
- Descarga: 22,1 GB.
- Runtime: FastFlowLM 1.0.15 o posterior (probado también con 1.0.14), en Linux. Windows no fue probado.
- No cabe en GPUs de consumo convencionales porque no usa GPU: requiere la NPU integrada del SoC.
- Despliegue: `flm run` para ejecución directa y `flm serve` para exponerlo como servicio local. La herramienta comunitaria `flm-add` 0.2.0 permite registrarlo en instalaciones antiguas, aunque esa ruta no se probó de extremo a extremo.
- Rendimiento medido: 16,5–17,6 tokens/s de decodificación y 2–3 s de prefill en prompts cortos sobre Ryzen AI 9 HX 370.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-NPU2 (esta conversión) | 35B | ~3B | 8.192 probado / 32.768 registro | Q4NX | NPU AMD XDNA 2 | MIT |
| ornith-ai/Ornith-1.5-35B-A3B (original) | 35B | ~3B | No disponible | Pesos originales y GGUF | GPU/CPU convencionales | MIT |
| Qwen3.6-35B-A3B (modelo de referencia arquitectónica) | 35B | ~3B | No disponible | Múltiples | GPU/CPU convencionales | No disponible |

La comparación directa con alternativas de la misma categoría (modelos MoE de ~35B para NPU) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por ornith-ai, Qwen, AMD ni el proyecto FastFlowLM.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM; no es un GGUF y no carga en Transformers, llama.cpp ni Ollama.
- El contexto solo se probó con 8.192 tokens; no hay validación de contextos mayores aunque el registro indique 32.768.
- El bloque MTP del modelo fuente fue eliminado, por lo que no se dispone de decodificación especulativa en esta conversión.
- La plantilla de chat difiere de la del modelo original en el tratamiento del razonamiento de turnos anteriores, lo que puede alterar el comportamiento en conversaciones largas.
- El modo thinking no fue examinado en las pruebas; las respuestas se generaron sin bloque de razonamiento con la configuración predeterminada.
- FastFlowLM advierte que no puede verificar que los archivos de kernels coincidan con los esperados por la conversión.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; aplican los del modelo base.
- Idiomas soportados: no disponible.
- Licencia MIT, que permite uso comercial, pero al ser una conversión comunitaria conviene verificar la licencia y condiciones del modelo base original antes de desplegarlo en producción.
- La ruta de instalación con `flm-add` no se probó de extremo a extremo y puede romper la carga de otros modelos de FastFlowLM si no se enlazan los kernels empaquetados.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/istitov/Ornith-1.5-35B-A3B-NPU2
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Proyecto FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
