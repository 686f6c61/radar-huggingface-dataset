# mradermacher/Saetbyeol-30B-i1-GGUF

## Resumen

Saetbyeol-30B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Saetbyeol-30B, desarrollado originalmente por el usuario gilje y cuantizado por mradermacher. Se trata de un modelo de generación de texto de aproximadamente 30.000 millones de parámetros, etiquetado por su autor como perteneciente a la familia "gemma4" y con especial orientación al coreano y al inglés. La cuantización i1 emplea ficheros imatrix para preservar la calidad en rangos de compresión agresivos, lo que permite ejecutar un modelo de este tamaño en hardware de consumo.

La relevancia de esta ficha radica en que el repositorio ofrece una batería muy amplia de cuantizaciones (desde IQ1_S de 7,1 GB hasta Q6_K de 24,7 GB), lo que facilita el despliegue local en GPU de consumo y en CPU mediante llama.cpp u Ollama. El modelo base declara licencia Apache 2.0, lo que simplifica su uso comercial, aunque la información técnica publicada por el autor es escasa.

No se dispone de datos detallados sobre arquitectura interna, longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks en la información proporcionada. Esta ficha recoge únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no ha sido publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como "gemma4" por el autor; detalles no disponibles) |
| Parámetros totales | 29.954.167.356 (~30B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta "gemma4" incluida en los tags del repositorio, que sugiere una inspiración o derivación de la familia Gemma. El recuento real de parámetros en safetensors es de 29.954.167.356, lo que confirma un modelo denso de aproximadamente 30B. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

La contribución técnica de este repositorio concreto es la cuantización. mradermacher ha generado cuantizaciones i1 (imatrix) empleando ficheros de importancia por tensor, lo que mejora la calidad frente a cuantizaciones estáticas equivalentes en tamaño. El repositorio incluye además el propio fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. Se ofrece también una variante de cuantizaciones estáticas en el repositorio hermano Saetbyeol-30B-GGUF.

## Capacidades

- Generación de texto conversacional en coreano e inglés, según los idiomas declarados.
- Soporte de conversación multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que permite su despliegue en infraestructuras de inferencia estándar.
- Ejecución local mediante llama.cpp y derivados gracias al formato GGUF.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se ha documentado capacidad de generación de código o matemáticas de forma específica.

## Casos de uso

- Asistente conversacional en coreano: el modelo declara soporte nativo de coreano, por lo que puede emplearse en atención al cliente o asistentes virtuales para ese mercado, desplegado localmente con una cuantización Q4_K_M (18,3 GB) en una GPU de 24 GB.
- Traducción coreano-inglés: al cubrir ambos idiomas, es adecuado para tareas de traducción y localización de contenido entre estos dos idiomas, ejecutándose en CPU con cuantizaciones IQ2 o IQ3 si no hay GPU disponible.
- Generación de contenido editorial en coreano: redacción de borradores, resúmenes y reescritura de textos, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones adicionales.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ1_S (7,1 GB) e IQ2 (8,6-10,8 GB) permiten ejecutar el modelo en CPU con RAM moderada, aunque con pérdida de calidad en los rangos más agresivos.
- Experimentación e investigación: investigadores que necesiten un modelo de 30B multilingüe (coreano/inglés) pueden usar las distintas cuantizaciones para comparar el impacto de la compresión en la calidad de salida.
- Fine-tuning sobre la versión safetensors y redistribución cuantizada: al ser Apache 2.0, es posible adaptar el modelo base y publicar nuevas cuantizaciones, práctica habitual en la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente el tamaño del fichero GGUF más 1-3 GB adicionales para KV cache y buffers.
- Cuantización Q4_K_M (18,3 GB): cabe en GPU de 24 GB (RTX 3090, RTX 4090, A10G, L4 de 24 GB) con contexto moderado.
- Cuantización Q5_K_M (21,4 GB) y Q6_K (24,7 GB): requieren 24 GB con contexto muy limitado o GPU de 32 GB o superior (A100 40 GB, H100, RTX 5090).
- Cuantizaciones IQ2 (8,6-10,8 GB) e IQ3 (11,9-16,3 GB): aptas para GPU de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) o para ejecución en CPU con RAM suficiente.
- Cuantización IQ1_S (7,1 GB): ejecutable en CPU con 16 GB de RAM; calidad degradada según el propio autor ("for the desperate").
- Despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte en vLLM o TGI para esta cuantización concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Saetbyeol-30B-i1-GGUF | ~30B | No disponible | ko, en | Apache 2.0 | GGUF |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Multilingüe | Gemma license | Safetensors, GGUF |
| Qwen2.5 32B | 32B | 128K | Multilingüe (incl. coreano) | Apache 2.0 | Safetensors, GGUF |

La comparativa con Gemma 2 27B y Qwen2.5 32B se ofrece a título orientativo por tamaño y categoría; no se dispone de datos de rendimiento del modelo Saetbyeol que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que no es posible verificar su calidad frente a alternativas de tamaño similar.
- El modelo está orientado a coreano e inglés; su rendimiento en castellano no está documentado y probablemente sea limitado.
- Las cuantizaciones IQ1 e IQ2 conllevan pérdida de calidad notable; el propio autor desaconseja IQ1 salvo en casos desesperados.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agénticos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- No se dispone de información sobre sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (gilje/Saetbyeol-30B) antes de su explotación en producción.
- El repositorio ocupa 327 GB por la acumulación de todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Saetbyeol-30B-i1-GGUF
- Modelo base: https://huggingface.co/gilje/Saetbyeol-30B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Saetbyeol-30B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Saetbyeol-30B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
