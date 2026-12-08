# bahattinyunus/kam-r1-nano-1.5b-gguf

## Resumen

KAM-R1-Nano 1.5B es un modelo de generación de texto de 1.777 millones de parámetros publicado por Bahattin Yunus Çetin (usuario `bahattinyunus`) bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF (1,1 GB) y está pensado para ejecutarse en Ollama sobre hardware muy limitado, con un perfil de misión declarado de razonamiento chain-of-thought en entornos de 1-2 GB de RAM y temperaturas superiores a 85 °C. El modelo forma parte de un ecosistema mayor denominado KAM (Sovereign OS v4.0), que el autor describe como un motor cognitivo local air-gapped con agentes autónomos, telemetría eBPF y componentes de defensa.

La model card sitúa el modelo como la variante "nano" de la familia KAM, orientada a razonamiento táctico en hardware restringido, y lo presenta como un motor de razonamiento CoT con etiquetas think. El autor lo vincula conceptualmente al principio de energía libre de Friston y a las redes neuronales líquidas, aunque la información disponible no permite verificar qué parte de esas afirmaciones corresponde a la arquitectura real del modelo y qué parte es envoltorio narrativo del proyecto.

Es relevante ahora por su propuesta de despliegue extremo en el borde (edge AI) y por integrarse en un stack de agentes con tool calling y múltiples personas, pero conviene tratarlo con cautela: el repositorio tiene 86 descargas y ningún like, y no se han publicado resultados de benchmarks verificables en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona conceptos de active inference, liquid neural networks y BitNet b1.58, sin detallar la arquitectura del transformer) |
| Parametros totales | 1.777.088.000 (dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo distribuye un unico archivo de 1,1 GB; no se detallan los niveles de cuantizacion) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo. La model card lo encuadra en el proyecto KAM v4.0 y lo describe como un "motor de razonamiento CoT" para hardware restringido, con referencias al principio de energía libre de Karl Friston (minimización de energía libre), a redes neuronales líquidas, a BitNet b1.58 y a telemetría eBPF. No se especifica si el modelo base es un transformer denso, un modelo híbrido o una variante derivada de otra familia (la familia KAM incluye modelos basados en Qwen 2.5, Qwen3 y DeepSeek-R1, pero la model card no indica qué base corresponde a esta variante nano).

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Las afirmaciones sobre JIT en memoria, latencia de hooks eBPF inferior a 12 μs y auto-reparación en 41,2 ms corresponden al runtime KAM descrito en la model card, no a propiedades verificables del modelo de lenguaje en sí. Cualquier evaluación técnica del modelo debería basarse en pruebas empíricas propias, dado que la documentación disponible es fundamentalmente descriptiva y de marketing.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento chain-of-thought con etiquetas think, según la model card.
- Integración declarada con el agente KAM: bucle ReAct + CodeAct de 6 pasos y más de 40 herramientas (Win32, PowerShell, Python, web, archivos).
- Soporte de tool calling y function calling a través del runtime KAM (no se documenta el formato nativo del modelo).
- Perfiles de persona dinámicos (`sovereign`, `engineer`, `secops`, `minimal`) definidos en el stack, no en el modelo.
- Memoria episódica de largo plazo y motor de recuperación BM25/TF-IDF proporcionados por el runtime.
- Capacidades multimodales (visión) atribuidas al sistema KAM completo; no se confirma que el modelo de 1.5B las implemente por sí mismo.
- Ejecución local air-gapped sin envío de datos a la nube.

## Casos de uso

- Asistente de terminal en máquinas con poca memoria: el modelo cabe en 1,1 GB en formato GGUF y puede ejecutarse con Ollama en equipos de 2 GB de RAM, útil para entornos de escritorio antiguos o dispositivos industriales.
- Razonamiento guiado paso a paso en turco: para tareas de clasificación, extracción o resolución de problemas donde se necesita una traza de razonamiento explícita con etiquetas think, sin depender de APIs externas.
- Componente de un pipeline de agentes local: integrado en el runtime KAM, puede actuar como cerebro de un bucle ReAct que invoca herramientas del sistema operativo, aunque su tamaño limita la fiabilidad en cadenas largas.
- Prototipado de asistentes bilingües turco-inglés: para demos y pruebas de concepto en las que el coste de infraestructura debe ser mínimo.
- Filtro o clasificador previo en el borde: dado su tamaño, puede emplearse para tareas de enrutamiento o etiquetado rápido antes de invocar un modelo mayor como `kam:apex`.
- Entornos air-gapped y de defensa: el autor lo posiciona para despliegues sin conectividad; encaja en escenarios de laboratorio o formación donde no se permite salida a internet, siempre que se validen sus respuestas.
- Educación y experimentación: útil para estudiar el comportamiento de modelos pequeños con razonamiento CoT y comparar con alternativas de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF ocupa 1,1 GB; la inferencia requiere aproximadamente 1,5-2 GB de memoria total, incluyendo overhead del runtime.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida suficiente.
- CPU: viable en CPU con llama.cpp u Ollama; el autor declara un objetivo de 1-2 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/bahattinyunus/kam-r1-nano-1.5b-gguf`), llama.cpp, y presumiblemente vLLM o TGI si se convierte el GGUF a otros formatos (no documentado).
- Latencia y throughput: no disponibles. El autor menciona cifras del runtime (hooks eBPF < 12 μs, JIT 41,2 ms) que no son métricas de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KAM-R1-Nano 1.5B | 1.777 M | no disponible | Apache 2.0 | GGUF | Enfoque CoT turco-inglés, ecosistema KAM |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Base ampliamente validada, multilingüe |
| Llama 3.2 1B Instruct | 1.240 M | 128.000 tokens | Llama 3.2 Community | safetensors, GGUF | Multilingüe, muy extendido en edge |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens | MIT | safetensors, GGUF | Razonamiento CoT destilado, benchmarks publicados |

La comparación se limita a parámetros, contexto y licencia: no hay datos de rendimiento del modelo KAM que permitan contrastar calidad. Frente a las alternativas, la principal diferencia es la integración con el runtime KAM y el soporte declarado de turco; en contra, carece de benchmarks públicos y de comunidad.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados: no es posible evaluar su calidad frente a alternativas del mismo tamaño.
- La model card mezcla descripciones del modelo con las del sistema KAM (eBPF, JIT, defensa, radar): muchas capacidades atribuidas no son propiedades verificables del modelo de lenguaje.
- Riesgo elevado de alucinación y de razonamiento incorrecto en cadenas largas, habitual en modelos de 1,5B.
- Contexto no documentado: se desconoce la ventana real, lo que dificulta planificar usos con documentos largos.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está garantizado.
- Sesgos no evaluados: no se documentan datos de entrenamiento ni procesos de alineación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el proyecto tiene muy poca tracción (86 descargas, 0 likes).
- Las afirmaciones de seguridad y defensa del ecosistema KAM no deben tomarse como garantías técnicas sin auditoría independiente.
- Para producción, conviene validar el modelo en el caso de uso concreto y considerar alternativas con benchmarks públicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor: https://github.com/bahattinyunus
- Modelo relacionado `kam-apex-8b-gguf`: https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Modelo relacionado `kam-7b-gguf`: https://huggingface.co/bahattinyunus/kam-7b-gguf
- Modelo relacionado `kam-r1-gguf`: https://huggingface.co/bahattinyunus/kam-r1-gguf
- Modelo relacionado `kam-coder-7b-gguf`: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Modelo relacionado `kam-coder-nano-1.5b-gguf`: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Modelo relacionado `kam-1.5b-edge-gguf`: https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
- Modelo relacionado `kam-edge-moe-b158`: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
