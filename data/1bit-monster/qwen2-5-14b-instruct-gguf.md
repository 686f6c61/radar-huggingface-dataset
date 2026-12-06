# 1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF

## Resumen

Qwen2.5-14B-Instruct-GGUF es un espejo (re-host) de los ficheros GGUF Q4_K_M publicados originalmente por Qwen para su modelo Qwen2.5-14B-Instruct, un transformer denso de 14.770.033.664 parámetros. El repositorio lo mantiene el usuario 1bit-MONSTER y no introduce ninguna modificación sobre los bytes originales: no cuantiza, no convierte ni reescribe la model card de Qwen, sino que redistribuye los tres shards Q4_K_M tal cual, junto con mediciones de rendimiento propias para su motor de inferencia sobre hardware Strix Halo.

El modelo base, desarrollado por el equipo Qwen de Alibaba, es un instructivo conversacional entrenado para generación de texto, razonamiento, código y matemáticas, con soporte multilingüe y de tool calling. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de este repositorio concreto es acotada: sirve como punto de descarga alternativo y como referencia de rendimiento medido en un motor específico (1bit engine), pero el propio autor advierte que la cuantización Q4_K_M queda por debajo de su umbral de calidad (84,3 % de coincidencia top-1 frente al BF16), por lo que recomienda usar Q8_0 o superior si la fidelidad es prioritaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), familia Qwen2.5 |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (3 shards); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Qwen2.5, con 14.770.033.664 parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card original de Qwen, que no forma parte del material disponible en este repositorio.

El repositorio en sí no aporta innovaciones de arquitectura ni de entrenamiento: es una redistribución byte a byte de la cuantización Q4_K_M oficial de Qwen, publicada en la revisión `b466e1f8c07172155743e8e1307507d8a4f91fbd`. El único valor añadido técnico son las mediciones de rendimiento del motor 1bit sobre Strix Halo con backend Vulkan (posteriormente retirado del motor, que ahora usa la ruta HRX GPU).

## Capacidades

- Generación de texto conversacional multi-turno en modo instructivo.
- Razonamiento y resolución de problemas de matemáticas (capacidad declarada del modelo base Qwen2.5-14B-Instruct).
- Generación y comprensión de código (el repositorio se agrupa en la familia Qwen2.5 / Qwen2.5-Coder).
- Soporte de tool calling / function calling, según las capacidades del modelo base.
- Capacidades multilingües del modelo base (lista concreta de idiomas no disponible en la información proporcionada).
- Ejecución local en CPU y GPU mediante la ruta GGUF de llama.cpp.
- No se declaran capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp: el formato GGUF con shards permite cargar el modelo en equipos sin GPU de datacenter, apuntando al primer shard y dejando que la herramienta resuelva los restantes.
- Asistente conversacional autoalojado: el modelo es instructivo y conversacional, adecuado para chat multi-turno en entornos donde no se quiere enviar datos a APIs externas.
- Generación de código en flujos de desarrollo: integrable en asistentes de IDE o pipelines de revisión mediante la ruta GGUF, con la salvedad de que Q4_K_M introduce degradación medible frente a BF16.
- Prototipado rápido y evaluación comparativa: útil para probar la familia Qwen2.5-14B en hardware modesto antes de comprometerse con una cuantización de mayor calidad.
- Benchmarking de motores de inferencia: las mediciones publicadas (pp512 692 tok/s, tg128 20,3 tok/s en Strix Halo/Vulkan) sirven como referencia para comparar backends.
- Tareas de razonamiento y matemáticas de complejidad media en local, siempre que la pérdida de calidad del 4-bit sea aceptable para el caso de uso.
- Base para fine-tuning o destilación: al ser Apache 2.0, se puede usar como punto de partida, aunque para entrenamiento conviene partir de los safetensors BF16 originales.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs BF16 | 84,3 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,2187 | misma medición |
| pp512 (prefill) | 692 tok/s | Strix Halo, backend Vulkan (retirado) |
| tg128 (generación) | 20,3 tok/s | Strix Halo, backend Vulkan (retirado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de prefill y generación corresponden a un backend que el autor indica que ya no está soportado por el motor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,0 GB, por lo que la inferencia Q4_K_M requiere aproximadamente 9-10 GB de memoria (GPU o memoria unificada).
- Cabe en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080) y en sistemas de memoria unificada como Strix Halo.
- GPUs de datacenter (A100, H100) no son necesarias para esta cuantización; quedan sobredimensionadas salvo para servir muchas peticiones concurrentes.
- Opciones de despliegue: llama.cpp (ruta GGUF estándar), motor 1bit engine (`1bit serve ... --device hrx`), y cualquier runtime compatible con GGUF.
- Rendimiento medido: 692 tok/s de prefill y 20,3 tok/s de generación en Strix Halo con Vulkan; no hay cifras publicadas para la ruta HRX actual ni para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct (BF16) | 14,77 B | no disponible | safetensors | Apache 2.0 | Referencia de calidad; requiere ~30 GB |
| Qwen2.5-14B-Instruct-GGUF (Qwen oficial) | 14,77 B | no disponible | GGUF | Apache 2.0 | Origen de estos bytes; incluye otras cuantizaciones (Q8_0, etc.) |
| Este repositorio (Q4_K_M) | 14,77 B | no disponible | GGUF | Apache 2.0 | Espejo con mediciones propias; 84,3 % top-1 vs BF16 |
| Qwen2.5-Coder-14B-Instruct | 14,77 B | no disponible | safetensors/GGUF | Apache 2.0 | Variante especializada en código de la misma familia |

No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar el rendimiento frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 84,3 % de coincidencia top-1 y KLD medio de 0,2187 frente al BF16, cuando su criterio para una cuantización aceptable es el 95 %. Para producción con requisitos de fidelidad, usar Q8_0 o superior.
- Las mediciones de rendimiento se hicieron con un backend Vulkan que el motor ya no soporta; las cifras HRX están pendientes de re-medición, por lo que no deben extrapolarse al estado actual del motor.
- No es un modelo nuevo ni afinado: es una redistribución de bytes de Qwen, con las mismas limitaciones que el modelo base (sesgos, riesgo de alucinación, fecha de corte de conocimiento).
- La información sobre idiomas soportados, longitud de contexto y detalles de entrenamiento no está disponible en este repositorio; debe consultarse la model card original de Qwen.
- Riesgo de alucinación inherente a los modelos instructivos de esta escala, no mitigado por la cuantización.
- El repositorio tiene un mantenimiento mínimo (0 likes, 248 descargas) y depende de que el autor conserve los shards; para uso crítico conviene descargar desde el repositorio oficial de Qwen.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base por si Qwen añade condiciones adicionales en su model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
