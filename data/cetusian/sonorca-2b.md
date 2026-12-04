# cetusian/sonorca-2b

## Resumen

sonorca-2b es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por cetusian como parte de su colección "action fleet" (unidad ct-20, apodada "the deep diver"). El modelo está especializado en responder preguntas multi-salto (multi-hop QA) mediante llamadas a herramientas sobre una colección privada de documentos: busca, lee, vuelve a buscar y finalmente responde. Su propuesta central es ejecutar este bucle de agente de forma completamente offline, sin que ningún documento salga de la máquina.

El modelo parte de una arquitectura híbrida Qwen3.5 de 2B parámetros con 24 capas organizadas en ritmo 3:1 (18 capas de gated DeltaNet con memoria recurrente rápida y 6 capas de atención completa), anchura de 2048. El adaptador se entrena con GRPO (Group Relative Policy Optimization) durante 40 pasos sobre una GPU L40S en aproximadamente una hora, con LoRA de rango 16.

Su relevancia radica en demostrar que un ajuste por refuerzo muy económico puede transformar el comportamiento de un modelo pequeño en una tarea de agente con herramientas: la F1 de respuesta pasa del 26,0% del modelo base al 63,6% en 300 preguntas de validación de HotpotQA hard nunca vistas en entrenamiento. Es un ejemplo reproducible de cómo construir agentes de búsqueda locales y de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 atención completa), anchura 2048 |
| Parametros totales | 2B (modelo base); adaptador LoRA r16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (turnos de hasta 512 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | peft |
| Herramientas | `search` (BM25, top 5 títulos con palabras iniciales) y `open_document` (un párrafo por título) |
| Entrenamiento | GRPO, 40 pasos, LoRA r16, lr 5e-5 con coseno a una décima, 16 preguntas × 8 rollouts, hasta 8 turnos de 512 tokens |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer híbrido que combina capas de gated DeltaNet (memoria recurrente rápida, 18 capas) con capas de atención completa (6 capas), en proporción 3:1 y anchura 2048. Esta mezcla busca eficiencia en secuencias largas manteniendo capacidad de "mirada profunda" en las capas de atención completa.

El entrenamiento usa GRPO (reinforcement learning) con LoRA de rango 16 sobre una única GPU L40S durante aproximadamente una hora (40 pasos). El dataset es HotpotQA en configuración distractor: todos los párrafos de todas las preguntas se agrupan en una colección única de 22.184 documentos. La recompensa es la F1 de respuesta sobre el texto dentro de la etiqueta answer: una respuesta corta y correcta obtiene 1, una respuesta con relleno obtiene puntuación parcial, y un "sí" o "no" solo cuenta si es exacto. Se usan 16 preguntas por paso con 8 rollouts cada una y hasta 8 turnos de 512 tokens. El motor de entrenamiento es surogate (Apache 2.0), con trainer e inferencia compartiendo la misma tarjeta gráfica (grpo-colocate). Requiere surogate 1.5.17 o superior (la versión 1.5.16 desbordaba un carril de prefill con prompts multi-turno largos a alta concurrencia).

## Capacidades

- Respuesta a preguntas multi-salto mediante un bucle de agente: buscar, abrir documentos, volver a buscar y responder.
- Uso de dos herramientas concretas: `search` (BM25 sobre títulos, devuelve top 5 con palabras iniciales) y `open_document` (abre un párrafo por título).
- Razonamiento multi-paso con hasta 8 turnos de 512 tokens.
- Generación de respuestas cortas y precisas dentro de la etiqueta answer.
- Operación completamente offline sobre una colección privada de documentos.
- Soporte de function calling / tool calling en el sentido de invocar herramientas definidas por el entorno.
- Capacidad de "thinking mode" desactivable mediante `enable_thinking=False` (etiquetas think del modelo base).
- Idioma: únicamente inglés.

## Casos de uso

- Investigación sobre documentos propios: el modelo busca y lee una colección privada de forma offline, dejando rastro de qué documentos abrió, útil para auditar el proceso de búsqueda.
- Due diligence en un portátil: responder preguntas que requieren unir dos fuentes sin enviar los documentos a ningún servicio externo, gracias al bucle de búsqueda local.
- Plantilla para agentes de búsqueda: el retriever es BM25 puro de la biblioteca estándar; se pueden sustituir documentos y preguntas y reentrenar con el kit abierto.
- Asistentes de soporte documental interno: responder consultas que exigen combinar información de varios párrafos de una base de conocimiento corporativa.
- Automatización de preguntas frecuentes complejas: preguntas que no se resuelven con una sola búsqueda y requieren reformular y buscar de nuevo.
- Prototipado de agentes en dispositivos de borde: modelo de 2B con adaptador LoRA ligero, adecuado para entornos con recursos limitados y requisito de privacidad.
- Evaluación de pipelines de RL para agentes: servir como referencia reproducible de cómo GRPO mejora el comportamiento de un modelo pequeño en tareas de herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo / paso | Answer F1 (300 preguntas held-out de HotpotQA hard) |
|---|---|
| Qwen3.5-2B base | 26,0% |
| Paso 10 | 49,6% |
| Paso 20 | 58,6% |
| Paso 30 | 61,4% |
| Paso 40 (este adaptador) | 63,6% |

Comprobación externa (transformers + peft, decodificación greedy, herramientas, colección y scorer del kit, primeras 12 preguntas held-out): base 15,7% → adaptador 65,3% de F1; puntuación completa en 7 de 12 preguntas frente a ninguna del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de 2B en bfloat16, el peso ronda los 4 GB, más overhead de contexto y adaptador.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia basta una GPU consumer moderna con suficiente VRAM.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más (no confirmado en la información disponible).
- Opciones de despliegue: transformers + peft (receta oficial de la model card); el bucle de herramientas se ejecuta manualmente. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sonorca-2b | 2B (LoRA) | no disponible | Multi-hop QA con herramientas | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | Texto general | no disponible en la información | Hugging Face |
| corvex-0.8b (misma flota) | 0,8B | no disponible | Aritmética countdown | no disponible en la información | Hugging Face |
| pocket-atlas-0.8b (misma flota) | 0,8B | no disponible | Explicaciones offline | no disponible en la información | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- A veces invoca una herramienta llamada `answer` que no existe en lugar de escribir la etiqueta answer; ocurrió en 3 de 12 preguntas y agotó los turnos. Si se ejecuta el bucle manualmente, conviene tratar esa llamada como la respuesta.
- Una sola búsqueda no basta: buscar con la pregunta en bruto encuentra ambos párrafos necesarios solo el 51% de las veces, por lo que el modelo debe aprender a leer y volver a buscar.
- Entrenado sobre una única colección de párrafos cortos de Wikipedia; los documentos largos se recortan a 1.500 caracteres al abrirlos.
- La métrica F1 premia el solapamiento de palabras: una respuesta correcta expresada con otras palabras puntúa bajo.
- El rendimiento seguía subiendo en el paso 40; un entrenamiento más largo podría mejorar la puntuación.
- Un solo entrenamiento y una sola semilla; resultados no verificados de forma independiente.
- Idioma limitado al inglés.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base y del dataset HotpotQA (CC BY-SA 4.0).
- Riesgo de alucinación cuando responde de memoria en lugar de consultar herramientas, como muestran los ejemplos de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/sonorca-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Motor surogate: https://github.com/invergent-ai/surogate
- Pull request de corrección del motor: https://github.com/invergent-ai/surogate/pull/381
- Documentación del kit de investigación: https://docs.surogate.ai/engine/examples/kits/research/
- Unidad pocket-atlas-0.8b: https://huggingface.co/cetusian/pocket-atlas-0.8b
- Unidad corvex-0.8b: https://huggingface.co/cetusian/corvex-0.8b
