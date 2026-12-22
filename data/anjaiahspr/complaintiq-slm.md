# anjaiahspr/complaintiq-slm

## Resumen

`complaintiq-slm` es un modelo de lenguaje de 10,2 millones de parámetros entrenado desde pesos aleatorios por el usuario anjaiahspr como parte del curso *Tensor to Token*. Su propósito es generar borradores de primeras respuestas a reclamaciones de clientes bancarios, trabajando exclusivamente con datos sintéticos. Es un modelo de uso educativo, no un sistema listo para producción.

Arquitectura tipo Llama (`LlamaForCausalLM`) con RoPE, RMSNorm, SwiGLU, atención con query agrupada y embeddings atados, con un tokenizador BPE a nivel de byte de solo 2063 tokens entrenado sobre el corpus del curso. La ventana de contexto no está documentada en la model card, aunque el ejemplo de despliegue con vLLM sugiere un límite práctico de 512 tokens.

Su relevancia es formativa: muestra el ciclo completo de entrenamiento de un SLM desde cero, con un caso de uso acotado (atención al cliente) y licencia MIT. No compite con modelos fundacionales; sirve para entender tokenización, arquitectura y flujo de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (RoPE, RMSNorm, SwiGLU, grouped-query attention, tied embeddings) |
| Parametros totales | 10.234.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de vLLM con `--max-model-len 512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Tokenizador | byte-level BPE, 2063 tokens |
| Datos de entrenamiento | 5700 reclamaciones sinteticas y respuestas de referencia |
| Perplejidad de validacion | 1.32 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Llama: transformer causal con atención de query agrupada (GQA), normalización RMSNorm, activación SwiGLU, codificación posicional rotatoria (RoPE) y embeddings atados entre entrada y salida. Con 10,2 M de parámetros y un vocabulario de 2063 tokens, se trata de un modelo muy pequeño orientado a un dominio estrecho.

El entrenamiento se realizó desde pesos aleatorios (no es un fine-tuning) sobre 5700 reclamaciones sintéticas y sus respuestas de referencia, sin datos reales de clientes. La model card no detalla el número de tokens, la composición del dataset, ni si se aplicó RLHF, DPO o algún tipo de ajuste posterior. La perplejidad de validación reportada es de 1.32, un valor muy bajo que refleja la naturaleza repetitiva y plantillada del corpus sintético más que una capacidad general de lenguaje.

## Capacidades

- Generación de texto en inglés orientada a borradores de respuesta a reclamaciones bancarias.
- Plantilla de conversación mediante `apply_chat_template` (formato de mensajes con roles).
- Generación autoregresiva estándar compatible con `transformers` y `vllm serve`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no disponible: el modelo está etiquetado solo para inglés.
- Especialización muy estrecha: aprende un único estilo de respuesta plantillado del corpus sintético.

## Casos de uso

- Docencia y formación en IA: el modelo sirve para ilustrar el pipeline completo de entrenamiento de un SLM desde cero, desde la tokenización BPE hasta la generación con `transformers`.
- Prototipado de chatbots de atención al cliente en entornos de laboratorio: permite experimentar con plantillas de conversación y flujos de chat sin depender de modelos grandes.
- Evaluación de técnicas de tokenización: su vocabulario de 2063 tokens es útil para estudiar el efecto del tamaño de vocabulario en modelos pequeños.
- Pruebas de despliegue con vLLM: el ejemplo de `vllm serve --max-model-len 512` sirve para validar infraestructura de inferencia en local.
- Generación de borradores sintéticos para aumentar datasets: al estar entrenado sobre datos sintéticos, puede usarse para estudiar la amplificación de plantillas en corpus de reclamaciones.
- Experimentos de cuantización y eficiencia: por su tamaño reducido, es un banco de pruebas para medir latencia y consumo de memoria en GPUs de consumo.
- Demostraciones educativas de límites de alucinación: útil para mostrar cómo un modelo pequeño inventa detalles cuando se sale de su distribución de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la perplejidad de validación de 1.32 sobre el corpus sintético del curso.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (10,2 M de parámetros en FP32 ocupan aproximadamente 41 MB de pesos; en FP16, unos 20 MB), más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, e incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, y también en CPU.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), `vllm serve` con `--max-model-len 512`, y en principio `llama.cpp` u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, la latencia será muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables directamente en la información proporcionada. Como referencia cualitativa, los SLM educativos de tamaño similar (por ejemplo, modelos de juguete tipo nanoGPT o TinyStories) comparten el enfoque de entrenamiento desde cero con vocabulario reducido, pero no hay datos de benchmarks que permitan una comparación rigurosa con `complaintiq-slm`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| complaintiq-slm | 10,2 M | no disponible (ejemplo 512) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo educativo: la propia model card indica que no debe usarse con clientes reales.
- Riesgo alto de alucinación: al haber aprendido un único estilo plantillado de datos sintéticos, inventa detalles cuando la entrada se aleja de su distribución.
- Sesgos conocidos: no documentados, pero el corpus sintético de 5700 ejemplos condiciona fuertemente el estilo y el contenido de las respuestas.
- Limitación de idioma: solo inglés; no hay soporte multilingüe.
- Limitación de contexto: no documentada; el ejemplo de vLLM sugiere 512 tokens como límite práctico.
- Licencia MIT: permite uso comercial, pero la model card desaconseja explícitamente su uso en producción con clientes reales.
- Sin datos de benchmarks públicos que permitan evaluar su calidad fuera del corpus de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/anjaiahspr/complaintiq-slm
- Curso *Tensor to Token*: no disponible (mencionado en la model card sin enlace)
- Paper, blog o demo adicionales: no disponibles
