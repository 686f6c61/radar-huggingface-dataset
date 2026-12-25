# aidevgen/Pomelo-Qwen4-35B-A3B-GGUF

## Resumen

Pomelo es una cuantización GGUF de dos shards del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Se trata de una variante de investigación etiquetada como "not-chosen": fue evaluada contra el candidato final de CPU de aidevgen (Mango) y descartada para uso en producción por una razón concreta de velocidad, no de calidad. El autor la mantiene pública por transparencia experimental.

La arquitectura del modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina capas DeltaNet, hyper-connections y expertos compartidos, con decodificación especulativa MTP en la cadena de ejecución de aidevgen. El recetario de cuantización es mixto y protege más bytes de precisión que la variante Yuzu de la misma ronda: `dn_in` y `hc` en Q4_K, `attn` en Q6_K, `head` en Q4_K, y `ssm_out` más `shexp` en Q8_0; los expertos enrutados quedan sin cambios respecto al lanzamiento original de Unsloth.

Su relevancia es fundamentalmente metodológica: documenta con datos reproducibles (KLD media de 0.0804, 89.06% de coincidencia en el token de mayor probabilidad, 97.7% de acierto en un test de 300 preguntas) cómo una ganancia de calidad estadísticamente no significativa no compensa una pérdida de velocidad del 7,1% frente a Mango. Los usuarios que busquen un GGUF de Qwen4-35B-A3B para ejecución local en CPU deberían decantarse por Mango.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE (arquitectura GGUF `qwen4exp`), capas DeltaNet y hyper-connections |
| Parámetros totales | 56 376 690 560 (metadatos del Hub para el conjunto de pesos); el nombre comercial indica 35B activos/A3B, pero no se detalla el desglose |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, sin cifra confirmada en la información disponible) |
| Longitud de contexto | no disponible en el repositorio; el comando de ejemplo de aidevgen usa `-c 8192` |
| Tipos de cuantización | GGUF mixto: Q4_K (`dn_in`, `hc`, `head`), Q6_K (`attn`), Q8_0 (`ssm_out`, `shexp`), expertos enrutados sin cambios respecto al archivo original |
| Idiomas soportados | inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (campo `license: other`, archivo `LICENSE` en el repositorio) |
| Formato de pesos | GGUF en dos shards (22,79 GB + 11,52 GB; 34,3 GB en total) |

## Arquitectura y entrenamiento

Los archivos declaran la arquitectura `qwen4exp`, compatible con llama.cpp a partir de la build b12969, con ik_llama.cpp y con el motor propio de aidevgen. La model card detalla que el modelo base Qwen4-35B-A3B emplea capas DeltaNet, proyecciones de entrada (`dn_in`), mezcladores de hyper-connection (`hc`), un módulo `ssm_out`, un componente `shexp` de expertos compartidos y un output head separado (`head`). No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Pomelo no es un reentrenamiento: es una receta de cuantización posterior que redistribuye los bits entre tensores. Concretamente, sube a Q6_K/Q8_0 tensores que en una cuantización uniforme habrían caído a Q4_K, lo que incrementa el coste en bytes por token. Este coste se midió explícitamente: Pomelo lee 2,32 GB por token frente a los 2,10 GB por token de Mango. En la ejecución se admite decodificación especulativa MTP con 1 token adelantado (`--spec-type`), además de un conjunto de banderas de optimización `AIDEV_*` para CPU.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat Jinja (`--jinja`).
- Razonamiento y respuesta en peticiones de formato libre, conforme a los casos recogidos en la model card.
- Ejecución local en CPU sin GPU (`-dev none -ngl 0`), sobre motores llama.cpp, ik_llama.cpp y el motor de aidevgen.
- Compatibilidad con decodificación especulativa MTP para acelerar la generación.
- Cuantización mixta con perfil de precisión orientado a calidad (imatrix incluida en las etiquetas).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Comportamiento agéntico o multiturno complejo: no documentado más allá del formato conversacional.

## Casos de uso

- Evaluación reproducible de recetas de cuantización: el repositorio aporta KLD media contra el archivo original y una métrica de coincidencia del top-1 token, utilizables como referencia al ajustar el equilibrio precisión/velocidad en un MoE en CPU.
- Investigación sobre coste en bytes por token en modelos MoE: los datos de 2,32 GB/token frente a 2,10 GB/token permiten calibrar modelos analíticos de rendimiento antes de descargar decenas de gigabytes.
- Validación de motores de inferencia: sirve para comprobar compatibilidad de llama.cpp (b12969+), ik_llama.cpp y arechivos GGUF de dos shards con la arquitectura `qwen4exp`.
- Experimentos de calidad en tests cortos de pregunta-respuesta: el protocolo de 300 preguntas con intervalos de confianza y test de McNemar es directamente reutilizable para comparar variantes de cuantización.
- Reproducción de un caso de decisión de ingeniería documentada: resulta útil para entender por qué un archivo con mejor calidad no se convierte en valor por defecto en un pipeline cuando falla el criterio de velocidad.
- Generación de texto conversacional en inglés de forma local como uso exploratorio, siempre que se acepte la advertencia del autor de que no está recomendado para producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Métrica | Pomelo | Referencia (archivo original) | Mango (finalista) | Notas |
|---|---|---|---|---|
| KLD media (held-out) | 0.0804 | — | 0.099 | El más bajo de los candidatos CPU de la ronda |
| Coincidencia de token top-1 | 89.06% | — | no disponible | — |
| Test de 300 preguntas | 97.7% | 96.0% | no disponible | +1,67 puntos; IC 95% [+0,00, +3,67]; McNemar p = 0,125 (no significativo) |
| Velocidad CPU | 18,55 tok/s | — | 19,97 tok/s | Déficit del 7,1%; medido back-to-back en Ryzen 9 5900X con ik_llama.cpp y MTP 1 |
| Bytes leídos por token | 2,32 GB | — | 2,10 GB | Modelo de coste de aidevgen |

Criterio de decisión pre-registrado: Pomelo sustituiría a Mango solo si el límite inferior del IC del 95% en precisión fuese ≥ -2 y su velocidad en CPU fuese ≥ 97% de la de Mango. La precisión pasó; la velocidad se quedó en el 85-86%, por lo que la decisión fue mantener Mango. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks públicos en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 34,3 GB en dos shards (22,79 GB + 11,52 GB); ambos deben descargarse en la misma carpeta.
- VRAM estimada: no disponible como valor publicado; el autor documenta esta variante como candidata de CPU con `-ngl 0` y sin GPU.
- GPU recomendadas: no disponibles. Existe una variante hermana (Cherry) descrita como opción de GPU dentro del mismo proyecto.
- Cabe en GPU de consumo: la model card no lo afirma para Pomelo; con 34,3 GB de pesos en formato mixto no cabe en una GPU de 24 GB sin descarga de capas.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp y el motor de aidevgen (v1.2.4 o superior para `--dld-profile exact_fast`; en v1.2.3 usar `exact`). El launcher de aidevgen no selecciona Pomelo automáticamente.
- Latencia y throughput: 18,55 tok/s en CPU (Ryzen 9 5900X) con ik_llama.cpp y MTP 1 adelantado, medido frente a 19,97 tok/s de Mango en la misma sesión.
- Precisión de ejecución: el perfil `exact_fast` produjo las mismas respuestas que `exact` en las pruebas del autor, pero Pomelo no formó parte de esas pruebas y no hay garantía explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD media | Velocidad CPU | Archivo | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| Pomelo | 56,38B (metadatos Hub) | no disponible | 0.0804 | 18,55 tok/s | 34,3 GB | aidevgen-community-license-1.0 | Variante de investigación, no elegida |
| Mango | mismo base Qwen4-35B-A3B | no disponible | 0.099 | 19,97 tok/s | 2,10 GB/token leído | aidevgen-community-license-1.0 | Finalista CPU recomendado |
| Yuzu | mismo base Qwen4-35B-A3B | no disponible | no disponible | no disponible | menor protección de precisión que Pomelo | aidevgen-community-license-1.0 | Otra variante de la misma ronda |
| Cherry | mismo base Qwen4-35B-A3B | no disponible | no disponible | no disponible | orientado a GPU | aidevgen-community-license-1.0 | Opción GPU del proyecto |

No se han facilitado comparaciones con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- El autor la declara explícitamente no recomendada para producción: fue evaluada y no seleccionada como opción por defecto de CPU.
- Licencia propia (aidevgen-community-license-1.0, registrada como `license: other`): las condiciones de uso comercial dependen del archivo `LICENSE` del repositorio y no se detallan en la información disponible; conviene revisarlo antes de cualquier despliegue.
- Solo inglés declarado en los metadatos; no se documenta cobertura multilingüe.
- Longitud de contexto no publicada; el único valor presente en la documentación es el `-c 8192` de los comandos de ejemplo.
- La mejora de precisión (+1,67 puntos con p = 0,125) no es estadísticamente significativa, por lo que no puede afirmarse una ganancia real de calidad frente al archivo original.
- Riesgo de alucinación no cuantificado en la información disponible; la métrica KLD mide deriva respecto al original, no veracidad.
- El uso de `--dld-profile exact_fast` no ha sido validado específicamente con este archivo.
- El número de parámetros del Hub (56,38B) no coincidente con la nomenclatura comercial 35B-A3B hace recomendable verificar el desglose de capas antes de planificar memoria.
- No hay datos sobre sesgos del modelo, ni benchmarks estándar de seguridad o fidelidad.

## Enlaces

- Repositorio del modelo: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motore de aidevgen y releases: https://github.com/aidevgen-dev/aidevgen-engine/releases/latest
- Web de aidevgen: https://aidevgen.org
- Variante recomendada para CPU: https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante para GPU: https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante de 1 bit: https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante ternaria: https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Variante Yuzu de la misma ronda: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
