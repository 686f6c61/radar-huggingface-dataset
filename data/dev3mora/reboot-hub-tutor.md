# dev3mora/reboot-hub-tutor

## Resumen

REBOOT HUB Tutor (v2) es un ajuste fino mediante QLoRA de Qwen2.5-1.5B-Instruct, publicado por el usuario dev3mora, que actúa como tutor conversacional dentro del videojuego REBOOT, un juego en el que los jugadores aprenden programación reparando las máquinas de un campamento. El modelo no sustituye al tutor en la nube del juego (HUB), sino que resuelve en local las consultas fáciles y repetitivas: qué hacer a continuación, datos de misión, primeras pistas en lecciones de código y respuestas de "no dispongo de ese dato" cuando la información no está en el contexto.

La relevancia práctica reside en su despliegue: con el GGUF Q4_K_M (aproximadamente 1 GB) responde en torno a 1,6 s por consulta en CPU, sin GPU ni conexión a internet, y con un coste marginal cercano a cero frente a los 0,0017 USD por pregunta del modelo en la nube. El proyecto es experimental, solo en inglés y todavía no está integrado en el juego.

La arquitectura subyacente es la del transformer Qwen2.5-1.5B-Instruct (1.500 millones de parámetros, ventana de contexto de Qwen2.5-1.5B-Instruct), sobre el que se aplica un adaptador LoRA r16/α32 entrenado con cuantización 4-bit NF4. El modelo está pensado para responder exclusivamente a partir de los hechos incluidos en el prompt, con decodificación greedy y un límite de unos 120 tokens nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (base Qwen2.5-1.5B-Instruct); adaptador LoRA r16 sobre todas las proyecciones de atención y MLP |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de despliegue con llama.cpp; contexto nativo de Qwen2.5-1.5B-Instruct no disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador PEFT en precisión original |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`hub-tutor-v2-q4_k_m.gguf`) y adaptador PEFT/LoRA (`adapter/`) en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct (revisión 989aa79) y se ajusta con QLoRA: cuantización 4-bit NF4 con cómputo en FP16 y adaptadores LoRA de rango 16, α 32 y dropout 0,05 aplicados a todas las proyecciones de atención y MLP. El entrenamiento se realizó en 3 épocas, con tasa de aprendizaje 1e-4, tamaño de lote efectivo 8, semilla 42 y cálculo de pérdida únicamente sobre la respuesta; el mejor checkpoint por pérdida de validación fue el de la época 2 (pérdida 1,31). Todo el proceso se ejecutó en una única RTX 2060 de 6 GB en 14,4 minutos.

El conjunto de datos consta de 600 ejemplos de entrenamiento y 100 de validación en inglés, cubriendo 50 misiones del juego y conceptos de programación. Los datos son sintéticos: generados por un LLM, parcialmente corregidos a mano y verificados para que cada número de una respuesta exista en los hechos proporcionados. El prompt de sistema define tres modos de respuesta (step, clarify y concept) y exige responder solo con los hechos dados, en una a tres frases cortas en texto plano.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves (1-3 frases) y formato de una sola línea.
- Razonamiento guiado por hechos: responde únicamente a partir de la información incluida en el prompt y admite explícitamente cuando no dispone de un dato.
- Tres modos de tutoría definidos en el prompt de sistema: `step` (siguiente paso concreto o dato solicitado), `clarify` (aclarar qué pide la tarea sin dar la solución) y `concept` (explicar una idea de programación con un ejemplo cotidiano y sin código).
- Soporte de estado del jugador mediante una línea opcional `State:` con inventario y progreso.
- Reconocimiento de preguntas no respondibles: en el conjunto de test admite no saber sin inventar en 39 de 50 casos, frente a 1 del modelo base.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Tutor integrado en el juego REBOOT: el modelo responde en local a las consultas repetitivas de los jugadores ("¿qué hago ahora?", datos de misión) con los hechos de la misión en el prompt, liberando al tutor en la nube para preguntas complejas.
- Atención al cliente o soporte de producto con base de conocimiento cerrada: el patrón de "responder solo con los hechos del prompt y admitir cuando no se sabe" es reutilizable para asistentes que deban citar datos verificados sin inventar.
- Asistente de primeros auxilios en lecciones de programación: el modo `clarify` permite orientar al alumno sin revelar la solución ni nombrar comandos o bloques concretos.
- Despliegue en dispositivos sin GPU ni conexión: con el GGUF Q4_K_M (aproximadamente 1 GB) y llama.cpp, el modelo responde en torno a 1,6 s en CPU, adecuado para entornos educativos con hardware modesto u offline.
- Servidor local compatible con la API de OpenAI: `llama-server -hf dev3mora/reboot-hub-tutor -c 2048 -t 4` expone `/v1/chat/completions` en `http://127.0.0.1:8080`, lo que facilita integrarlo en clientes existentes.
- Filtro de primera línea en arquitecturas híbridas: el modelo atiende las consultas fáciles y deriva al modelo en la nube las que requieren explicaciones conceptuales, reduciendo coste por pregunta de 0,0017 USD a prácticamente cero.
- Generación de pistas contextualizadas en juegos y simuladores: el prompt admite estado del jugador (`State:`) para adaptar la respuesta al inventario y al progreso de la misión.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 150 preguntas nuevas de las misiones de entrenamiento, con un tercio deliberadamente no respondibles, calificadas a ciegas (A/B, orden aleatorizado) por un evaluador LLM; un segundo lector coincidió en 84 de 90 respuestas.

| Subconjunto | Base (Qwen2.5-1.5B-Instruct) | Este modelo |
|---|---:|---:|
| Respuestas buenas, total (150) | 32% | 68% |
| Siguiente paso y datos de misión (78) | 30% | 62% |
| Aclaración de lección (36) | 0% | 23% |
| Conceptos de programación (36) | 18% | 17% |
| No respondibles, admitidas sin inventar (50) | 1% | 39% |

- 27 preguntas del test son paráfrasis cercanas de preguntas de entrenamiento; en las otras 123 el resultado pasa de 32% a 63%.
- Frente al HUB en la nube del juego, sobre 120 preguntas: 1,6 s de mediana frente a 2,6 s, coste aproximado de 0 USD frente a 0,0017 USD por pregunta y menos invenciones; el modelo en la nube explicaba mejor los conceptos. Esta comparación la calificó un único lector no ciego.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el GGUF Q4_K_M; el adaptador LoRA requiere cargar la base Qwen2.5-1.5B-Instruct (en torno a 3 GB en FP16).
- GPU recomendadas: no requiere GPU; el entrenamiento se realizó en una RTX 2060 de 6 GB. Para inferencia en GPU cabe en cualquier tarjeta consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU consumer: sí, con holgura en modelos de 4 GB o más; también funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf dev3mora/reboot-hub-tutor -c 2048 -t 4`), LM Studio y Ollama con el GGUF; el adaptador PEFT se carga sobre Qwen/Qwen2.5-1.5B-Instruct.
- Latencia y throughput: aproximadamente 1,6 s por respuesta en CPU con 4 hilos y contexto de 2048 tokens; throughput no disponible.
- Configuración recomendada: decodificación greedy (temperatura 0) y límite de unos 120 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REBOOT HUB Tutor (v2) | 1,5B (base) + LoRA | 2048 en el ejemplo de despliegue | 68% respuestas buenas; 39/50 no respondibles admitidas | Apache 2.0 | GGUF y adaptador PEFT en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | Contexto nativo de Qwen2.5-1.5B-Instruct no disponible | 32% respuestas buenas; 1/50 no respondibles admitidas | Apache 2.0 | Hugging Face |
| HUB en la nube del juego | No disponible | No disponible | Mejor en conceptos; más lento (2,6 s) y con coste (0,0017 USD/pregunta) | No disponible | Servicio en la nube del juego |

## Limitaciones y advertencias

- Necesita los hechos en el prompt: sin ellos, el modelo adivina.
- Las analogías para conceptos de programación suelen ser extrañas; el autor recomienda delegar los conceptos en un modelo mayor (17% frente a 18% del base en ese subconjunto).
- A veces distorsiona un dato o añade un paso de interfaz inventado, como un botón inexistente; conviene validar las respuestas antes de mostrarlas, y el plan del juego recurre al tutor en la nube como respaldo.
- Solo inglés.
- Conjunto de entrenamiento pequeño y sintético; las misiones del test se vieron durante el entrenamiento, aunque las preguntas eran nuevas.
- Proyecto experimental y no integrado todavía en el juego.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev3mora/reboot-hub-tutor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Juego REBOOT: https://reboot-game.3mora-tech.workers.dev/
