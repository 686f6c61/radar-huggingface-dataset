# mradermacher/Attune-Au1-GGUF

## Resumen

Attune-Au1 es un modelo de lenguaje de gran escala desarrollado por Nivelato Labs (identificador `nivelatolabs/Attune-Au1`) y publicado originalmente bajo licencia Apache 2.0. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher, pensada para su uso con llama.cpp y herramientas compatibles. El modelo se presenta como una arquitectura MoE (mixture of experts) de tipo transformer, con aproximadamente 56.377 millones de parámetros totales según los metadatos del Hub, y está etiquetado con conceptos como "cortical-qwen4", "latent-reasoning", "coconut", "engram" y "adaptive-compute", lo que sugiere un diseño orientado al razonamiento latente y al cómputo adaptativo.

La relevancia de esta ficha reside en que la versión GGUF facilita el despliegue local del modelo sin necesidad de infraestructura de GPU de datacenter, algo poco habitual en modelos de este tamaño. Sin embargo, la información pública disponible es muy limitada: la model card del repositorio cuantizado se limita a listar los ficheros de cuantización y no incluye datos sobre entrenamiento, contexto, benchmarks ni capacidades detalladas. Todo lo que se indica a continuación se basa estrictamente en los metadatos y la model card proporcionados, y los campos no cubiertos se marcan como "no disponible".

El modelo está etiquetado únicamente para inglés (`language: en`) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribución. El repositorio GGUF ocupa 412,8 GB en total, aunque cada cuantización individual es mucho menor (desde 25,6 GB en Q2_K hasta 60,4 GB en Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, según etiquetas del autor; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La información disponible indica que Attune-Au1 es un modelo MoE con etiquetas que apuntan a "cortical-qwen4", "latent-reasoning", "coconut", "engram" y "adaptive-compute". Estas etiquetas sugieren una arquitectura derivada o inspirada en la familia Qwen, con mecanismos de razonamiento latente y cómputo adaptativo, pero no se proporcionan detalles sobre el número de expertos, el enrutamiento, la dimensión oculta ni el número de capas. Tampoco se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

Respecto a innovaciones técnicas, las etiquetas "latent-reasoning" y "adaptive-compute" apuntan a un modo de razonamiento que no se limita a la generación token a token convencional, pero no hay documentación pública en la información proporcionada que describa el mecanismo exacto. La model card del repositorio GGUF no incluye sección de arquitectura ni de entrenamiento; se limita a indicar que son cuantizaciones estáticas del modelo original y a listar los ficheros.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento latente, según la etiqueta `latent-reasoning` del autor; el mecanismo concreto no está documentado en la información disponible.
- Cómputo adaptativo, según la etiqueta `adaptive-compute`; no se detalla cómo se activa ni qué implica en latencia o calidad.
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (multi-modal supplement) en Q8_0 y f16, lo que indica capacidad de procesar entradas multimodales, probablemente visión, aunque no se especifica qué modalidades exactamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo thinking: no disponible en la información proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Despliegue local de un modelo de ~56 mil millones de parámetros en formato GGUF: gracias a las cuantizaciones Q4_K_M (36,7 GB) y Q5_K_M (41,6 GB), es posible ejecutar el modelo en estaciones de trabajo con GPUs de 48 GB o en configuraciones multi-GPU consumer, algo inviable con los pesos en precisión completa.
- Asistentes conversacionales en inglés: la etiqueta `conversational` y el soporte de llama.cpp permiten integrar el modelo en aplicaciones de chat multi-turno mediante Ollama o llama.cpp, con la ventaja de que los datos no salen de la infraestructura propia.
- Procesamiento de documentos con componente visual: los ficheros mmproj permiten combinar el modelo con un proyector multimodal para tareas de descripción de imágenes o extracción de información de capturas y documentos escaneados, aunque la modalidad exacta no está documentada.
- Experimentación en investigación sobre razonamiento latente: las etiquetas "latent-reasoning" y "coconut" lo convierten en un candidato para estudiar mecanismos de razonamiento que no dependen de la generación explícita de cadenas de pensamiento, siempre que se validen empíricamente sus capacidades.
- Inferencia en entornos con requisitos de privacidad: al poder ejecutarse íntegramente en local con llama.cpp, es adecuado para prototipos en sectores regulados donde no se permite enviar datos a APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 cuantizaciones distintas del mismo modelo, lo que facilita estudios de degradación de calidad frente a tamaño (de Q2_K a Q8_0) en tareas de inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización, sin contar overhead de contexto):
  - Q2_K: ~25,6 GB
  - Q3_K_M: ~29,5 GB
  - IQ4_XS: ~31,8 GB
  - Q4_K_M: ~36,7 GB
  - Q5_K_M: ~41,6 GB
  - Q6_K: ~51,8 GB
  - Q8_0: ~60,4 GB
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) no es suficiente por sí sola; se requiere una A100 80 GB, una H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 o 2× RTX 3090). Para Q2_K o Q3_K_S podría intentarse en una GPU de 32 GB (por ejemplo, RTX 5090 si está disponible) o en configuraciones con offload parcial a CPU.
- ¿Cabe en consumer GPU? Las cuantizaciones más pequeñas (Q2_K, Q3_K_S) caben en GPUs de 32 GB; el resto requiere multi-GPU consumer o GPUs de datacenter.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), y servidores compatibles con la API de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo, por lo que se recomienda el modelo base en transformers para esos entornos.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| Attune-Au1 (este) | ~56,4 mil millones (MoE) | no disponible | Apache 2.0 | Sí (mradermacher) | Etiquetas de razonamiento latente y cómputo adaptativo; solo inglés |
| Qwen2.5-72B | 72 mil millones (denso) | 128K (según documentación pública de Qwen) | Apache 2.0 (mayoría de variantes) | Sí | Alternativa densa de tamaño similar; contexto documentado |
| Mixtral 8x7B | 46,7 mil millones (MoE, ~12,9B activos) | 32K | Apache 2.0 | Sí | MoE con parámetros activos conocidos; referencia habitual en despliegues GGUF |
| Llama 3.1 70B | 70 mil millones (denso) | 128K | Llama 3.1 Community License | Sí | Restricciones de licencia para uso comercial a gran escala |

La comparación se ofrece a título orientativo: no se dispone de benchmarks de Attune-Au1 que permitan una comparación cuantitativa con estos modelos, y varios de sus datos clave (contexto, parámetros activos) no están publicados en la información disponible.

## Limitaciones y advertencias

- Información pública muy escasa: la model card del repositorio GGUF no documenta arquitectura interna, contexto, entrenamiento ni evaluación; cualquier uso en producción requiere validación empírica propia.
- Idiomas: el modelo está etiquetado únicamente para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no hay información publicada sobre sesgos conocidos; al ser un modelo entrenado principalmente con datos en inglés, es probable que herede sesgos culturales y lingüísticos de esos datos, pero no se puede confirmar sin documentación.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks publicados, no es posible estimar la tasa de alucinación en tareas factuales.
- Licencia: Apache 2.0 permite uso comercial, pero obliga a conservar avisos de copyright y licencia; conviene revisar también la licencia del modelo base original por si hubiera condiciones adicionales no reflejadas en los metadatos.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_S pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rápidas.
- Cuantizaciones ponderadas/imatrix: el autor indica que no están disponibles en el momento de la publicación, lo que puede afectar a la calidad relativa frente a cuantizaciones con imatrix.
- Soporte multimodal: los ficheros mmproj están presentes, pero no se documenta qué modalidades cubren ni su calidad; no asumir visión de alta fidelidad sin pruebas.
- Fecha de creación del repositorio: 2026-12-11, según los metadatos; verificar la vigencia de la información antes de tomar decisiones de despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Attune-Au1-GGUF
- Modelo base: https://huggingface.co/nivelatolabs/Attune-Au1
- Página de descargas del autor: https://hf.tst.eu/model#Attune-Au1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
