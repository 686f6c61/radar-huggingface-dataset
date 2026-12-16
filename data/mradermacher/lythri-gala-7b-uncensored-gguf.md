# mradermacher/Lythri-Gala-7B-Uncensored-GGUF

## Resumen

Lythri-Gala-7B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo zaakirio/Lythri-Gala-7B-Uncensored, un modelo de lenguaje de 7.463.013.674 parametros (~7,46 B) orientado a escritura creativa, conversacion y compania, con ajustes de "abliteration" y decensurado (etiquetas heretic, abliterated, uncensored) que eliminan parcialmente los rechazos del modelo base. El autor de esta ficha de cuantizacion es mradermacher, que distribuye los pesos en 12 variantes GGUF desde Q2_K hasta f16, manteniendo la licencia Apache 2.0 del modelo original.

El modelo base pertenece a la familia Lythri y esta etiquetado como "gemma4", lo que sugiere una arquitectura derivada de Gemma, aunque la model card no detalla la arquitectura exacta ni los datos de entrenamiento. Esta pensado para uso conversacional en ingles (unico idioma declarado) y para aplicaciones de escritura creativa sin las restricciones tipicas de los modelos alineados.

Su relevancia actual radica en que ofrece una alternativa de 7 B ejecutable en GPU de consumo (a partir de ~4,5 GB en Q2_K y ~5,4 GB en Q4_K_M) con comportamiento desinhibido, algo demandado por desarrolladores que construyen personajes virtuales, herramientas de escritura o agentes conversacionales donde el filtrado excesivo resulta contraproducente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" en el modelo base, sin detalle en la model card) |
| Parametros totales | 7.463.013.674 (~7,46 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en transformers/safetensors en zaakirio/Lythri-Gala-7B-Uncensored) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base. Los metadatos lo etiquetan como "gemma4" y el pipeline declarado es transformers, lo que apunta a un transformer decoder-only derivado de la familia Gemma, pero no se confirman capas, dimensiones, atencion ni mecanismos de normalizacion. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o SFT.

Lo que si consta es el proceso de modificacion: el modelo se presenta como "abliterated", "heretic" y "decensored", tecnicas que tipicamente eliminan o atenuan las direcciones de rechazo en el espacio de activaciones para reducir los comportamientos de negativa del modelo alineado original. La cuantizacion GGUF la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), y existe una variante adicional con cuantizaciones ponderadas por imatrix en el repositorio mradermacher/Lythri-Gala-7B-Uncensored-i1-GGUF.

## Capacidades

- Generacion de texto en ingles con enfasis en estilo creativo, narrativa y conversacion abierta.
- Escritura creativa y roleplay: el ajuste "uncensored" reduce los rechazos en temas sensibles o adultos.
- Conversacion multi-turno orientada a "companion" (personajes virtuales, asistencia conversacional).
- Generacion de codigo y razonamiento general: no documentada explicitamente en la model card; no disponible como capacidad verificada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo de pensamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Personajes virtuales y compania conversacional: el modelo esta etiquetado como "companion" y "conversational", y el decensurado permite mantener personajes con personalidad sin rechazos intermitentes; su tamano de 7 B cabe en GPU de consumo con cuantizacion Q4_K_M (~5,4 GB).
- Escritura creativa y ficcion: la etiqueta "creative-writing" y el ajuste uncensored lo hacen adecuado para generar relatos, dialogos y escenas sin las restricciones de modelos alineados, ejecutandolo localmente con llama.cpp u Ollama.
- Roleplay interactivo en local: con Q4_K_S o Q4_K_M (~5,3-5,4 GB) puede correr en una RTX 3060 de 12 GB o superior, manteniendo conversaciones largas en ingles.
- Prototipado de chatbots sin filtros para investigacion: util para estudiar comportamiento conversacional y evaluar diferencias entre modelos alineados y abliterated en entornos controlados.
- Generacion de contenido para juegos narrativos: guiones de dialogo y ramificaciones argumentales en ingles, con despliegue via llama.cpp o vLLM (este ultimo requiere el modelo base en safetensors).
- Evaluacion de tecnicas de abliteration: como referencia practica para comparar la calidad de un modelo decensurado frente a su version alineada en tareas de instruccion general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4,5 GB (Q2_K) hasta ~15 GB (f16); Q4_K_M ocupa ~5,4 GB y Q8_0 ~8,1 GB, a los que hay que sumar el KV cache segun la longitud de contexto (no documentada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca throughput alto o el modelo base en precision completa.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas para Q4_K_S/Q4_K_M; con 8 GB se puede usar Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF; para el modelo base en safetensors, transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lythri-Gala-7B-Uncensored-GGUF | ~7,46 B | no disponible | Apache 2.0 | GGUF | Decensurado, solo ingles, orientado a creatividad y conversacion |
| Modelo base zaakirio/Lythri-Gala-7B-Uncensored | ~7,46 B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Llama 3.1 8B Instruct | 8 B | 128 K | Llama 3.1 Community | GGUF/safetensors | Alineado, multilingue, con benchmarks publicos |
| Mistral 7B Instruct | 7,2 B | 32 K | Apache 2.0 | GGUF/safetensors | Alineado, licencia permisiva, ampliamente soportado |

La comparativa con Llama 3.1 8B y Mistral 7B es orientativa: no hay datos de benchmarks del modelo Lythri que permitan una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- Modelo decensurado ("abliterated"/"uncensored"): puede generar contenido sensible, ofensivo o inapropiado; no es apto para productos dirigidos al publico general sin moderacion adicional.
- Solo soporta ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones largas sin verificarla en el modelo base.
- Riesgo de alucinacion: no hay datos de evaluacion; los modelos pequenos decensurados suelen degradar la fidelidad factual tras el proceso de abliteration.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base remite a un LICENSE en Lythri/Lythri-Gala-7B que conviene revisar por si anade condiciones.
- El proceso de cuantizacion introduce perdida de calidad en las variantes bajas (Q2_K, Q3_K_M); se recomienda Q4_K_M o superior para produccion.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad.
- La fecha de creacion del repositorio (2026) y la ausencia de likes y de benchmarks publicos limitan la confianza en su validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/zaakirio/Lythri-Gala-7B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Lythri-Gala-7B-Uncensored-i1-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Lythri-Gala-7B-Uncensored-GGUF
- Licencia referenciada: https://huggingface.co/Lythri/Lythri-Gala-7B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
