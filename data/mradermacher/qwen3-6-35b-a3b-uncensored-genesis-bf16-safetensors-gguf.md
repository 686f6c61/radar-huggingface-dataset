# mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35.505.251.456 parámetros totales, publicado por el usuario LuffyTheFox con el identificador "Qwen3.6-35B-A3B" y etiquetas que apuntan a la familia Qwen. La versión aquí descrita es una cuantización estática en formato GGUF realizada por mradermacher a partir de los pesos BF16 en safetensors del modelo base. El repositorio incluye 11 cuantizaciones GGUF (de Q2_K a Q8_0) más dos ficheros mmproj para el componente multimodal (visión).

El modelo se presenta como una variante "uncensored" orientada a roleplay, conversación, programación y uso agéntico, con soporte declarado de visión y de MTP (multi-token prediction). No obstante, la model card del repositorio de cuantización no aporta detalles sobre arquitectura interna, datos de entrenamiento, contexto o benchmarks; toda la información técnica disponible procede de los metadatos del Hub y de la tabla de cuantizaciones.

Su relevancia práctica reside en que permite ejecutar un MoE de ~35B en hardware de consumo mediante cuantizaciones de 13,4 a 37,9 GB, con ficheros multimodales de 0,7–1,0 GB, y con compatibilidad declarada con transformers, vLLM y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

La única información disponible sobre la arquitectura es la etiqueta "moe" del repositorio y el recuento de parámetros totales (35.505.251.456). No se especifican el número de expertos, el número de expertos activos, la dimensión de las capas, el mecanismo de atención ni la longitud de contexto. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron etapas de RLHF o DPO.

Las etiquetas del repositorio indican soporte multimodal (vision), MTP (multi-token prediction) y uso agéntico, pero la model card no documenta cómo se implementa ninguna de estas capacidades. El repositorio es una cuantización estática generada con un script de conversión de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Programación y asistencia de código (etiqueta "coding").
- Uso agéntico y razonamiento multi-paso (etiqueta "agentic"), aunque sin detalles de implementación de tool calling.
- Roleplay y narrativa (etiquetas "roleplay", "rp"), con un ajuste declarado como "uncensored".
- Multimodal con visión: el repositorio incluye ficheros mmproj (Q8_0 y f16) para el componente de proyección visual.
- MTP (multi-token prediction) según etiquetas del repositorio, sin documentación de uso.
- Multilingüe con soporte declarado de inglés, chino y otros idiomas.
- Compatibilidad con transformers, vLLM y endpoints (etiquetas y sección "endpoints_compatible").
- El modelo base conserva la etiqueta "qwen4" en el repositorio.

## Casos de uso

- **Roleplay y narrativa interactiva local**: el modelo se publica específicamente con etiquetas "roleplay" y "uncensored", y las cuantizaciones Q4_K_M (21,8 GB) permiten ejecutarlo en una GPU consumer de 24 GB con llama.cpp u Ollama, sin depender de APIs externas.
- **Asistencia de código en local**: con etiqueta "coding" y compatibilidad con vLLM, puede servir de backend a extensiones de editor para autocompletado y generación de funciones, usando la cuantización Q8_0 (37,9 GB) en una GPU profesional o Q4_K_M en una RTX 4090.
- **Flujos agénticos experimentales**: la etiqueta "agentic" y el soporte declarado de MTP apuntan a pipelines de agentes; la verificación real de tool calling requeriría pruebas propias, ya que la model card no lo documenta.
- **Procesamiento de documentos con imágenes**: los ficheros mmproj permiten el análisis de capturas, diagramas y páginas escaneadas; las cuantizaciones de 20,5–25,5 GB más el mmproj de 0,7–1,0 GB caben en una GPU de 24–32 GB.
- **Conversación multilingüe inglés-chino**: los idiomas declarados (en, zh, multilingual) lo hacen adecuado para asistentes bilingües en atención al cliente o soporte técnico en mercados asiáticos y anglosajones.
- **Investigación sobre modelos sin censura**: la variante "uncensored" es útil para estudiar sesgos, comportamiento en dominios restringidos y comparación con el modelo base, siempre que se cumpla la licencia de atribución.
- **Evaluación de cuantizaciones**: el repositorio ofrece 11 niveles de cuantización, útil para medir la degradación de calidad frente al BF16 original en un mismo MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del repositorio de cuantización ni los metadatos del Hub incluyen valores de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño del fichero GGUF, sin contar el contexto en KV cache):
  - Q2_K: 13,4 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: 15,7 / 17,3 / 18,7 GB.
  - Q4_K_S / Q4_K_M: 20,5 / 21,8 GB.
  - Q5_K_S / Q5_K_M: 24,7 / 25,5 GB.
  - Q6_K: 29,3 GB.
  - Q8_0: 37,9 GB.
  - Componente multimodal adicional: mmproj-Q8_0 (0,7 GB) o mmproj-f16 (1,0 GB).
- GPUs recomendadas: Q8_0 en A100 40 GB, H100 o RTX 6000 Ada; Q6_K en A6000 48 GB o A40 48 GB; Q5 en RTX 3090/4090 24 GB solo con margen muy limitado; Q4_K_M en RTX 4090 24 GB (21,8 GB de pesos) con contexto reducido.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB con cuantizaciones Q4 o inferiores, siempre que se reserve espacio para KV cache y el mmproj; en tarjetas de 16 GB solo con Q2_K o Q3_K_S y contexto muy corto.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM (compatibilidad declarada), transformers (modelo base en safetensors BF16) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis (GGUF) | 35,5B totales (activos no disponibles) | no disponible | GGUF Q2_K–Q8_0, mmproj | apache-2.0-with-hauhaucs-attribution | Variante uncensored, multimodal, MTP |
| Modelo base LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 35,5B totales | no disponible | safetensors BF16 | no disponible en esta ficha | Origen de las cuantizaciones |
| Otras variantes de la familia Qwen de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se han verificado datos concretos en la información disponible |

No hay datos suficientes en la información proporcionada para establecer una comparación cuantitativa con alternativas concretas del mismo tamaño o de la misma tarea.

## Limitaciones y advertencias

- La model card no documenta la licencia con detalle: el Hub indica "apache-2.0-with-hauhaucs-attribution" pero la etiqueta de licencia es "other" y existe un enlace a un fichero LICENSE. Es necesario leer ese fichero antes de cualquier uso comercial, porque puede imponer condiciones de atribución adicionales.
- El ajuste "uncensored" implica que las salvaguardas de contenido han sido reducidas; el modelo puede generar contenido sensible, ofensivo o legalmente problemático. No es recomendable exponerlo directamente a usuarios finales sin filtrado.
- Riesgo de alucinación alto y no medido: no hay benchmarks publicados que cuantifiquen precisión factual ni robustez.
- La longitud de contexto, el número de parámetros activos por token y los detalles de la arquitectura MoE no están disponibles, lo que impide calcular coste real de inferencia y límites de memoria con precisión.
- Las cuantizaciones Q2_K y Q3_K tienen degradación de calidad conocida en formatos GGUF; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha: no hay validación comunitaria ni evidencia de pruebas independientes.
- Soporte multilingüe declarado en inglés, chino y "multilingual", pero sin evaluación pública de calidad por idioma; el castellano no está declarado explícitamente.
- El modelo base referencia etiquetas "qwen4" y un nombre de variante ("Qwen3.6") que no corresponden a un release oficial documentado en la información disponible; se debe verificar el origen y la trazabilidad del modelo antes de confiar en su comportamiento.
- Los ficheros mmproj son necesarios para la modalidad visual; sin ellos el soporte de visión no funciona, aunque el prompt del repositorio no lo advierte de forma explícita.

## Enlaces

- Repositorio de cuantizaciones GGUF (Hugging Face): https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Modelo base en safetensors BF16: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Página de descarga de cuantizaciones (listado y tamaños): https://hf.tst.eu/model#Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors-GGUF
- Guía de uso de GGUF de TheBloke (referenciada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa responsable de la cuantización: https://www.nethype.de/
- Perfil del autor de la cuantización: https://huggingface.co/nicoboss
