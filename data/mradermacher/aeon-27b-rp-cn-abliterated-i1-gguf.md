# mradermacher/AEON-27B-RP-cn-abliterated-i1-GGUF

## Resumen

AEON-27B-RP-cn-abliterated-i1-GGUF es la versión cuantizada en formato GGUF del modelo AEON-27B-RP-cn-abliterated, un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) afinado para roleplay (RP) en chino y sometido a un proceso de "abliteration" que elimina las capas de rechazo del modelo. El modelo base original fue desarrollado por el usuario don0ox1 y esta versión cuantizada la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face. La relevancia de esta ficha radica en que ofrece un conjunto completo de cuantizaciones (desde IQ1_S hasta Q6_K) para ejecutar un modelo de 27B en hardware de consumo, algo imposible con los pesos originales en precisión completa.

El modelo se etiqueta como basado en Qwen3.5, lo que sugiere que parte de una arquitectura transformer de la familia Qwen, aunque no se especifica la variante exacta ni los detalles de contexto. Está especializado en diálogo de roleplay en chino, con etiquetas que indican "three-way-dialogue" y "first-time-realism", lo que apunta a un entrenamiento orientado a conversaciones multi-personaje y a respuestas realistas en primeras interacciones. Al estar "abliterated" y "uncensored", el modelo no aplica los filtros de seguridad habituales, lo que lo hace adecuado para narrativa adulta y escenarios creativos sin restricciones, pero también conlleva riesgos importantes de contenido inapropiado.

La versión i1-GGUF utiliza cuantizaciones con imatrix (importance matrix), que mejoran la calidad respecto a las cuantizaciones estáticas tradicionales, especialmente en rangos bajos de bits. El repositorio tiene un tamaño de 313,5 GB e incluye 24 variantes de cuantización más el archivo imatrix. La licencia es Apache 2.0, lo que permite uso comercial, aunque el contenido generado puede estar sujeto a restricciones legales según la jurisdicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3.5, según etiquetas; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más archivo imatrix) |
| Idiomas soportados | Chino (zh) principalmente; otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Qwen3.5, según las etiquetas del repositorio, con 27,3 mil millones de parámetros. No se dispone de información detallada sobre el número de capas, dimensiones ocultas, mecanismos de atención ni longitud de contexto en la información proporcionada. El modelo base don0ox1/AEON-27B-RP-cn-abliterated fue afinado mediante QLoRA (según la etiqueta "qlora") sobre un modelo Qwen3.5 preentrenado, con un enfoque específico en roleplay en chino. El proceso de "abliteration" consiste en eliminar o modificar las direcciones de activación asociadas al rechazo de contenido, de modo que el modelo deja de negarse a responder a solicitudes que un modelo alineado rechazaría.

El entrenamiento se orienta a tres aspectos destacados en las etiquetas: "three-way-dialogue" (diálogo a tres bandas, probablemente conversaciones con múltiples personajes), "first-time-realism" (realismo en primeras interacciones, posiblemente para evitar respuestas genéricas o repetitivas en el primer turno) y "uncensored" (sin censura). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización i1-GGUF utiliza una importance matrix (imatrix) generada a partir de datos de calibración, lo que mejora la fidelidad de las cuantizaciones de baja precisión respecto a las estáticas.

## Capacidades

- Generación de texto conversacional en chino, con especial énfasis en roleplay y narrativa interactiva.
- Diálogo multi-turno y multi-personaje (etiqueta "three-way-dialogue").
- Respuestas sin censura ni rechazo de contenido (abliterated/uncensored), incluyendo temas adultos o sensibles.
- Realismo en primeras interacciones (etiqueta "first-time-realism"), orientado a evitar clichés en el primer turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo chino confirmado; otros idiomas no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponible. La model card menciona que es un "vision model" y que los archivos mmproj estarían en el repositorio estático, pero no se confirma que esta versión i1-GGUF incluya proyección visual.

## Casos de uso

- Roleplay conversacional en chino: el modelo está afinado específicamente para interpretar personajes y mantener conversaciones multi-turno con coherencia narrativa, gracias a su entrenamiento en diálogo a tres bandas y su enfoque en realismo inicial. Se usaría con prompts de sistema que definan el personaje y el escenario.
- Narrativa interactiva y ficción colaborativa: adecuado para generar tramas ramificadas y diálogos entre múltiples personajes, aprovechando la etiqueta "three-way-dialogue" para gestionar conversaciones con más de dos interlocutores.
- Creación de contenido para juegos de rol de mesa o videojuegos narrativos: el modelo puede generar respuestas de PNJ (personajes no jugadores) en chino con tono realista y sin restricciones de contenido, integrándose en motores de diálogo mediante la API de llama.cpp u Ollama.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve como caso de estudio para analizar cómo la eliminación de capas de rechazo afecta a la generación de contenido sensible y a la coherencia general.
- Generación de diálogos para doblaje o subtitulado en chino: con la cuantización Q4_K_M (17,1 GB) puede ejecutarse en una GPU de 24 GB y generar líneas de diálogo con estilo natural para producción audiovisual.
- Prototipado rápido de chatbots de rol en entornos de consumo: las cuantizaciones IQ2_M (11,0 GB) o Q3_K_M (13,8 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, facilitando pruebas de concepto sin infraestructura de servidor.
- Fine-tuning posterior o experimentación con LoRA: el formato GGUF no es ideal para entrenamiento, pero el modelo base en safetensors permite adaptaciones adicionales; esta versión cuantizada sirve para evaluar el comportamiento antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, incluyendo overhead de contexto):
  - i1-IQ1_S (8,3 GB): ~9-10 GB VRAM.
  - i1-IQ2_M (11,0 GB): ~12-13 GB VRAM.
  - i1-Q3_K_M (13,8 GB): ~15-16 GB VRAM.
  - i1-Q4_K_M (17,1 GB): ~18-20 GB VRAM.
  - i1-Q5_K_M (19,7 GB): ~21-23 GB VRAM.
  - i1-Q6_K (22,5 GB): ~24-26 GB VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar; A100 40 GB o H100 para cuantizaciones altas con contexto largo; GPUs de 12 GB (RTX 3060, RTX 4070) para IQ2_M o Q3_K_S con contexto reducido.
- ¿Cabe en consumer GPU? Sí: las cuantizaciones IQ1-IQ3 caben en GPUs de 12-16 GB; Q4_K_M y Q5_K_M en GPUs de 24 GB; Q6_K en 24 GB con contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp; también servidores compatibles con endpoints (según etiqueta "endpoints_compatible"). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp para producción con GGUF.
- Latencia y throughput estimados: no disponibles. Dependen en gran medida de la GPU, la cuantización y la longitud de contexto; en una RTX 4090 con Q4_K_M se puede esperar un throughput de decenas de tokens por segundo, pero no se confirma en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AEON-27B-RP-cn-abliterated-i1-GGUF | 27,3B | No disponible | Apache 2.0 | GGUF | Roleplay en chino, abliterated, cuantizaciones i1 con imatrix |
| Modelo base don0ox1/AEON-27B-RP-cn-abliterated | 27,3B | No disponible | Apache 2.0 | Safetensors | Pesos originales sin cuantizar, mismo entrenamiento |
| Versión estática mradermacher/AEON-27B-RP-cn-abliterated-GGUF | 27,3B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas (sin imatrix), incluye posibles mmproj |
| Alternativas de roleplay en chino de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (roleplay en chino, ~27B, abliterated) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated y entrenado para roleplay sin censura, puede generar contenido estereotipado, ofensivo o sexualmente explícito; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar hechos, nombres o eventos; en roleplay esto es esperado, pero en usos informativos requiere verificación.
- Limitaciones de contexto o idioma: solo se confirma chino como idioma; el rendimiento en castellano u otros idiomas no está garantizado. La longitud de contexto no está documentada, lo que limita la planificación de conversaciones largas.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir leyes de difamación, obscenidad o protección de menores según la jurisdicción; el usuario es responsable del uso.
- Caveat importante para producción: las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad y coherencia; para producción se recomienda Q4_K_M o superior. Además, el modelo no incluye salvaguardas de seguridad, por lo que no es adecuado para aplicaciones orientadas al público sin moderación adicional.
- La model card menciona que es un "vision model", pero no se confirma que esta versión i1-GGUF incluya los archivos mmproj necesarios para visión; verificar en el repositorio estático antes de asumir capacidades multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AEON-27B-RP-cn-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/don0ox1/AEON-27B-RP-cn-abliterated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/AEON-27B-RP-cn-abliterated-GGUF
- Página de overview del modelo: https://hf.tst.eu/model#AEON-27B-RP-cn-abliterated-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265f
