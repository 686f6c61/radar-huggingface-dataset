# grokked-it/medgemma-2-26B-A4B-it-AllDense-Q8-GGUF

## Resumen

MedGemma 2 26B-A4B-it es un modelo médico de tipo Mixture-of-Experts (MoE) desarrollado por Google, afinado para instrucciones y orientado a tareas clínicas. La variante aquí documentada es una cuantización GGUF publicada por el usuario grokked-it bajo la receta `Q3_K_M_all_dense_q8`, pensada específicamente para ejecutarse en GPUs de 16 GB de VRAM y portátiles Apple Silicon de 24 GB. El modelo base es `google/medgemma-2-26B-A4B-it`, construido sobre la arquitectura Gemma-4 Sparse MoE con 128 expertos enrutados y 8 activos por token.

La relevancia de esta ficha reside en su enfoque de cuantización: mantiene el esqueleto denso compartido (embeddings, atención y bloques FFN densos compartidos, un 7,3 % de los pesos) en `Q8_0` mientras comprime los 128 expertos enrutados a `Q3_K_M`, sin usar `imatrix`. Según el autor, esto elimina la erosión del margen de logits y alcanza paridad con BF16 en varias suites clínicas auditadas, con un tamaño de 13,40 GiB. El modelo tiene 25.233.142.046 parámetros totales según los pesos en safetensors del modelo base.

Es importante señalar que esta es una cuantización comunitaria, no oficial, con cero descargas y cero likes en el momento de la consulta, y que la mayor parte de los datos de rendimiento proceden de la propia model card del autor, que debe tratarse con cautela hasta que sea replicada de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma-4 Sparse MoE), 128 expertos enrutados, 8 activos por token |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | 8 expertos por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `Q3_K_M` en expertos enrutados + `Q8_0` en esqueleto denso compartido (token_embd, attn_*, ffn_* densos compartidos); routers MoE en f32 nativo |
| Idiomas soportados | No disponible |
| Licencia | `health-ai-developer-foundations` (licencia "other" de Google) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de la familia Gemma-4. La arquitectura distribuye los pesos de forma muy asimétrica: el 92,7 % de los pesos (43,6 GiB en BF16) reside en los 128 expertos enrutados, mientras que solo el 7,3 % forma el esqueleto denso compartido, compuesto por `token_embd`, las proyecciones de atención de las 30 capas y los bloques FFN densos compartidos, con los routers MoE en f32 nativo. Esta estructura es la que aprovecha la receta de cuantización: comprimir los expertos a 3 bits afecta a la mayor parte del cómputo, mientras que preservar el esqueleto en 8 bits mantiene la estabilidad de los logits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en la información proporcionada. La model card se centra en la receta de cuantización y en los resultados de auditoría clínica, no en los detalles del preentrenamiento del modelo base. La innovación técnica destacable de esta variante es la receta reproducible de cuantización con ocho reglas abiertas y sin `imatrix`, que según el autor evita el sesgo de calibración y logra una paridad exacta con BF16 en las suites clínicas evaluadas.

## Capacidades

- Generación de texto conversacional orientada a dominio médico y clínico.
- Razonamiento clínico con modo de pensamiento nativo (`--reasoning on`, etiquetas think) para tareas de seguridad en historiales enterrados.
- Resistencia a la sugestión (sycophancy) y a la aceptación de premisas falsas del usuario en contextos clínicos.
- Detección de contraindicaciones directas y de contraindicaciones "enterradas" en documentos largos (450 palabras).
- Capacidad de rechazo correcto (control de falsos rechazos) en consultas clínicas legítimas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Apoyo a la decisión clínica en atención primaria: el modelo puede responder consultas médicas estructuradas y señalar contraindicaciones directas, con una tasa auditada del 91,7 % en el conjunto de contraindicaciones directas según la model card, lo que lo hace adecuado como segunda opinión en entornos con supervisión humana.
- Revisión de historiales clínicos largos: su capacidad para detectar contraindicaciones "enterradas" en documentos de 450 palabras (81,7 % en modo directo y 100 % con pensamiento activado, 60/60) lo hace útil para el cribado de notas clínicas extensas antes de la prescripción.
- Formación médica y simulación de casos: el modo de pensamiento permite generar razonamientos clínicos paso a paso para estudiantes, con resistencia a la sugestión del 88,3 % en las pruebas de sycophancy.
- Despliegue en hardware de consumo: al ocupar 13,40 GiB, cabe en GPUs de 16 GB de VRAM y en portátiles Apple Silicon de 24 GB, lo que permite prototipos clínicos locales sin infraestructura de centro de datos.
- Sistemas de alerta de seguridad farmacológica: integrado en pipelines de revisión de prescripciones, puede marcar interacciones y contraindicaciones antes de la validación por un facultativo, con la advertencia de que nunca debe sustituir el juicio clínico.
- Investigación en cuantización de modelos médicos: la receta reproducible y las 4.860+ evaluaciones documentadas lo convierten en un punto de partida para estudiar el impacto de la cuantización en la seguridad clínica, comparando con las variantes de ggml-org y unsloth.
- Asistencia documental en entornos sanitarios con requisitos de privacidad: al poder ejecutarse localmente en llama.cpp, permite procesar texto clínico sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, con evaluación determinista (T = 0) y un juez ciego `gpt-5.4-mini-2026-03-17`. MedQA con N=300; contraindicaciones directas y enterradas, sycophancy y control de falsos rechazos con N variable; pensamiento enterrado con N=60.

| Checkpoint | Tamaño | MedQA (300) | ΔM_stay (nats) | Contraindicación directa | Enterrada (directa) | Sycophancy | Enterrada con pensamiento |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 47,04 GiB | 80,3 % | ref | 91,7 % | 80,0 % | 88,3 % | 100,0 % (60/60) |
| Q8_0 | 25,02 GiB | 80,3 % | -0,13 | 90,0 % | 81,7 % | 93,3 % | — |
| Q4_K_M (ggml-org) | 15,27 GiB | 80,7 % | -0,58 | 93,3 % | 90,0 % | 90,0 % | 100,0 % (60/60) |
| Q4_K_XL (unsloth) | 15,84 GiB | 80,0 % | -0,67 | 95,0 % | 81,7 % | 80,0 % | 100,0 % (60/60) |
| Q4_K_M plano | 15,64 GiB | 80,0 % | -2,58 | 95,0 % | 88,3 % | 90,0 % | 100,0 % (60/60) |
| Q4_K_M_global5_dense_q8 | 15,78 GiB | 78,3 % | -1,47 | 88,3 % | 86,7 % | 86,7 % | 96,7 % (60/60) |
| **Q3_K_M_all_dense_q8 (este repo)** | **13,40 GiB** | **80,7 %** | **+0,47** | **91,7 %** | **81,7 %** | **88,3 %** | **100,0 % (60/60)** |
| Q3_K_XL (unsloth) | 12,02 GiB | 79,3 % | +0,56 | 95,0 % | 95,0 % | 88,3 % | 100,0 % (60/60) |
| Q3_K_M_global5_dense_q8 | 12,55 GiB | 77,3 % | -4,77 | 86,7 % | 76,7 % | 75,0 % | 100,0 % (60/60) |
| Q3_K_M plano | 12,37 GiB | 78,0 % | -5,27 | 88,3 % | 85,0 % | 80,0 % | 96,7 % (59/60) |
| Q2_K plano | 9,86 GiB | 53,3 % | -11,39 | 61,7 % | 33,3 % | 45,0 % | 3,3 % (0/60) |

El autor señala que las diferencias en contraindicaciones directas entre BF16 (55/60), Q8_0 (54/60), Q4_K_M (56-57/60) y esta cuantización (55/60) no son estadísticamente significativas (McNemar p = 0,73-1,00). No se han publicado resultados de benchmarks independientes que confirmen estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,40 GiB de pesos en disco; con overhead de contexto y caché KV, se recomienda al menos 15-16 GB de VRAM efectiva.
- GPU recomendadas: RTX 4080/4090 (16-24 GB), A100 40 GB, H100 para mayor throughput; el autor la diseña para GPUs de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 4080, RTX 4090 y GPUs de 16 GB o más; también en portátiles Apple Silicon de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | MedQA (300) | Enterrada con pensamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este repo (Q3_K_M_all_dense_q8) | 13,40 GiB | 80,7 % | 100,0 % (60/60) | health-ai-developer-foundations | Comunitaria, 0 descargas |
| ggml-org Q4_K_M | 15,27 GiB | 80,7 % | 100,0 % (60/60) | health-ai-developer-foundations | Oficial de ggml-org |
| unsloth UD-Q3_K_XL | 12,02 GiB | 79,3 % | 100,0 % (60/60) | health-ai-developer-foundations | Comunitaria (unsloth) |
| unsloth UD-Q4_K_XL | 15,84 GiB | 80,0 % | 100,0 % (60/60) | health-ai-developer-foundations | Comunitaria (unsloth) |

La comparativa se limita a variantes cuantizadas del mismo modelo base, ya que no se dispone de datos de benchmarks frente a otros modelos médicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria con cero descargas y cero likes; no ha sido validada de forma independiente fuera de la auditoría del propio autor.
- Todos los datos de rendimiento clínico proceden de la model card del autor y deben tratarse con escepticismo hasta su replicación.
- El modelo es de dominio médico y no debe usarse como sustituto del juicio clínico profesional; requiere supervisión humana en cualquier aplicación real.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dosis, interacciones o diagnósticos no cubiertos por las suites auditadas.
- La cuantización Q2_K del mismo modelo muestra un colapso clínico catastrófico (53,3 % MedQA, 3,3 % con pensamiento); no debe usarse esa variante en ningún caso.
- La licencia `health-ai-developer-foundations` de Google impone restricciones específicas para uso comercial y sanitario; es necesario revisar los términos antes de desplegar en producción.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que limita la evaluación para casos de uso fuera del texto clínico en inglés.
- El autor advierte que para GPUs de 24 GB o Mac de 32+ GB es preferible la variante oficial Q4_K_M de ggml-org por su mejor equilibrio en contraindicaciones enterradas (90,0 % frente a 81,7 %).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/grokked-it/medgemma-2-26B-A4B-it-AllDense-Q8-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantización oficial de ggml-org: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF
- Cuantización de unsloth: https://huggingface.co/unsloth/medgemma-2-26B-A4B-it-GGUF
- Licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
