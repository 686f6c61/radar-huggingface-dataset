# Gs3s/Inkling-2-Mini-DFlash2

## Resumen

Inkling-2-Mini-DFlash2 para Strata es una cuantización del modelo borrador (draft model) DFlash 2 de `incoai/Inkling-2-Mini-DFlash2`, desarrollado originalmente por Inco AI y z-lab. No se trata de un modelo generativo autónomo, sino de un drafter para decodificación especulativa: se ejecuta junto al modelo principal Inkling 2 Mini para proponer tokens candidatos que el modelo grande verifica, acelerando así la generación. El autor de esta versión, Gs3s, lo ha empaquetado en el formato propietario `strata-dflash2-q1` (variante `mix`) que solo el motor Strata puede leer.

El problema que resuelve es doble: por un lado, reduce el coste de la decodificación especulativa en producción al comprimir el drafter de aproximadamente 990 MB a 552 MB, manteniendo la tasa de aceptación de tokens dentro de unos 2 puntos porcentuales del original; por otro, lo integra en el ecosistema Strata, que lo descarga y verifica automáticamente junto al modelo principal. Su relevancia es práctica: mejora el throughput en escenarios de alta concurrencia (hasta +47% en una RTX 5060 Ti con 64 usuarios) sin degradar la salida en modo exacto.

Arquitectura, número de parámetros totales y longitud de contexto del drafter no se detallan en la información disponible; la model card solo especifica que consta de 5 capas y que se cuantizan las matrices q/o y gate/up/down, mientras que las proyecciones fc, K/V y de convolución, el selector con sus dos codebooks y las normas conservan sus valores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash 2 (draft model para decodificación especulativa), 5 capas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | atención 8-bit (una escala por fila), feed-forward 4-bit SF4; formato `strata-dflash2-q1`, variante `mix` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`Inkling-2-Mini-DFlash2-mix.safetensors`) |
| Tamaño del archivo | 551.600.700 bytes (552 MB); original: 989.975.616 bytes (990 MB) |
| Pesos del drafter en memoria | 331 MiB (original en BF16: 748 MiB) |
| Modelo base | incoai/Inkling-2-Mini-DFlash2 |
| Motor compatible | Strata (versión medida: 0.2.23) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash 2 de 5 capas concebido para decodificación especulativa junto a Inkling 2 Mini. Esta versión no reentrena ni modifica el comportamiento del original: aplica cuantización post-entrenamiento sobre las matrices grandes. Concretamente, las proyecciones q/o y gate/up/down de las 5 capas pasan a cuantización de atención a 8 bits con una escala por fila y de feed-forward a 4 bits en formato SF4. Las proyecciones fc, K/V y de convolución, el selector con sus dos codebooks y las capas de normalización mantienen sus valores originales, lo que preserva la calidad de las propuestas de tokens.

El script `make_mix_from_original.py` (solo requiere numpy) reconstruye el archivo byte a byte desde el original, lo que permite auditar la transformación. El soporte de DFlash 2 en Strata que ejecuta este drafter se basa en el port de DFlash 2 de tjm8874. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que se trata de una cuantización de un modelo existente.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: propone secuencias que el modelo principal Inkling 2 Mini verifica, acelerando la decodificación sin alterar la distribución de salida en modo exacto.
- Aceleración de decodificación en producción: mejora el throughput end-to-end en escenarios multiusuario, con ganancias medidas de +10,5% (4 usuarios), +22% (8), +20% (16) y +8,6% (32) en RTX 5090, y +11% (16 usuarios), +29% (32) y +47% (64) en RTX 5060 Ti.
- Modo exacto: la salida es idéntica a la del drafter original en las pruebas realizadas (6 prompts, dos tarjetas distintas).
- Integración con el motor Strata: descarga y verificación automática por SHA-256 junto al modelo principal.
- Ejecución sin drafter: si el archivo no está presente, Inkling 2 Mini funciona igualmente sin decodificación especulativa.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias: es un componente auxiliar, no un modelo de chat.

## Casos de uso

- Servicio de inferencia de Inkling 2 Mini en producción: colocar el drafter en la carpeta del modelo permite a Strata activar la decodificación especulativa y aumentar el throughput por GPU sin cambiar el modelo principal ni el pipeline de serving.
- Despliegue en GPUs de consumo con alta concurrencia: en una RTX 5060 Ti (16 GB) con 64 usuarios, el drafter aporta +47% de tokens por segundo, lo que hace viable atender más sesiones simultáneas en hardware económico.
- Reducción de costes de descarga y almacenamiento: el archivo pesa 552 MB frente a 990 MB del original y ocupa 331 MiB en memoria frente a 748 MiB en BF16, lo que abarata el aprovisionamiento de instancias y el almacenamiento en caché de modelos.
- Generación de código en pipelines de CI/CD: con salidas de tipo code se midieron 241,5 tokens/s con drafter frente a 83,9 sin él en RTX 5060 Ti, lo que acelera tareas de autocompletado y generación de parches en entornos de integración.
- Generación de JSON estructurado: 159,3 tokens/s frente a 83,8 en RTX 5060 Ti, útil para APIs que devuelven respuestas estructuradas y requieren baja latencia.
- Validación y auditoría de cuantizaciones: el script `make_mix_from_original.py` permite reconstruir el archivo desde el original y verificar la integridad byte a byte, útil en equipos que exigen trazabilidad de artefactos.
- Reproducción de benchmarks de decodificación especulativa: el SHA-256 y los tamaños documentados permiten comparar tasas de aceptación y throughput entre el drafter original y esta versión cuantizada en distintas GPUs.

## Benchmarks y rendimiento

Resultados medidos con el motor Strata 0.2.23, modelo Inkling-2-Mini-SQ-20, decodificación greedy, comparando DFlash 2 frente a sin drafter:

| Escenario | Métrica | Con drafter | Sin drafter | Mejora |
|---|---|---|---|---|
| RTX 5090, 4 usuarios | tokens/s end-to-end (fast mode) | no disponible | no disponible | +10,5% |
| RTX 5090, 8 usuarios | tokens/s end-to-end (fast mode) | no disponible | no disponible | +22% |
| RTX 5090, 16 usuarios | tokens/s end-to-end (fast mode) | no disponible | no disponible | +20% |
| RTX 5090, 32 usuarios | tokens/s end-to-end (fast mode) | no disponible | no disponible | +8,6% |
| RTX 5090, 64 usuarios | tokens/s end-to-end (fast mode) | no disponible | no disponible | -1% (el motor decodifica sin drafter) |
| RTX 5060 Ti, 1 usuario, prosa | tokens/s decodificación | 82,9 | 83,8 | -1,1% |
| RTX 5060 Ti, 1 usuario, json | tokens/s decodificación | 159,3 | 83,8 | +90,1% |
| RTX 5060 Ti, 1 usuario, code | tokens/s decodificación | 241,5 | 83,9 | +187,8% |
| RTX 5060 Ti, 16 usuarios | tokens/s | no disponible | no disponible | +11% |
| RTX 5060 Ti, 32 usuarios | tokens/s | no disponible | no disponible | +29% |
| RTX 5060 Ti, 64 usuarios | tokens/s | no disponible | no disponible | +47% |

Otros datos medidos: aceptación de tokens propuestos dentro de unos 2 puntos del archivo original en RTX 5090 y RTX 5060 Ti; salida en modo exacto idéntica a la del original en ambas tarjetas (6 prompts); tiempo de carga del drafter de 0,25 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un generador autónomo.

## Requisitos de hardware

- VRAM estimada: 331 MiB para los pesos del drafter, adicionales a la memoria del modelo principal Inkling 2 Mini.
- GPUs verificadas: RTX 5090 (32 GB) y RTX 5060 Ti (16 GB).
- Cabe en GPU de consumo: sí, con 331 MiB de sobrecoste sobre el modelo principal; validado en RTX 5060 Ti de 16 GB.
- Opciones de despliegue: exclusivamente el motor Strata (versión medida 0.2.23), que descarga y verifica el archivo por SHA-256; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: carga del drafter en 0,25 s; ganancias de throughput de hasta +47% en RTX 5060 Ti con 64 usuarios y de hasta +22% en RTX 5090 con 8 usuarios; en un solo usuario con prosa el rendimiento es prácticamente neutro (82,9 frente a 83,8 tokens/s).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| Gs3s/Inkling-2-Mini-DFlash2 (esta ficha) | Drafter DFlash 2 cuantizado | 552 MB en disco, 331 MiB en memoria | atención 8-bit, FF 4-bit SF4 | Apache 2.0 | Strata |
| incoai/Inkling-2-Mini-DFlash2 | Drafter DFlash 2 original | 990 MB en disco, 748 MiB en BF16 | 16-bit | Apache 2.0 | Strata y otros compatibles con DFlash 2 |
| Modelos sin drafter (Inkling 2 Mini directo) | Modelo principal | no disponible | variable | no disponible | Strata y otros |

La comparativa se limita al original y a la ejecución sin drafter porque no se dispone de información sobre otros drafters cuantizados para el mismo modelo principal. Frente al original, esta versión reduce el tamaño un 44% y la memoria un 56%, con una tasa de aceptación dentro de 2 puntos y salida idéntica en modo exacto.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo funciona como drafter junto a Inkling 2 Mini y el motor Strata; no puede usarse para chat, código o razonamiento por sí solo.
- Dependencia de un motor propietario: el formato `strata-dflash2-q1` solo lo lee Strata; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento neutro o negativo en un solo usuario con prosa (-1,1% en RTX 5060 Ti) y en alta concurrencia extrema en RTX 5090 (64 usuarios, -1%, donde el motor decodifica sin drafter).
- La cuantización introduce una pérdida de aceptación de hasta 2 puntos porcentuales frente al original, lo que puede reducir ligeramente la aceleración en cargas no medidas.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas propias, ya que el drafter hereda el comportamiento del modelo principal y no genera contenido de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` y atribuir a Inco AI, z-lab y, en su caso, a tjm8874 por el port de DFlash 2 en Strata.
- El archivo se creó el 2026-11-26 y el repositorio no registra descargas ni likes; conviene verificar el SHA-256 antes de desplegarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gs3s/Inkling-2-Mini-DFlash2
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor Strata: https://github.com/Niko1221/Strata
