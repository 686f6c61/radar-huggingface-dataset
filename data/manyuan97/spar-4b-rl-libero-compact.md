# manyuan97/SPAR-4B-RL-LIBERO-Compact

## Resumen

SPAR-4B-RL-LIBERO-Compact es un modelo de vision-lenguaje-accion (VLA) de 4B parámetros desarrollado por Meituan Robotics, obtenido mediante ajuste fino con aprendizaje por refuerzo online multi-turno sobre el backbone Qwen/Qwen3.5-4B. Su objetivo es actuar como agente robótico nativo: recibe observaciones de imagen y texto y emite comandos de acción motriz de forma directa, sin cabezas de acción adicionales ni modificaciones del vocabulario del modelo base.

El checkpoint corresponde a la etapa 3 del ciclo de entrenamiento SPAR (Stage 3, online multi-turn RL) sobre el benchmark LIBERO, empleando el denominado Compact Action Protocol (Plan B): una línea de anclas de una sola letra (`x<v> y<v> z<v> r<v> p<v> w<v> g<v>`) que reduce la salida a 24,8 tokens por turno de media (un 57,8 % menos que el formato JSON con vallas) manteniendo una validez de parseo del 100 %. Esta compactación del protocolo es relevante porque permite control en bucle cerrado en tiempo real sobre una sola GPU de consumo: 37,73 Hz (26,50 ms por turno) con la variante cuantizada NVFP4 sobre una RTX 5090D.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y tamaño de repositorio de 9,1 GB (BF16). Su interés actual radica en que demuestra que un VLM de 4B puede servir como política robótica de baja latencia sin arquitecturas específicas de acción, compitiendo en precisión con sistemas especializados en LIBERO-2000 (99,85 %) y LIBERO-Plus (89,76 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida sobre Qwen3.5-4B: 24 capas Gated DeltaNet + 8 capas Full-Attention |
| Parametros totales | 4.539.265.536 (aprox. 4,54B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Hasta 32.768 tokens (configuración de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); NVFP4 en la variante `SPAR-4B-RL-LIBERO-Compact-NVFP4` (4,55 GiB) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |
| Etapa de entrenamiento | Stage 3: RL online multi-turno (LIBERO, Compact Action Protocol) |
| Repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen3.5-4B sin modificar: 24 capas Gated DeltaNet (atención lineal recurrente) combinadas con 8 capas de Full-Attention, lo que da un modelo híbrido de atención lineal y atención completa. No se añaden cabezas de acción ni se altera el vocabulario; los 24 tensores `linear_attn.A_log` se conservan en `float32`. El modelo se ajusta en la etapa 3 del pipeline SPAR mediante RL online multi-turno sobre LIBERO, con el Compact Action Protocol (Plan B) como contrato de salida.

La innovación técnica central es el protocolo de acción compacto: en lugar de JSON con vallas, el modelo emite una única línea de anclas con siete componentes (brazo único de 7 DoF): `x<v> y<v> z<v> r<v> p<v> w<v> g<v>`, con `x, y, z` en centímetros, `r, p, w` (roll, pitch, yaw) en radianes y `g` como apertura del gripper en centímetros. Esto reduce la salida de 58,7 a 24,8 tokens por turno (57,8 %) con 100,0 % de validez de parseo, eliminando el coste de serialización JSON sin cirugía de vocabulario. El protocolo se activa con `SPAR_COMPACT_ACTION_FORMAT=plan_b` o mediante las utilidades `build_compact_system_prompt`, `format_compact_action` y `parse_compact_action` del paquete `spar.protocol`.

## Capacidades

- Generación de acciones robóticas de 7 DoF (posición x, y, z; orientación roll, pitch, yaw; apertura de gripper) en formato compacto de una línea.
- Comprensión de imagen y texto (pipeline image-text-to-text) para interpretar observaciones visuales del entorno.
- Control en bucle cerrado multi-turno: el modelo recibe realimentación de cada paso y emite la siguiente acción.
- Agente de uso robótico (robot-use-agent) y razonamiento multi-paso orientado a ejecución de tareas de manipulación.
- Salida altamente parseable (100,0 % de validez en el protocolo compacto), adecuada para integración directa en controladores.
- Capacidades generales de VLM heredadas del backbone Qwen3.5-4B (evaluado en un conjunto de 16 benchmarks VLM con 59.214 muestras, 70,67 % de media).
- Soporte de conversación multi-turno con contexto de hasta 32.768 tokens.
- No se declara soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Manipulación robótica en bucle cerrado sobre LIBERO: el modelo actúa como política que, a partir de la imagen de la escena y la instrucción, emite la acción de 7 DoF en una línea compacta; su 99,85 % en LIBERO-2000 y 89,76 % en LIBERO-Plus lo hacen adecuado para evaluación y despliegue en tareas de manipulación estándar.
- Control en tiempo real en hardware de consumo: con la variante NVFP4 y `SPAREdge4B` alcanza 37,73 Hz (26,50 ms/turno) en una RTX 5090D, lo que permite bucles de control a frecuencia de decenas de hercios sin clúster.
- Integración en pipelines de robótica con vLLM: el checkpoint BF16 se sirve con `vllm serve ... --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`, encajando en infraestructura de inferencia estándar para agentes robóticos.
- Robótica de laboratorio con perturbaciones OOD: su 81,30 % en LIBERO-Pro (4 perturbaciones) y 89,76 % en LIBERO-Plus (7 perturbaciones) lo hacen útil para validar robustez ante cambios de cámara, iluminación o disposición de objetos.
- Agente embodied con planificación multi-paso: al conservar las capacidades VLM del backbone (70,67 % de media en 16 benchmarks VLM), puede interpretar instrucciones en lenguaje natural y descomponer tareas de manipulación en acciones sucesivas.
- Prototipado de bajo coste en investigación: al ser Apache 2.0 y no requerir cabezas de acción ni vocabulario modificado, se puede reutilizar como punto de partida para ajuste fino en nuevas tareas robóticas con el mismo contrato de acción.
- Evaluación comparativa de protocolos de acción: el formato Plan B permite medir el impacto de la representación de la acción (compacta frente a JSON) en latencia y tasa de parseo dentro de un mismo backbone.

## Benchmarks y rendimiento

| Benchmark | SPAR-4B-RL-LIBERO-Compact |
|---|---|
| LIBERO-2000 Overall | 99,85 % (1.995 / 1.998) |
| LIBERO-Plus (7 perturbaciones OOD) | 89,76 % (1.253 / 1.396) |
| LIBERO-Pro (4 perturbaciones OOD) | 81,30 % |
| 16-Benchmark VLM (59.214 muestras) | 70,67 % |
| Tokens de salida medios por turno | 22,9–24,8 tok (−57,8 % frente a JSON) |
| Velocidad en una RTX 5090D (`SPAREdge4B` NVFP4, `2×256`) | 37,73 Hz (26,50 ms media / 26,46 ms P50) |
| Velocidad en una RTX 5090D (`SPAREdge4B` NVFP4, `2×512`) | 24,70 Hz (40,48 ms media / 38,18 ms P50) |

La model card indica que este checkpoint obtiene la mayor precisión de la familia 4B de SPAR tanto en LIBERO-2000 como en LIBERO-Plus, y que `SPAREdge4B` es 18,8 veces más rápido que BF16 con JSON sobre vLLM. No se han publicado en la información disponible resultados desglosados por benchmark VLM ni comparativas numéricas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 9 GB de pesos (repositorio de 9,1 GB), más overhead de contexto; el checkpoint BF16 se sirve con vLLM y `--max-model-len 32768`.
- Variante cuantizada NVFP4 (`SPAR-4B-RL-LIBERO-Compact-NVFP4`): 4,55 GiB, pensada para despliegue en una sola GPU.
- GPU recomendadas: RTX 5090D para el despliegue de 37,73 Hz con `SPAREdge4B` NVFP4; para BF16 se recomienda una GPU con al menos 16 GB de VRAM (A100, H100, L40S o RTX 4090/5090), aunque la model card no detalla requisitos mínimos.
- Cabe en GPU de consumo: sí, en la variante NVFP4 sobre RTX 5090D; el BF16 completo requiere comprobar VRAM disponible según longitud de contexto.
- Opciones de despliegue: vLLM (>= 0.34.0) para BF16; `spar.edge_5090d.build_4b` con `--format plan_b --megakernel-only` para exportar el despliegue edge en RTX 5090D. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 37,73 Hz (26,50 ms/turno, P50 26,46 ms) con `2×256` y 24,70 Hz (40,48 ms/turno, P50 38,18 ms) con `2×512` en una RTX 5090D con NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO-2000 | LIBERO-Plus | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SPAR-4B-RL-LIBERO-Compact | 4,54B | 32.768 | 99,85 % | 89,76 % | Apache 2.0 | Hugging Face (BF16 y NVFP4) |
| SPAR-4B-RL-LIBERO-Compact-NVFP4 | 4,54B | 32.768 | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,54B | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone en la información proporcionada de resultados de otros modelos VLA de la misma categoría (por ejemplo, políticas robóticas de 3B–7B) para establecer una comparativa numérica; la model card solo afirma que este checkpoint lidera la familia 4B de SPAR. La comparativa con el backbone base Qwen3.5-4B no es directa porque este último no está entrenado para el protocolo de acción robótica.

## Limitaciones y advertencias

- El checkpoint está especializado en el dominio LIBERO (manipulación de brazo único de 7 DoF); su comportamiento fuera de ese contrato de acción no está documentado.
- El formato de salida depende del Compact Action Protocol (Plan B): si no se activa `SPAR_COMPACT_ACTION_FORMAT=plan_b` o no se usan las utilidades de `spar.protocol`, la validez de parseo del 100 % no está garantizada.
- Las métricas de precisión (99,85 % en LIBERO-2000) corresponden al benchmark de entrenamiento/evaluación declarado; el rendimiento en entornos reales con distribución distinta no se reporta.
- La model card no declara la lista de idiomas soportados ni evalúa sesgos; no hay información sobre comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un VLM de propósito general ajustado para acción, puede emitir texto fuera del contrato de acción si el prompt no lo restringe.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-4B deben verificarse por separado.
- El despliegue a 37,73 Hz requiere la variante NVFP4 y la ruta `SPAREdge4B` con megakernel; el BF16 con vLLM no alcanza esas cifras (la model card indica 18,8 veces más lento con JSON).
- No se documentan requisitos de VRAM mínimos ni latencias en otras GPU distintas de la RTX 5090D.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Compact
- Variante NVFP4: https://huggingface.co/manyuan97/SPAR-4B-RL-LIBERO-Compact-NVFP4
- Colección SPAR: https://huggingface.co/collections/manyuan97/spar
- Página del proyecto: https://manyuan97.github.io/spar/
- arXiv: https://arxiv.org/abs/2612.22941
- Paper PDF: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- GitHub: https://github.com/manyuan97/spar
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
