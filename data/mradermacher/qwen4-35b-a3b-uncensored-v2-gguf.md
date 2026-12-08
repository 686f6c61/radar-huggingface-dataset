# mradermacher/Qwen4-35B-A3B-Uncensored-v2-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v2-GGUF es una compilación de cuantizaciones estáticas en formato GGUF del modelo base InterpreticAI/Qwen4-35B-A3B-Uncensored-v2, un derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) y aproximadamente 56.400 millones de parámetros totales. La nomenclatura "35B-A3B" indica que el modelo activa alrededor de 3.000 millones de parámetros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de la comunidad.

La particularidad del modelo es su carácter "uncensored": el autor original (InterpreticAI) ha eliminado o reducido los mecanismos de rechazo y censura política del modelo base, orientándolo a usos donde se requiere baja interferencia en las respuestas. Esto lo hace relevante para investigación sobre alineación, evaluación de sesgos y aplicaciones donde la moderación automática resulta contraproducente, pero introduce riesgos importantes para despliegues en producción orientados al público general.

El repositorio ofrece 11 cuantizaciones estáticas (desde Q2_K hasta Q8_0) más dos ficheros mmproj, lo que sugiere soporte multimodal de visión. Con 7.956 descargas y un tamaño de repo de 413 GB, está pensado para despliegue local con llama.cpp y derivados. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), según nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (≈56,4 B) |
| Parametros activos | ≈3 B por token (según nomenclatura "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors/transformers |
| Tamano del repo | 413,0 GB |
| Descargas | 7.956 |
| Creado | 2026-12-05 |
| Actualizado | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base es InterpreticAI/Qwen4-35B-A3B-Uncensored-v2, un derivado de la familia Qwen4. La etiqueta "A3B" en el nombre indica una arquitectura Mixture of Experts en la que, pese a contar con unos 56.400 millones de parámetros totales, solo se activan aproximadamente 3.000 millones por token durante la inferencia. Esta configuración permite obtener la capacidad de un modelo grande con un coste de cómputo y memoria activa mucho menor, aunque el peso total sigue requiriendo espacio en VRAM o RAM equivalente al tamaño completo de los parámetros en la cuantización elegida.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La etiqueta "uncensored" y el tag "political-censorship" sugieren que el ajuste del modelo base buscó reducir los rechazos y la censura política, probablemente mediante fine-tuning sobre datasets filtrados o mediante abliteration (eliminación de direcciones de rechazo). No se confirma el método exacto. Los ficheros mmproj indican que el modelo base incorpora un codificador visual, por lo que se trata de un modelo multimodal, aunque no se detalla la arquitectura del componente de visión.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento y respuesta a instrucciones, con menor tasa de rechazos que el modelo base original.
- Capacidad multimodal de visión, inferida por la presencia de ficheros mmproj (Q8_0 y f16) en el repositorio.
- Posible soporte de tool calling y function calling, no confirmado explícitamente en la información disponible.
- Capacidad de agentes y razonamiento multi-paso: no confirmada en la información disponible.
- Multilingüismo: limitado a inglés según la model card; no se declaran otros idiomas.
- Modo "thinking": no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo varía el comportamiento de un LLM al eliminar mecanismos de rechazo, comparando respuestas frente al modelo base original en tareas sensibles.
- Evaluación de sesgos y robustez: útil para medir la tasa de respuestas no filtradas y diseñar contramedidas en pipelines de moderación propios.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa donde el modelo base podría rechazar ciertos temas; el contexto largo (no confirmado) ayudaría en documentos extensos.
- Análisis de documentos con componente visual: gracias a los ficheros mmproj, puede procesar imágenes junto a texto para tareas de descripción o extracción de información, siempre que se valide su calidad.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB) permiten ejecución en equipos con 48 GB de VRAM o con RAM suficiente vía llama.cpp, útil para prototipado offline.
- Entorno de pruebas de seguridad: sirve como modelo "rojo" para testear sistemas de moderación y filtros de contenido antes de desplegar modelos alineados en producción.
- Fine-tuning posterior sobre dominio específico: al ser Apache 2.0 y estar disponible en GGUF, puede servir de base para adaptaciones con LoRA en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ≈25,7 GB; Q3_K_M ≈29,6 GB; IQ4_XS ≈31,8 GB; Q4_K_M ≈36,7 GB; Q5_K_M ≈41,6 GB; Q6_K ≈51,8 GB; Q8_0 ≈60,4 GB (más overhead de contexto).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas (Q6_K, Q8_0); RTX 4090 24 GB no es suficiente para el modelo completo, pero puede ejecutarse con offloading parcial a RAM o con cuantizaciones Q2/Q3 en configuraciones multi-GPU.
- Consumer GPU: posible en RTX 3090/4090 (24 GB) solo con offloading a RAM del sistema, lo que reduce drásticamente el throughput; más viable en configuraciones de 2×24 GB o 48 GB combinados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato; requerirían el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser MoE con ~3 B activos, el throughput por token debería ser superior al de un denso de 56 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v2 (este) | ≈56,4 B | ≈3 B | no disponible | Apache 2.0 | GGUF, safetensors |
| Qwen4-35B-A3B (base, sin uncensor) | ≈56,4 B | ≈3 B | no disponible | no disponible | safetensors |
| Modelos MoE de tamaño similar (p. ej. Mixtral 8x7B) | ≈46,7 B | ≈12,9 B | 32k | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad. Los datos del modelo base Qwen4-35B-A3B no están confirmados más allá de lo que sugiere la nomenclatura.

## Limitaciones y advertencias

- Modelo "uncensored": reduce deliberadamente los rechazos y la moderación, por lo que puede generar contenido sensible, ofensivo o políticamente sesgado. No recomendado para aplicaciones orientadas al público sin capas de moderación externas.
- Sesgos conocidos: al derivar de Qwen4, hereda los sesgos del corpus original, además de los introducidos por el proceso de "uncensoring", que puede amplificar posturas políticas o culturales concretas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en modelos con censura eliminada el riesgo de respuestas inventadas o afirmaciones no verificadas puede aumentar.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Contexto: longitud de contexto no disponible; conviene validarla empíricamente antes de usarla en tareas de documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado; el modelo base puede tener condiciones adicionales no reflejadas en este repo.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- Tamaño del repo (413 GB) y del modelo completo: requiere planificación de almacenamiento y ancho de banda considerables.
- No se documenta el método exacto de "uncensoring" ni si se preservaron las capacidades de tool calling o agentes del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v2-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v2-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v2-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
