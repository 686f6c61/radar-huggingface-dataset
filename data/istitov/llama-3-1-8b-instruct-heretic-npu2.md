# istitov/Llama-3.1-8B-Instruct-heretic-NPU2

## Resumen

Llama-3.1-8B-Instruct-heretic-NPU2 es una conversión no oficial del modelo Heretic de p-e-w, que a su vez es un fine-tune "abliterated" (sin censura) de meta-llama/Llama-3.1-8B-Instruct. El repositorio, publicado por el usuario istitov, no entrena nada: se limita a cuantizar y reempaquetar los pesos en el formato Q4NX propietario de FastFlowLM para que puedan ejecutarse en las NPU AMD XDNA 2 (Ryzen AI 300 y posteriores). El modelo base es un transformer de 8.000 millones de parámetros con 128.000 tokens de contexto nativo en Llama 3.1, aunque esta conversión se ha probado con 16.384 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de lenguaje de 8B localmente en la NPU de un portátil Ryzen AI, sin GPU dedicada ni servicios en la nube. La modificación Heretic suprime (no elimina) los rechazos del modelo original, lo que amplía su utilidad en dominios como seguridad, medicina, derecho o ficción, pero también incrementa el riesgo de generar contenido dañino o falso. Es un artefacto de nicho, ligado a un runtime concreto (FastFlowLM) y a un hardware concreto, por lo que no es intercambiable con GGUF ni con safetensors estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, decoder-only) |
| Parámetros totales | 8.000 millones (8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens probados (contexto nativo de Llama 3.1: 128.000) |
| Tipos de cuantización | Q4NX (formato propietario de FastFlowLM) |
| Idiomas soportados | no disponible en la model card (el modelo base Llama 3.1 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | Q4NX (no es GGUF ni safetensors; no carga en Transformers, llama.cpp ni Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. No hay innovaciones arquitectónicas propias en esta conversión. El proceso de "abliteration" de Heretic, obra de p-e-w, edita los pesos para suprimir la dirección de rechazo en el espacio de activaciones, sin reentrenamiento ni ajuste fino adicional. El repositorio de istitov únicamente cuantiza a Q4NX y reempaqueta los pesos para los kernels de FastFlowLM; no se ha entrenado nada.

Los datos de entrenamiento originales corresponden a Llama 3.1 Instruct (más de 15 billones de tokens según Meta, con RLHF y DPO), pero la model card de esta conversión no aporta cifras propias ni detalles sobre el dataset de la modificación Heretic. Tampoco se publican métricas de rechazo para este build concreto, ya que el repositorio original de p-e-w dejó de ser público. La cuantización Q4NX puede alterar tanto las capacidades como la tasa de rechazos en cualquier dirección.

## Capacidades

- Generación de texto conversacional en modo Instruct, con la plantilla de chat y el tokenizador estándar de Llama 3.1.
- Razonamiento y respuesta a preguntas de propósito general, heredados del modelo base.
- Generación de código y matemáticas básicas, según las capacidades de Llama 3.1 8B Instruct.
- Soporte multilingüe limitado a los idiomas del modelo base (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés según Meta; la model card de esta conversión no lo detalla).
- Tool calling y function calling: no documentado en esta conversión; el modelo base Llama 3.1 Instruct sí los soporta.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles.
- Supresión parcial de rechazos: el modelo acepta solicitudes que el Llama 3.1 original declinaría, aunque los rechazos se reducen, no se eliminan.

## Casos de uso

- Asistente local en portátil Ryzen AI: el modelo se ejecuta íntegramente en la NPU XDNA 2 mediante FastFlowLM, sin GPU ni conexión a la nube, lo que permite un asistente conversacional privado con hasta 16.384 tokens de contexto.
- Análisis de seguridad y pentesting: al suprimir rechazos innecesarios, el modelo puede redactar explicaciones sobre vulnerabilidades, exploits educativos o análisis de malware que el Llama 3.1 original rechazaría por similitud con solicitudes dañinas.
- Redacción de ficción con contenido sensible: guiones, novelas o diálogos que abordan violencia, temas médicos o situaciones legales sin las reticencias habituales del modelo base.
- Consultas jurídicas o médicas de carácter informativo: el modelo responde a preguntas técnicas que el original podría declinar por precaución, siempre con una capa de moderación y aviso legal en producción.
- Generación de código en entornos de desarrollo local: integrado en un IDE o pipeline mediante la API de FastFlowLM (`flm serve`), aprovechando el soporte de chat Instruct para autocompletado y explicación de código.
- Prototipado de agentes conversacionales en hardware de borde: al ejecutarse en NPU con 11,3 tokens/s, es adecuado para demos y prototipos de agentes multi-turno en dispositivos sin GPU dedicada.
- Investigación sobre alineación y seguridad: útil para estudiar el efecto de la abliteración en la tasa de rechazos y en la calidad de las respuestas, comparando con el Llama 3.1 Instruct original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no sobreviven cifras de rechazos del repositorio original de p-e-w y que no hay métricas propias para este build. Los únicos datos de rendimiento son de inferencia: aproximadamente 11,3 tokens/s en decodificación (frente a 12,0 del modelo stock) en un Ryzen AI 9 HX 370, con 16.384 tokens de contexto probados.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 5,7 GB; la descarga indicada en la model card es de 5,8 GB. Al ejecutarse en NPU, no consume VRAM de GPU.
- Hardware obligatorio: NPU AMD XDNA 2, presente en procesadores Ryzen AI 300 y posteriores. No funciona en GPU NVIDIA, GPU AMD Radeon ni CPU.
- GPU recomendadas: no aplica; el modelo no se ejecuta en GPU.
- ¿Cabe en GPU de consumo? No, porque el formato Q4NX solo lo carga FastFlowLM sobre NPU XDNA 2.
- Opciones de despliegue: FastFlowLM 1.0.15 o superior en Linux (probado en 1.0.12 y 1.0.15), con `flm run` o `flm serve`; para versiones antiguas o instalación registrada, la herramienta comunitaria `flm-add` 0.2.0. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 11,3 tokens/s en decodificación en un Ryzen AI 9 HX 370; no se publican datos de latencia de prefill.
- Sistema operativo: Linux; Windows no fue probado según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-heretic-NPU2 (este) | 8B | 16.384 probados (128K nativo) | Q4NX | NPU AMD XDNA 2 | llama3.1 | Hugging Face, 613 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | safetensors, GGUF | GPU, CPU | llama3.1 | Hugging Face oficial |
| p-e-w/Llama-3.1-8B-Instruct-heretic | 8B | 128.000 | no disponible (repo retirado) | GPU, CPU | llama3.1 | Repositorio ya no público |
| bartowski/Llama-3.1-8B-Instruct-heretic-GGUF | 8B | 128.000 | GGUF | GPU, CPU | llama3.1 | Hugging Face (fuente de esta conversión) |

La diferencia clave frente al resto es el formato y el hardware: este modelo solo corre en NPU XDNA 2 mediante FastFlowLM, mientras que las alternativas GGUF o safetensors se ejecutan en GPU o CPU con llama.cpp, Ollama o Transformers. En capacidades, la versión Heretic suprime rechazos respecto al Instruct original, pero no hay cifras públicas que cuantifiquen la diferencia.

## Limitaciones y advertencias

- Contenido dañino: el modelo puede producir material ofensivo, falso o peligroso que otros modelos declinan. La responsabilidad de uso y de la capa de moderación recae en el despliegue.
- Rechazos reducidos, no eliminados: la abliteración no garantiza que el modelo acepte todas las solicitudes; la cuantización Q4NX puede alterar la tasa en cualquier dirección.
- Efectos desconocidos en capacidades: no hay datos publicados sobre cómo la abliteración y la cuantización afectan al rendimiento en tareas estándar.
- Licencia Llama 3.1: se aplica la Llama 3.1 Community License y la Acceptable Use Policy de Meta, que restringen usos comerciales a gran escala y prohíben determinados usos.
- Compatibilidad muy restringida: solo funciona en NPU AMD XDNA 2 con FastFlowLM en Linux; no carga en Transformers, llama.cpp, Ollama ni TGI, y Windows no está probado.
- Contexto reducido en la práctica: aunque Llama 3.1 soporta 128.000 tokens, esta conversión solo se ha probado con 16.384.
- Idiomas: la model card no detalla los idiomas soportados; se heredan los del modelo base, con calidad desigual fuera del inglés.
- Conversión no oficial: no está afiliada ni respaldada por Meta, p-e-w, bartowski, AMD ni el proyecto FastFlowLM; el repositorio original de p-e-w ya no es público, lo que dificulta la trazabilidad.
- Sin benchmarks: no hay métricas publicadas de MMLU, HumanEval, GSM8K ni de tasa de rechazos para este build.

## Enlaces

- Hugging Face: https://huggingface.co/istitov/Llama-3.1-8B-Instruct-heretic-NPU2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
- Colección de conversiones Heretic para NPU2: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
- Conversión GGUF de bartowski (fuente): https://huggingface.co/bartowski/Llama-3.1-8B-Instruct-heretic-GGUF
- Repositorio original de p-e-w (ya no público): https://huggingface.co/p-e-w/Llama-3.1-8B-Instruct-heretic
