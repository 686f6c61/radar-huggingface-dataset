# agentic-underground/lfm2-350m-to-1.2b-bridge

## Resumen

El modelo `agentic-underground/lfm2-350m-to-1.2b-bridge` no es un modelo de lenguaje completo, sino un puente de memoria (KV bridge) entrenado para transferir el estado interno de LFM2-350M al modelo mayor LFM2-1.2B. El 350M procesa el prompt y este puente traduce su estado latente a la memoria que el 1.2B habría construido, de modo que el 1.2B responde a partir de esa memoria leyendo un único token del prompt. Aplica el metodo LatentPort de Simon Villani (arXiv:2609.25053) sobre la arquitectura de Liquid AI, que combina convoluciones cortas con atención de consultas agrupadas (GQA).

El interés técnico reside en que los dos tamanos de LFM2 comparten estructura (16 capas, atención en las capas 2, 5, 8, 10, 12 y 14) pero no anchura (1024 en el 350M frente a 2048 en el 1.2B), por lo que ningun estado puede copiarse directamente. El puente mapea las 6 capas de atención y las 10 capas de convolución corta, incluyendo el estado recurrente de estas ultimas, algo que el paper original solo hacia entre modelos de geometria coincidente.

El artefacto pesa 109 MB y se distribuye bajo la LFM Open License v1.0, no Apache-2.0, con un umbral de ingresos de 10 millones de dólares para uso comercial. No es un modelo autónomo: requiere los dos modelos base y el tooling de reproducción del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente KV sobre LFM2 (convoluciones cortas + GQA); 16 capas, atención en 2, 5, 8, 10, 12 y 14 |
| Parametros totales | No disponible (el fichero pesa 109 MB; el puente mapea residual 1024 a 2048) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de los modelos base) |
| Tipos de cuantizacion | No disponible (tensores en f16 y f32) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (sin `__metadata__`) |

## Arquitectura y entrenamiento

El puente opera sobre dos tipos de memoria de LFM2. En las 6 capas de atención mapea el residual del 350M a las claves y valores del 1.2B (8 cabezas KV de anchura 64 en ambos modelos). En las 10 capas de convolución corta mapea el residual del 350M a las filas de `B·x` que lee la convolución del 1.2B, y las dos ultimas filas pasan a ser el estado convolucional del modelo mayor. Los tensores `k.<l>` y `v.<l>` son de f16 con forma 2049 × 512 para atención y 2049 × 2048 para convolución; `ck.<l>` y `cv.<l>` son correcciones aprendidas en f32 de 64 × 64 por capa de atención, plegadas a una matriz por anchura de cabeza. El fichero incluye ademas `layer_of` (que capa del 350M alimenta cada capa del 1.2B) y `meta`.

El ajuste se realizo con el metodo LatentPort y tooling propio no publicado de agentic-underground, partiendo de los checkpoints `f37d3f5c8c5484bc01dad379a595cf4c68c4e70e` (LFM2-350M) y `40f3da0d0164913923aee9462c23077868b816a3` (LFM2-1.2B), ambos en f32. La corrección aprendida se entrena solo sobre claves y valores de atención y, segun el autor, no mejora este par concreto (baja el NCR de 0,982 a 0,978).

## Capacidades

- Transferencia de estado latente entre LFM2-350M y LFM2-1.2B para evitar que el modelo mayor reprocese el prompt completo.
- Reduccion del tiempo hasta el primer token: 1,88× (intervalo 1,86–1,91) con ambos modelos en una RTX 3090 y 1,71× (1,69–1,72) con un modelo por tarjeta en dos RTX 3090.
- Mapeo de estado recurrente de convolución corta entre modelos de geometria distinta, capacidad no cubierta por el paper original.
- No incorpora generacion, razonamiento ni tool calling propios: esas capacidades dependen del LFM2-1.2B subyacente.
- No soporta etiquetas think ni modo de razonamiento propio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegar el 350M como preprocesador del prompt y el 1.2B como generador, reduciendo el tiempo hasta el primer token casi a la mitad en prompts de unos 256 tokens.
- Servicio con dos GPUs modestas: colocar cada modelo en una RTX 3090 y usar el puente para el traspaso de estado, con una ganancia medida de 1,71×.
- Investigacion sobre transferencia de estado entre modelos: reproduccion del metodo LatentPort en arquitecturas hibridas conv+atención mediante el repositorio `prattle_not`.
- Evaluacion de tecnicas de compresion de contexto: comparar calidad de respuesta con memoria puenteada frente a lectura nativa usando la metrica NCR del paper.
- Experimentos de destilacion de contexto: estudiar cuanto del estado de un modelo mayor puede reconstruirse desde uno menor con una transformacion lineal mas correccion.
- Benchmarking de pipelines de decodificacion especulativa alternativa: usar el puente como linea base frente a otras tecnicas de aceleracion de prefill.

## Benchmarks y rendimiento

| Metrica | Maps solos | Maps + correccion (este fichero) | Donante incorrecto |
|---|---|---|---|
| NCR (cierre del hueco read-nothing → read-everything) | 0,982 | 0,978 | 0,730 |
| Perdida por token sobre respuesta nativa | 0,522 | 0,545 | 2,171 |
| Respuestas correctas de 7 | — | 7 | — |

Referencia: perdida nativa del 1.2B leyendo todo el prompt, 0,401 por token; leyendo nada, 6,957 por token. El autor advierte que el NCR mide sobre todo la distancia frente a una linea base vacia muy mala y que la comparacion mas informativa es la perdida directa.

| Escenario | Aceleracion TTFT (bridged vs nativo) | Techo del mismo run |
|---|---|---|
| Una RTX 3090, ambos modelos | 1,88× (1,86–1,91) | 2,50× |
| Dos RTX 3090, un modelo por tarjeta | 1,71× (1,69–1,72) | 2,65× |

Prompts sinteticos de unos 256 tokens, 8 prompts × 3 repeticiones en orden rotado, un token de puente.

## Requisitos de hardware

- El puente en si ocupa 109 MB y puede residir en CPU o GPU junto a los modelos.
- VRAM total: la de LFM2-350M mas la de LFM2-1.2B, con sus cuantizaciones respectivas; no disponible el desglose exacto.
- Configuracion validada por el autor: una RTX 3090 con ambos modelos, o dos RTX 3090 con un modelo en cada una.
- Cabe en GPUs de consumo con al menos 24 GB si se ejecutan ambos modelos en la misma tarjeta en precision reducida; no confirmado para tarjetas menores.
- Despliegue: tooling propio `prattle_not` (variable `PRATTLE_DEVICES`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- El traspaso entre dos tarjetas pasa por el host y anade latencia, reflejada en la diferencia entre 1,88× y 1,71×.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm2-350m-to-1.2b-bridge | Puente KV | No disponible (109 MB) | No disponible | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LFM2-350M | LLM base | 350M | No disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| LFM2-1.2B | LLM base | 1,2B | No disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |

No se dispone de datos de benchmarks de los modelos base ni de puentes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puenteado no lee el prompt ni el system prompt; el puente no transporta de forma fiable las instrucciones del sistema. En seis pares medidos, las reglas de system prompt se incumplen mas a menudo con puente que sin el. No usar el system prompt como barrera de seguridad.
- La correccion aprendida no mejora este par y reduce ligeramente el NCR (0,978 frente a 0,982).
- El NCR puede resultar enganoso: un donante incorrecto cierra 0,730 del hueco, por lo que la metrica mide sobre todo la distancia a una linea base vacia.
- La perdida puenteada (0,545 por token) sigue por encima de la nativa (0,401), lo que implica perdida de calidad respecto a la lectura completa.
- Licencia LFM Open License v1.0: el uso comercial por entidades con ingresos anuales de 10 millones de dólares o mas no esta licenciado; el uso investigador sin animo de lucro queda exento.
- El tooling de ajuste no es publico, lo que dificulta la reproducibilidad completa del entrenamiento.
- Sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario nulos.
- Idiomas soportados y comportamiento multilingue no documentados.

## Enlaces

- [Hugging Face: agentic-underground/lfm2-350m-to-1.2b-bridge](https://huggingface.co/agentic-underground/lfm2-350m-to-1.2b-bridge)
- [Paper LatentPort (arXiv:2609.25053)](https://huggingface.co/papers/2609.25053)
- [LatentPort](https://latentport.com/)
- [Repositorio prattle_not](https://github.com/agentic-underground/prattle_not)
- [LiquidAI/LFM2-350M](https://huggingface.co/LiquidAI/LFM2-350M)
- [LiquidAI/LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B)
