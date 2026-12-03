# mradermacher/ROMA-7B-i1-GGUF

## Resumen

ROMA-7B es un modelo multimodal de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) desarrollado por GeWu-Lab y publicado en Hugging Face bajo licencia Apache 2.0. A diferencia de los modelos visión-lenguaje convencionales, ROMA está diseñado para robótica y percepción activa: combina entradas visuales, táctiles y de audio para razonar sobre el entorno físico y guiar tareas de manipulación. Esta ficha describe la versión cuantizada en GGUF publicada por mradermacher bajo el identificador `mradermacher/ROMA-7B-i1-GGUF`, que incluye cuantizaciones con imatrix (i1) desde IQ1_S hasta Q6_K.

La relevancia de esta publicación radica en que permite ejecutar un modelo de robótica multimodal de 7B en hardware de consumo mediante llama.cpp y derivados, algo imposible con los pesos originales en precisión completa. El repositorio ocupa 89 GB en total al albergar todas las variantes de cuantización, aunque cada fichero individual pesa entre 2,0 GB (IQ1_S) y 6,4 GB (Q6_K).

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada: la model card del cuantizador remite al modelo base `GeWu-Lab/ROMA-7B` y no detalla composición del dataset ni resultados de evaluación. Los datos que se ofrecen a continuación provienen de los metadatos de Hugging Face y de la model card del repositorio GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal transformer con entradas visual, táctil y de audio; detalles internos no publicados en la información disponible) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix y variantes estáticas en el repo hermano) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna en la información proporcionada. Los metadatos indican que el modelo es multimodal con modalidades visual, táctil y de audio, orientado a robótica y percepción activa, y que se ejecuta con la librería transformers en su forma original. El pipeline declarado en Hugging Face es `robotics`. No se especifican número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta publicación concreta es la cuantización: mradermacher ha generado cuantizaciones i1 (con fichero imatrix de 0,1 GB) que mejoran la calidad respecto a las cuantizaciones estáticas equivalentes en tamaño. El autor advierte que los ficheros mmproj (proyección multimodal) no están en este repositorio sino en el repositorio estático `mradermacher/ROMA-7B-GGUF`, un detalle crítico para usar las capacidades multimodales con llama.cpp.

## Capacidades

- Procesamiento multimodal de imágenes, señales táctiles y audio, según los tags del repositorio.
- Orientación a robótica y percepción activa: el pipeline declarado es `robotics`.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, matemáticas o generación de código.
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Manipulación robótica con retroalimentación táctil: el modelo acepta entradas táctiles además de visuales, lo que permite integrarlo en bucles de control donde el robot ajusta la fuerza de agarre según la señal del sensor. Es el caso de uso central declarado por los tags del repositorio.
- Percepción activa en entornos físicos: al combinar visión y audio, puede emplearse para decidir qué zona del entorno inspeccionar a continuación en tareas de exploración o localización de objetos.
- Investigación en robótica de bajo presupuesto: las cuantizaciones Q4_K_M (4,8 GB) e IQ4_XS (4,3 GB) permiten ejecutar el modelo en una GPU de consumo de 8-12 GB, facilitando experimentos académicos sin acceso a clústeres.
- Prototipado rápido de pipelines multimodal-robótica: al estar en GGUF, se integra con llama.cpp y Ollama para validar ideas antes de pasar al modelo en precisión completa.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 24 variantes i1, lo que permite medir el impacto de la cuantización en tareas de percepción táctil y visual con un mismo modelo base.
- Despliegue en entornos con recursos limitados: la variante IQ2_M (2,9 GB) cabe en GPUs de 4 GB, útil para robots embebidos o sistemas de borde donde el espacio es crítico.
- Docencia y divulgación: sirve para explicar modelos multimodales no convencionales (táctil, audio) con un coste de hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,5 y 3 GB para IQ1_S/IQ2_XXS, en torno a 5-6 GB para Q4_K_M, y 7-8 GB para Q6_K, considerando overhead de contexto y del proyector multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las variantes de mayor calidad; A100/H100 solo si se necesita throughput alto o el modelo base en precisión completa.
- Cabe en GPU de consumo: sí, desde una GTX 1650 4 GB con IQ1/IQ2 hasta una RTX 4090 con Q6_K.
- Opciones de despliegue: llama.cpp, Ollama y otros frontends compatibles con GGUF; el modelo base usa transformers. Para las capacidades multimodales es necesario descargar los ficheros mmproj del repositorio estático `mradermacher/ROMA-7B-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de robótica multimodal con entradas táctiles en la documentación consultada. Como referencia de tamaño, se incluyen alternativas multimodales de 7B ampliamente conocidas, aunque no comparten la modalidad táctil:

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| ROMA-7B (esta ficha) | 7,6 B | no disponible | visión, táctil, audio | Apache 2.0 | sí (i1) |
| Qwen2.5-VL-7B | 7-8 B | no disponible en esta ficha | visión, texto | Apache 2.0 | sí |
| LLaVA-1.6-7B | 7 B | no disponible en esta ficha | visión, texto | Apache 2.0 | sí |

La comparación de rendimiento no es posible porque no hay benchmarks publicados de ROMA-7B en la información disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- No hay benchmarks publicados, por lo que no se puede verificar su calidad frente a alternativas.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; el propio autor marca IQ1_S como "for the desperate" y Q2_K_S como "very low quality".
- Los ficheros mmproj no están en este repositorio: sin ellos, las capacidades multimodales no funcionan en llama.cpp.
- El repositorio completo ocupa 89 GB; conviene descargar solo la variante necesaria.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por tratarse de un modelo de lenguaje de 7B.
- Aunque la licencia es Apache 2.0, el uso en robótica real requiere validación de seguridad independiente; el modelo no está certificado para aplicaciones críticas.
- La fecha de creación del repositorio (2026-10-17) y la de actualización (2026-11-27) sugieren un proyecto reciente con poca validación comunitaria (1 like, 4103 descargas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ROMA-7B-i1-GGUF
- Repositorio de cuantizaciones estáticas y mmproj: https://huggingface.co/mradermacher/ROMA-7B-GGUF
- Modelo base: https://huggingface.co/GeWu-Lab/ROMA-7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#ROMA-7B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
