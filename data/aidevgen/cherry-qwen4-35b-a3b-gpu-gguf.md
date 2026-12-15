# aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF

## Resumen

Cherry es una cuantización GGUF de dos shards derivada de Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La publica aidevgen como parte de una familia de variantes optimizadas para inferencia local (Mango, Durian, Kiwi, etc.), y esta edición concreta está orientada al perfil de máxima velocidad en GPU. Se distribuye bajo licencia Apache 2.0 y solo declara soporte para inglés.

La particularidad técnica de Cherry es que mantiene la cuantización original de los tensores densos (siempre leídos) y baja un nivel k-quant todos los tensores de expertos enrutados de todas las capas MoE respecto al archivo UD-Q4_K_M de Unsloth. Con ello se reduce el tamaño en 4,04 GB frente a la versión original, a costa de una pérdida de calidad mayor que la de su predecesor de menor alcance (que solo rebajaba las capas 28-39). El resultado se valida contra un presupuesto de pérdida de 1-2 puntos de precisión aprobado explícitamente por el autor, no contra un criterio estricto de equivalencia con el modelo base.

Es relevante porque demuestra una estrategia práctica de cuantización selectiva por tipo de tensor en arquitecturas MoE: sacrificar precisión en los expertos enrutados (que dominan el tráfico de memoria) mientras se preservan los tensores densos, logrando mejoras de velocidad en tarjetas de gama consumer con caché de expertos en GPU y el resto en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados), arquitectura GGUF `qwen4exp` |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | GGUF k-quant; expertos enrutados un nivel k-quant por debajo de UD-Q4_K_M de Unsloth; tensores densos en su cuantización original |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Cherry no reentrena ni modifica la arquitectura: es una recuantización de pesos del archivo GGUF original de Unsloth (UD-Q4_K_M). La innovación de esta variante es la política de cuantización diferenciada: los tensores densos mantienen la cuantización de partida y solo los tensores de expertos enrutados de todas las capas MoE se rebajan un nivel k-quant. El predecesor interno, denominado "lowbit", aplicaba la misma idea únicamente a las capas 28-39; Cherry extiende el recorte a todas las capas de expertos para obtener una reducción de tamaño mayor (2,80 GB más pequeño que ese predecesor y 4,04 GB más pequeño que el archivo original).

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición de datos ni si hubo RLHF o DPO en el modelo base. La model card menciona que el perfil de producción de máxima velocidad emplea decodificación especulativa con MTP (multi-token prediction) y n-gram, además de una caché de expertos en GPU, pero no detalla si esas capacidades provienen del modelo base o del motor de inferencia.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`, idioma declarado: en).
- Razonamiento y resolución de problemas de conocimiento general, evaluado con un test de 300 preguntas de precisión (97,0% frente al 96,0% del archivo original).
- Inferencia local en GPU con soporte de caché de expertos MoE en VRAM y expertos en RAM del sistema.
- Compatibilidad con llama.cpp (build b12969 o superior), ik_llama.cpp y el motor aidevgen.
- Soporte de decodificación especulativa con MTP y n-gram en el perfil de producción de máxima velocidad.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- No se declaran capacidades de visión, audio, tool calling ni agentes en la información proporcionada.

## Casos de uso

- Inferencia local de máxima velocidad en GPU consumer: el modelo está optimizado para el perfil `max-speed` con caché de expertos en una RTX 3060 de 12 GB, alcanzando 64,8-68,1 tok/s en el perfil completo de producción. Es adecuado cuando se prioriza velocidad de generación sobre equivalencia exacta con el modelo base.
- Asistentes de texto en inglés en estaciones de trabajo con VRAM limitada: al mantener los expertos en RAM y cachear en GPU los más usados (`--moe-cache-mib 7488` para 12 GB), permite ejecutar un modelo de 35B totales en tarjetas que no podrían alojarlo completo.
- Evaluación y prototipado de pipelines de cuantización: sirve como referencia para medir el impacto de bajar un nivel k-quant a los expertos enrutados frente a los tensores densos, con métricas publicadas de KLD (0,0923), same-top (89,45%) y ratio de perplejidad (0,9957).
- Despliegue en entornos con restricciones de tamaño de disco o ancho de banda de memoria: la reducción de 4,04 GB frente al archivo original disminuye las lecturas de expertos, que son el cuello de botella en inferencia MoE.
- Servidores de generación de texto en inglés mediante `llama-server -hf aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF`, con descarga automática de ambos shards en builds recientes de llama.cpp.
- Benchmarking comparativo de variantes: junto con Mango, Durian, Kiwi y el resto de la familia, permite comparar compensaciones entre tamaño, velocidad y pérdida de calidad en el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Cherry | Predecesor "lowbit" (capas 28-39) | Archivo original (UD-Q4_K_M) |
|---|---|---|---|
| KLD medio vs. original | 0,0923 | 0,0178 | referencia |
| Same-top-token | 89,45% | 94,94% | referencia |
| Ratio de perplejidad | 0,9957 | no disponible | referencia |
| Test de precisión (300 preguntas) | 97,0% | no disponible | 96,0% |
| Reducción de tamaño vs. original | 4,04 GB | 1,24 GB | — |
| Velocidad GPU aislada (RTX 3060 12 GB) | 66,3 tok/s | 63,4 tok/s | no disponible |
| Velocidad GPU perfil max-speed completo | ~64,8-68,1 tok/s | no disponible | no disponible |
| Velocidad CPU (Ryzen 9 5900X) | 13,65 tok/s | no disponible | no disponible |

Notas de interpretación publicadas por el autor: Cherry falla el criterio estricto de calidad (KL ≤ 0,024, same-top ≥ 93%) pero pasa el presupuesto laxo de ~0,10 aprobado para variantes con pérdida. La diferencia de +1,00 punto en el test de 300 preguntas tiene un intervalo de confianza del 95% de [-1,00, +3,00], por lo que no es estadísticamente significativa. La mejora de velocidad en el perfil completo de producción se reporta como plana frente a la medición aislada de 66,3 tok/s. En CPU no hay ganancia medible.

## Requisitos de hardware

- Tamaño del modelo: aproximadamente 29 GB en disco (dos shards GGUF).
- VRAM: no cabe completo en una GPU de 12 GB. El perfil medido usa una RTX 3060 de 12 GB con caché de expertos de 7488 MiB y los expertos restantes en RAM del sistema.
- Con `-ngl 99` sin caché de expertos, el primer shard ocupa unos 19,6 GB en VRAM, por lo que se necesita una tarjeta de aproximadamente 20 GB o más (estimación del autor, no medida).
- Fallback universal: `-ngl 99 -cmoe` coloca todos los expertos en CPU; cabe en casi cualquier GPU pero es más lento.
- Throughput medido: 66,3 tok/s en configuración aislada y 64,8-68,1 tok/s en perfil de producción sobre RTX 3060 12 GB; 13,65 tok/s en CPU Ryzen 9 5900X.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, motor aidevgen; servidor mediante `llama-server`.
- No se han publicado mediciones en A100, H100 ni otras GPU de datacenter en la información disponible.

## Comparativa con modelos similares

| Variante | Enfoque | Tamaño relativo | Pérdida de calidad | Perfil objetivo |
|---|---|---|---|---|
| Cherry | Expertos enrutados un nivel k-quant abajo en todas las capas MoE | 4,04 GB menos que el original | KLD 0,0923; same-top 89,45% | GPU max-speed |
| Predecesor "lowbit" | Expertos rebajados solo en capas 28-39 | 1,24 GB menos que el original | KLD 0,0178; same-top 94,94% | GPU, criterio estricto |
| Mango | Recuantiza tensores densos siempre leídos | no disponible | finalista CPU estándar | CPU |
| Durian | Recuantiza tensores densos, versión uncensored | no disponible | finalista CPU uncensored | CPU |
| Kiwi | Expertos 1-bit UD-IQ1_S de Unsloth | ~21 GB | ~3x la pérdida de Mango | Máquinas con poca RAM |

Todas las variantes derivan del mismo modelo base Qwen4-35B-A3B y comparten licencia Apache 2.0. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La calidad se aparta del modelo base más de lo que permite un criterio estricto de equivalencia: same-top-token del 89,45% frente al umbral del 93%. No es adecuado si se necesita salida estadísticamente indistinguible del original.
- El test de precisión de 300 preguntas no muestra una mejora estadísticamente significativa (+1,00 punto con IC 95% de [-1,00, +3,00]).
- Solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad específicas en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del archivo UD-Q4_K_M de Unsloth del que deriva.
- Requiere llama.cpp b12969 o superior; builds antiguos pueden no cargar la arquitectura `qwen4exp`.
- El rendimiento medido corresponde a una RTX 3060 de 12 GB y un Ryzen 9 5900X; no hay datos en otras configuraciones.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado del repo es 0,0 GB, lo que sugiere que los shards pueden no estar completamente subidos o indexados.
- La ganancia de velocidad del perfil completo de producción no está confirmada como adicional frente a la medición aislada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Mango: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Durian: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Lemon: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Variante Lime: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Variante Yuzu: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Variante Pomelo: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Variante Citron: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Variante Kiwi: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Repositorio de resultados y documentación técnica: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Sitio del autor: https://aidevgen.org
