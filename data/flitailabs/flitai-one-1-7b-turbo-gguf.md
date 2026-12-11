# flitailabs/flitai-one-1.7b-turbo-gguf

## Resumen

Flitai One 1.7B-Turbo (GGUF) es un modelo de decisión de un solo paso ("System-1") desarrollado por Flitai Labs y publicado en formato GGUF para su ejecución en CPU, Metal, Vulkan y CUDA mediante llama.cpp, Ollama o LM Studio. Con 2.031.739.904 parámetros totales y una ventana de contexto de 40K tokens, está diseñado específicamente para tareas de clasificación y enrutamiento: guardrails de seguridad, enrutamiento de intenciones y puntuación de complejidad en pasarelas de IA. No es un modelo conversacional de propósito general, sino un motor de decisión calibrado que devuelve una respuesta en un único token de salida.

El modelo se ha destilado mediante Soft-KL con compuerta de corrección (T=1,5) a partir de Flitai One 30B-A3B, un MoE de 30,5B parámetros con 3,3B activos, sobre 18.957 muestras de decisión multitarea, desidentificadas y limpias comercialmente. Esta destilación permite que una variante de 1,7B iguale el comportamiento de decisión de un modelo mucho mayor en tareas de clasificación zero-shot, con una calibración de confianza (ECE) razonablemente baja.

Su relevancia actual radica en la portabilidad: el build Q8_0 ocupa 2,0 GB y el Q4_K_M 1,2 GB, lo que permite desplegar guardrails y routers calibrados en portátiles, nodos edge y equipos sin GPU dedicada. La licencia Apache 2.0 y la compatibilidad con llama.cpp, Ollama y LM Studio lo convierten en una pieza práctica para pipelines de producción que necesitan decisiones rápidas y deterministas sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de un MoE 30B-A3B); no se detalla la arquitectura interna exacta |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantizacion | Q8_0 (2,0 GB), Q4_K_M (1,2 GB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,7B parámetros obtenido por destilación de conocimiento desde Flitai One 30B-A3B, un modelo de mezcla de expertos con 30,5B parámetros totales y 3,3B activos. La destilación emplea Soft-KL con compuerta de corrección y temperatura T=1,5 sobre un conjunto de 18.957 muestras multitarea de decisión, desidentificadas y con limpieza comercial. El checkpoint GGUF se convierte directamente desde el checkpoint fusionado BF16 sin cuantizar, con una plantilla ChatML limpia y sin etiquetas think sin usar.

La innovación principal es el enfoque "System-1": el modelo está optimizado para producir una decisión en un único paso de generación (un token), en lugar de razonamiento multi-paso. Esto reduce la latencia y hace viable su uso como componente de enrutamiento o guardrail en línea. La calibración de confianza es un objetivo explícito del entrenamiento, reflejada en las métricas ECE reportadas. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las 18.957 muestras citadas.

## Capacidades

- Clasificación zero-shot de sentimiento, tema, inferencia de lenguaje natural y preguntas booleanas.
- Motor de decisión de un solo paso: devuelve una respuesta en un único token, adecuado para enrutamiento de baja latencia.
- Guardrails de seguridad y filtrado de contenido en pasarelas de IA.
- Enrutamiento de intenciones y puntuación de complejidad para decidir si escalar a un modelo mayor.
- Salida con confianza calibrada (métricas ECE reportadas), útil para umbrales de decisión.
- Soporte de plantilla ChatML limpia, sin etiquetas think residuales.
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Guardrail de entrada en pasarelas de IA: el modelo clasifica en un solo paso si una petición de usuario es segura o debe bloquearse, con latencia de decenas de milisegundos en CPU o Metal, lo que permite filtrar en línea sin añadir un salto a GPU.
- Enrutamiento de intenciones: dado un mensaje, el modelo decide a qué flujo o modelo mayor derivarlo, usando su salida de clasificación y la confianza calibrada para fijar umbrales de escalado.
- Puntuación de complejidad de consultas: en un sistema con modelos de distintos tamaños, el 1.7B-Turbo estima la dificultad de la petición y decide si basta un modelo pequeño o conviene invocar el flagship de 30B.
- Clasificación de sentimiento en atención al cliente: con 91,5% de accuracy zero-shot en SST-2 (subconjunto de 200 muestras), puede etiquetar tickets o reseñas en tiempo real en un portátil o nodo edge.
- Categorización de noticias y contenido: con 80,5% en AG News, sirve para etiquetar temas en agregadores o pipelines de moderación sin infraestructura de servidor.
- Detección de implicación textual en validación de respuestas: con 71,5% en MNLI, puede usarse como comprobador barato de consistencia entre una premisa y una hipótesis en pipelines de QA.
- Respuestas booleanas de verificación: con 79,5% en BoolQ, adecuado para preguntas sí/no en flujos de validación de datos o formularios.
- Despliegue en dispositivos sin GPU: el build Q4_K_M de 1,2 GB cabe en equipos de bajos recursos y permite guardrails locales en aplicaciones de escritorio o IoT.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre subconjuntos de 200 muestras, evaluados con llama-server (llama.cpp 1.1.0, Metal GPU en Apple M4 Max, --jinja):

| Tarea | Dataset | Accuracy (%) | ECE |
|---|---|---|---|
| Clasificación de sentimiento zero-shot | SST-2 (200 muestras, validation) | 91,5 | 0,061 |
| Clasificación de tema zero-shot | AG News (200 muestras, test) | 80,5 | 0,123 |
| Inferencia de lenguaje natural zero-shot | MNLI (200 muestras, validation_matched) | 71,5 | 0,0886 |
| QA booleana zero-shot | BoolQ (200 muestras, validation) | 79,5 | 0,1457 |

Rendimiento por cuantización (suite universal4 de 800 ítems, M4 Max, p50 en SST-2):

| Fichero | Cuantización | Tamano | SST-2 | AG News | MNLI | BoolQ | Media universal4 | ECE media | p50 SST-2 |
|---|---|---|---|---|---|---|---|---|---|
| flitai-one-1.7b-turbo-Q8_0.gguf | Q8_0 | 2,0 GB | 91,5% | 80,5% | 71,5% | 79,5% | 80,75% | 0,1046 | 40,0 ms |
| flitai-one-1.7b-turbo-Q4_K_M.gguf | Q4_K_M | 1,2 GB | 91,5% | 80,5% | 72,0% | 77,0% | 80,25% | 0,1039 | 41,6 ms |

## Requisitos de hardware

- VRAM estimada: 2,0 GB para Q8_0 y 1,2 GB para Q4_K_M; en la práctica puede ejecutarse íntegramente en RAM de sistema.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Metal, Vulkan y CUDA. Para máxima velocidad, Apple Silicon (M4 Max reportado) o cualquier GPU con soporte llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM libre; también en portátiles sin GPU dedicada usando Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio. Existen variantes FP8 y MLX para vLLM/SGLang y Apple Silicon respectivamente.
- Latencia y throughput: p50 de 40,0 ms (Q8_0) y 41,6 ms (Q4_K_M) en SST-2 sobre Apple M4 Max con llama-server. No se reportan cifras de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (GGUF) | 2,03B | 40K | GGUF | Apache 2.0 | Motor de decisión System-1, calibrado, CPU/edge |
| Flitai One 1.7B-Turbo (FP8) | 2,03B | 40K | FP8 E4M3 | Apache 2.0 | Misma familia, para vLLM/SGLang en CUDA |
| Flitai One 30B-A3B (FP8/GGUF/MLX) | 30,5B (3,3B activos) | 256K | FP8, GGUF, MLX | Apache 2.0 | Modelo flagship del que se destila el 1.7B |
| Modelos de clasificación zero-shot de propósito general | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- Modelo especializado en decisión de un solo paso; no está pensado para generación de texto libre, razonamiento multi-paso ni conversación abierta.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano ni otras lenguas.
- Los benchmarks se han evaluado sobre subconjuntos de solo 200 muestras y están marcados como no verificados por el autor; la varianza estadística puede ser significativa.
- Riesgo de alucinación en la etiqueta de clasificación cuando la entrada queda fuera de la distribución de entrenamiento; la confianza calibrada (ECE) ayuda a fijar umbrales, pero no elimina el error.
- No se documentan sesgos conocidos en la información disponible; al entrenarse sobre datos desidentificados y limpios comercialmente, persiste el riesgo de sesgo heredado del modelo profesor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de destilación y del modelo profesor.
- No se documentan capacidades de tool calling ni de agentes; su uso en pipelines debe limitarse a la clasificación y el enrutamiento.
- El contexto de 40K es amplio para su tamaño, pero no se han publicado pruebas de rendimiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-gguf
- Variante FP8: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Modelo flagship 30B-A3B FP8: https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante MLX 1.7B: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante MLX 30B-A3B: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Variante GGUF 30B-A3B: https://huggingface.co/flitailabs/flitai-one-30b-a3b-gguf
- Demo en vivo (ZeroGPU Space): https://huggingface.co/spaces/flitailabs/flitai-one-demo
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
