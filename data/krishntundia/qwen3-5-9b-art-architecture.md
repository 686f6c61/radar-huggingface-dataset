# KrishnTundia/Qwen3.5-9B-ART-architecture

## Resumen

`KrishnTundia/Qwen3.5-9B-ART-architecture` es un adaptador PEFT (LoRA) de tipo "clean-room" que implementa la arquitectura Adaptive Recurrent Transformer (ART) sobre el modelo base `Qwen/Qwen3.5-9B`, un transformer de 32 capas. El adaptador añade 43,2 millones de parámetros entrenables (un 0,48 % del total de los pesos base) con rango r = 16 y alpha = 32, y habilita modos de ejecución elásticos: salidas tempranas en las capas 4, 8, 16 y 24, ejecución completa en 32 capas y decodificación auto-especulativa sin pérdida (borrador en 4/8 capas, verificación en 32).

El objetivo declarado es reducir el coste computacional y de memoria de la inferencia en transformers profundos mediante compartición recursiva de pesos (esquema Prelude–Loop–Coda), atención con valores eliminados (EV-Cache), tiempo de cómputo adaptativo por token (ACT) y destilación on-policy de las trazas de razonamiento del modelo base hacia las salidas intermedias. Según la model card, esto se traduce en una aceleración de hasta 3,90x en la salida de 4 capas y de 1,8x a 2,4x en modo especulativo, sin VRAM adicional.

Es relevante ahora porque propone una vía de eficiencia alternativa al escalado bruto de parámetros, empaquetada como adaptador ligero sobre un modelo abierto ya existente y con licencia Apache 2.0. No obstante, el repositorio tiene 0 descargas y 0 likes, y la información publicada procede únicamente de la model card del autor, sin validación externa ni benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer adaptado con Adaptive Recurrent Transformer (Prelude–Loop–Coda, LayerSkip, early exit, self-speculative decoding); adaptador PEFT LoRA |
| Parametros totales | Modelo base `Qwen/Qwen3.5-9B` (tamaño total no disponible); adaptador con 43,2 M de parámetros entrenables (0,48 % de los pesos base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en detalle; la model card menciona cuantización low-bit y Hadamard sin especificar esquemas concretos (GPTQ, AWQ, GGUF, etc.) |
| Idiomas soportados | Inglés (`en`) según la model card; el campo de idiomas de Hugging Face figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (librería `peft`); tamaño del repositorio 4,2 GB; formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

El adaptador implementa los siete principios declarados de la arquitectura ART sobre el backbone de 32 capas de Qwen3.5-9B. El núcleo es un pipeline Prelude–Loop–Coda: una etapa Prelude proyecta los tokens a espacio latente y calcula una proyección de query estática una sola vez (Q-Once / KV-Loop), un bloque recurrente con pesos compartidos se recorre L ciclos (lo que según el autor comprime los parámetros físicos entre un 75 % y un 85 %), y una etapa Coda aplica RMSNorm y proyecta la salida. Las transiciones entre pasos recurrentes usan vectores de gating gamma_1 y gamma_2 inicializados en gamma_0 = -2,197 (sigma ≈ 0,10) para forzar una inicialización residual casi identitaria.

Sobre esa base se añaden mecanismos de eficiencia: EV-Cache con valores eliminados (W_V = 0), que según la model card reduce la caché KV entre un 50 % y un 65 %; Adaptive Computation Time (ACT) con halting escalar por token, que permite saltar entre un 30 % y un 40 % de pasos recurrentes; y decodificación auto-especulativa con borradores de 4 u 8 capas verificados en paralelo por las 32 capas. El entrenamiento incluye una etapa de destilación on-policy (Stage 5) sobre trazas de razonamiento nativas del modelo base, que según el autor reduce la pérdida de entropía cruzada de la salida de 24 capas de 2,52 a 1,64. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`).
- Ejecución elástica por profundidad: salidas tempranas en 4, 8, 16 y 24 capas, o ejecución completa en 32 capas.
- Decodificación auto-especulativa sin pérdida: borrador de 4 u 8 capas con K = 5 y verificación en 32 capas, sin VRAM adicional según la model card.
- Cómputo adaptativo por token (ACT) para saltar pasos recurrentes en tokens sencillos.
- Interceptación dual-stream con aborto por entropía (umbral tau = 0,05) y fallback determinista a herramientas o SearXNG, orientado a reducir alucinaciones.
- Soporte de tool calling y function calling: no disponible de forma explícita; la model card menciona fallback a herramientas, pero no detalla el protocolo.
- Capacidades de razonamiento, código o matemáticas: no disponibles de forma específica; dependen del modelo base Qwen3.5-9B.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Inferencia de baja latencia en producción: usar la salida de 8 capas como borrador y las 32 capas como verificador permite, según la model card, aceleraciones de 1,8x a 2,4x sin pérdida de calidad y sin VRAM extra, adecuado para servicios de generación de texto con SLA estrictos.
- Despliegue con presupuesto de memoria reducido: el EV-Cache elimina los valores de la caché KV (W_V = 0) y reduce su huella entre un 50 % y un 65 %, lo que facilita servir secuencias más largas en GPUs con poca VRAM.
- Enrutado por dificultad de token: el mecanismo ACT permite gastar menos pasos recurrentes en tokens triviales (puntuación, palabras funcionales) y reservar el cómputo completo para tokens analíticos, útil en pipelines de generación masiva por lotes.
- Sistemas con mitigación de alucinaciones: la interceptación dual-stream con aborto por entropía (tau = 0,05) y fallback a SearXNG o herramientas encaja en asistentes que necesitan derivar consultas a fuentes externas cuando la confianza del modelo cae.
- Investigación en arquitecturas recurrentes eficientes: el adaptador sirve como banco de pruebas reproducible (clean-room, Apache 2.0) para estudiar compartición de pesos, early exit y destilación on-policy sobre un backbone abierto de 9B.
- Evaluación comparativa de profundidades: la tabla Pareto de salidas (4L, 8L, 16L, 24L, 32L) permite medir el compromiso precisión/velocidad en tareas concretas antes de fijar una configuración de despliegue.
- Fine-tuning adicional: al ser un adaptador LoRA de 43,2 M de parámetros, se puede ajustar o combinar con otros adaptadores sin tocar los pesos base de 9B.

## Benchmarks y rendimiento

La model card publica métricas de rendimiento interno (throughput y aceleración) por configuración de salida, medidas por el autor y no verificadas de forma independiente:

| Configuracion | Capas activas | Throughput (tok/s) | Aceleracion vs. 32L | Rol en modo especulativo | VRAM adicional |
|---|---|---|---|---|---|
| Exit 4L | 4 | 39,63 | 3,90x | Borrador ultrarrápido (K = 5) | 0 B |
| Exit 8L | 8 | 31,50 | 3,10x | Borrador de alta aceptación (K = 5) | 0 B |
| Exit 16L | 16 | 18,78 | 1,85x | Inferencia autónoma de profundidad media | 0 B |
| Exit 24L | 24 | 13,56 | 1,34x | Inferencia autónoma de alta precisión (CE: 1,64) | 0 B |
| Full Base 32L | 32 | 10,15 | 1,00x | Verificador paralelo sin pérdida | 0 B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica de calidad citada es la pérdida de entropía cruzada de la salida de 24 capas, que pasa de 2,52 a 1,64 tras la destilación on-policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 9B parámetros; el adaptador añade 43,2 M de parámetros entrenables y el repositorio ocupa 4,2 GB. En precisión de 16 bits, un backbone de 9B requiere del orden de 18 GB solo para pesos, más la caché KV (reducida entre un 50 % y un 65 % según el autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del backbone, serían necesarias GPUs de datacenter (A100, H100) o consumer de gama alta con cuantización.
- Cabe en consumer GPU: no disponible; depende de la cuantización aplicada al modelo base, que la model card no detalla.
- Opciones de despliegue: el adaptador es PEFT, por lo que requiere cargar el modelo base `Qwen/Qwen3.5-9B` y aplicar el adaptador. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; los modos de early exit y decodificación especulativa descritos implican lógica de ejecución personalizada no incluida en el repositorio.
- Latencia y throughput estimados: 39,63 tok/s con 4 capas, 31,50 tok/s con 8 capas, 18,78 tok/s con 16 capas, 13,56 tok/s con 24 capas y 10,15 tok/s con 32 capas, según la model card. El hardware empleado para estas mediciones no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrishnTundia/Qwen3.5-9B-ART-architecture | Base 9B + adaptador LoRA de 43,2 M | No disponible | Adaptador ART con early exit y speculative decoding | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B | 9B | No disponible en la informacion proporcionada | Transformer denso de 32 capas | No disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Adaptadores LayerSkip de Meta (Llama) | Depende del backbone | No disponible | Early exit con self-speculative decoding sobre Llama | Licencia Llama | Publicados por Meta |

La comparación con alternativas de la misma categoría es limitada: no hay datos de benchmarks independientes ni de contexto para el adaptador ART, y la información sobre el modelo base Qwen3.5-9B en esta ficha se reduce a su tamaño y número de capas. El adaptador ART se diferencia de un fine-tuning convencional por exponer múltiples profundidades de salida sobre un único conjunto de pesos.

## Limitaciones y advertencias

- Los datos de rendimiento (throughput, aceleración, reducción de caché KV, pérdida CE) proceden únicamente de la model card del autor, sin verificación independiente ni detalle del hardware de medida.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (24 de noviembre de 2026), lo que indica ausencia de validación por la comunidad.
- El idioma declarado es únicamente inglés; no hay información sobre rendimiento multilingüe.
- No se especifican la longitud de contexto, los esquemas de cuantización concretos ni el formato de los ficheros de pesos, lo que dificulta planificar el despliegue.
- Los modos de early exit, ACT y decodificación auto-especulativa requieren lógica de ejecución específica que no se documenta en el repositorio; el adaptador PEFT por sí solo no los activa en frameworks estándar.
- La licencia Apache 2.0 permite uso comercial, pero la licencia y las condiciones del modelo base `Qwen/Qwen3.5-9B` deben verificarse por separado antes de producción.
- Riesgo de alucinación: la model card propone mitigarlo con aborto por entropía y fallback a herramientas, pero no aporta tasas de alucinación medidas.
- No hay información sobre sesgos, datos de entrenamiento del adaptador ni evaluación de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KrishnTundia/Qwen3.5-9B-ART-architecture
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
