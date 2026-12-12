# agentic-underground/qwen3.5-4b-to-9b-bridge

## Resumen

El qwen3.5-4b-to-9b-bridge es un artefacto de tipo KV bridge desarrollado por agentic-underground que permite que Qwen3.5-4B-Base procese un prompt y transfiera su estado interno latente a Qwen3.5-9B-Base, de modo que el modelo mayor genere la respuesta a partir de esa memoria sin leer el prompt completo. No se trata de un modelo de lenguaje independiente, sino de un fichero de pesos de 172 MB que contiene las matrices de proyeccion necesarias para traducir el estado residual del 4B a las claves y valores del 9B en las capas de atencion completa.

El trabajo reproduce, en Rust y con herramientas propias no publicadas, el metodo de bridge descrito por Simon Villani en LatentPort (arXiv:2609.25053). La arquitectura subyacente es la familia Qwen3.5, que intercala capas de atencion lineal (Gated DeltaNet) con capas de atencion completa; el bridge trata de forma diferenciada ambos tipos de memoria, mapeando solo las 8 capas de atencion completa y copiando sin transformacion el estado recurrente de las 24 capas Gated DeltaNet, cuya geometria es identica entre el 4B y el 9B.

Su relevancia es fundamentalmente metodologica: demuestra que es posible transferir estado latente entre modelos de distinto tamano de la misma familia con alta fidelidad (NCR de 0.989), aunque la ganancia de velocidad es modesta (1.15-1.16x en tiempo hasta el primer token) y el propio paper no reclama speed-up para este par. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KV bridge sobre Qwen3.5 (transformer hibrido: 8 capas de atencion completa + 24 capas Gated DeltaNet) |
| Parametros totales | no disponible (el fichero de bridge pesa 172 MB; los modelos base son 4B y 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los tensores del bridge son f16 y f32; los modelos base se usan en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fichero qwen3.5-4b-to-9b.safetensors, sin metadatos) |

## Arquitectura y entrenamiento

El bridge se apoya en dos modelos base de la familia Qwen3.5: Qwen3.5-4B-Base (commit 1001bb4d) y Qwen3.5-9B-Base (commit 68c46c4b), ambos Apache-2.0, con 32 capas y 4 cabezas KV de anchura 256. La anchura oculta es de 2560 en el 4B y 4096 en el 9B. Qwen3.5 intercala tres capas de atencion lineal Gated DeltaNet por cada capa de atencion completa. El bridge distingue ambos tipos de memoria: para las 8 capas de atencion completa (3, 7, 11, ..., 31) aprende un mapeo desde el flujo residual del 4B a las claves y valores del 9B; para las 24 capas Gated DeltaNet, cuya geometria (ventana de convolucion y 32 cabezas de valor de 128 x 128) es identica en ambos modelos, copia el estado recurrente del 4B sin transformacion, por lo que el fichero no contiene mapas para esas capas.

El fichero contiene los tensores `k.<l>` y `v.<l>` (f16, 5121 x 1024) por capa de atencion completa, las correcciones aprendidas `ck.<l>` y `cv.<l>` (f32, 256 x 256) plegadas a una matriz por anchura de cabeza, el tensor `layer_of` que indica que capa del 4B alimenta cada capa del 9B, y `meta` con las constantes de forma. El ajuste se realizo con el metodo de LatentPort y herramientas propias no publicadas. El bridge se lee mediante `prattle_core::bridge` del repositorio prattle_not, escrito en Rust; no es un modelo de transformers y no contiene pesos de ninguno de los dos Qwen3.5.

## Capacidades

- Transferencia de estado latente entre Qwen3.5-4B-Base y Qwen3.5-9B-Base con fidelidad medida mediante el native-closure ratio (NCR) del paper.
- Generacion de respuestas por parte del 9B a partir de la memoria construida por el 4B, leyendo un solo token del prompt.
- Manejo diferenciado de memoria de atencion completa (mapeada) y memoria recurrente Gated DeltaNet (copiada sin cambios).
- Aplicacion de una correccion aprendida que eleva el NCR de 0.974 (solo mapas) a 0.989.
- No soporta tool calling, function calling, agentes ni capacidades multilingues propias: es un artefacto de transferencia de estado, no un modelo generativo autonomo.
- Los modelos base son base models, no instruction-tuned, por lo que no incorporan modo thinking ni alineacion conversacional.

## Casos de uso

- Investigacion sobre transferencia de estado latente entre modelos: el bridge sirve como reproduccion independiente del metodo de LatentPort para validar el NCR y la correccion aprendida en un par concreto de modelos.
- Experimentos de decodificacion especulativa a nivel de estado: permite estudiar si un modelo pequeno puede precomputar memoria para uno grande y reducir el tiempo hasta el primer token en prompts largos.
- Benchmarking de infraestructura de inferencia: con el comando de prattle_not se puede medir el speed-up en dos GPUs (por ejemplo, dos RTX 3090) y comparar con el techo teorico del par.
- Analisis de seguridad de bridges: el aviso del autor sobre la rotura de reglas de system prompt en modelos bridged lo convierte en un caso de estudio para evaluar guardrails externos al modelo.
- Estudio de arquitecturas hibridas: permite analizar como se comporta la copia directa de estado recurrente Gated DeltaNet frente al mapeo aprendido de capas de atencion completa.
- Docencia y formacion tecnica: ilustra de forma concreta la diferencia entre memoria KV y estado recurrente en modelos hibridos, con tensores y dimensiones verificables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NCR con solo los mapas | 0.974 |
| NCR con mapas + correccion aprendida | 0.989 |
| NCR con donante incorrecto (control) | 0.308 |
| Perdida del 9B leyendo todo el prompt | 0.268 |
| Perdida del 9B bridged con correccion | 0.286 |
| Perdida del 9B sin leer nada | 1.840 |
| Respuestas correctas de 7 (bridged) | 7 (igual que cada modelo por separado) |
| Speed-up en tiempo hasta primer token, ~256 tokens | 1.16x (1.16-1.16) |
| Speed-up en tiempo hasta primer token, ~2048 tokens | 1.15x (1.14-1.15) |
| Techo del par (9B solo / 4B solo), ~256 tokens | 1.38x |
| Techo del par (9B solo / 4B solo), ~2048 tokens | 1.26x |

Medido en dos RTX 3090 (4B en una, 9B en otra), ambos en bf16, prompts sinteticos, 8 prompts x 3 repeticiones en orden rotado, un token de bridge.

## Requisitos de hardware

- VRAM: el bridge en si ocupa 172 MB; los modelos base requieren la VRAM habitual de un 4B y un 9B en bf16 (aproximadamente 8 GB y 18 GB respectivamente, estimacion orientativa no publicada en la model card).
- GPU recomendadas segun la medicion del autor: dos RTX 3090, una por modelo, en bf16.
- Cabe en GPU consumer: si, con dos tarjetas de 24 GB o una configuracion equivalente que aloje ambos modelos.
- Opciones de despliegue: el bridge se lee exclusivamente mediante `prattle_core::bridge` del repositorio prattle_not (Rust). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de transformers.
- Latencia: el primer token tarda aproximadamente 52 ms en el nucleo Gated DeltaNet en ambas tarjetas, lo que limita el techo de speed-up a 1.38x.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-to-9b-bridge | no disponible (bridge de 172 MB) | no disponible | Transferencia de estado latente 4B a 9B | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Modelo base de lenguaje | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | Modelo base de lenguaje | apache-2.0 | Hugging Face |
| Bridge de LatentPort (paper) | no disponible | no disponible | Metodo original de bridge para el mismo par | no disponible | Paper arXiv:2609.25053 |

No se dispone de otros bridges publicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo bridged no lee el prompt ni el system prompt; el bridge no transporta de forma fiable las instrucciones del system prompt. En seis pares medidos, las reglas de system prompt se incumplen mas a menudo en modo bridged que cuando el 9B lee el prompt directamente.
- No deben usarse instrucciones de system prompt como guardrails en un modelo bridged: hay que hacer que el modelo grande lea el system prompt o aplicar la politica fuera del modelo.
- El control con donante incorrecto cierra 0.308 del gap, un valor alto atribuido a que 24 de las 32 capas transportan estado recurrente general del 4B, lo que reduce la especificidad del prompt.
- La ganancia de velocidad es pequena (1.15-1.16x) y el techo del par es bajo (1.38x y 1.26x) porque ambos modelos comparten la geometria Gated DeltaNet y gastan unos 52 ms por primer token en ese nucleo.
- Los modelos base no estan instruction-tuned; el recuento de respuestas correctas (7 de 7) solo demuestra que el bridge no causa dano, no que aporte mejora.
- El bridge no es un modelo de transformers y no contiene pesos de Qwen3.5; requiere descargar ambos modelos base por separado.
- Las herramientas de ajuste de agentic-underground no estan publicadas, lo que limita la reproducibilidad completa del proceso.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue del artefacto.
- Licencia Apache-2.0 permite uso comercial del fichero, pero las advertencias de seguridad sobre system prompts deben tenerse en cuenta en cualquier despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-underground/qwen3.5-4b-to-9b-bridge
- Paper LatentPort: https://huggingface.co/papers/2609.25053
- Sitio de LatentPort: https://latentport.com/
- Repositorio prattle_not: https://github.com/agentic-underground/prattle_not
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo base Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
