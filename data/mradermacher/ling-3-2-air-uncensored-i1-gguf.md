# mradermacher/Ling-3.2-air-Uncensored-i1-GGUF

## Resumen

Ling-3.2-air-Uncensored-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo hletrd/Ling-3.2-air-Uncensored, una variante «abliterated» y sin censura de la familia Ling 3.2 air. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 127.486.405.600 parámetros totales según los metadatos del Hub, distribuido en ficheros GGUF con distintos niveles de compresión y orientado a inferencia local y conversacional en inglés.

El interés de esta ficha radica en que combina un modelo MoE de gran tamaño con cuantizaciones que van desde los 25,9 GB (i1-IQ1_S) hasta los 77,1 GB (i1-Q4_K_M), lo que permite desplegarlo en hardware muy distinto según la tolerancia a pérdida de calidad. Las cuantizaciones se han generado con imatrix (importance matrix) y el sufijo i1 de mradermacher, una metodología que busca minimizar el impacto de la cuantización en los pesos más sensibles.

La relevancia actual es alta porque permite ejecutar localmente un MoE de 127B en configuraciones consumer o de gama alta con VRAM limitada, y porque la línea Ling 3.2 air se sitúa como una de las alternativas MoE de ingeniería china accesible a millones de descargas (90.954 descargas registradas en el repositorio). La licencia MIT y las etiquetas vllm y sglang indican compatibilidad con servidores de inferencia de alto rendimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix) en IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero imatrix) |

## Arquitectura y entrenamiento

El modelo base es hletrd/Ling-3.2-air-Uncensored, derivado de la familia Ling 3.2 y sometido a un proceso de «abliteration» para reducir el comportamiento de rechazo (refusal behavior). Según la model card, es un MoE de aproximadamente 127,5 miles de millones de parámetros en total, aunque no se especifica el número de parámetros activos por token. La arquitectura es de tipo Mixture-of-Experts, lo que explica que, pese al tamaño total, las cuantizaciones IQ1/IQ2 puedan mantenerse en rangos de 25-45 GB.

Las cuantizaciones se generaron con imatrix (importance matrix) y la metodología i1 de mradermacher, que ajusta el nivel de compresión por tensor según su importancia relativa, mejorando la calidad frente a cuantizaciones estándar de tamaño comparable. La model card incluye la etiqueta fp8 y las etiquetas vllm y sglang, lo que sugiere soporte para inferencia con precisiones reducidas en esos servidores. No se han publicado en la información proporcionada detalles sobre el dataset de entrenamiento, el número de tokens, el proceso de RLHF/DPO ni innovaciones técnicas concretas más allá de la cuantización imatrix y el abliteration.

La model card también indica que es un «vision model» y que los ficheros mmproj (si existen) se encuentran en el repositorio estático de cuantizaciones: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-GGUF. No obstante, las etiquetas del repositorio no listan vision explícitamente, por lo que la capacidad multimodal no está confirmada en la ficha.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas de chat orientadas a diálogo multi-turno.
- Comportamiento «uncensored» o abliterated: menor tendencia al rechazo de peticiones.
- Inferencia compatible con vllm y sglang (etiquetas del repositorio), además de llama.cpp/Ollama por el formato GGUF.
- Soporte potencial de visión si se usa junto al fichero mmproj del repositorio estático (según la model card).
- Capacidad de razonamiento general propia de un modelo MoE de 127B parámetros, no cuantificada en benchmarks en la información disponible.
- No se dispone de información sobre tool calling, function calling, agentes, capacidades multilingües adicionales ni modos especiales de pensamiento.

## Casos de uso

- Investigación de seguridad y alineación: desplegar un modelo sin rechazo permite estudiar comportamientos marginales y evaluar filtros de seguridad sin que el propio modelo bloquee las respuestas.
- Redacción creativa y ficción sin restricciones temáticas: para autores que necesitan explorar narrativas oscuras o temas sensibles sin que el modelo termine rechazando la petición.
- Pruebas de robustez de filtros en producción: usar un modelo potencialmente tóxico como fuente adversarial para validar sistemas de moderación y clasificación de contenido.
- Inferencia local en equipos con VRAM limitada: las cuantizaciones i1-Q4_K_S (72,5 GB) o i1-IQ4_XS (68,1 GB) permiten ejecutar un MoE de 127B en configuraciones multi-GPU de consumo o servidores con 80 GB de VRAM.
- Servidores de alto rendimiento con vllm o sglang: las etiquetas del repositorio y el soporte fp8 lo hacen adecuado para despliegue con batching de peticiones en GPU de centro de datos.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 20 variantes desde IQ1_S hasta Q4_1, lo que permite analizar la curva calidad-tamaño y elegir el punto de equilibrio.
- Educación e investigación lingüística en inglés: generación de texto expositivo y análisis de modelos MoE de gran escala sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según la cuantización: de ~25,9 GB (i1-IQ1_S) a ~77,1 GB (i1-Q4_K_M); la recomendación práctica por equilibrio tamaño/calidad suele ser i1-Q4_K_S (~72,5 GB) o i1-IQ4_XS (~68,1 GB), según la propia model card.
- La cuantización i1-IQ1_S (25,9 GB) y i1-IQ1_M (28,8 GB) caben en GPUs de consumo de gama muy alta (RTX 4090 de 24 GB no alcanza; se necesita multi-GPU o una GPU profesional de 32-48 GB) y en Apple Silicon con memoria unificada ≥32 GB.
- Para cuantizaciones Q4_K_M en adelante se recomienda multi-GPU (por ejemplo, 2x A100 40GB, 2x H100 o configuración equivalente con ≥80 GB totales).
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vllm y sglang para el modelo base o versiones fp8 según las etiquetas del repositorio; transformers como librería declarada.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño total del repositorio: 1342,1 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Ling-3.2-air-Uncensored-i1-GGUF | ~127,5B totales (MoE) | no disponible | MIT | GGUF | Este modelo; sin benchmarks publicados |
| mradermacher/Ling-3.2-air-Uncensored-GGUF (cuantizaciones estáticas) | ~127,5B totales (MoE) | no disponible | MIT | GGUF | Mismo modelo base; incluye mmproj para visión según la model card |
| hletrd/Ling-3.2-air-Uncensored | ~127,5B totales (MoE) | no disponible | MIT (según base) | safetensors (presumible) | Modelo base sin cuantizar; acceso con gate de edad de 18 años |
| Otros MoE de la familia Ling 3.2 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas concretas |

No se dispone de otras alternativas comparables en la información proporcionada con parámetros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- El modelo es explícitamente «uncensored» y su comportamiento de rechazo está reducido según la model card: puede producir contenido ofensivo, incorrecto o inseguro, y no incorpora filtro de seguridad integrado.
- La model card exige tener al menos 18 años y prohíbe el contenido sexual con menores; el uso debe ser conforme a la ley.
- Riesgo de alucinación: no se han publicado benchmarks, pero los modelos abliterated suelen degradar su precisión al reducir el comportamiento de rechazo; debe validarse antes de usar en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitación de idioma: solo inglés (etiqueta «en»); no está confirmado el soporte multilingüe.
- La cuantización IQ1 e IQ2 pierde calidad notablemente según la propia model card (indicaciones como «for the desperate», «mostly desperate», «very low quality»); para uso serio se recomienda Q4_K_S o superior.
- Requiere fichero mmproj para las capacidades de visión; este se encuentra en el repositorio estático, no en este repositorio de cuantizaciones i1.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías y de filtro de seguridad traslada toda la responsabilidad al desplegador.
- No se dispone de longitud de contexto ni de parámetros activos del MoE, por lo que no puede garantizarse el rendimiento en tareas de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-GGUF
- Página de resumen de mradermacher: https://hf.tst.eu/model#Ling-3.2-air-Uncensored-i1-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
