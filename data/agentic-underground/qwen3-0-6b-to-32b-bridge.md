# agentic-underground/qwen3-0.6b-to-32b-bridge

## Resumen

El repositorio `agentic-underground/qwen3-0.6b-to-32b-bridge` no contiene un modelo de lenguaje en sentido estricto, sino un puente de memoria KV (KV bridge) entrenado para transferir el estado interno de Qwen3-0.6B al espacio de claves y valores que habria construido Qwen3-32B. Lo desarrolla el colectivo agentic-underground aplicando el metodo LatentPort de Simon Villani (arXiv:2609.25053), y se distribuye como un unico fichero safetensors de 546 MB con tensores de proyeccion y una correccion aprendida, sin pesos de ninguno de los dos modelos base.

El objetivo es reducir el coste de prefill en el modelo grande: el 0.6B lee el prompt y el puente traduce su estado residual a la memoria KV del 32B, de modo que este ultimo genera la respuesta leyendo un unico token del prompt. Segun la model card, esto produce una mejora de tiempo hasta el primer token de 4,21x con prompts de ~256 tokens y 7,17x con ~1024 tokens, medido sobre dos RTX 3090 con el 32B cuantizado a Q4K.

Es relevante ahora porque propone una via practica para abaratar la inferencia de modelos grandes en escenarios de contexto largo, aunque con una advertencia explicita: el puente no alcanza el umbral de calidad de sus autores (6 de 7 preguntas retenidas frente a 7 de 7 del 32B leyendo el prompt) y no transporta de forma fiable las instrucciones del system prompt, por lo que no debe usarse como barrera de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente KV sobre transformers Qwen3 (no es un modelo generativo; proyecta el residual stream del 0.6B a las claves/valores del 32B) |
| Parametros totales | no disponible (el fichero pesa 546 MB; no contiene pesos de los modelos base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de Qwen3-32B; los experimentos llegan a ~1024 tokens y fallan por memoria a ~2048 en su runtime) |
| Tipos de cuantizacion | El puente se distribuye en f16 (mapas `k.<l>`, `v.<l>`) y f32 (correcciones `ck.<l>`, `cv.<l>`); el destino debe cargarse en Q4K segun `PRATTLE_TARGET_DTYPE=q4k` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sin `__metadata__`), leido por `prattle_core::bridge` en Rust; no es un modelo `transformers` |

## Arquitectura y entrenamiento

El puente se compone de tres tipos de tensores por capa destino: mapas lineales `k.<l>` y `v.<l>` en f16 de forma `2049 x 1024`, que proyectan el residual stream del Qwen3-0.6B (anchura oculta 1024) a las claves y valores del Qwen3-32B (anchura oculta 5120); correcciones aprendidas `ck.<l>` y `cv.<l>` en f32 de forma `128 x 128`, una matriz por anchura de cabeza; y un tensor `layer_of` que indica que capa del 0.6B alimenta cada una de las 64 capas del 32B. Ambos modelos base comparten 8 cabezas KV de 128 dimensiones, lo que hace compatible el espacio de atencion pese a la diferencia de profundidad (28 capas frente a 64).

El ajuste sigue el metodo LatentPort (arXiv:2609.25053v1) con herramientas propias de agentic-underground no publicadas. Los prompts usan la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think desactivadas). La evaluacion se hace con la metrica NCR (native-closure ratio) del paper, una ratio de perdida teacher-forced sobre la respuesta nativa del 32B, no una tasa de coincidencia de tokens. Los mapas solos alcanzan NCR 0,794 y con la correccion aprendida del paper suben a 0,866; usar la memoria de una pregunta incorrecta cae a 0,197.

## Capacidades

- Generacion de texto y respuesta a preguntas delegando en Qwen3-32B: el puente no genera por si mismo, sino que habilita al 32B a responder sin leer el prompt completo.
- Transferencia de estado KV entre modelos de distinto tamano y profundidad (factor 54x en parametros, 28 frente a 64 capas).
- Reduccion del coste de prefill: el 32B solo procesa un token del prompt en modo puenteado.
- Compatibilidad con el template de chat de Qwen3 con razonamiento desactivado.
- No soporta tool calling ni function calling de forma nativa como puente; cualquier capacidad de ese tipo depende del 32B subyacente y de que lea el prompt directamente.
- No soporta vision, audio ni modo thinking en el flujo puenteado.
- Multilingue: no disponible (heredado del 32B, no documentado para el puente).

## Casos de uso

- Aceleracion de prefill en contextos largos: con prompts de ~1024 tokens el tiempo hasta el primer token se reduce 7,17x frente a que el 32B lea el prompt, util en pipelines donde la latencia de arranque domina el coste.
- Prototipado de arquitecturas de inferencia distribuida: permite separar el modelo lector (0.6B en una GPU) del modelo respondedor (32B en otra), como en la configuracion de dos RTX 3090 descrita.
- Investigacion sobre transferencia de estado latente: sirve como reproduccion practica del metodo LatentPort para estudiar hasta que punto el estado de un modelo pequeno aproxima el de uno grande.
- Evaluacion de tecnicas de compresion de contexto: util para medir la degradacion de calidad al sustituir la lectura completa del prompt por memoria transferida (NCR 0,866 frente a 1,0 nativo).
- Despliegues con restricciones de VRAM en el nodo lector: el 0.6B en bf16 ocupa poco y libera al nodo del 32B de procesar la historia completa.
- Experimentos de latencia en serving: integrable en el runtime Rust `prattle_not` para comparar throughput puenteado frente a nativo con la misma cuantizacion Q4K.

## Benchmarks y rendimiento

| Metrica | Puenteado | 32B nativo | 0.6B solo | Memoria de pregunta incorrecta |
|---|---|---|---|---|
| NCR (mapas solos) | 0,794 | 1,0 (referencia) | — | — |
| NCR (con correccion aprendida) | 0,866 | 1,0 (referencia) | — | 0,197 |
| Respuestas correctas de 7 retenidas | 6 | 7 | 7 | — |
| Perdida por token sobre respuesta nativa | 0,410 | 0,188 | — | 1,518 |
| Perdida leyendo nada | 1,844 | — | — | — |

| Prompt | Aceleracion en tiempo hasta primer token (puenteado vs 32B nativo) | Techo en la misma ejecucion |
|---|---|---|
| ~256 tokens | 4,21x (IC 95%: 4,19-4,23) | 11,60x |
| ~1024 tokens | 7,17x (IC 95%: 7,11-7,24) | 14,33x |

Medido sobre dos RTX 3090 (0.6B en bf16 en una, 32B en Q4K en la otra), prompts sinteticos, 8 prompts x 3 repeticiones en orden rotado, un token de puente y contadores verificados en cada ejecucion. A ~2048 tokens el 32B nativo agota la memoria en ese runtime y no hay cifra.

## Requisitos de hardware

- VRAM: el puente ocupa 546 MB; requiere ademas cargar Qwen3-0.6B en bf16 y Qwen3-32B cuantizado a Q4K, que es la configuracion validada.
- GPU recomendadas: dos RTX 3090 (configuracion medida); cabe esperar funcionamiento en A100, H100 o RTX 4090 con suficiente VRAM para el 32B en Q4K.
- Cabe en GPU consumer: si, con el 32B en Q4K en una GPU de 24 GB y el 0.6B en otra, o ambos en una sola GPU de gran capacidad.
- Despliegue: exclusivamente mediante el runtime Rust `prattle_not` (`prattle_core::bridge`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo `transformers`.
- Latencia: tiempo hasta el primer token 4,21x-7,17x menor que el 32B nativo segun longitud del prompt; throughput de generacion no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-to-32b-bridge | no disponible (546 MB) | no disponible | Puente KV sobre Qwen3 | Apache-2.0 | Hugging Face, runtime propio |
| Qwen3-32B | 32B | no disponible en esta ficha | LLM denso nativo | Apache-2.0 | Hugging Face |
| Qwen3-0.6B | 0,6B | no disponible en esta ficha | LLM denso nativo | Apache-2.0 | Hugging Face |
| LatentPort (metodo) | no aplica | no aplica | Metodo de transferencia de estado | Apache-2.0 | Paper y repositorio |

No se dispone de comparativas con otros puentes KV publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No alcanza el umbral de calidad de los autores: 6 de 7 preguntas retenidas correctas frente a 7 de 7 del 32B nativo; el fallo documentado es no nombrar el dioxido de carbono al preguntar que respiran las plantas.
- El puente no transporta de forma fiable las instrucciones del system prompt: en seis pares medidos, las reglas del system prompt se incumplen mas a menudo puenteado que nativo. No debe usarse como barrera de seguridad.
- Requiere que el 32B se cargue con las capas lineales en Q4K; otra cuantizacion invalida el ajuste.
- Depende de un runtime propietario no publicado (`prattle_not`) y de herramientas de ajuste no publicadas.
- El 32B nativo agota la memoria a ~2048 tokens en el runtime de referencia, lo que limita la evaluacion en contextos largos.
- Riesgo de alucinacion heredado del 32B y potencialmente agravado por la perdida de informacion en la transferencia (perdida por token 0,410 frente a 0,188 nativo).
- Idiomas soportados no documentados; sesgos no documentados.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias de calidad y la advertencia de seguridad desaconsejan produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-underground/qwen3-0.6b-to-32b-bridge
- Paper LatentPort: https://huggingface.co/papers/2609.25053
- Sitio de LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Reproduccion prattle_not: https://github.com/agentic-underground/prattle_not
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
