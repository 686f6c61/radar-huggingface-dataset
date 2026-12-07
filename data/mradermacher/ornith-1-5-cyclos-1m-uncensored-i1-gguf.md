# mradermacher/Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF

## Resumen

Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF es una recopilación de cuantizaciones GGUF, generadas con matrices de importancia (imatrix), del modelo base abhaymin/Ornith-1.5-Cyclos-1M-Uncensored. El trabajo de cuantización lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen3, con capacidades de visión, contexto largo (etiqueta long-context y RoPE escalado con YaRN) y una orientación explícita a la ausencia de censura (uncensored).

El paquete incluye 22 variantes de cuantización que van desde i1-Q2_K (13,3 GB) hasta i1-Q6_K (29,3 GB), además de un fichero imatrix de 0,3 GB para que otros usuarios puedan generar sus propias cuantizaciones. El modelo declara 35.505.251.456 parámetros totales en safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 35B, manejables en estaciones de trabajo con GPU de gran capacidad de memoria o en configuraciones multi-GPU.

La relevancia de esta ficha radica en que combina tres características poco habituales en un mismo artefacto: arquitectura MoE, soporte multimodal de visión y un contexto declarado de 1M de tokens (según el nombre del modelo). Es, además, una versión "uncensored", lo que implica que las salvaguardas de alineamiento del modelo original han sido reducidas o eliminadas, un aspecto crítico para cualquier evaluación de despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3, con soporte de visión y RoPE escalado con YaRN |
| Parámetros totales | 35.505.251.456 (35,5B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (según el nombre del modelo; no verificado en la model card) |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3 en configuración MoE, según las etiquetas de la model card. Esto implica un transformer con capas de atención y capas de mezcla de expertos con enrutamiento disperso, donde solo un subconjunto de parámetros se activa por token. La etiqueta `yarn` indica que el modelo emplea YaRN (Yet another RoPE extensioN) para extender la longitud de contexto efectiva más allá de la ventana nativa, lo que explica la referencia a 1M de tokens en el nombre. La etiqueta `vision` confirma que el modelo incorpora un codificador visual y acepta entradas de imagen, aunque la model card no detalla la arquitectura del componente multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento. La etiqueta `uncensored` sugiere que el modelo base fue sometido a algún proceso de eliminación o reducción de las capas de rechazo y salvaguardas, pero no se documenta la metodología. El autor de las cuantizaciones (mradermacher) no aporta detalles adicionales sobre el entrenamiento: su trabajo se limita a la conversión y cuantización con imatrix, con el objetivo de preservar la calidad del modelo original en formatos de menor precisión.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado como conversational.
- Razonamiento y generación de código, heredados de la familia Qwen3.
- Procesamiento de imágenes (visión): el modelo acepta entradas visuales, aunque los ficheros mmproj necesarios para el componente visual se alojan en el repositorio estático, no en el de imatrix.
- Contexto largo: la etiqueta `long-context` y el uso de YaRN apuntan a ventanas de hasta 1M de tokens, adecuadas para documentos extensos y conversaciones de muchas vueltas.
- Ausencia de censura: el modelo está etiquetado como `uncensored`, por lo que no aplica los filtros de rechazo típicos de los modelos alineados.
- Compatibilidad con motores de inferencia de alto rendimiento: las etiquetas `vllm` y `sglang` indican que el modelo base es desplegable en estos servidores.
- Soporte de tool calling y agentes: no documentado explícitamente en la model card; no disponible.

## Casos de uso

- Análisis de documentos extensos: con una ventana declarada de 1M de tokens, el modelo puede procesar libros completos, expedientes legales o bases de código de gran tamaño en una sola pasada, sin necesidad de fragmentación ni recuperación externa.
- Asistente conversacional de dominio específico: su naturaleza uncensored lo hace adecuado para entornos de investigación donde se necesita explorar respuestas sin filtros de rechazo, como estudios de sesgo, red teaming o generación de contenido creativo sin restricciones.
- Procesamiento de imágenes en flujos documentales: la capacidad de visión permite extraer información de capturas, diagramas o documentos escaneados y combinarla con el razonamiento textual en la misma conversación.
- Investigación en seguridad y alineamiento: al ser una variante sin censura, sirve como referencia para comparar el comportamiento de modelos alineados frente a no alineados en tareas sensibles.
- Despliegue en infraestructura propia con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en hardware sin GPUs de datacenter, usando las variantes Q4_K_M (21,8 GB) o IQ4_XS (19,3 GB) para equilibrar tamaño y calidad.
- Generación de código en pipelines locales: la herencia Qwen3 y el soporte de vLLM/SGLang permiten integrar el modelo en entornos de desarrollo con requisitos de privacidad, manteniendo el código en infraestructura propia.
- Prototipado rápido de aplicaciones multimodales: el fichero imatrix y las cuantizaciones de bajo bit (Q2_K, IQ3) permiten probar el modelo en equipos con recursos limitados antes de escalar a la versión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de cuantizaciones no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas de rendimiento frente a otros modelos. Tampoco se aportan datos de perplejidad de las distintas cuantizaciones, más allá de la referencia genérica a la gráfica de ikawrakow sobre calidad de tipos de cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,3 GB (i1-Q2_K) y 29,3 GB (i1-Q6_K) solo para los pesos; hay que añadir la memoria para el contexto KV, que con ventanas de 1M de tokens puede ser muy elevada y requiere cuantización del caché KV o técnicas de atención eficiente.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para contexto completo; RTX 4090 (24 GB) puede alojar cuantizaciones Q4_K_S (20,5 GB) o IQ4_XS (19,3 GB) con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones de 4 bits y contexto limitado; en GPUs de 16 GB solo con cuantizaciones de 2-3 bits (Q2_K, IQ3_S) y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base admite vLLM y SGLang, aunque las cuantizaciones GGUF están pensadas para llama.cpp y derivados.
- Latencia y throughput: no disponible. No se han publicado mediciones de tokens por segundo para ninguna de las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-Cyclos-1M-Uncensored (i1-GGUF) | 35,5B (MoE) | 1M (declarado) | Apache 2.0 | GGUF | Visión, uncensored, cuantizaciones imatrix |
| Qwen3 MoE (modelo base de referencia) | ~30B (MoE) | 128K-1M según variante | Apache 2.0 | safetensors, GGUF | Alineado, sin variante uncensored |
| Llama 3.3 70B Instruct | 70B (denso) | 128K | Llama 3.3 Community License | safetensors, GGUF | Mayor tamaño, sin visión |
| Mixtral 8x7B Instruct | 46,7B (MoE, 12,9B activos) | 32K | Apache 2.0 | safetensors, GGUF | Sin visión, contexto menor |

La comparativa es aproximada: no se dispone de datos de benchmarks del modelo Ornith que permitan una comparación cuantitativa de rendimiento. Las alternativas se incluyen por similitud de tamaño, arquitectura MoE o licencia permisiva.

## Limitaciones y advertencias

- Modelo uncensored: la reducción de salvaguardas implica un riesgo elevado de generar contenido dañino, ofensivo o inexacto sin advertencia; no es adecuado para aplicaciones orientadas al público general sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar hechos, citas o código incorrecto.
- Contexto de 1M no verificado: la cifra proviene del nombre del modelo y de la etiqueta long-context, pero no se documenta la degradación de calidad en ventanas extremas ni el coste real de memoria del caché KV.
- Idioma: solo se declara inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el modelo base ni sobre el cumplimiento de las condiciones de los datos de entrenamiento originales.
- Componente visual: los ficheros mmproj no están en este repositorio sino en el estático; un despliegue multimodal requiere descargar artefactos adicionales.
- Cuantizaciones de muy bajo bit: Q2_K e IQ2 pueden degradar notablemente la calidad; mradermacher recomienda IQ3_XXS o IQ3_S frente a Q3_K en esos rangos.
- Sin benchmarks: la ausencia de métricas impide validar afirmaciones de rendimiento frente a modelos comparables.

## Enlaces

- Repositorio Hugging Face de las cuantizaciones imatrix: https://huggingface.co/mradermacher/Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Ornith-1.5-Cyclos-1M-Uncensored-GGUF
- Modelo base: https://huggingface.co/abhaymin/Ornith-1.5-Cyclos-1M-Uncensored
- Página de descarga del autor: https://hf.tst.eu/model#Ornith-1.5-Cyclos-1M-Uncensored-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
