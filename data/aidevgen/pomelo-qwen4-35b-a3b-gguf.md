# aidevgen/Pomelo-Qwen4-35B-A3B-GGUF

## Resumen

Pomelo es una cuantización GGUF en dos shards del modelo Qwen4-35B-A3B, publicada por aidevgen como variante de investigación dentro de una ronda de optimización para CPU. No es un modelo nuevo: es un empaquetado cuantizado del modelo base Qwen/Qwen4-35B-A3B, de arquitectura MoE (según los metadatos del Hub, el checkpoint completo tiene 56.376.690.560 parámetros), orientado a inferencia local con llama.cpp, ik_llama.cpp y el motor propio de aidevgen.

Su relevancia es metodológica más que de producto: aidevgen lo evaluó frente a su finalista para CPU (Mango) y no lo eligió, pero lo mantiene público por transparencia. En las mediciones del autor obtuvo el menor KL de divergencia de todos los candidatos de CPU de esa ronda (0,0804 de media, 89,06 % de coincidencia en el token top-1) y una precisión del 97,7 % frente al 96,0 % del fichero original en un test de 300 preguntas, pero rindió un 7,1 % más lento que Mango (18,55 tok/s frente a 19,97 tok/s en un Ryzen 9 5900X), por lo que el autor lo desaconseja explícitamente para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura GGUF `qwen4exp`; mezcla de tensores densos y expertos enrutados) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | no disponible como máximo del modelo; los scripts de ejemplo usan `-c 8192` |
| Tipos de cuantización | Mezcla: `dn_in` (DeltaNet-in-projection) y `hc` (hyper-connection mixers) en Q4_K; `attn` en Q6_K; `head` (output head) en Q4_K; `ssm_out` y `shexp` (shared-expert) en Q8_0; expertos enrutados sin cambios respecto a la release original de Unsloth |
| Idiomas soportados | inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF, 2 shards (22,79 GB + 11,52 GB; ~34 GB de descarga) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes híbridos: la receta de cuantización de Pomelo menciona explícitamente proyecciones DeltaNet (`dn_in`), mezcladores de hyper-connection (`hc`) y un shared-expert (`shexp`), además de capas de atención (`attn`) y una output head (`head`). Esto indica una combinación de mecanismos de atención lineal/DeltaNet con capas de atención clásica y expertos enrutados, aunque la model card no detalla el número de capas, la dimensión oculta ni el número de expertos.

No hay información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la documentación disponible. Lo que sí está documentado es el proceso de cuantización: aidevgen aplica una receta mixta de tensores densos que protege más bytes de lectura frecuente en precisión alta que su variante Yuzu (DeltaNet-in y hyper-connections a Q4_K, atención a Q6_K, shared-expert y `ssm_out` a Q8_0), con calibración mediante imatrix (etiqueta `imatrix` en el Hub). El resultado es un coste de 2,32 GB/token leídos frente a los 2,10 GB/token de Mango.

## Capacidades

- Generación de texto conversacional en inglés (tag `conversational`).
- Razonamiento y respuesta a preguntas de conocimiento: el test interno de 300 preguntas del autor mide precisión del 97,7 % frente al fichero original.
- Decodificación especulativa mediante MTP (multi-token prediction) con vocabulario de draft de 65.536 tokens (`draft_vocab_65536.txt`), soportada por ik_llama.cpp y el motor de aidevgen.
- Ejecución en CPU pura (`-dev none`) o con backends CUDA y Vulkan incluidos en el mismo paquete.
- Compatibilidad con endpoints (`endpoints_compatible`) y plantillas de chat vía `--jinja`.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponibles en la información proporcionada.

## Casos de uso

- Investigación de cuantización: reproducir la comparativa de KLD (0,0804) y precisión (97,7 % frente a 96,0 %) contra el fichero original de Qwen4-35B-A3B para validar recetas mixtas de precisión por tensor. Es el uso principal declarado por el autor.
- Inferencia local en CPU como referencia de calidad: servir el modelo con llama-server en un equipo sin GPU para obtener la mejor calidad medida entre los candidatos de CPU de esa ronda, aceptando el coste de velocidad (18,55 tok/s en Ryzen 9 5900X).
- Evaluación de decodificación especulativa MTP: usar el vocabulario de draft incluido para medir el impacto de `--spec-draft-n-max 1` en throughput con y sin los flags `AIDEV_*` del motor de aidevgen.
- Pruebas de regresión de cuantizaciones: integrar el test de 300 preguntas y el cálculo de KLD en un pipeline de CI para detectar degradaciones al cambiar recetas de cuantización.
- Desarrollo de backends alternativos: al ser GGUF estándar de arquitectura `qwen4exp`, sirve para probar compatibilidad en llama.cpp (b12969 o superior) e ik_llama.cpp.
- Despliegue en entornos con menos de 40 GB de RAM: con `--cache-ram 0` y contexto de 8192 tokens, el par de shards (~34 GB) cabe en estaciones de trabajo con 40 GB o más de memoria del sistema, sin GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks estándar tipo MMLU o HumanEval):

| Métrica | Pomelo | Mango | Original |
|---|---|---|---|
| KLD medio (held-out) | 0,0804 | 0,099 | referencia |
| Coincidencia token top-1 | 89,06 % | no disponible | referencia |
| Precisión test 300 preguntas | 97,7 % | no disponible | 96,0 % |
| Diferencia de precisión | +1,67 puntos (IC 95 % [+0,00, +3,67], McNemar p = 0,125) | no disponible | — |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 18,55 tok/s | 19,97 tok/s | no disponible |
| Bytes leídos por token | 2,32 GB | 2,10 GB | no disponible |

La regla de decisión pre-registrada exigía un límite inferior del IC 95 % de precisión ≥ -2 puntos y una velocidad ≥ 97 % de la de Mango. La precisión pasó; la velocidad falló (85-86 % de la de Mango).

## Requisitos de hardware

- VRAM: no aplica en el perfil recomendado; el modelo está pensado para CPU con `-ngl 0` y `-dev none`. El paquete incluye backends CUDA y Vulkan seleccionables con `-dev CUDA0` / `-dev Vulkan0`, pero no se publican requisitos de VRAM para GPU.
- RAM: ~34 GB de descarga en dos shards; el autor recomienda añadir `--cache-ram 0` en equipos con menos de ~40 GB de RAM, porque la caché de prompt por defecto de 8 GB compite con el modelo.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No hay datos; el tamaño de los shards (22,79 + 11,52 GB) supera la VRAM de la mayoría de GPU de consumo, y el perfil documentado es CPU.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, el motor aidevgen (con su launcher para Windows y Linux) y llama-server con `--jinja` y decodificación especulativa MTP.
- Latencia y throughput: 18,55 tok/s en un Ryzen 9 5900X con ik_llama.cpp y MTP de 1 token, medido por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pomelo-Qwen4-35B-A3B-GGUF | 56,38 B totales (MoE) | no disponible | KLD 0,0804; 97,7 % en test de 300 preguntas; 18,55 tok/s CPU | aidevgen-community-license-1.0 | Público en HF, 2364 descargas, 1 like |
| Mango-Qwen4-35B-A3B-GGUF | mismo base | no disponible | KLD 0,099; 19,97 tok/s CPU; finalista elegido por el autor | aidevgen-community-license-1.0 | Público en HF |
| Yuzu-Qwen4-35B-A3B-GGUF | mismo base | no disponible | misma ronda, menos tensores en precisión alta que Pomelo | aidevgen-community-license-1.0 | Público en HF |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | mismo base | no disponible | perfil GPU | aidevgen-community-license-1.0 | Público en HF |

## Limitaciones y advertencias

- El autor lo marca explícitamente como variante de investigación evaluada y no elegida: no se recomienda para producción.
- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- Licencia aidevgen-community-license-1.0 (etiqueta `other`): las condiciones de uso comercial no están detalladas en la información disponible y deben revisarse en el fichero LICENSE antes de cualquier despliegue.
- La ganancia de precisión observada (+1,67 puntos) no es estadísticamente significativa (p = 0,125), por lo que no hay evidencia sólida de mejora de calidad frente al fichero original.
- El modelo base Qwen4-35B-A3B no está documentado aquí: no se conocen sesgos, riesgo de alucinación ni límites de contexto máximos.
- La cuantización mixta mantiene más tensores en Q6_K/Q8_0, lo que eleva la lectura por token (2,32 GB frente a 2,10 GB) y penaliza la velocidad en CPU; es la causa directa del rechazo.
- Requiere llama.cpp b12969 o superior para cargar la arquitectura `qwen4exp`; versiones anteriores fallarán.
- La comparativa de velocidad inicial publicada (18,55 tok/s frente a "velocidad similar" de Mango) no se reprodujo en medición back-to-back; el autor indica que solo vale la cifra back-to-back.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (finalista CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Yuzu: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
