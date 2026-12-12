# agentic-underground/qwen3-0.6b-to-8b-bridge

## Resumen

Qwen3-0.6B → Qwen3-8B bridge es un artefacto de pesos, no un modelo de lenguaje completo, publicado por el colectivo agentic-underground bajo licencia Apache-2.0. Implementa el método LatentPort de Simon Villani (arXiv:2609.25053) para transferir el estado interno de un modelo pequeño (Qwen3-0.6B) al espacio de memoria clave/valor que habría construido un modelo grande (Qwen3-8B), de forma que el 8B responde a partir de esa memoria sin leer el prompt completo. El resultado es un puente KV ajustado que cierra el 80,3 % de la brecha de pérdida entre "no leer nada" y "leerlo todo" (ratio de cierre nativo, NCR), con una latencia de primer token hasta 2,82 veces menor que la del 8B leyendo el prompt.

El interés práctico está en la reducción del coste de prefill: un modelo de 0,6B procesa la entrada unas seis veces más rápido que uno de 8B, y el puente reutiliza ese trabajo para que el modelo grande arranque casi de inmediato. No obstante, el propio autor advierte que el modelo puenteado no lee el prompt ni el system prompt, por lo que las instrucciones de sistema no funcionan como barrera de seguridad. El repositorio ocupa 0,3 GB y contiene únicamente tensores del puente (mapas de claves/valores y correcciones aprendidas), sin pesos de ninguno de los dos Qwen3.

Se trata de un artefacto experimental de investigación, con cero descargas y cero likes en el momento de la consulta, pensado para reproducir el paper con el tooling en Rust del autor (`prattle_not`), no para despliegue estándar en `transformers`, vLLM o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Puente KV (mapa del residual stream del 0.6B a claves/valores del 8B) sobre transformers Qwen3 densos |
| Parámetros totales | No disponible (el puente no contiene pesos de modelo; los modelos base son de 0,6B y 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de los modelos base Qwen3) |
| Tipos de cuantización | No disponible (los tensores del puente están en f16 y f32; los modelos base admiten las cuantizaciones de Qwen3) |
| Idiomas soportados | No disponible (heredados de Qwen3) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3-0.6b-to-8b.safetensors`, 307 MB, sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente no es un transformer: es un conjunto de tensores que mapea el estado residual del Qwen3-0.6B (28 capas, hidden 1024, 8 cabezas KV × 128) al espacio de claves y valores del Qwen3-8B (36 capas, hidden 4096, 8 cabezas KV × 128). Para cada capa destino contiene `k.<l>` y `v.<l>` en f16 de forma `2049 × 1024` (la proyección del residual del 0.6B a claves/valores del 8B), `ck.<l>` y `cv.<l>` en f32 de forma `128 × 128` (la corrección aprendida plegada a una matriz por anchura de cabeza), además de `layer_of` (qué capa del 0.6B alimenta cada capa del 8B) y `meta` (constantes de forma). El ajuste sigue el método LatentPort de Simon Villani con tooling propio de agentic-underground no publicado; los modelos base se fijan a los commits `c1899de` (0.6B) y `b968826` (8B), ambos Apache-2.0. Los prompts usan la plantilla de chat de Qwen3 con thinking desactivado.

El handoff es de un solo token: el 0.6B lee el prompt, el puente traduce su estado a la memoria KV del 8B y el 8B genera la respuesta leyendo únicamente un token del prompt. La corrección aprendida del paper es la que aporta prácticamente todo el rendimiento: sin ella el NCR cae a 0,092 (equivalente a usar la memoria de una pregunta equivocada).

## Capacidades

- Generación de texto y razonamiento heredados del Qwen3-8B, condicionados a la memoria transferida por el puente.
- Reducción del tiempo hasta el primer token en el modelo grande (hasta 2,82× en una RTX 3090 con ambos modelos).
- Ejecución en Rust mediante `prattle_core::bridge` del repositorio `prattle_not`.
- Compatibilidad con la plantilla de chat de Qwen3 con thinking desactivado.
- No soporta tool calling ni function calling de forma fiable cuando está puenteado (el modelo no lee el prompt).
- No soporta agentes multi-paso ni modo thinking de forma segura en configuración puenteada.
- Capacidades multilingües: no disponibles como dato específico del puente; dependen de Qwen3.
- No es un modelo `transformers` y no se carga con `AutoModelForCausalLM`.

## Casos de uso

- Investigación sobre transferencia de estado latente entre modelos: reproducir los experimentos del paper LatentPort con el comando `just speedup` del repositorio, verificando contadores de tokens leídos por el 8B.
- Aceleración de prefill en pipelines de inferencia con dos modelos acoplados: usar el 0.6B como lector rápido y el 8B como generador, midiendo la ganancia de TTFT en una o dos GPUs.
- Evaluación de seguridad de puentes KV: el propio autor mide que las reglas del system prompt se rompen más a menudo en modo puenteado, lo que convierte este artefacto en banco de pruebas para políticas externas al modelo.
- Estudio de la fidelidad de la memoria transferida: comparar la pérdida del 8B sobre su propia respuesta en modo nativo (0,089), puenteado (0,451) y sin lectura (1,923) para caracterizar cuánta información retiene el 0.6B.
- Prototipado de arquitecturas "small-reads, large-writes" en entornos con VRAM limitada: el 0.6B y el 8B en bf16 caben en una sola RTX 3090 según las mediciones del autor.
- Docencia y divulgación sobre mecanismos de atención y caché KV: el archivo permite inspeccionar directamente las matrices `k.<l>`, `v.<l>`, `ck.<l>` y `cv.<l>` y el mapa `layer_of` entre 28 y 36 capas.
- No recomendado para atención al cliente, generación de código en producción ni agentes autónomos, dado que el modelo puenteado no lee el prompt ni respeta instrucciones de sistema.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| NCR con corrección aprendida (held-out) | 0,803 |
| NCR desde un donante incorrecto (control) | 0,092 |
| Respuestas correctas (de 7) | 7 (igual que el 8B solo) |
| Pérdida del 8B sobre su propia respuesta, leyendo todo | 0,089 |
| Pérdida del 8B sobre su propia respuesta, puenteado | 0,451 |
| Pérdida del 8B sobre su propia respuesta, sin leer nada | 1,923 |
| Pérdida del 8B sobre su propia respuesta, memoria de pregunta incorrecta | 1,755 |
| Aceleración de TTFT, una RTX 3090 (ambos modelos) | 2,82× (IC 95 %: 2,82–2,83) |
| Aceleración de TTFT, dos RTX 3090 (un modelo por GPU) | 2,51× (IC 95 %: 2,49–2,53) |
| Techo teórico en la misma ejecución (8B solo ÷ 0.6B solo) | 6,03× (una GPU) / 5,80× (dos GPU) |

Mediciones con ambos modelos en bf16, prompts sintéticos de unas 256 tokens, 8 prompts × 3 repeticiones en orden rotado y un token de puente, con verificación de contadores en cada ejecución. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra del puente (307 MB); los modelos base Qwen3-0.6B y Qwen3-8B en bf16 deben residir en memoria según la configuración.
- GPU recomendadas: RTX 3090 (medido por el autor en configuraciones de una y dos tarjetas); A100 y H100 no han sido probadas en la información disponible.
- Cabe en GPU de consumo: sí, según las mediciones del autor con ambos modelos en bf16 en una RTX 3090.
- Opciones de despliegue: exclusivamente `prattle_core::bridge` del repositorio `prattle_not` en Rust; no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: TTFT 2,82× menor en una RTX 3090 y 2,51× en dos RTX 3090 frente al 8B leyendo el prompt; throughput de generación no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B → Qwen3-8B bridge | Puente de 307 MB sobre 0,6B + 8B | No disponible | NCR 0,803; TTFT 2,82× menor | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-8B (base, sin puente) | 8B | No disponible en la información | Pérdida nativa 0,089 leyendo todo | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (base, sin puente) | 0,6B | No disponible en la información | Lector rápido, sin respuesta de calidad 8B | Apache-2.0 | Hugging Face |

No se dispone de datos de otros puentes KV comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo puenteado no lee el prompt ni el system prompt; el puente no transporta de forma fiable las instrucciones de sistema. En seis pares medidos por el autor, una regla fijada en el system prompt se incumple más a menudo en modo puenteado que cuando el 8B lee el prompt directamente.
- No debe usarse el system prompt como barrera de seguridad en modo puenteado: hay que hacer que el modelo grande lea el system prompt o aplicar la política fuera del modelo.
- El 0.6B retiene la mayor parte del prompt, pero no todo: la pérdida del 8B puenteado (0,451) es cinco veces mayor que leyendo todo (0,089).
- El puente no contiene pesos de Qwen3; hay que descargar los modelos base por separado desde Qwen.
- No es un modelo `transformers` ni se integra en ecosistemas estándar de inferencia; requiere el tooling en Rust `prattle_not`, cuyo código de ajuste no está publicado.
- Sesgos conocidos: no disponibles como dato específico; heredados de Qwen3 en la medida en que la memoria transferida los preserve.
- Riesgo de alucinación: no cuantificado en la información disponible; la pérdida de información en el puente es un factor plausible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la falta de validación en producción y la advertencia de seguridad del autor desaconsejan ese uso.
- Repositorio con cero descargas y cero likes; sin validación comunitaria independiente.
- Idiomas soportados y longitud de contexto no documentados para el puente.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-underground/qwen3-0.6b-to-8b-bridge
- Paper LatentPort: https://huggingface.co/papers/2609.25053 (arXiv:2609.25053)
- Sitio de LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Reproducción prattle_not: https://github.com/agentic-underground/prattle_not
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
