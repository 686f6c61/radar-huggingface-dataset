# 1c99/holoct-p150

## Resumen

HoloCT-p150 es un port del modelo HoloCT-4B de Alibaba DAMO Academy para ejecutarse sobre un acelerador Tenstorrent Blackhole p150a mediante la pila tt-metal y TTNN. El modelo original recibe un volumen CT 3D y un prompt de texto, responde en texto y, cuando se solicita segmentación, devuelve una máscara 3D. Este repositorio no contiene un modelo nuevo, sino la implementación de inferencia del modelo de 4.000 millones de parámetros sobre hardware de Tenstorrent.

El proyecto es experimental y de uso exclusivamente investigador. La propia model card declara que la comprobación de precisión v2 falla: 3 de 21 filas fallan en el perfil `accurate` y 5 de 21 en el perfil `fast`, con 6 filas sin datos en cada uno. El error en los logits de prefill no tiene causa identificada y el control con CT sustituido por aire no discriminó en 6 de 6 celdas. Además, el autor advierte explícitamente de que no es un dispositivo médico y que no debe usarse para diagnóstico ni tratamiento.

La relevancia es doble: por un lado, demuestra la viabilidad de ejecutar un modelo médico multimodal de 4B con encoders 3D sobre un chip no-GPU; por otro, documenta con rigor los fallos de validación numérica de ese port, algo poco habitual en repositorios de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto con encoder 3D global, encoder de detalle, proyector, decoder de máscara y modelo de lenguaje (detalles de arquitectura interna no disponibles) |
| Parametros totales | 4B (según el nombre del modelo original HoloCT-4B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 y bfloat8_b (pesos del modelo de lenguaje en perfil `fast`); HiFi4 y HiFi2 para matmuls y convoluciones en TTNN |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos para tt-metal/TTNN; 9,4 GB de pesos y 8,0 GB para una copia solo-texto del modelo de lenguaje |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal que procesa un volumen CT 3D junto con un prompt de texto. Según la model card, la inferencia se reparte entre el dispositivo y el host: en el chip Tenstorrent Blackhole p150a se ejecutan el encoder global y el proyector, el encoder de detalle, el decoder de máscara y el modelo de lenguaje; en el host se realizan el preprocesado del CT (código original de Alibaba sobre CPU, en un segundo entorno Python), la búsqueda de embeddings de texto, los índices de posición y la selección de cada token.

No se proporcionan datos sobre el entrenamiento del modelo original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna del transformer ni innovaciones técnicas del modelo base. La información disponible se centra en el port a Tenstorrent y en su validación numérica.

## Capacidades

- Generación de texto a partir de un volumen CT 3D y un prompt.
- Segmentación 3D: devuelve una máscara 3D cuando la petición es de segmentación.
- Tareas de cribado (screening) sobre CT, según los casos de benchmark del repositorio.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Ejecución en un único acelerador Tenstorrent Blackhole p150a con dos perfiles de precisión (`accurate` y `fast`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación en segmentación médica 3D: el modelo permite experimentar con segmentación de estructuras en volúmenes CT usando prompts de texto, siempre en entorno de laboratorio y sin uso clínico.
- Evaluación de hardware Tenstorrent en cargas médicas: sirve como banco de pruebas para medir latencia y precisión de un modelo multimodal 3D sobre Blackhole p150a frente a referencia en CPU.
- Cribado exploratorio en investigación: el perfil de screening procesa un CT y un prompt en 1,94 a 2,89 segundos (perfil `fast` y `accurate` respectivamente), adecuado para experimentos por lotes en laboratorio.
- Estudio de cuantización en TTNN: los perfiles `accurate` (bfloat16, HiFi4) y `fast` (HiFi2 y bfloat8_b) permiten analizar el impacto de la precisión en la salida del modelo.
- Reproducibilidad de validación numérica: el repositorio incluye pruebas preregistradas (`docs/GATES_PREREG.md`) y resultados (`results.json`) que pueden reutilizarse como metodología para validar otros ports.
- Docencia y formación en despliegue de modelos médicos en hardware no-GPU: el flujo de dos entornos Python (tt-metal y preprocesado) ilustra la integración de pipelines heterogéneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican resultados de la comprobación de precisión numérica frente a la referencia en CPU y medidas de velocidad.

Comprobación de precisión v2 (distancia = 1 - PCC frente a fp32 en CPU; una fila pasa si está en o por debajo de su límite):

| Perfil | Filas | PASS | FAIL | NO-DATA |
|---|---|---|---|---|
| `accurate` | 21 | 12 | 3 | 6 |
| `fast` | 21 | 10 | 5 | 6 |

Filas fallidas:

| Perfil | Split | Fila | Distancia | Límite |
|---|---|---|---|---|
| `accurate` | sample | `prefill_logits_pcc` | 0,00136 | 0,00076 |
| `accurate` | gate | `prefill_logits_pcc` | 0,002 | 0,000862 |
| `accurate` | heldout | `prefill_logits_pcc` | 0,00124 | 0,00119 |
| `fast` | sample | `prefill_logits_pcc` | 0,0126 | 0,00076 |
| `fast` | gate | `detail_tokens_pcc` | 0,0001 | 6,43e-05 |
| `fast` | gate | `prefill_logits_pcc` | 0,0177 | 0,000862 |
| `fast` | heldout | `prefill_logits_pcc` | 0,012 | 0,00119 |
| `fast` | heldout | `maskdec_isolated_pcc` | 8,98e-05 | 6,18e-05 |

Velocidad en una p150a (AMD Ryzen 7 9700X, tt-metal 18b718f8, 2026-12-19; batch 1, una petición de calentamiento y 5 cronometradas por caso; no incluye preprocesado del CT ni carga del modelo):

| Perfil | Petición | Total | De ello, encoders CT | Un paso de decodificación |
|---|---|---|---|---|
| `accurate` | segmentación | 3,60 a 5,39 s | 1,29 a 2,01 s | 42 a 45 ms |
| `accurate` | screening | 2,15 a 2,89 s | 1,33 a 1,98 s | 42 a 42 ms |
| `fast` | segmentación | 3,36 a 5,15 s | 1,31 a 2,05 s | 28 a 28 ms |
| `fast` | screening | 1,94 a 2,54 s | 1,32 a 2,02 s | 28 a 28 ms |

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole p150a (hardware objetivo del port).
- tt-metal en el commit `18b718f8` y su `python_env`.
- Un segundo entorno virtual para el preprocesado del CT en CPU.
- Unos 35 GB de disco: 9,4 GB de pesos, 8,0 GB para una copia solo-texto del modelo de lenguaje, 16,7 GB de caché de pesos de tt-metal para ambos perfiles y 1,3 GB de caché de kernels tras una ejecución `accurate` desde caché vacía.
- No hay servidor: un script procesa un CT y un prompt, imprime la respuesta y el número de vóxeles de la máscara, y no escribe fichero de máscara.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el único camino de ejecución descrito es tt-metal/TTNN.
- Lote fijo de 1; el perfil (`accurate` o `fast`) se elige al cargar el modelo.
- VRAM estimada: no aplica (no es GPU); no se dispone de datos de memoria del dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloCT-p150 (este) | 4B | No disponible | Tenstorrent Blackhole p150a | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| HoloCT-4B (Alibaba DAMO Academy) | 4B | No disponible | CPU/GPU (referencia) | No disponible en la información | Hugging Face |
| Alternativas de segmentación médica 3D con texto | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable identificado es el modelo original HoloCT-4B, del que este repositorio es un port. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador; no es un dispositivo médico y no debe usarse para diagnóstico ni tratamiento. La salida del modelo no es un hallazgo clínico y nadie la ha verificado.
- La comprobación de precisión v2 falla en ambos perfiles (3/21 filas en `accurate`, 5/21 en `fast`), con 6 filas sin datos en cada uno.
- La causa del error en los logits de prefill es desconocida.
- Las 12 filas principales (texto de respuesta y acuerdo token a token) no tienen veredicto: la referencia en bfloat16 produjo los mismos tokens que fp32, por lo que la regla no tiene vara de medir.
- El control con CT sustituido por aire no discriminó en 6 de 6 celdas; con aire en lugar del CT cambiaron 0 de 2 respuestas en sample, 2 de 6 en gate y 1 de 4 en heldout.
- Dos controles (posiciones, consultas de máscara) sí fallaron como se esperaba en todas las celdas ejecutadas.
- Hueco conocido en el scorer: umbraliza los logits de máscara sin comprobarlos, por lo que un vóxel NaN contaría como fondo, y usa `min()` de Python sobre los PCC por caso, que puede descartar un NaN. Una comprobación aparte del 2026-12-31 no encontró NaN ni inf en el fichero de resultados ni en los 88 ficheros de salida almacenados.
- Restricciones de licencia: Apache 2.0, pero con la advertencia de uso solo investigador y no clínico del propio autor.
- El repositorio no tiene descargas ni likes y fue creado el 2026-12-31; no hay evidencia de uso en producción.
- No se documentan sesgos, idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/holoct-p150
- Modelo original HoloCT-4B: https://huggingface.co/Alibaba-DAMO-Academy/HoloCT-4B
- Repositorio del port: https://github.com/1c99/holoct-p150
- Repositorio upstream de HoloCT: https://github.com/alibaba-damo-academy/HoloCT
- tt-metal: https://github.com/tenstorrent/tt-metal
- Pruebas preregistradas: `docs/GATES_PREREG.md` (en el repositorio del port)
- Resultados de la comprobación v2: `packaging/evidence/p150/wavefive-r7-9700x/cleanroom-v2/results.json`
- Comprobación de valores finitos: `packaging/evidence/p150/wavefive-r7-9700x/cleanroom-v2/finite_check_2026-12-31.json`
- Benchmarks: `packaging/evidence/p150/wavefive-r7-9700x/bench.accurate.json`, `bench.fast.json` y `platform.json`
- arXiv: 2611.06471 (referenciado en los tags del repositorio)
