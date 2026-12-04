# jayyun98/Looped-Qwen4-35B-A3B-MLX-6bit

## Resumen

Looped-Qwen4-35B-A3B-MLX-6bit es una variante experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario jayyun98 para su ejecución en Apple Silicon mediante MLX. El modelo aplica un esquema de "recurrent-depth" en el que las capas 12 a 27 (índice cero) se ejecutan dos veces compartiendo pesos pero manteniendo cachés independientes, mientras que el resto de capas se ejecuta una sola vez. El resultado es una red de 35.000 millones de parámetros totales con 3.000 millones activos por token (arquitectura MoE) que reutiliza cómputo en la franja central de la red sin entrenamiento adicional del overlay.

El paquete incluye el base MLX de 45,14 GB en cuantización de 6 bits, un overlay no entrenado y un runner propio (`run.py`) que lee el base local sin descargar un segundo modelo. La relevancia es doble: por un lado, demuestra la viabilidad de ejecutar un MoE de 35B en un Mac con memoria unificada de 64 GiB (validado en un M5 Pro); por otro, explora el interés técnico de repetir capas intermedias como sustituto barato de profundidad adicional, un patrón relacionado con la literatura de recurrent-depth y Universal Transformers.

Conviene subrayar que se trata de un artefacto experimental y no de un modelo afinado: el autor no publica métricas de precisión y limita la validación a comprobaciones de generación y coherencia de caché. La licencia es Apache 2.0 tanto para los pesos como para el overlay, con el runner bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrent-depth (capas 12-27 ejecutadas dos veces) |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y overlay); runner MIT |
| Formato de pesos | safetensors (MLX), base de 45,14 GB en `base/` |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B original de Qwen, un transformer con mezcla de expertos (MoE) de aproximadamente 35B parámetros totales y 3B activos por token, cuantizado a 6 bits por mlx-community para Apple Silicon. Sobre esa base, jayyun98 añade un overlay (`adapter.safetensors`, SHA-256 `81d4efc1ccb19b3ae0a81e90e5505fb15d9c0daec1ee3c028dd3942cf7354b42`) que no ha sido entrenado: su función es modificar el grafo de ejecución para que las capas 12 a 27 se ejecuten dos veces, compartiendo los mismos pesos pero con cachés KV independientes por pasada. El resto de capas (0-11 y 28 en adelante) se ejecuta una sola vez.

No se documenta el volumen de tokens de entrenamiento del modelo base ni la composición del dataset, ya que esta ficha se limita a la información del repositorio. Tampoco se especifica si Qwen4-35B-A3B incorpora RLHF, DPO u otras etapas de alineamiento. La innovación técnica destacable es precisamente el bucle de profundidad recurrente: en lugar de añadir capas nuevas, se reutilizan pesos existentes en la zona central de la red, lo que incrementa el cómputo efectivo sin aumentar el número de parámetros almacenados. El autor advierte que el bucle no es ejecutable directamente en vLLM o SGLang sin portar la lógica del bucle y la gestión de caché.

## Capacidades

- Generación de texto en inglés (los prompts de ejemplo del runner están en inglés).
- Razonamiento aritmético básico: el ejemplo de la model card es `What is 17 × 24? Give the final number.`, ejecutable con `--reasoning-effort off`.
- Modo de razonamiento conmutable mediante el flag `--reasoning-effort` (on/off), heredado del base Qwen4.
- Comparación entre una pasada y dos pasadas mediante `--passes 1` para evaluar el efecto del bucle.
- Ejecución local en Apple Silicon con MLX, sin dependencia de servicios en la nube.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada (el paquete se etiqueta como `text-generation` y el base es la variante `-text`).

## Casos de uso

- **Investigación sobre recurrent-depth en transformers**: el modelo permite comparar directamente la salida con una pasada (`--passes 1`) frente a dos pasadas sobre las mismas capas, aislando el efecto del bucle sin reentrenar. Es adecuado porque el overlay es determinista y el runner expone el flag de número de pasadas.
- **Desarrollo y depuración en Mac con memoria unificada**: un M5 Pro con 64 GiB puede cargar el base de 45,14 GB y generar texto, lo que convierte al paquete en un banco de pruebas local para pipelines MLX. Útil para equipos que no tienen acceso a GPU de datacenter.
- **Prototipado de asistentes conversacionales en local**: el runner acepta prompts de texto libre y permite desactivar el modo razonamiento para respuestas rápidas, lo que sirve para validar flujos de chat antes de desplegar en infraestructura mayor.
- **Evaluación de cuantización 6-bit en MoE**: al incluir el base cuantizado por mlx-community y comprobaciones de error de logits (error absoluto medio máximo de 0,335 en las seis pruebas del autor), es útil para estudiar la degradación de la cuantización en modelos con expertos.
- **Educación y demostración de arquitecturas MoE**: el repositorio documenta explícitamente qué capas se repiten y cómo se gestionan las cachés, lo que lo hace apropiado para cursos o talleres sobre arquitecturas eficientes.
- **Pruebas de integración de runners personalizados**: al incluir `run.py` y `requirements.txt` con `huggingface-hub==1.33.0`, sirve como caso de estudio para construir runners que lean pesos locales sin descargar duplicados.
- **Comparación de motores de inferencia**: dado que el autor señala que vLLM y SGLang no soportan el bucle sin portarlo, el paquete es útil para medir el coste de portar una innovación arquitectónica a un motor de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comprobaciones de runtime: en las seis pruebas realizadas sobre el base 6-bit completo, las ejecuciones con caché y con prefijo completo coincidieron en el siguiente token greedy, con un error absoluto medio máximo de logits de 0,335, y el bucle de dos pasadas generó texto para tres prompts cortos. No se reporta precisión en MMLU, HumanEval, GSM8K ni otras tareas.

## Requisitos de hardware

- **Memoria**: el base ocupa 45,14 GB; se necesita memoria unificada suficiente para el base más el overhead de generación. El autor validó el paquete en un M5 Pro con 64 GiB de memoria unificada.
- **GPU recomendadas**: Apple Silicon con memoria unificada de 64 GiB o superior (validado en M5 Pro). No se documenta soporte para A100, H100 ni RTX 4090, ya que el formato es MLX y el runner está pensado para macOS.
- **Consumer GPU**: no aplica en el sentido habitual; el modelo está empaquetado para Apple Silicon, no para CUDA. En un Mac con 64 GiB entra; en configuraciones de 32 GiB no hay margen documentado.
- **Despliegue**: MLX mediante `run.py`; el autor indica que vLLM y SGLang no pueden ejecutar el bucle sin un port de la lógica y la gestión de caché. No se menciona soporte para llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor no publica tokens por segundo ni tiempos de generación.
- **Software**: Python 3.12, Git, `huggingface-hub==1.33.0` y las dependencias de `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | completa | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-6bit-text | 35B totales / 3B activos | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face |

La diferencia principal frente al base es el bucle de profundidad en las capas 12-27, que incrementa el cómputo efectivo sin añadir parámetros. Frente a la versión de mlx-community, el paquete de jayyun98 añade el overlay y el runner, pero no modifica los pesos del base. No se dispone de datos de rendimiento comparado con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- **Modelo experimental**: el overlay no ha sido entrenado; el autor lo describe como una comprobación de runtime, no como un modelo afinado.
- **Sin benchmarks**: no hay métricas de precisión publicadas; no se puede afirmar que el bucle mejore la calidad frente a una sola pasada.
- **Sesgos**: no disponibles en la información proporcionada; hereda los del base Qwen4-35B-A3B, que no se documentan en este repositorio.
- **Alucinación**: riesgo no cuantificado; el autor no reporta evaluaciones de fidelidad factual.
- **Idioma**: los ejemplos y la documentación están en inglés; no se confirma soporte multilingüe.
- **Contexto**: la longitud de contexto no está documentada en el repositorio.
- **Licencia**: Apache 2.0 permite uso comercial, pero el runner es MIT y el autor no ofrece garantías; conviene revisar los términos del base Qwen4 y de la cuantización de mlx-community.
- **Portabilidad limitada**: no ejecutable en vLLM ni SGLang sin portar el bucle; solo Apple Silicon con MLX.
- **Requisito de memoria**: 45,14 GB de base más overhead; no cabe en Mac de 32 GiB según la información disponible.
- **Reproducibilidad**: el autor fija un SHA-256 del overlay y una revisión concreta del base de mlx-community, lo que ayuda, pero no se especifican semillas ni parámetros de muestreo en los ejemplos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX-6bit
- Overlay compartido: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos 6-bit de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit-text/tree/fecea25b27ab18ee40217e20f1e5277ec10cf472
- Repositorio de MLX: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
