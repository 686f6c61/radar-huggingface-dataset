# jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-C1-1ep-470970

## Resumen

HexaShell-Qwen3.5-4B-Opus1717-Context-C1-1ep-470970 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario de Hugging Face jungwook2358. El modelo está orientado a tareas de agente multimodal de tipo image-text-to-text: recibe una vista inicial de agente renderizada como una rejilla de imágenes de 64 píxeles y responde siguiendo el formato de respuesta original de HexaShell.

El entrenamiento consistió en una única época de SFT de lenguaje sobre 1.717 demostraciones exitosas, que suman 13.183 turnos y 412 actualizaciones. El codificador visual y el módulo merger se mantuvieron congelados durante el ajuste, por lo que las capacidades de percepción visual provienen íntegramente del modelo base. La aumentación de contexto se aplica de forma externa en inferencia y la cámara inicial actúa como referencia fija.

Es relevante como ejemplo de adaptación ligera y de bajo coste de un modelo multimodal de ~4.500 millones de parámetros a un protocolo de agente concreto, con licencia Apache 2.0 y pesos en safetensors. El autor no reclama puntuaciones de rollout, por lo que el modelo debe evaluarse como una base experimental para pipelines de agentes y no como un sistema validado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; el codificador visual y el merger se congelaron durante el ajuste |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y conserva su arquitectura multimodal de tipo image-text-to-text. El ajuste se limitó a los componentes de lenguaje: el codificador visual y el merger permanecieron congelados, de modo que la representación visual no se modificó. La entrada visual del agente es una rejilla de imágenes de 64 píxeles correspondiente a la vista inicial, y la salida sigue el formato de respuesta original de HexaShell.

El entrenamiento fue un SFT de lenguaje de una sola época sobre 1.717 demostraciones exitosas, con 13.183 turnos de conversación y 412 actualizaciones de pesos. La aumentación de contexto no forma parte del entrenamiento: se aplica externamente en el momento de la inferencia, tomando la cámara inicial como referencia fija. No se documenta el uso de RLHF, DPO ni decodificación especulativa, y el autor declara explícitamente que no reclama puntuaciones de rollout.

## Capacidades

- Generación de texto conversacional en formato multi-turno (13.183 turnos de entrenamiento).
- Comprensión de imágenes en formato image-text-to-text heredada del base Qwen3.5-4B.
- Seguimiento del formato de respuesta propio de HexaShell para tareas de agente.
- Procesamiento de vistas iniciales de agente en rejilla de 64 píxeles.
- Uso de aumentación de contexto aplicada externamente en inferencia.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con la librería transformers.
- No se documenta soporte de tool calling, function calling, modo thinking, audio ni capacidades multilingües específicas.

## Casos de uso

- Agentes visuales sobre entornos simulados: el modelo consume la rejilla de 64 píxeles de la vista inicial y devuelve respuestas en el formato de HexaShell, lo que permite integrarlo como política de bajo coste en entornos donde la observación se reduce a una imagen inicial fija.
- Investigación en SFT de trayectorias de agente: con 1.717 demostraciones y 13.183 turnos, sirve como referencia reproducible para estudiar cuánto efecto tiene una época de SFT sobre los componentes de lenguaje con el codificador visual congelado.
- Prototipado rápido de pipelines de agentes: al ser un ajuste de 4.539 millones de parámetros sobre un base Apache 2.0 y con pesos safetensors, se puede cargar con transformers en scripts de evaluación sin infraestructura adicional.
- Evaluación de protocolos de aumentación de contexto: como la aumentación se aplica externamente en inferencia, el modelo permite comparar variantes de contexto manteniendo pesos fijos y la cámara inicial como referencia.
- Generación de descripciones de escenas a partir de una vista inicial: la combinación de codificador visual congelado y ajuste de lenguaje favorece tareas de captioning y respuesta a preguntas sobre la imagen de entrada.
- Base para ajustes posteriores de dominio: al publicarse con licencia Apache 2.0 y en formato transformers, puede reutilizarse como punto de partida para SFT adicional en tareas de agente con otros formatos de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica además que no reclama puntuaciones de rollout.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): alrededor de 9-10 GB solo para pesos (4.539 millones de parámetros), más memoria para activaciones y la rejilla de imagen; el repositorio ocupa 9,1 GB en el Hub.
- GPU recomendadas: una GPU con 16 GB o más de VRAM para bf16 (por ejemplo, RTX 4090, A100 40 GB, H100). Con cuantización de 8 bits cabría en 12-16 GB y con 4 bits en torno a 6-8 GB, aunque el autor no publica cuantizaciones oficiales.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen en bf16; en GPUs de 12-16 GB requeriría cuantización o descarga parcial a CPU.
- Opciones de despliegue: transformers es la vía documentada por el autor; llama.cpp, Ollama, vLLM o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus1717-Context-C1-1ep-470970 | 4.539.265.536 | no disponible | Apache 2.0 | SFT de 1 época sobre 1.717 demostraciones; codificador visual congelado |
| Qwen/Qwen3.5-4B (base) | no disponible en la información | no disponible | no disponible en la información | Modelo base del ajuste; conserva el codificador visual original |
| Otras variantes de HexaShell sobre Qwen3.5-4B | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B hereda los sesgos del base, que no se documentan en la ficha.
- Riesgo de alucinación: el ajuste se realizó sobre 1.717 demostraciones exitosas en una sola época, un volumen reducido que no garantiza generalización fuera de la distribución de esas trayectorias.
- Limitaciones de contexto e idioma: no se publica longitud de contexto ni lista de idiomas soportados; la aumentación de contexto depende de un procedimiento externo no incluido en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B antes de desplegar.
- Caveat para producción: el autor no reclama puntuaciones de rollout ni benchmarks; el modelo tiene 0 descargas y 0 likes, por lo que no existe evidencia pública de validación. El formato de respuesta de HexaShell debe respetarse estrictamente para que el agente funcione.
- El codificador visual está congelado: cualquier mejora en percepción visual requeriría un ajuste distinto del realizado.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus1717-Context-C1-1ep-470970
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
