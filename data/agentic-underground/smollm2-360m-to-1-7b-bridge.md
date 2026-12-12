# agentic-underground/smollm2-360m-to-1.7b-bridge

## Resumen

El modelo `smollm2-360m-to-1.7b-bridge` es un puente KV (*KV bridge*) entrenado por agentic-underground que conecta SmolLM2-360M-Instruct con SmolLM2-1.7B-Instruct. No es un modelo generativo al uso: es un conjunto de tensores que traduce el estado interno (residual stream) del modelo pequeño al espacio de claves y valores que el modelo grande habría construido al leer el prompt. El resultado es que el 1.7B responde a partir de esa memoria transferida leyendo un único token del prompt, en lugar de procesar la secuencia completa.

La técnica aplicada es LatentPort, método de Simon Villani descrito en el artículo arXiv:2609.25053, que aquí se reproduce sobre una brecha de tamaño de cinco veces (360M frente a 1.7B). El puente incorpora una corrección aprendida que permite que un solo token de puente transporte la respuesta del modelo grande. Según la model card, cierra el 84,5 % de la brecha de pérdida entre el 1.7B leyendo nada y leyéndolo todo (NCR), frente al 61,1 % que consiguen los mapas sin corrección.

Su relevancia es doble: por un lado demuestra que la transferencia de estado latente entre modelos de distinto tamaño y forma es viable en la práctica; por otro, mide una ganancia de latencia concreta (tiempo hasta el primer token 1,67 veces menor) que crece con la longitud del prompt. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y el propio autor advierte de que el puente no transporta de forma fiable las instrucciones de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente KV sobre transformers (SmolLM2-360M-Instruct como donante, SmolLM2-1.7B-Instruct como receptor); no es un modelo transformers |
| Parametros totales | No disponible (el fichero pesa 378 MB; no contiene pesos de ninguno de los dos SmolLM2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del contexto nativo de SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | No disponible (tensores en f16 y f32 dentro del safetensors) |
| Idiomas soportados | No disponible (heredados de los modelos base SmolLM2) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`smollm2-360m-to-1.7b.safetensors`, 378 MB, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente se compone de tensores por capa de destino: `k.<l>` y `v.<l>` en f16 con forma `1921 × 2048`, que mapean el residual stream del 360M a las claves y valores del 1.7B; `ck.<l>` y `cv.<l>` en f32 con forma `64 × 64`, que contienen la corrección aprendida plegada en una matriz por anchura de cabeza; además de `layer_of`, que indica qué capa del 360M alimenta cada capa del 1.7B, y `meta`, con las constantes de forma que necesita el lector. Los dos modelos base tienen formas distintas (32 capas con 5 cabezas KV frente a 24 capas con 32 cabezas KV, ambas de anchura 64), por lo que los mapas leen el residual stream del 360M en lugar de sus propias claves y valores.

El entrenamiento se realizó con el método de puente de LatentPort (Simon Villani) y herramientas propias de agentic-underground que no se han publicado. La corrección aprendida es la pieza que permite que un único token de puente transporte la respuesta del 1.7B: sin ella, el puente acierta 6 de 7 preguntas retenidas (igual que el 360M solo), y con ella acierta 7 de 7 (igual que el 1.7B leyendo todo). El control con donante erróneo (el mismo puente alimentado con la memoria de otra pregunta) obtiene un NCR de −0,266, lo que confirma que la transferencia es específica del contenido. El fichero se lee mediante `prattle_core::bridge`, implementado en Rust dentro del repositorio prattle_not.

## Capacidades

- Transferencia de estado latente entre modelos de distinto tamaño y forma (360M a 1.7B, factor 5).
- Generación de respuestas por parte del 1.7B a partir de la memoria KV transferida, leyendo un solo token del prompt.
- Reducción del tiempo hasta el primer token en prompts largos, con ganancia creciente según aumenta la longitud de entrada.
- Corrección aprendida que preserva la calidad de respuesta del modelo receptor en el conjunto de evaluación retenido.
- Control de donante erróneo integrado en la metodología de evaluación (NCR negativo cuando la memoria no corresponde).
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependerían de los modelos SmolLM2 subyacentes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia con prompts largos y baja latencia: el 360M procesa la entrada y el puente entrega la memoria al 1.7B, que solo lee un token; útil en aplicaciones interactivas donde el tiempo hasta el primer token es crítico y el prompt supera varios cientos de tokens.
- Reproducción de investigación sobre transferencia de estado latente: el repositorio prattle_not incluye el comando `just speedup` para repetir la medición de latencia en una GPU local, lo que facilita validar el método de LatentPort en un par de modelos pequeños.
- Evaluación comparativa de técnicas de compresión de contexto: el NCR (0,845 con corrección) sirve como referencia para medir otras propuestas de condensación de memoria KV.
- Despliegue en servidor con una sola GPU: la model card reporta mediciones en una RTX 3090 con ambos modelos en la misma tarjeta, lo que permite montar un prototipo sin infraestructura multi-GPU.
- Docencia y divulgación: el par de modelos pequeños y el puente de 378 MB hacen asequible explicar y experimentar con mecanismos de atención y caché KV en entornos con recursos limitados.
- Investigación sobre seguridad de instrucciones de sistema: la advertencia del autor sobre la rotura de reglas de sistema en modo puenteado abre una línea de estudio sobre guardrails en arquitecturas desacopladas.

## Benchmarks y rendimiento

| Metrica | Mapas solos | Mapas + correccion aprendida |
|---|---|---|
| NCR (cierre de la brecha de perdida) | 0,611 | 0,845 |
| NCR con donante erroneo (control) | −0,352 | −0,266 |
| Aciertos de 7, un token de puente | 6 (igual que el 360M solo) | 7 (igual que el 1.7B leyendo todo) |

| Metrica de latencia | Valor |
|---|---|
| Tiempo hasta el primer token, 1.7B puenteado frente a 1.7B leyendo el prompt | 1,67× (intervalo 1,66–1,69) |
| Techo en la misma ejecucion (1.7B solo ÷ 360M solo) | 2,59× |
| Condiciones | RTX 3090, prompts sinteticos de ~256 tokens, 8 prompts × 3 repeticiones, un token de puente |

El NCR se define como `(ℓ_empty − ℓ_bridged) / (ℓ_empty − ℓ_native)`, donde cada ℓ es la pérdida del 1.7B sobre su propia respuesta nativa, evaluada con teacher forcing. La ganancia de latencia crece con la longitud del prompt: en el par 4B → 27B de LatentPort se reporta 1,36× a 128 tokens y 3,39× a unos 16K tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; requiere cargar SmolLM2-360M-Instruct y SmolLM2-1.7B-Instruct además del puente de 378 MB.
- GPU recomendadas: RTX 3090 es la tarjeta usada en las mediciones publicadas; tarjetas con al menos esa VRAM (A100, H100, RTX 4090) son opciones razonables, aunque no se documentan cifras para ellas.
- Cabe en GPU de consumo: sí, según la ejecución de referencia en una RTX 3090 con ambos modelos en la misma tarjeta.
- Opciones de despliegue: `prattle_core::bridge` del repositorio prattle_not (Rust); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo transformers.
- Latencia y throughput: tiempo hasta el primer token 1,67× menor que el 1.7B leyendo el prompt completo en prompts de ~256 tokens; el throughput no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-360m-to-1.7b-bridge | No disponible (378 MB de tensores) | No disponible | Puente KV entre dos SmolLM2 | Apache-2.0 | Hugging Face |
| prattle_not / smollm2-135m-to-360m-bridge | No disponible | No disponible | Puente KV entre SmolLM2-135M y 360M, ejecutable en navegador | Apache-2.0 | Hugging Face |
| LatentPort 4B → 27B (referencia del paper) | No disponible | No disponible | Puente KV a mayor escala | Apache-2.0 (LatentPort) | Repositorio LatentPort |

No se dispone de datos de benchmarks comparables con modelos generativos convencionales, ya que el puente no es un modelo de lenguaje autónomo.

## Limitaciones y advertencias

- El modelo receptor no lee el prompt ni el system prompt cuando opera en modo puenteado, y el puente no transporta de forma fiable las instrucciones de sistema: en seis pares medidos, una regla fijada en el system prompt se incumple más a menudo puenteada que cuando el 1.7B lee el prompt.
- No debe usarse el system prompt como mecanismo de seguridad en modo puenteado; hay que hacer que el modelo grande lea el system prompt directamente o aplicar la política fuera del modelo.
- El puente no es un modelo transformers y no contiene pesos de SmolLM2: requiere descargar ambos modelos base por separado desde HuggingFaceTB.
- Las herramientas de entrenamiento de agentic-underground no están publicadas, lo que limita la reproducibilidad del ajuste (aunque sí se documenta la medición).
- Los resultados de latencia se obtuvieron con prompts sintéticos de ~256 tokens, que según el autor son el caso difícil; no se documentan cifras para otras longitudes en este par concreto.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación externa por parte de la comunidad.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada, aunque serían heredados de los modelos SmolLM2 subyacentes.
- Licencia Apache-2.0: permite uso comercial, pero obliga a mantener la atribución a LatentPort (Simon Villani) y a SmolLM2 (Hugging Face).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentic-underground/smollm2-360m-to-1.7b-bridge
- Modelo hermano 135M → 360M: https://huggingface.co/agentic-underground/smollm2-135m-to-360m-bridge
- Articulo LatentPort (arXiv:2609.25053): https://huggingface.co/papers/2609.25053
- Sitio de LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Repositorio prattle_not: https://github.com/agentic-underground/prattle_not
- Guia de reproduccion: https://github.com/agentic-underground/prattle_not/blob/main/documents/REPRODUCTION.md
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
