# mradermacher/Swift-Inkling-2-Mini-i1-GGUF

## Resumen

Swift-Inkling-2-Mini-i1-GGUF es la versión cuantizada con imatrix del modelo Swift-Inkling-2-Mini, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por ukisai y orientado a razonamiento eficiente en tokens y uso agéntico. Esta ficha describe concretamente la publicación de cuantizaciones GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base cuenta con 26.070.385.152 parámetros totales según los safetensors publicados, aunque al ser MoE el número de parámetros activos por token es menor (dato no disponible en la información proporcionada).

La relevancia de esta publicación radica en que ofrece un abanico muy amplio de cuantizaciones (desde IQ1_S de 8,7 GB hasta Q6_K de 23,6 GB), lo que permite desplegar un modelo de gran tamaño en GPUs de consumo, estaciones de trabajo con poca VRAM o incluso en configuraciones con CPU y memoria RAM compartida. El modelo base está etiquetado como vision model según la model card del cuantizador, con ficheros mmproj disponibles en el repositorio estático, y está orientado a tareas de razonamiento, agentes y terminal-bench.

La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales más allá de las obligaciones de atribución propias de dicha licencia. El idioma declarado en la model card es únicamente inglés, y no se dispone de información sobre la longitud de contexto ni sobre los datos de entrenamiento en la documentación accesible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según etiquetas del modelo base |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de fichero imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Swift-Inkling-2-Mini se presenta en las etiquetas como un modelo MoE (mixture of experts) con capacidades de razonamiento, efficient-thinking, token-efficient, post-training, agentic y terminal-bench. La información disponible no detalla el número de expertos, la proporción de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica el número total de tokens de entrenamiento ni innovaciones técnicas concretas como decodificación especulativa o atención lineal.

La publicación que nos ocupa es una cuantización con imatrix (importance matrix) generada por mradermacher sobre el modelo base ukisai/Swift-Inkling-2-Mini. El uso de imatrix permite obtener cuantizaciones de baja precisión con una degradación de perplejidad menor que las cuantizaciones estáticas equivalentes, especialmente en rangos IQ. La model card indica que el modelo base es un modelo de visión y que los ficheros mmproj, si existen, se encuentran en el repositorio estático (Swift-Inkling-2-Mini-GGUF), no en este repositorio i1.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta conversational y el idioma declarado.
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas efficient-thinking y token-efficient), orientado a reducir el coste por consulta.
- Capacidades agénticas y de razonamiento multi-paso, según las etiquetas agentic y terminal-bench.
- Posible soporte de visión, ya que la model card del cuantizador lo describe como vision model y remite a los ficheros mmproj del repositorio estático.
- Capacidades de post-entrenamiento declaradas en las etiquetas (post-training), sin detalle adicional disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.

## Casos de uso

- Razonamiento agéntico en local: el modelo puede ejecutarse con llama.cpp u Ollama en una estación de trabajo con GPU de consumo usando cuantizaciones Q4_K_M (17,6 GB), lo que permite prototipar agentes multi-paso sin depender de APIs externas.
- Automatización de tareas de terminal y scripting: las etiquetas terminal-bench y agentic sugieren uso en asistentes que interpretan comandos, generan scripts y razonan sobre la salida de la shell; la cuantización Q4_K_S (16,2 GB) ofrece un equilibrio razonable entre calidad y velocidad.
- Asistente conversacional en inglés con contexto moderado: para despliegues en los que el idioma de trabajo sea el inglés, el modelo puede servir como backend de chat mediante llama.cpp server o endpoints compatibles (etiqueta endpoints_compatible).
- Evaluación de razonamiento eficiente en tokens: investigadores que estudien trade-offs entre precisión y coste de decodificación pueden comparar las distintas cuantizaciones i1 (de IQ1_S a Q6_K) para medir la degradación de calidad en tareas de razonamiento.
- Despliegue en hardware limitado: las cuantizaciones IQ1_S (8,7 GB) e IQ2_M (10,8 GB) permiten ejecutar el modelo en GPUs de 12 GB o en configuraciones CPU+RAM, a costa de una calidad notablemente inferior, según advierte el propio autor.
- Procesamiento de imágenes con el modelo base: si se confirma el soporte de visión mediante los ficheros mmproj del repositorio estático, podría emplearse en tareas de descripción de imágenes o extracción de información visual, aunque esta capacidad no está documentada en detalle en la información disponible.
- Fine-tuning o destilación sobre el modelo base: al estar el modelo original en safetensors y con licencia Apache 2.0, se puede partir de él para ajuste supervisado o para generar datos sintéticos, usando las cuantizaciones GGUF solo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de fichero GGUF, más overhead de contexto y KV cache):
  - i1-IQ1_S: ~8,7 GB.
  - i1-IQ2_M: ~10,8 GB.
  - i1-IQ3_M: ~13,0 GB.
  - i1-IQ4_XS: ~14,5 GB.
  - i1-Q4_K_S: ~16,2 GB.
  - i1-Q4_K_M: ~17,6 GB (recomendado por el autor como rápido).
  - i1-Q5_K_M: ~20,0 GB.
  - i1-Q6_K: ~23,6 GB.
- GPU recomendadas: para Q4_K_M y superiores, GPUs de 24 GB o más (RTX 3090, RTX 4090, A100 40 GB, H100). Para cuantizaciones IQ2 e IQ3, GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti Super 16 GB, RTX 4080).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantizaciones Q4_K_M o Q5_K_M; en RTX 3060 12 GB solo con IQ2 o IQ3, con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints (etiqueta endpoints_compatible); vLLM y TGI requerirían los pesos originales en safetensors, no estos GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE, el throughput dependerá del número de parámetros activos, dato no publicado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de ~26B orientado a razonamiento y agentes) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Las cuantizaciones de baja precisión (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las describe como "for the desperate" o "mostly desperate".
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto; se debe asumir el riesgo habitual de los modelos generativos.
- No hay información sobre la longitud de contexto efectiva del modelo base, lo que impide planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar la licencia del modelo base enlazada en la model card (LICENSE de ukisai/Swift-Inkling-2-Mini) antes de un despliegue en producción.
- El repositorio ocupa 311,6 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- La fecha de creación del repositorio (2026-12-04) y la ausencia de likes y de pipeline declarado sugieren una publicación reciente y poco validada por la comunidad; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.
- El soporte de visión no está confirmado en este repositorio; los ficheros mmproj, si existen, están en el repositorio estático.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Swift-Inkling-2-Mini-i1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Swift-Inkling-2-Mini-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Swift-Inkling-2-Mini-i1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
