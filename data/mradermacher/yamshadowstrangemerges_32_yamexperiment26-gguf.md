# mradermacher/YamshadowStrangemerges_32_YamExperiment26-GGUF

## Resumen

YamshadowStrangemerges_32_YamExperiment26-GGUF es la version cuantizada en formato GGUF del modelo de lenguaje YamshadowStrangemerges_32_YamExperiment26, publicado por el usuario MaziyarPanahi y empaquetado por mradermacher. Se trata de un merge de modelos (tag "merge" en la model card) orientado a generacion de texto en ingles, con 7.241.732.096 parametros reales (aproximadamente 7,2 mil millones) segun los pesos en safetensors del modelo base. La licencia declarada es Apache 2.0.

La relevancia de esta publicacion es fundamentalmente practica: mradermacher ofrece un conjunto completo de cuantizaciones GGUF estaticas (desde Q2_K hasta f16) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo imposible con los pesos completos en safetensors. El repositorio ocupa 63,9 GB en total, aunque cada archivo individual es mucho menor (el Q4_K_M, recomendado por el autor, pesa 4,5 GB).

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base. La model card se limita a describir el proceso de cuantizacion y a listar los archivos generados; no incluye resultados de benchmarks ni detalles tecnicos del modelo original. Todo lo que sigue se basa estrictamente en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como "merge"; transformer, presumiblemente, sin confirmar) |
| Parametros totales | 7.241.732.096 (7,2 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y Safetensors (modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la documentacion disponible. La etiqueta "merge" indica que YamshadowStrangemerges_32_YamExperiment26 es el resultado de la fusion de dos o mas modelos, una practica habitual para combinar capacidades de distintos checkpoints sin reentrenamiento adicional. El nombre sugiere una experimentacion (YamExperiment26) sobre modelos de la familia Yamshadow y Strangemerges, pero no se detalla la receta de fusion, los modelos de origen ni los hiperparametros empleados.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El modelo base fue publicado por MaziyarPanahi y esta disponible en Hugging Face; la version aqui descrita es una conversion estatica a GGUF realizada por mradermacher con convert_type hf y output_tensor_quantised. El autor indica que no hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion, y que no las tiene planificadas salvo peticion explicita.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado como text-generation y su unico idioma declarado es el ingles.
- Compatibilidad con text-generation-inference (TGI): la etiqueta aparece en los metadatos del modelo base.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio, koboldcpp) gracias al formato GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible" en los metadatos de Hugging Face).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues mas alla del ingles.
- No se dispone de informacion sobre etiquetas think ni modos de pensamiento explicito.

## Casos de uso

- Prototipado local de generacion de texto: con la cuantizacion Q4_K_M (4,5 GB) el modelo puede ejecutarse en una GPU de consumo de 8 GB de VRAM o incluso en CPU con RAM suficiente, lo que permite experimentar con un LLM de 7 B sin infraestructura cloud.
- Generacion de texto creativo en ingles: el origen del modelo como merge de checkpoints sugiere un ajuste orientado a estilo narrativo o conversacional, adecuado para redaccion de ficcion, guiones y contenido editorial en ingles.
- Chat conversacional de proposito general: al ser un modelo de 7 B en ingles, puede servir como base para asistentes conversacionales ligeros desplegados en local o en servidores modestos.
- Fine-tuning posterior sobre datos propios: al estar disponible en safetensors y con licencia Apache 2.0, el modelo base puede adaptarse con LoRA o QLoRA para dominios especificos antes de recuantizar a GGUF.
- Experimentacion con tecnicas de cuantizacion: el repositorio ofrece doce variantes de cuantizacion del mismo modelo, lo que permite comparar calidad (perplejidad) frente a tamano y velocidad en un mismo checkpoint, util para investigacion sobre cuantizacion.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,8 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en dispositivos con poca memoria, como mini-PC o portatiles sin GPU dedicada, a costa de degradar la calidad.
- Evaluacion comparativa de merges: investigadores interesados en el efecto de las fusiones de modelos pueden usar esta version cuantizada como referencia rapida sin descargar los pesos completos en f16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,8 GB
  - Q3_K_S: ~3,3 GB
  - Q3_K_M: ~3,6 GB
  - Q3_K_L: ~3,9 GB
  - IQ4_XS: ~4,0 GB
  - Q4_K_S: ~4,2 GB
  - Q4_K_M: ~4,5 GB (recomendado por el autor)
  - Q5_K_S: ~5,1 GB
  - Q5_K_M: ~5,2 GB
  - Q6_K: ~6,0 GB
  - Q8_0: ~7,8 GB
  - f16: ~14,6 GB
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 o RTX 4090 pueden alojar comodamente las cuantizaciones Q4 a Q8. Para f16 se recomienda una GPU de 16 GB o superior (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de consumo con 8 GB o mas de VRAM; las variantes Q2 a Q4 caben incluso en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en safetensors es compatible con transformers y text-generation-inference.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo para ninguna de las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YamshadowStrangemerges_32_YamExperiment26-GGUF | 7,2 B | no disponible | Apache 2.0 | GGUF, Safetensors | Merge experimental, solo ingles, sin benchmarks publicos |
| Mistral-7B-Instruct (referencia de categoria) | 7,2 B | 32 K (v0.2) | Apache 2.0 | Safetensors, GGUF | Ampliamente evaluado, soporte multilingue parcial, ecosistema maduro |
| Llama 3.1 8B Instruct (referencia de categoria) | 8,0 B | 128 K | Llama 3.1 Community License | Safetensors, GGUF | Benchmarks publicos extensos, multilingue, uso comercial con restricciones |
| Qwen2.5 7B Instruct (referencia de categoria) | 7,6 B | 128 K | Apache 2.0 | Safetensors, GGUF | Multilingue, buenos resultados en codigo y matematicas |

La comparativa se ofrece como referencia de categoria (modelos de ~7-8 B), ya que no se han publicado datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa directa. El modelo aqui descrito carece de benchmarks publicos y de informacion sobre contexto, lo que limita cualquier comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica del rendimiento del modelo en tareas estandar, por lo que su calidad real es desconocida.
- Modelo solo en ingles: la model card declara unicamente el idioma ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Origen opaco: al ser un merge sin documentacion de la receta, se desconoce que modelos lo componen y que sesgos o comportamientos hereda de ellos.
- Riesgo de alucinacion: inherente a los modelos de 7 B sin alineacion documentada; no se ha publicado informacion sobre RLHF, DPO o filtros de seguridad.
- Sesgos desconocidos: sin informacion sobre los datos de entrenamiento, no es posible evaluar sesgos de genero, raza, religion u otros.
- Contexto desconocido: se desconoce la longitud de ventana; usarlo con contextos largos puede producir degradacion o errores.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Sin cuantizaciones imatrix: el autor indica que no hay cuantizaciones ponderadas disponibles, lo que suele implicar una perdida de calidad algo mayor en tamanos pequenos frente a alternativas imatrix.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los modelos fusionados en el merge original no impongan restricciones adicionales, algo que no se puede confirmar con la informacion disponible.
- Fecha de actualizacion futura: el repositorio muestra una fecha de actualizacion de 2026-12-06, lo que puede indicar metadatos inconsistentes o un error de la plataforma; conviene verificar el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/YamshadowStrangemerges_32_YamExperiment26-GGUF
- Modelo base en Hugging Face: https://huggingface.co/MaziyarPanahi/YamshadowStrangemerges_32_YamExperiment26
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#YamshadowStrangemerges_32_YamExperiment26-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
