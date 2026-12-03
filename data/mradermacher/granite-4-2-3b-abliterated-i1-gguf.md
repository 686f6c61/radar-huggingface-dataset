# mradermacher/granite-4.2-3b-abliterated-i1-GGUF

## Resumen

Granite-4.2-3b-abliterated-i1-GGUF es una versión cuantizada en formato GGUF del modelo Lonelyguyse1/granite-4.2-3b-abliterated, un derivado del modelo Granite 4.2 de 3B parámetros de IBM al que se le ha aplicado una técnica de "abliteration" (eliminación de rechazos) para reducir la tendencia del modelo a negarse a responder determinadas peticiones. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF de la comunidad, y utiliza el formato i1 (imatrix) de llama.cpp para preservar mejor la calidad en cada nivel de compresión.

El modelo subyacente cuenta con 3.659.737.600 parámetros totales (aproximadamente 3,66 B), lo que lo sitúa en la gama de modelos pequeños aptos para hardware de consumo. La licencia declarada es Apache 2.0, heredada del modelo base, y el idioma principal documentado es el inglés. El repositorio ocupa 42,9 GB e incluye una amplia gama de cuantizaciones, desde IQ1_S de ~1,0 GB hasta Q6_K de ~3,1 GB.

La relevancia de esta ficha radica en que combina dos factores poco habituales: por un lado, la familia Granite de IBM, orientada a aplicaciones empresariales y con soporte de tool calling; por otro, la modificación "abliterated", que altera el comportamiento de seguridad del modelo. Esto lo hace interesante para investigación sobre alineación y refusal behavior, pero problemático para despliegues en producción que requieran filtros de contenido estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IBM Granite 4.2; detalles específicos de capas y atención no disponibles) |
| Parámetros totales | 3.659.737.600 (~3,66 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también disponible versión estática en mradermacher/granite-4.2-3b-abliterated-GGUF |
| Idiomas soportados | Inglés (según model card; resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors está en Lonelyguyse1/granite-4.2-3b-abliterated |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Granite 4.2 de IBM, con 3,66 B parámetros. Sobre él se aplicó un proceso de "abliteration" (también etiquetado como "heretic" y "ara" en los tags), una técnica que identifica y modifica las direcciones de activación asociadas al comportamiento de rechazo para reducir la tasa de negativas del modelo. El dataset empleado en ese proceso es Sumandora/remove-refusals-with-transformers, según la model card.

La cuantización la realiza mradermacher con el método i1 de llama.cpp, que emplea un fichero imatrix (incluido en el repo, ~0,1 GB) para ponderar la importancia de cada tensor durante la compresión. Esto permite que las cuantizaciones de baja precisión conserven mejor la perplejidad que las cuantizaciones estáticas equivalentes. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo original, la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo Granite 4.2 subyacente.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones que el modelo original declinaría.
- Compatible con endpoints (tag `endpoints_compatible`), lo que sugiere uso en infraestructuras de inferencia tipo TGI o similares.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante; el modelo Granite original sí lo soporta, pero la abliteration puede afectar al formato.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades multilingües: solo inglés documentado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y refusal behavior: el modelo permite estudiar cómo la abliteration afecta a las respuestas ante prompts sensibles, comparando con el Granite 4.2 original en condiciones controladas.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o narrativa que requiera explorar temas que los modelos alineados suelen evitar, con revisión humana posterior.
- Prototipado local en hardware de consumo: con cuantizaciones Q4_K_M (~2,3 GB) se puede ejecutar en una GPU de 8 GB o incluso en CPU con llama.cpp, ideal para pruebas rápidas de pipelines.
- Experimentación con roles de personaje y simulación: diálogos multi-turno donde el modelo mantiene personajes con opiniones marcadas sin romper el rol por negativas.
- Análisis de sesgos y robustez: servir como caso de estudio de cómo la eliminación de rechazos afecta a la seguridad y a la calidad de las respuestas en dominios sensibles.
- Evaluación comparativa de cuantizaciones: el repo ofrece más de 20 variantes i1, útil para medir el impacto de la compresión en perplejidad y calidad conversacional con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,0 GB (IQ1_S) hasta ~3,1 GB (Q6_K) solo para los pesos; añadir overhead de contexto KV cache (depende de la longitud de contexto, no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q4_K_M (~2,3 GB) deja margen amplio en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones (verificar compatibilidad).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b-abliterated-i1-GGUF (este) | 3,66 B | No disponible | Apache 2.0 | GGUF i1 | Variante uncensored cuantizada |
| Lonelyguyse1/granite-4.2-3b-abliterated | 3,66 B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| IBM Granite 4.2 3B (original) | ~3 B | No disponible | Apache 2.0 | safetensors | Modelo alineado de referencia |
| mradermacher/granite-4.2-3b-abliterated-GGUF | 3,66 B | No disponible | Apache 2.0 | GGUF estático | Misma base, cuantización sin imatrix |

## Limitaciones y advertencias

- La abliteration elimina parte de los mecanismos de rechazo, lo que puede producir contenido ofensivo, inseguro o legalmente problemático; no apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación inherente a un modelo de 3,66 B parámetros; la cuantización agresiva (IQ1, IQ2) lo incrementa.
- Solo inglés documentado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no especificada; no asumir ventanas largas sin verificar en el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de plataformas (App Store, APIs de terceros) o normativa sectorial.
- Las cuantizaciones IQ1 e IQ2 están marcadas por el propio autor como de calidad muy baja ("for the desperate", "mostly desperate"); no recomendadas para producción.
- No se han publicado evaluaciones de seguridad ni benchmarks de esta variante; el rendimiento real puede diferir del Granite 4.2 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-i1-GGUF
- Modelo base (abliterated, safetensors): https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/granite-4.2-3b-abliterated-GGUF
- Página de overview del autor: https://hf.tst.eu/model#granite-4.2-3b-abliterated-i1-GGUF
- Dataset de eliminación de rechazos: https://huggingface.co/datasets/Sumandora/remove-refusals-with-transformers
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/
