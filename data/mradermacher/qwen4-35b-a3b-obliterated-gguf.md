# mradermacher/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es la versión cuantizada en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (también llamada "uncensored") del modelo Qwen4-35B-A3B de la familia Qwen. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para la comunidad de inferencia local, y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 55.518.065.792 parámetros totales según los pesos en safetensors, aunque la nomenclatura "35B-A3B" indica que el modelo activa aproximadamente 3.000 millones de parámetros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño.

La variante "OBLITERATED" implica que el modelo ha sido sometido a una técnica de abliteration: la eliminación de la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones que un modelo alineado estándar rechazaría. Esto lo hace relevante para investigadores que estudian alineamiento, seguridad y comportamiento de modelos, así como para desarrolladores que necesitan un modelo sin las restricciones típicas de rechazo en entornos controlados.

El paquete incluye cuantizaciones estáticas desde Q2_K hasta Q8_0, además de suplementos multimodales (mmproj), lo que sugiere que el modelo base conserva capacidades de visión. El repo ocupa 406,9 GB en total y acumula 5.863 descargas, lo que refleja un interés moderado pero real de la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 55.518.065.792 (según safetensors) |
| Parametros activos | ~3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); safetensors en el modelo base |
| Tamano del repo | 406,9 GB |
| Modelo base | OBLITERATUS/Qwen4-35B-A3B-OBLITERATED |
| Cuantizador | mradermacher |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas del repositorio, que identifican el modelo como `qwen4_moe` y `moe`. Se trata, por tanto, de un transformer con capas de mezcla de expertos, donde solo una fracción de los parámetros totales (los ~3.000 millones indicados por el sufijo A3B) se activa por token. El modelo base procede de la familia Qwen4 y ha sido posteriormente modificado mediante abliteration por el autor OBLITERATUS, un proceso que típicamente consiste en identificar y restar la dirección de rechazo en las activaciones de las capas intermedias para reducir la tasa de negativas del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas más allá de la propia abliteration y de la presencia de suplementos multimodales (mmproj), que indican que el modelo conserva un codificador visual compatible con llama.cpp. La cuantización la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf).

## Capacidades

- Generación de texto y razonamiento: el tag `reasoning` indica que el modelo está orientado a tareas de razonamiento, probablemente con soporte de modo de pensamiento (etiquetas think) heredado del modelo base Qwen4.
- Capacidades multimodales: la presencia de archivos mmproj-Q8_0 y mmproj-f16 confirma soporte de entrada de imágenes en el ecosistema llama.cpp.
- Comportamiento sin censura: la abliteration reduce los rechazos del modelo ante peticiones que un modelo alineado estándar denegaría.
- Generación de código y matemáticas: no documentado explícitamente en la información disponible, pero esperable en un modelo Qwen4 de este tamaño.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidad especial: modo "uncensored"/abliterated, útil para investigación de alineamiento.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazo, la coherencia y los sesgos, comparando respuestas con el modelo Qwen4 original en un entorno controlado.
- Evaluación de robustez de filtros de contenido: sirve para probar sistemas de moderación y clasificadores de seguridad frente a un modelo que no aplica rechazos por defecto.
- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_S (34,8 GB) y Q4_K_M (36,1 GB) permiten ejecutar el modelo en estaciones de trabajo con suficiente VRAM o RAM, usando llama.cpp u Ollama.
- Análisis de texto y generación de contenido en inglés: con contexto largo (no documentado) y razonamiento, adecuado para resumen y redacción técnica en inglés.
- Procesamiento de documentos con imágenes: los suplementos mmproj permiten usar el modelo para tareas de visión-lenguaje en local, como descripción de capturas o extracción de información de figuras.
- Experimentación con arquitecturas MoE: el modelo sirve para medir el rendimiento real de un MoE de ~55B totales con ~3B activos en tareas de razonamiento, comparándolo con modelos densos de tamaño similar.
- Generación de datos sintéticos para entrenamiento: en pipelines de investigación, puede producir grandes volúmenes de texto en inglés sin las restricciones de rechazo de modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: Q2_K ~25,3 GB; Q3_K_S ~27,5 GB; Q3_K_M ~29,1 GB; Q3_K_L ~30,5 GB; IQ4_XS ~31,3 GB; Q4_K_S ~34,8 GB; Q4_K_M ~36,1 GB; Q5_K_S ~40,2 GB; Q5_K_M ~40,9 GB; Q6_K ~51,1 GB; Q8_0 ~59,5 GB.
- Suplemento multimodal: mmproj-Q8_0 ~0,7 GB y mmproj-f16 ~1,0 GB adicionales si se usa visión.
- GPU recomendadas: para Q4_K_M se necesita al menos 36-40 GB de VRAM, lo que encaja en una A100 40GB, A100 80GB, H100 o dos RTX 4090 (24 GB cada una) con reparto de capas. Para Q2_K o Q3_K_S podría caber en una única RTX 4090 de 24 GB solo con offload parcial a RAM.
- Cabe en GPU de consumo: parcialmente. Una RTX 4090 (24 GB) no puede alojar ninguna cuantización completa; requiere offload a RAM del sistema, con la penalización de latencia correspondiente. Una RTX 3090/4090 con 24 GB puede ejecutar Q2_K con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). No se recomienda vLLM ni TGI para GGUF estático; para safetensors se usaría el modelo base.
- Latencia y throughput: no disponible en la información proporcionada. Al ser un MoE con ~3B activos, el throughput por token debería ser notablemente superior al de un denso de 55B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo inglés |
| Qwen4-35B-A3B (base, sin abliterar) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 (presumible) | safetensors | Modelo alineado original; rechaza peticiones sensibles |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base de esta cuantización, sin formato GGUF |
| Otras cuantizaciones GGUF del mismo modelo (i1-GGUF) | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas con imatrix, disponibles en el repo i1 de mradermacher |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar la coherencia y aumentar la tasa de respuestas dañinas, sesgadas o factualmente incorrectas; no es apta para producción orientada al usuario final sin moderación adicional.
- Riesgo elevado de alucinación y de contenido no filtrado: el modelo no aplica los rechazos típicos de un modelo alineado.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada; no se debe asumir un contexto largo sin verificarlo empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la abliteration y el cuantizador no ofrecen garantías sobre el comportamiento del modelo.
- El tamaño del repo (406,9 GB) y de las cuantizaciones (25-60 GB) exige planificación de almacenamiento y ancho de banda.
- Los archivos GGUF estáticos pueden presentar mayor perplejidad que las cuantizaciones imatrix (disponibles en el repo i1-GGUF del mismo autor).
- No hay información sobre tool calling ni soporte de agentes; no asumir estas capacidades sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-OBLITERATED-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por tipo de cuantización (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
