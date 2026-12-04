# mradermacher/DaisyRose-27B-Heretic-v2-MTP-i1-GGUF

## Resumen

DaisyRose-27B-Heretic-v2-MTP-i1-GGUF es una cuantización GGUF del modelo DaisyRose-27B-Heretic-v2-MTP, publicada por el cuantizador mradermacher. El modelo original, alojado por kelsey1337, es un modelo de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) derivado de la familia Qwen3.8, etiquetado como "heretic" y "abliterated", lo que indica que ha sido sometido a un proceso de eliminación de rechazos (abliteration) para reducir las negativas del modelo ante ciertas peticiones. La variante MTP hace referencia a multi-token prediction, una técnica de decodificación especulativa que permite generar varios tokens por paso de decodificación.

Esta publicación concreta no contiene los pesos en formato safetensors, sino un conjunto de cuantizaciones GGUF generadas con imatrix (matriz de importancia) para preservar la calidad en tasas de compresión agresivas. El repositorio ocupa 220,5 GB e incluye 23 variantes de cuantización que van desde i1-Q2_K (11,3 GB) hasta i1-Q6_K (22,5 GB), además del fichero imatrix de 0,1 GB. La licencia declarada es Apache 2.0 y el único idioma soportado oficialmente es el inglés.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo mediante cuantización GGUF, con soporte de decodificación especulativa MTP y compatibilidad con endpoints. Es una opción orientada a despliegues locales y a experimentación con modelos "abliterated", no a producción empresarial con garantías de alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8, segun tags del autor); no se detalla en la model card |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (23 variantes en total, segun tags); fichero imatrix incluido |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 220,5 GB |
| Cuantizacion mas pequena | i1-Q2_K, 11,3 GB |
| Cuantizacion mas grande | i1-Q6_K, 22,5 GB |
| Tecnicas declaradas | MTP (multi-token prediction), speculative-decoding, heretic, abliterated |
| Compatibilidad | endpoints_compatible |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO). Los tags indican que el modelo deriva de Qwen3.8 y que incorpora MTP (multi-token prediction), una técnica de decodificación especulativa que predice varios tokens futuros por paso para acelerar la generación. También aparece la etiqueta "heretic", asociada a procesos de abliteration que eliminan la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo.

El trabajo de cuantización de mradermacher se basa en imatrix (matriz de importancia calculada a partir de datos de calibración), lo que permite mantener la calidad en cuantizaciones de baja precisión. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar, y que i1-Q4_K_S es el punto óptimo entre tamaño, velocidad y calidad, mientras que i1-Q4_K_M es la opción rápida recomendada. No se documenta el proceso de calibración concreto ni el dataset usado para la imatrix.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational".
- Razonamiento multi-paso y decodificación especulativa mediante MTP.
- Soporte declarado de decodificación especulativa (speculative-decoding), orientado a reducir latencia.
- Capacidad multimodal: el autor indica que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Modelo "abliterated/heretic": reduce las negativas ante peticiones, lo que afecta al comportamiento de rechazo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización i1-Q4_K_S (15,9 GB) permite ejecutar el modelo de 27B en una GPU con 24 GB de VRAM, como una RTX 4090, usando llama.cpp u Ollama.
- Experimentación con modelos abliterated: investigadores que estudian el efecto de la eliminación de rechazos pueden comparar esta variante con el modelo base sin abliterar usando las mismas cuantizaciones.
- Generación de texto conversacional en inglés: el modelo está orientado a diálogo y puede usarse en prototipos de asistentes conversacionales locales donde la privacidad de los datos es prioritaria.
- Aceleración de inferencia con MTP: entornos que necesitan baja latencia pueden aprovechar la decodificación especulativa multi-token para reducir el tiempo por token generado.
- Evaluación de cuantizaciones: el repositorio incluye 23 variantes y un fichero imatrix, lo que permite medir el impacto de la compresión en la perplejidad y la calidad de salida.
- Pruebas de pipelines con endpoints compatibles: la etiqueta endpoints_compatible facilita integrar el modelo en servidores compatibles con la API de OpenAI para pruebas de integración.
- Investigación sobre visión (si se dispone de mmproj): el autor indica que es un modelo de visión, por lo que podría emplearse en tareas imagen-texto si se descargan los ficheros mmproj del repositorio estático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - i1-Q2_K (11,3 GB): aproximadamente 13-14 GB de VRAM.
  - i1-IQ3_M (13,1 GB): aproximadamente 15-16 GB.
  - i1-Q4_K_S (15,9 GB): aproximadamente 18-19 GB.
  - i1-Q4_K_M (17,1 GB): aproximadamente 19-20 GB.
  - i1-Q5_K_M (19,7 GB): aproximadamente 22-23 GB.
  - i1-Q6_K (22,5 GB): aproximadamente 25-26 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S/Q4_K_M; RTX 3090 (24 GB) para las mismas; A100 40/80 GB y H100 para cuantizaciones altas y contextos largos; GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo para Q2_K o IQ3 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_S o Q4_K_M; en GPUs de 16 GB con Q2_K o IQ3.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (etiqueta endpoints_compatible). vLLM y TGI no están confirmados para este formato GGUF en la información disponible.
- Latencia y throughput: no disponibles. La presencia de MTP sugiere mejoras de latencia frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-MTP-i1-GGUF | 27,3B | no disponible | GGUF (23 cuantizaciones) | apache-2.0 | Abliterated, MTP, vision declarada |
| Modelo base kelsey1337/DaisyRose-27B-Heretic-v2-MTP | 27,3B | no disponible | safetensors | apache-2.0 | Pesos originales sin cuantizar |
| mradermacher/DaisyRose-27B-Heretic-v2-MTP-GGUF | 27,3B | no disponible | GGUF (cuantizaciones estáticas) | apache-2.0 | Variante sin imatrix del mismo autor |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras familias de 27B (por ejemplo, Gemma o Mistral). La comparación se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- El modelo está entrenado y declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser un modelo "abliterated/heretic", se ha reducido deliberadamente la tendencia a rechazar peticiones, lo que incrementa el riesgo de generar contenido inapropiado, inseguro o dañino sin filtros. No es recomendable para producción orientada al usuario final sin capas adicionales de moderación.
- Riesgo de alucinación inherente a los modelos de lenguaje de 27B; no se aportan evaluaciones de fidelidad.
- La model card no documenta sesgos conocidos, composición del dataset ni proceso de alineación, lo que dificulta evaluar riesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base podría arrastrar obligaciones adicionales no documentadas; conviene verificar el repositorio original.
- El repositorio ocupa 220,5 GB; descargar todas las cuantizaciones no es necesario, pero requiere planificar el espacio en disco.
- Los ficheros mmproj para visión, si existen, están en el repositorio estático, no en este; sin ellos la funcionalidad multimodal no está disponible.
- No se documenta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El modelo tiene solo 1 like y 2720 descargas, lo que indica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DaisyRose-27B-Heretic-v2-MTP-i1-GGUF
- Modelo base: https://huggingface.co/kelsey1337/DaisyRose-27B-Heretic-v2-MTP
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/DaisyRose-27B-Heretic-v2-MTP-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#DaisyRose-27B-Heretic-v2-MTP-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafo comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
