# benANONYMOUS/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una compilación en formato GGUF derivada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante concreta la publica el usuario benANONYMOUS a partir del checkpoint cuantizado ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, e incorpora una modificación de "abliteración" (eliminación selectiva de la dirección de rechazo) sobre un subconjunto de capas residuales intermedias, orientada a reducir las negativas del modelo a generar cierto tipo de contenido.

El modelo conserva la arquitectura MoE del original, con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token (de ahí el sufijo A3B), lo que permite un coste de inferencia por token relativamente bajo para su tamaño total. La build publicada está pensada para GPUs de consumo: incluye cuantizaciones IQ3_XXS (unos 14 GB en GPU) e IQ2_S (unos 11,9 GB), lo que la hace desplegable en tarjetas de 16 GB y 12 GB respectivamente.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos MoE eficientes, cuantización de precisión mixta con tipos GGML específicos por tensor, y variantes "uncensored" que modifican el comportamiento de alineación del modelo base. Es importante señalar que se trata de una build de terceros, no oficial, y que la información disponible sobre rendimiento y evaluación es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con capa de borrador MTP (multi-token prediction) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | aproximadamente 3 000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (14,03 GB en GPU), IQ2_S (11,88 GB en GPU); tipos GGML RCO por tensor |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Incluye una capa de borrador MTP (multi-token prediction) de 30 tensores en Q4_K, destinada a decodificación especulativa y aceleración de generación. La build de benANONYMOUS hereda la cuantización GSQ-RCO del checkpoint ISTA-DASLab y aplica una "abliteración quirúrgica" sobre 78 tensores escritores de residuo de las capas L8–L33 (26 capas × 3 escritores), reproyectados desde BF16 sin pérdida mediante una receta Rank-2 denominada P3 y re-codificados a tipos GGML RCO exactos por tensor. Los 833 tensores restantes de 911 se mantienen byte-idénticos al upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La model card del autor de esta build se centra en los detalles del proceso de cuantización y abliteración, no en el entrenamiento del modelo base. La innovación técnica destacable de esta variante es el "transplante de tensores" de precisión mixta con auditoría blake2b y delta de tamaño de ±0 bytes, así como la sincronización in-place de los pesos MTP oficiales (30/30 tensores, ±0 B) respecto a Qwen/Qwen4-35B-A3B.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento multi-paso y conversación multi-turno (heredado del modelo base).
- Generación de código y matemáticas (capacidad esperada del modelo base, no verificada en esta build).
- Soporte de decodificación especulativa mediante la capa MTP incluida.
- Comportamiento "uncensored" o "abliterated": reducción de rechazos ante ciertas peticiones, orientada a contenido que el modelo base declinaría.
- Compatibilidad con llama.cpp y ecosistema GGUF.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Despliegue en GPU de consumo para generación de texto: la cuantización IQ2_S (11,88 GB) permite ejecutar el modelo en tarjetas de 12 GB, y la IQ3_XXS (14,03 GB) en tarjetas de 16 GB, usando llama.cpp con offload completo a GPU.
- Investigación sobre alineación y abliteración: la build permite estudiar el efecto de modificar 78 tensores residuales intermedios sobre el comportamiento de rechazo, comparándola con el checkpoint upstream byte-idéntico en el resto de tensores.
- Generación creativa sin restricciones de contenido: útil para escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría, siempre con revisión humana.
- Prototipado de asistentes conversacionales en inglés y chino: el modelo cubre ambos idiomas y puede integrarse en aplicaciones de chat mediante llama.cpp o servidores compatibles.
- Experimentación con decodificación especulativa: la capa MTP incluida permite medir aceleraciones de throughput en pipelines de inferencia locales.
- Evaluación de cuantizaciones de precisión mixta: investigadores pueden comparar la calidad de IQ2_S e IQ3_XXS frente al BF16 original en tareas de razonamiento y generación.
- Despliegue en entornos con recursos limitados: al ser MoE con 3B activos, el coste por token es bajo comparado con un denso de 35B, lo que favorece su uso en estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,03 GB para IQ3_XXS (recomendado 16 GB de VRAM) y 11,88 GB para IQ2_S (recomendado 12 GB de VRAM).
- GPU recomendadas para IQ3_XXS: RTX 4080, RTX 4090, RTX 5080, A4000 de 16 GB o superiores.
- GPU recomendadas para IQ2_S: RTX 3060 de 12 GB, RTX 4070, RTX 5070 y similares.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB y 16 GB con las cuantizaciones indicadas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y servidores compatibles con GGUF como llama-server; Ollama podría cargarlo si se importa el GGUF, aunque no está confirmado en la información.
- Latencia y throughput: no disponibles. La capa MTP de 30 tensores está pensada para decodificación especulativa y debería mejorar el throughput, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (esta build) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B | ~3B | no disponible | Apache 2.0 | safetensors (presumible) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada. La diferencia principal entre ellas es el grado de modificación de pesos: la build oficial no está abliterada, la de ISTA-DASLab aplica cuantización GSQ-RCO, y la de benANONYMOUS añade la abliteración selectiva sobre L8–L33.

## Limitaciones y advertencias

- Modelo de terceros: no es una publicación oficial de Qwen; la calidad y seguridad dependen del proceso de abliteración del autor.
- La abliteración puede degradar capacidades de razonamiento, coherencia o seguridad, y no se han publicado evaluaciones que cuantifiquen ese impacto.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado al haberse reducido los mecanismos de rechazo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible en la información; conviene verificarla antes de usarla en tareas de contexto largo.
- Riesgo de alucinación inherente a los modelos de lenguaje, no mitigado por esta build.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated conlleva responsabilidad legal y reputacional sobre el contenido generado.
- No se han publicado benchmarks ni cifras de latencia/throughput; no se recomienda su uso en producción sin evaluación propia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/benANONYMOUS/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante hermana del autor (UD-GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante hermana del autor (Strata): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante hermana del autor (Basalt NVFP4): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Paper citado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper citado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
