# latentport/LPBridge-Qwen3.5-4b-Qwen3.5-9b

## Resumen

LPBridge-Qwen3.5-4b-Qwen3.5-9b es un puente de estado direccional entrenado que transfiere el estado interno de inferencia de Qwen/Qwen3.5-4B a Qwen/Qwen3.5-9B, de modo que el modelo destino pueda continuar una conversación sin volver a procesar (prefill) todo el contexto histórico. Lo desarrolla Simon P. Villani dentro del proyecto LatentPort, y se distribuye como un artefacto de pesos auxiliares (no como un modelo de lenguaje autónomo) bajo licencia Apache-2.0.

El puente traduce las claves y valores de atención, el historial de convolución, la memoria recurrente y el estado oculto terminal del modelo origen al espacio del modelo destino. El repositorio ocupa 0,2 GB y los metadatos del Hub registran 22.925.376 parámetros, coherentes con un transformador de estado y no con un LLM completo. La relevancia práctica está en la optimización de memoria y cómputo en despliegues con modelos emparejados: se captura el prefijo en el modelo pequeño y el modelo grande arranca directamente desde el estado traducido.

La librería `latentport` (versión 0.4.2 o superior) gestiona el flujo; los pesos de los modelos base se obtienen por separado. El modelo está pensado para pares fijados de revisiones concretas, con soporte de backends `bf16`, `nf4` y `gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de estado (puente de transferencia de KV-cache, estado recurrente y estado oculto terminal) sobre pares Qwen3.5; no es un LLM autónomo |
| Parametros totales | 22.925.376 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; heredada de los modelos base Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B |
| Tipos de cuantizacion | bf16, nf4, gguf (compatibilidad declarada en tags y model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los modelos base y dependencias mantienen sus licencias de origen) |
| Formato de pesos | safetensors (`step0064.safetensors`); soporte GGUF mediante librería nativa de LatentPort |

## Arquitectura y entrenamiento

El artefacto es un puente direccional aprendido de Qwen3.5-4B hacia Qwen3.5-9B. Su función es traducir el estado de inferencia del modelo origen —claves y valores de atención, historial de convolución, memoria recurrente y estado oculto terminal— al espacio representacional del modelo destino, permitiendo que este continúe la generación sin repetir el prefill del contexto previo. La operación expuesta es `bridge.translate(state)`, independiente del backend seleccionado.

El checkpoint liberado es `step0064.safetensors` (SHA-256 `7a2ae07911662520dc38a59b11f1e49917942777563beb0d10f9809c5c1679cd`). La model card indica que el checkpoint liberado empató con el "calibrated parent" (el writer antes del entrenamiento de continuación) en las dos pantallas de evaluación realizadas, por lo que la mejora sobre el padre no está verificada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transferencia de estado entre modelos emparejados: traduce KV-cache, historial de convolución, memoria recurrente y estado oculto terminal de Qwen3.5-4B a Qwen3.5-9B.
- Continuación de conversación sin prefill del contexto histórico en el modelo destino.
- Soporte de backends bf16, nf4 y gguf mediante la librería LatentPort 0.4.2 o superior.
- API de sesión compuesta (`port.composite.session()`) para conversaciones gestionadas.
- Requiere `thinking=False` en la configuración de uso.
- No es un modelo generativo autónomo: no produce texto por sí mismo, sino que habilita la generación del modelo destino.

## Casos de uso

- Enrutado por dificultad en producción: se procesa el contexto con Qwen3.5-4B (más barato) y, cuando la consulta requiere más capacidad, se transfiere el estado a Qwen3.5-9B para responder sin rehacer el prefill, reduciendo el coste de cómputo en consultas largas.
- Atención al cliente multi-turno: sesiones largas donde el prefijo del historial se captura una vez en el modelo pequeño y las respuestas de mayor calidad se generan en el 9B con el estado traducido.
- Optimización de memoria en GPU: al evitar el prefill completo en el modelo grande, se reduce el pico de memoria y el tiempo de arranque de la sesión en el 9B.
- Sistemas de agentes con contexto persistente: mantener el estado de conversación entre pasos y escalar a un modelo mayor solo cuando la tarea lo exige.
- Evaluación y benchmarking de puentes de estado: usar el runner de referencia incluido para reproducir las pruebas de recall y skills documentadas.
- Despliegue con cuantización NF4 o GGUF: escenarios con VRAM limitada donde el 9B se sirve cuantizado y el puente mantiene compatibilidad con esos backends.
- Investigación sobre transferencia de estado entre modelos: base para estudiar la alineación de espacios representacionales entre modelos de distinto tamaño de la misma familia.

## Benchmarks y rendimiento

Resultados publicados en la model card (NF4, `thinking=False`; cada fila son cuatro prompts simples):

| Skill | Checkpoint liberado | Calibrated parent | Native 9B | Question-only 9B |
|---|---:|---:|---:|---:|
| Coding | 4/4 | 4/4 | 4/4 | 0/4 |
| Reasoning | 4/4 | 4/4 | 4/4 | 0/4 |
| Document questions | 3/4 | 3/4 | 4/4 | 0/4 |
| Instruction following | 3/4 | 3/4 | 4/4 | 1/4 |
| **Total cuatro categorías** | **14/16** | **14/16** | **16/16** | **1/16** |

En una pantalla separada de recall de un hecho, el checkpoint liberado, el padre y el 9B nativo respondieron 12/12; el 9B solo con la pregunta respondió 6/12. En una pantalla de coding más difícil con contexto parcial se registraron cero éxitos en las primeras 15 comparaciones de cada brazo. La evaluación completa held-out prevista se recortó, por lo que la capacidad general y la mejora sobre el padre no están verificadas. Las pruebas de humo del paquete se ejecutaron en una NVIDIA L40S con BF16, NF4 y GGUF.

## Requisitos de hardware

- VRAM del puente: el repositorio ocupa 0,2 GB; el consumo dominante es el de los modelos base Qwen3.5-4B y Qwen3.5-9B, cuyos requisitos no se detallan en la información disponible.
- Backends soportados: bf16, nf4 y gguf (este último requiere librería nativa de LatentPort y archivos de modelo cualificados).
- GPU de referencia en las pruebas: NVIDIA L40S.
- Entorno: Python 3.11 o superior, PyTorch con CUDA y las dependencias del backend elegido.
- Latencia y throughput: no disponibles; la model card no publica mediciones de rendimiento del puente.
- Despliegue: mediante la librería `latentport` (API de sesión y API compuesta); no se documenta integración con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Aspecto | LPBridge-Qwen3.5-4b-Qwen3.5-9b | Qwen/Qwen3.5-4B (origen) | Qwen/Qwen3.5-9B (destino) |
|---|---|---|---|
| Tipo | Puente de estado | LLM | LLM |
| Parámetros | 22.925.376 (puente) | no disponible en esta ficha | no disponible en esta ficha |
| Contexto | heredado de los base | no disponible | no disponible |
| Función | Traducir estado entre ambos | Capturar prefijo | Continuar generación |
| Licencia | Apache-2.0 | licencia upstream | licencia upstream |
| Disponibilidad | Hugging Face (38 descargas) | Hugging Face | Hugging Face |

No se conocen en la información disponible otros puentes de estado comparables de la misma categoría.

## Limitaciones y advertencias

- Es una transformación de estado direccional (4B hacia 9B), no un modelo de lenguaje autónomo ni un puente inverso.
- La compatibilidad está fijada a un par concreto de modelos y revisiones; no funciona con otras variantes.
- No se admiten para traducción estados residentes del origen compactados ni de sufijo acotado.
- Requiere `thinking=False`; el uso con modo de razonamiento no está soportado.
- Los resultados de paneles pequeños de tareas no establecen capacidad general; la evaluación held-out más amplia se recortó y la mejora sobre el padre no está verificada.
- Las pruebas de humo de runtime no cualifican la calidad de las respuestas entre backends.
- Los modelos base y las dependencias de runtime conservan sus licencias upstream, que deben revisarse por separado para uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- [Hugging Face: latentport/LPBridge-Qwen3.5-4b-Qwen3.5-9b](https://huggingface.co/latentport/LPBridge-Qwen3.5-4b-Qwen3.5-9b)
- [GitHub de LatentPort](https://github.com/LatentPort/latentport)
- [PyPI: latentport](https://pypi.org/project/latentport/)
- [Guía de instalación](https://github.com/LatentPort/latentport/blob/main/docs/installation.md)
- [Documentación de la API](https://github.com/LatentPort/latentport/blob/main/docs/api.md)
- [Perfil del autor: Simon P. Villani](https://au.linkedin.com/in/simon-villani)
- Modelo base origen: [Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- Modelo base destino: [Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
