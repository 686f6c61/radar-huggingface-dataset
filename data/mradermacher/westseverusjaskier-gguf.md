# mradermacher/WestSeverusJaskier-GGUF

## Resumen

WestSeverusJaskier-GGUF es la versión cuantizada en formato GGUF del modelo base vishnukv/WestSeverusJaskier, un modelo de lenguaje de aproximadamente 7.241 millones de parámetros (7,24 B) generado mediante la técnica de fusión de modelos (merge) con la herramienta mergekit. El repositorio lo mantiene mradermacher, un conocido publicador de cuantizaciones estáticas en GGUF que distribuye versiones optimizadas para inferencia local de modelos de terceros. El modelo original está etiquetado como un merge, es decir, una combinación de pesos de modelos preexistentes, y se distribuye bajo licencia MIT.

El propósito de esta ficha es documentar la versión GGUF, que facilita su ejecución en hardware de consumo mediante llama.cpp, Ollama y otros motores compatibles con este formato. Al tratarse de una cuantización estática, no se han generado variantes con imatrix ni quants ponderados, según indica el propio autor en la model card. El modelo está orientado exclusivamente al idioma inglés y no se han publicado detalles sobre su arquitectura interna, datos de entrenamiento ni proceso de alineación.

La relevancia de este artefacto es principalmente práctica: ofrece un modelo de 7 B en múltiples niveles de cuantización (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite desplegarlo en GPUs de consumo con distintas restricciones de VRAM. No obstante, la ausencia de benchmarks, de documentación sobre el merge y de información sobre el modelo base limita seriamente su evaluación rigurosa para entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no es un modelo MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base vishnukv/WestSeverusJaskier. Las etiquetas del repositorio indican que se trata de un merge generado con mergekit, lo que implica que sus pesos resultan de la combinación de dos o más modelos preexistentes, probablemente mediante técnicas de fusión de capas o de interpolación de pesos. No se especifica qué modelos se fusionaron, ni la configuración del merge (por ejemplo, SLERP, TIES, DARE o linear).

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. La model card del repositorio GGUF se limita a describir el proceso de cuantización estática y a listar los ficheros generados, sin aportar información sobre el entrenamiento del modelo original. No se han aplicado cuantizaciones con imatrix ni ponderadas, según confirma el autor.

## Capacidades

- Generación de texto en inglés: el modelo está etiquetado únicamente para el idioma inglés, sin soporte multilingüe declarado.
- Razonamiento y conversación general: al ser un modelo de 7 B derivado de un merge, se espera capacidad de generar respuestas coherentes en tareas de texto, aunque no hay evaluación publicada que lo confirme.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad de visión, audio ni modo de razonamiento explícito (thinking mode).
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse a través de infraestructura compatible con la API de Hugging Face, aunque no se detalla el mecanismo.

## Casos de uso

- Inferencia local en equipos de consumo: gracias a las cuantizaciones Q4_K_S (4,2 GB) y Q4_K_M (4,5 GB), el modelo puede ejecutarse en GPUs con 6-8 GB de VRAM mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos y experimentación en estaciones de trabajo personales.
- Generación de texto creativo en inglés: el modelo puede emplearse para redacción de borradores, lluvia de ideas o generación de contenido en inglés en entornos donde no se requiera una calidad de estado del arte.
- Experimentación con modelos fusionados: investigadores interesados en estudiar el comportamiento de merges de 7 B pueden usar esta versión GGUF para comparar la calidad de las distintas cuantizaciones sin necesidad de cargar los pesos completos en safetensors.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K (2,8 GB) permite ejecutar el modelo en hardware muy limitado, como mini-PCs o GPUs integradas, a costa de una pérdida notable de calidad.
- Chatbot de propósito general autoalojado: para proyectos personales o internos que requieran un asistente conversacional en inglés sin dependencia de servicios en la nube, el modelo puede servirse con llama.cpp y una interfaz sencilla.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce niveles de cuantización, lo que permite medir el impacto de la compresión en la perplejidad y la calidad de generación sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB (tamaños de fichero; la VRAM necesaria es algo superior por el contexto y los buffers de inferencia).
- GPU recomendadas: para las cuantizaciones Q4 y Q5, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070 son suficientes; para Q8_0 se recomienda una RTX 4080/4090 o una GPU profesional con 16 GB o más; para f16 se requiere una A100 de 40 GB, H100 o una RTX 4090 con 24 GB (justo al límite).
- Cabe en GPU de consumo: sí, en todas las cuantizaciones hasta Q8_0 con GPUs de 8-12 GB; f16 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF. No se ha confirmado compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es un merge sin benchmarks publicados, por lo que no es posible establecer una comparación rigurosa con alternativas de la misma categoría (modelos de 7 B en inglés). Se indica "no disponible".

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, lo que impide valorar su calidad objetiva frente a otros modelos de 7 B.
- Documentación insuficiente del merge: se desconoce qué modelos se fusionaron, con qué configuración y con qué datos, lo que dificulta evaluar sesgos y comportamientos esperados.
- Riesgo de alucinación: al no haber información sobre el entrenamiento ni sobre fases de alineación, no puede descartarse un riesgo elevado de generar contenido factualmente incorrecto.
- Limitación idiomática: el modelo está etiquetado solo para inglés; su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto desconocido: no se ha publicado la longitud de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas.
- Cuantizaciones estáticas sin imatrix: el autor indica que no hay quants ponderados ni con imatrix, lo que puede suponer una pérdida de calidad adicional en los niveles bajos (Q2_K, Q3_K_S) frente a alternativas con calibración.
- Licencia MIT: permite uso comercial y modificación, pero al desconocerse la procedencia de los pesos fusionados, conviene verificar las licencias de los modelos originales que componen el merge antes de un despliegue comercial.
- Fecha de actualización del repositorio: la model card indica una actualización en diciembre de 2026, lo que sugiere posibles cambios en los ficheros; conviene fijar una revisión concreta para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WestSeverusJaskier-GGUF
- Modelo base: https://huggingface.co/vishnukv/WestSeverusJaskier
- Página de descargas del autor para este modelo: https://hf.tst.eu/model#WestSeverusJaskier-GGUF
- Repositorio de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
