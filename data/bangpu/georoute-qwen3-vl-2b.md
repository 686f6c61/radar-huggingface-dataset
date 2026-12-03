# bangpu/GeoRoute-Qwen3-VL-2B

## Resumen

GeoRoute-Qwen3-VL-2B es un ajuste fino de parámetros completos sobre Qwen/Qwen3-VL-2B-Instruct, desarrollado por el autor bangpu en el marco del proyecto GeoRoute. El modelo está especializado en razonamiento espacial y respuesta a preguntas visuales (spatial QA) sobre múltiples vistas ordenadas de una misma escena. Resuelve el problema de interpretar relaciones geométricas entre imágenes (posiciones relativas, distancias, trayectorias) combinando un backbone vision-language de 2.130 millones de parámetros con información geométrica externa.

La innovación principal es la arquitectura "pre-merger": los tres readouts DeepStack y el merger visual final reciben actualizaciones dispersas entre vistas (sparse cross-view updates), mientras que la geometría se aporta por separado mediante point tracks de un VGGT congelado. Esto permite al modelo razonar sobre escenas multi-imagen sin tener que aprender la geometría desde cero.

Es relevante para investigación en percepción 3D, robótica y navegación, donde se necesita responder preguntas espaciales sobre secuencias de vistas. El checkpoint declara una puntuación de 69,431 en VSI-Bench sobre 5.130 preguntas con 32 imágenes de 448 × 448 por ejemplo. La licencia es Apache 2.0 y el repo ocupa 4,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL) con merger visual y readouts DeepStack; actualizaciones dispersas entre vistas |
| Parametros totales | 2.131.734.528 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Entrada | Imagen-texto a texto, multi-imagen ordenada |
| Puntuacion VSI-Bench | 69,431 (5.130 preguntas, 32 imagenes 448 × 448 por ejemplo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer vision-language denso de 2.130 millones de parámetros. Sobre esta base, GeoRoute introduce una rama "pre-merger": los tres readouts DeepStack y el merger visual final reciben actualizaciones dispersas entre vistas (sparse cross-view updates), y se entrenan ocho bloques de transporte disperso (sparse transport blocks) junto con el resto del modelo en un ajuste de parámetros completos. La geometría no se aprende dentro del modelo, sino que se inyecta por separado mediante point tracks de un VGGT congelado (facebook/VGGT-1B).

El export incluye el modelo Qwen, los ocho bloques de transporte entrenados, el tokenizer, la plantilla de chat y el processor. El entrenamiento está orientado a spatial question answering sobre vistas ordenadas; el autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. No se documenta RLHF ni DPO. La innovación técnica destacable es la separación entre geometría (VGGT congelado) y razonamiento visual (Qwen ajustado), con routing visual entre vistas.

## Capacidades

- Respuesta a preguntas espaciales (spatial QA) sobre múltiples vistas ordenadas de una escena.
- Razonamiento geométrico entre imágenes: posiciones relativas, distancias y trayectorias, apoyado en point tracks de VGGT.
- Procesamiento multi-imagen: el ejemplo de evaluación usa 32 imágenes de 448 × 448 por pregunta.
- Conversación multimodal imagen-texto a texto (pipeline image-text-to-text).
- Integración de información de varias vistas mediante actualizaciones dispersas entre vistas.
- No se documentan tool calling, function calling, modo thinking, audio ni capacidades de agente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Navegación robótica: el modelo puede responder preguntas sobre la posición relativa de objetos en secuencias de vistas captadas por una cámara móvil, usando los point tracks de VGGT como referencia geométrica.
- Reconstrucción y comprensión de escenas: dado un conjunto ordenado de imágenes de una habitación o entorno, responder consultas sobre distancias y disposición espacial para tareas de mapeo.
- Evaluación de percepción 3D: servir como componente de razonamiento espacial en pipelines de investigación que comparan modelos sobre VSI-Bench con protocolos de 32 vistas.
- Asistencia en inspección técnica: analizar múltiples vistas de una infraestructura y responder preguntas sobre la ubicación relativa de componentes.
- Investigación en visión multi-vista: banco de pruebas para estudiar la separación entre geometría (VGGT) y razonamiento visual (Qwen) en tareas espaciales.
- Automatización de anotación espacial: generar respuestas y descripciones de relaciones entre vistas para construir datasets de spatial QA.
- Docencia e investigación en IA multimodal: experimentar con la arquitectura pre-merger y los bloques de transporte disperso sobre una base de 2B parámetros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| VSI-Bench | 69,431 | 5.130 preguntas, 32 imagenes de 448 × 448 por ejemplo, protocolo declarado por el autor |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en precisión completa (tamaño del repo en safetensors); en fp16/bf16 se sitúa en torno a 4,3 GB de pesos, más memoria para activaciones y las 32 imágenes de entrada.
- GPU recomendadas: no documentadas por el autor; por tamaño, una GPU con 16 GB o más permite inferencia cómoda con margen para activaciones.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 16 GB; en 8 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: el autor exige un cargador personalizado del repositorio GeoRoute; un cargador Qwen estándar no instala los cuatro hooks de routing visual. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoRoute-Qwen3-VL-2B | 2,13 B | No disponible | Spatial QA multi-vista | Apache 2.0 | Hugging Face, cargador propio |
| Qwen/Qwen3-VL-2B-Instruct | 2 B (aprox.) | No disponible | Vision-language general | Apache 2.0 | Hugging Face |
| facebook/VGGT-1B | 1 B (aprox.) | No aplica | Geometría multi-vista (point tracks) | No disponible en la información | Hugging Face |

La comparación cuantitativa de rendimiento frente a alternativas no está disponible; solo se conoce la puntuación VSI-Bench del propio GeoRoute.

## Limitaciones y advertencias

- Requiere un cargador y un comando de evaluación personalizados del repositorio GeoRoute; no funciona con un cargador Qwen estándar.
- Necesita un grafo de vistas de entrada ordenadas; no acepta imágenes sueltas sin estructura de grafo.
- Errores en el seguimiento entre vistas (cross-view tracking) pueden conectar parches no relacionados y producir respuestas incorrectas.
- El modelo puede responder de forma errónea incluso con geometría precisa.
- La puntuación VSI-Bench es válida solo bajo el protocolo y marco de evaluación declarados por el autor.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de VGGT.
- Para producción, la falta de soporte documentado en motores de inferencia estándar y de datos de latencia supone un riesgo operativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bangpu/GeoRoute-Qwen3-VL-2B
- Repositorio GeoRoute: https://github.com/chenbangpu/GeoRoute
- Página del método y resultados: https://chenbangpu.github.io/GeoRoute/
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Teacher VGGT: https://huggingface.co/facebook/VGGT-1B
