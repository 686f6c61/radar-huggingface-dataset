# lion-ai/Tectal

## Resumen
Tectal es un modelo de decisión orientado a tareas de elección múltiple en polaco e inglés, desarrollado por lion-ai. Recibe una pregunta, entre 2 y 26 opciones y un contexto opcional, y devuelve una probabilidad para cada opción. Por defecto razona primero en un canal oculto de pensamiento y después lee la probabilidad de cada letra de opción; dispone además de un modo rápido que responde en un único paso de inferencia (forward pass).

El modelo se presenta como versión cuantizada de google/gemma-4-31b-it, con 122.429.440 parámetros reales almacenados en safetensors y un tamaño de repositorio de 16,1 GB. Ocupa 13,7 GiB en disco y, según el autor, cabe en una GPU de 16 GiB con una ventana de contexto de 16k tokens. En las tareas de decisión propias del autor obtiene 90,1 en modo razonamiento y 91,7 en modo rápido, frente a 85,7 de basal-omni-1.0-ultra.

Su relevancia actual radica en el nicho: no es un modelo generativo de propósito general, sino un componente especializado para clasificación y elección entre alternativas con puntuaciones calibradas, empaquetado con licencia de vista previa para investigación y con soporte de GGUF y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-31b-it, relación declarada: quantized) |
| Parametros totales | 122.429.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 16k tokens (según el autor, en GPU de 16 GiB) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y GGUF; el autor indica versión cuantizada del modelo base) |
| Idiomas soportados | polaco (pl), inglés (en) |
| Licencia | research-preview (license: other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
No se detalla en la información disponible la arquitectura interna más allá de su relación con google/gemma-4-31b-it, declarada como cuantización del modelo base. El pipeline declarado es multiple-choice, con tags de feature-extraction, decision-model, reasoning, LoRA y llama.cpp, lo que sugiere un ajuste fino mediante LoRA sobre el modelo base y una conversión posterior a GGUF para despliegue local. El recuento real de parámetros en safetensors (122,4 millones) contrasta con el tamaño del modelo base citado, por lo que la información disponible no permite reconstruir el proceso exacto de compresión o destilación aplicado.

El funcionamiento en inferencia se articula en dos modos: un modo de razonamiento que emplea etiquetas think en un canal oculto antes de leer las probabilidades de las letras de opción, y un modo rápido de un solo paso. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Elección múltiple con probabilidades por opción, entre 2 y 26 alternativas.
- Razonamiento en canal oculto mediante etiquetas think antes de emitir la decisión.
- Modo rápido de un solo forward pass para baja latencia.
- Procesamiento de contexto opcional junto a la pregunta y las opciones.
- Soporte bilingüe polaco e inglés.
- Extracción de características (feature-extraction) según los tags del modelo.
- Despliegue mediante llama.cpp y formato GGUF.
- No se declara soporte de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso
- Clasificación de tickets de soporte: dado un mensaje y un conjunto de categorías predefinidas, el modelo devuelve la probabilidad de cada categoría, lo que permite umbrales de confianza y derivación a revisión humana.
- Enrutamiento de consultas en atención al cliente: con 2 a 26 intenciones posibles y contexto de conversación, se obtiene una distribución de probabilidad para decidir el flujo o el departamento adecuado.
- Evaluación automática de exámenes tipo test: el modelo puntúa cada opción de respuesta y permite analizar la confianza del sistema en preguntas de opción múltiple en polaco o inglés.
- Moderación y triaje de contenido: clasificación de textos en un conjunto acotado de políticas o niveles de riesgo, con puntuaciones calibradas para fijar umbrales operativos.
- Anotación asistida en investigación: selección entre hipótesis o etiquetas predefinidas en pipelines de etiquetado, aprovechando el modo rápido para procesar lotes con baja latencia.
- Sistemas de recomendación con opciones discretas: ranking probabilístico entre un conjunto cerrado de candidatos (productos, respuestas, acciones) condicionado a un contexto dado.
- Experimentación académica en razonamiento y decisión: el modo con etiquetas think permite estudiar el efecto del razonamiento previo frente al modo rápido en tareas de elección.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son las puntuaciones del autor en sus propias tareas de decisión.

| Modelo | Modo | Puntuación en tareas de decisión | Tamaño en disco |
|---|---|---|---|
| Tectal | Razonamiento | 90,1 | 13,7 GiB |
| Tectal | Rápido | 91,7 | 13,7 GiB |
| basal-omni-1.0-ultra | no disponible | 85,7 | 59 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el autor indica que cabe en una GPU de 16 GiB con contexto de 16k tokens; el peso en disco es de 13,7 GiB.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, encajan GPU de 16 GiB o más (por ejemplo, RTX 4080/4090 en el segmento de consumo, o A100/H100 en servidor).
- GPU de consumo: sí, según el dato del autor, en tarjetas con al menos 16 GiB de VRAM.
- Opciones de despliegue: transformers, llama.cpp (formato GGUF disponible); no se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; el modo rápido de un solo forward pass está pensado para reducir latencia frente al modo con razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tareas de decisión del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tectal | 122.429.440 (safetensors) | 16k | 90,1 / 91,7 | research-preview | Hugging Face, acceso bajo aprobación manual |
| basal-omni-1.0-ultra | no disponible | no disponible | 85,7 | no disponible | citado por el autor, 59 GiB en disco |
| google/gemma-4-31b-it | no disponible en la información | no disponible | no disponible | no disponible | modelo base declarado |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias
- Licencia research-preview con acceso controlado: el autor exige aprobación manual y declarar el uso previsto, lo que restringe el uso comercial sin autorización explícita.
- Solo soporta polaco e inglés; el rendimiento en otros idiomas no está garantizado.
- Es un modelo de decisión, no un generador de texto libre: su salida son probabilidades sobre opciones dadas, no respuestas abiertas.
- El límite de 26 opciones acota los escenarios de clasificación con muchas clases.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de una vista previa de investigación, la validación en producción corre por cuenta del usuario.
- Las puntuaciones de rendimiento provienen de las tareas propias del autor y no de benchmarks independientes, por lo que deben interpretarse con cautela.
- La relación exacta entre los 122,4 millones de parámetros almacenados y el modelo base citado no se explica en la información disponible, lo que dificulta anticipar el comportamiento fuera del dominio evaluado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lion-ai/Tectal
- Modelo base declarado: https://huggingface.co/google/gemma-4-31b-it
- Licencia (LICENSE.md del repositorio): https://huggingface.co/lion-ai/Tectal/blob/main/LICENSE.md
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
