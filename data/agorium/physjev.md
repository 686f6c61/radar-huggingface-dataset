# Agorium/PhysJev

## Resumen
PhysJev es un modelo de 4B parametros desarrollado por Agorium, un fine-tune de VideoJev-4B (a su vez basado en Qwen3.5-4B), orientado a la comprension del mundo fisico a partir de video. Su propuesta principal es la de un "System One model": en lugar de generar texto autoregresivamente, puntua directamente en el espacio latente respuestas candidatas y responde a cada pregunta en un unico forward pass. Esta disenado para tareas de razonamiento fisico sobre video, como deteccion de eventos fisicamente imposibles, temporal grounding y planificacion con acciones continuas.

El modelo se entrena sobre 313K preguntas de video ancladas en fisica y combina atencion bidireccional completa en 8 capas con etiquetas blandas sensibles a la distancia. Es relevante ahora porque propone una alternativa eficiente a los modelos de razonamiento generativo para tareas de percepcion fisica, reduciendo el coste de inferencia al evitar la generacion de cadenas de texto. El repositorio publicado contiene por el momento solo el codigo de carga e inferencia; los pesos se anuncian como proximos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con atencion bidireccional completa en 8 capas (base Qwen3.5-4B via VideoJev-4B) |
| Parametros totales | 4.471.106.560 (~4,47B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20480 tokens (valor usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento
PhysJev parte de VideoJev-4B, un modelo multimodal de video basado en Qwen3.5-4B. La innovacion arquitectonica clave es la atencion bidireccional completa aplicada en 8 capas concretas, lo que permite que el modelo vea toda la secuencia (video y pregunta) de forma no causal. Esta mascara no esta almacenada en los pesos: es necesario cargar el modelo mediante `load_physjev()` o aplicar `physjev.apply_bidirectional(model)` tras la carga, ya que un `AutoModel.from_pretrained` estandar ejecutaria todas las capas de forma causal y produciria resultados distintos.

El entrenamiento se realiza sobre 313K preguntas de video ancladas en fisica, con etiquetas blandas sensibles a la distancia (distance-aware soft labels) que permiten al modelo puntuar opciones de forma continua en lugar de predecir una respuesta categorica. El modelo no genera texto: produce probabilidades sobre opciones candidatas (softmax para eleccion multiple, sigmoide por frame para grounding temporal) y, en el caso de acciones continuas, calcula la accion esperada como expectativa sobre las probabilidades de las opciones. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Razonamiento fisico sobre video: evaluacion de eventos fisicamente imposibles y coherencia del mundo fisico.
- Eleccion multiple sobre video con probabilidades calibradas por opcion (softmax).
- Temporal grounding: localizacion de intervalos temporales en segundos mediante probabilidades por frame (sigmoide).
- Planificacion con acciones continuas: discretizacion de dimensiones de accion y calculo de la accion esperada como expectativa.
- Inferencia en un unico forward pass (paradigma System One), sin generacion autoregresiva de texto.
- Entrada de video muestreado a FPS configurable (ejemplo con fps=2.0 y max_frames=64).
- Soporte de contexto largo (20480 tokens en el ejemplo de inferencia).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso
- Deteccion de anomalias fisicas en video: el modelo puntua en un solo forward pass si un video contiene algo fisicamente imposible, adecuado para revision automatica de contenido generado o simulaciones.
- Temporal grounding para edicion y analisis: localizar el intervalo en segundos donde ocurre un evento descrito en texto ("The ball disappears"), util en pipelines de anotacion y busqueda en video.
- Planificacion con acciones continuas: discretizar acciones (por ejemplo, desplazamientos en pixeles) y obtener la accion esperada por expectativa, aplicable a agentes de control visual.
- Evaluacion de modelos generativos de video: usar las probabilidades sobre opciones como metrica de plausibilidad fisica en benchmarks internos.
- Sistemas de seguridad industrial: detectar secuencias fisicamente incoherentes en camaras gracias a la evaluacion por frame y a la ventana de contexto de 20480 tokens.
- Analisis de experimentos fisicos: responder preguntas de eleccion multiple sobre trayectorias, colisiones o conservacion en grabaciones, con probabilidades utiles para umbralizar confianza.
- Investigacion en modelos System One: base para comparar razonamiento latente frente a generacion autoregresiva en tareas de percepcion fisica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 4,47B parametros en fp16 se situa en torno a 9-10 GB solo de pesos, mas memoria para frames de video y activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPU de 16-24 GB (por ejemplo RTX 4090) en fp16 y en consumer GPU de 8-12 GB con cuantizacion.
- Cabe en consumer GPU: previsiblemente si con cuantizacion, aunque no hay datos verificados en la informacion disponible.
- Opciones de despliegue: carga mediante el codigo propio (`physjev.loading.load_physjev`) con transformers y custom_code; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el modelo responde en un unico forward pass, lo que reduce el coste frente a generacion autoregresiva, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysJev (Agorium) | 4,47B | 20480 tokens (ejemplo) | System One, puntuacion latente sobre video | Apache 2.0 | Codigo publicado; pesos "coming soon" |
| VideoJev-4B (ZhuYuhan) | ~4B | no disponible | Modelo base de video-text-to-text | no disponible | Disponible en Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | LLM base subyacente | no disponible | Disponible |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias
- Los pesos del modelo no estan publicados todavia; el repositorio contiene solo codigo de carga e inferencia.
- La mascara bidireccional no esta en los pesos: cargar con `AutoModel.from_pretrained` produce resultados incorrectos.
- El modelo no genera texto; solo puntua opciones candidatas, lo que limita su uso a tareas de eleccion, grounding y acciones discretizadas.
- Riesgo de alucinacion y sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no hay informacion sobre cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base VideoJev-4B y Qwen3.5-4B tienen condiciones propias no detalladas en la informacion disponible.
- No se han publicado benchmarks ni datos de entrenamiento detallados (tokens, composicion del dataset, RLHF/DPO).

## Enlaces
- Hugging Face: https://huggingface.co/Agorium/PhysJev
- Modelo base: https://huggingface.co/ZhuYuhan/VideoJev-4B
