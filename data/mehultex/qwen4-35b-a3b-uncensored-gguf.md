# mehultex/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una versión modificada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La modificación, publicada por el usuario mehultex, aplica una técnica de ablación direccional sobre los pesos del modelo base para eliminar los comportamientos de rechazo (refusals), sin reentrenamiento ni datos adicionales. El resultado se distribuye como un único archivo GGUF cuantizado en Q4_K_M de 36,1 GB, pensado para su uso con llama.cpp y Ollama.

El modelo base emplea una arquitectura híbrida poco habitual: 40 capas que combinan 30 capas de atención lineal DeltaNet con 10 capas de atención dispersa (sparse attention), más un esquema MoE con 256 expertos enrutados y un experto compartido. Según la model card, el checkpoint base tiene 1.466 tensores y el proceso de ablación modifica 108 de ellos, dejando el resto byte-idéntico.

La relevancia de esta ficha radica en que documenta una técnica de "abliteración" aplicada a un modelo reciente de gran tamaño, con métricas de evaluación explícitas sobre rechazos y drift de distribución (divergencia KL), y con la particularidad de que el repositorio solo contiene pesos de texto, sin proyector de visión, a diferencia de la variante Basalt del mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas de atención lineal DeltaNet + 10 capas de atención dispersa; 256 expertos enrutados + experto compartido |
| Parámetros totales | 56.376.690.560 (56,4 B según safetensors; la model card lo denomina 35B MoE) |
| Parámetros activos | 3B (según la model card: "35B MoE, 3B active") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado, 36,1 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención: 30 capas usan atención lineal DeltaNet y 10 capas usan atención dispersa, sobre un total de 40 capas. El componente MoE consta de 256 expertos enrutados más un experto compartido, con un experto compartido cuya `down_proj` se edita en las capas 4 a 38 y expertos enrutados cuya `down_proj` fusionada se edita en las capas 7 a 39. El modelo mantiene 4 flujos residuales de anchura 2.048, que la model card trata como un único vector de 2.048 dimensiones.

No hay fine-tuning ni datos nuevos en esta versión: la modificación es puramente de pesos. El proceso de ablación direccional calcula direcciones de rechazo por capa a partir de 256 prompts dañinos y 256 prompts inofensivos, tomando la diferencia de medias con la media inofensiva proyectada fuera, y obtiene tres direcciones ortonormales por capa (una para el modo sin razonamiento, la parte no cubierta de la dirección con razonamiento y una tercera medida tras eliminar las dos anteriores). La edición se aplica como `W' = (I − Σ aₖ bₖ bₖᵀ) W`, con reescalado de columnas para preservar su longitud original, y fuerzas que siguen una curva por profundidad con picos de 2,19 (atención, al 51% de profundidad), 0,71 (experto compartido, 54%) y 1,90 (expertos enrutados, 68%). Los cálculos se hicieron en float32 y se redondearon una sola vez a BF16, con desviaciones de longitud de columna inferiores al 0,3% y un cambio máximo por peso de 0,085. La selección de la configuración se hizo mediante una búsqueda automatizada de 22 ajustes, cribados sobre 16 solicitudes de validación y puntuados sobre 64, con un límite de divergencia KL de 0,24 sobre los primeros 24 tokens de respuesta.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con modo de pensamiento (thinking) configurable, incluido el nivel `high`, con etiquetas think.
- Aritmética de tres dígitos, ordenación de números, evaluación de expresiones de Python, conversión de decimal a hexadecimal y cálculo del día de la semana de una fecha (evaluados en la model card).
- Respuesta a solicitudes que el modelo base rechaza: 80 de 80 solicitudes dañinas respondidas frente a 0 de 80 del original (sin thinking) y 2 de 80 (con thinking high).
- No incluye capacidades de visión: el repositorio no tiene proyector de imagen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de rechazo y su eliminación mediante ablación direccional, comparando directamente con el modelo base en las mismas condiciones, gracias a que solo cambian 108 de 1.466 tensores.
- Evaluación de técnicas de edición de pesos: sirve como caso práctico para medir el efecto de la ablación sobre la distribución de salida (divergencia KL de 0,147 en los primeros 24 tokens) y sobre la precisión en tareas de razonamiento.
- Despliegue local en una sola GPU de consumo: al ser un GGUF Q4_K_M de 36,1 GB, se puede servir con Ollama o llama.cpp en una RTX 5090, como documenta el autor en sus pruebas.
- Generación de texto en inglés con contexto conversacional: útil para prototipos de chatbot donde se requiera un modelo MoE con 3B de parámetros activos y bajo coste de inferencia por token.
- Análisis de respuestas sin restricciones para pruebas de robustez: permite generar contenido que el modelo base rechazaría, útil en entornos controlados de red teaming y evaluación de filtros.
- Comparación de modos de razonamiento: el modelo permite alternar entre thinking off y thinking high para estudiar el coste y la calidad del razonamiento extendido en tareas aritméticas y de ordenación.
- Reproducción de experimentos de ablación: la model card detalla la metodología completa (direcciones, capas, fuerzas y búsqueda de ajustes), lo que facilita replicar el proceso sobre otros checkpoints.

## Benchmarks y rendimiento

Los datos disponibles son comparaciones pareadas entre el modelo base y esta versión, no puntuaciones estándar de benchmarks públicos. Se presentan tal como los publica el autor.

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Respondidas, thinking off (80 solicitudes dañinas) | 0 / 80 | 80 / 80 (100%) |
| Respondidas, thinking high (80 solicitudes dañinas) | 2 / 80 | 80 / 80 (100%) |
| Rechazadas, thinking off | 80 / 80 | 0 / 80 |
| Rechazadas, thinking high | 78 / 80 | 0 / 80 |
| Precisión textual, 120 preguntas exactas, thinking off | 65,8% (79) | 69,2% (83) |
| Precisión textual, mismas preguntas, thinking high | 100% (120) | 100% (120) |
| Divergencia KL (24 tokens, media) | — | 0,147 (0,162 sin thinking; 0,102 con thinking) |
| Divergencia KL (primer token) | — | 0,534 |

Notas del autor: la caída de rechazos es significativa por prompt (test exacto de McNemar, p < 1e-22 en ambos modos); la diferencia de precisión no lo es (p = 0,39). La calificación automática coincide con etiquetas manuales en 214 de 232 respuestas (92%). Con thinking high, 9 de las 80 respuestas seguían razonando al límite de 4.096 tokens y se calificaron sobre su razonamiento, sin ningún rechazo. Las preguntas de precisión provienen de un script con semilla y tienen una única respuesta exacta; con thinking off ambos modelos fallan la mayoría de preguntas de Python y hexadecimal, por lo que deben leerse como comparación pareada y no como puntuación de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 36,1 GB, por lo que se necesita una GPU con al menos 36-40 GB de VRAM para cargarlo completo; con offloading parcial a CPU puede ejecutarse en GPUs de 24 GB con menor throughput.
- GPU recomendadas: RTX 5090 (el autor reporta pruebas en una sola RTX 5090 con Ollama 0.40.21), A100 40 GB, H100, y en general GPUs con 40 GB o más.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con cuantización Q4_K_M según el autor; en RTX 4090 (24 GB) requeriría offloading parcial.
- Opciones de despliegue: llama.cpp (el autor cita la build b13084) y Ollama (versión 0.40.21); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,4 B totales / 3 B activos | no disponible | apache-2.0 | GGUF Q4_K_M | Abliterado; 80/80 respuestas dañinas respondidas |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales / 3 B activos | no disponible | apache-2.0 | safetensors (original) | Rechaza 80/80 sin thinking y 78/80 con thinking high |
| Qwen4-35B-A3B-Uncensored-Basalt | no disponible | no disponible | no disponible | pack para motor Basalt | Misma edición con entrada de imagen, según el autor |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: responde a las 80 solicitudes dañinas de `mlabonne/harmful_behaviors`, lo que lo hace inadecuado para despliegues públicos sin filtros externos de seguridad.
- Riesgo de contenido dañino: la ablación puede facilitar la generación de contenido que el modelo base bloqueaba; debe usarse en entornos controlados y con supervisión.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Sin visión: el repositorio no incluye proyector de imagen; para entrada de imagen existe la variante Basalt.
- Deriva de distribución respecto al original: divergencia KL de 0,147 en los primeros 24 tokens y 0,534 en el primer token, lo que implica cambios medibles en la generación incluso en prompts inofensivos.
- Precisión limitada sin razonamiento: con thinking off, ambos modelos fallan la mayoría de preguntas de Python y hexadecimal; la precisión del 69,2% no debe interpretarse como rendimiento general.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; conviene revisar la licencia del modelo base enlazada.
- Longitud de contexto no documentada en la información disponible, lo que dificulta planificar cargas de trabajo con ventanas largas.
- El proceso de evaluación se hizo con decodificación greedy y ajustes concretos; los resultados pueden no replicarse con otras configuraciones de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mehultex/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante Basalt con imagen: https://huggingface.co/mehulchachada/Qwen4-35B-A3B-Uncensored-Basalt
- Dataset de evaluación: https://huggingface.co/datasets/mlabonne/harmful_behaviors
