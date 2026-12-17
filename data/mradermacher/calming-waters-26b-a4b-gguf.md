# mradermacher/Calming-Waters-26B-A4B-GGUF

## Resumen

Calming-Waters-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Sorihon/Calming-Waters-26B-A4B, un merge de modelos de 26B de parametros con arquitectura de mezcla de expertos (MoE) y aproximadamente 4B de parametros activos, segun se deduce de la nomenclatura "26B-A4B". La cuantizacion ha sido realizada por mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo base es un merge generado con mergekit, lo que indica que combina pesos de varios modelos preentrenados o ajustados para obtener un comportamiento hibrido. Esta orientado a conversacion en ingles y su relevancia practica radica en que ofrece un modelo de 26B totales con solo 4B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso equivalente y facilita su despliegue en hardware de consumo mediante cuantizacion.

El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, con tamanos que van de 10,9 GB a 27,7 GB, lo que permite elegir el equilibrio entre calidad y requisitos de memoria segun el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura A4B; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; no hay quants ponderadas/imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 187,7 GB con todos los quants); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo base es un merge creado con mergekit, una herramienta que combina los pesos de varios modelos mediante tecnicas de fusion (como SLERP, TIES o DARE). La nomenclatura "26B-A4B" indica una arquitectura de mezcla de expertos con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, aunque la model card no detalla la configuracion de expertos, el numero de capas ni la dimension oculta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El unico dato de entrenamiento implicito es que el modelo esta etiquetado como conversacional y orientado a ingles.

## Capacidades

- Generacion de texto en ingles, con etiqueta "conversational" que sugiere ajuste para dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de 26B, aunque no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Chat conversacional en ingles: el modelo esta etiquetado como conversacional y puede gestionar dialogos multi-turno, aunque se desconoce la ventana de contexto exacta. Adecuado para asistentes de texto en entornos donde el ingles sea el idioma principal.
- Despliegue en hardware de consumo: gracias a la cuantizacion GGUF y a los ~4B parametros activos, puede ejecutarse en GPUs consumer con 12-16 GB de VRAM usando quants Q4_K_S o Q4_K_M, lo que lo hace viable para prototipos locales con llama.cpp u Ollama.
- Generacion de texto en servidores sin GPU dedicada: las versiones Q2_K (10,9 GB) y Q3_K_S (12,6 GB) permiten inferencia en CPU con memoria RAM moderada, util para entornos de desarrollo o pruebas.
- Evaluacion de tecnicas de merge: al ser un merge de mergekit, resulta util como caso de estudio para investigadores que analizan como la fusion de pesos afecta al rendimiento de modelos MoE.
- Integracion en pipelines de transformadores: al estar disponible en formato transformers y GGUF, puede integrarse en aplicaciones existentes que usen la libreria transformers o llama.cpp sin conversiones adicionales.
- Experimentacion con cuantizacion: el repositorio ofrece diez niveles de cuantizacion, lo que permite comparar calidad y rendimiento entre Q2_K y Q8_0 en un mismo modelo para calibrar el compromiso memoria/calidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~10,9 GB
  - Q3_K_S: ~12,6 GB
  - Q4_K_S: ~16,0 GB (recomendado por el autor, rapido)
  - Q4_K_M: ~17,3 GB (recomendado por el autor, rapido)
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~23,3 GB
  - Q8_0: ~27,7 GB
- GPU recomendadas: no hay datos especificos del autor. Por tamano, Q4_K_M cabe en GPUs de 24 GB (RTX 3090, RTX 4090, A5000) con margen para contexto; Q8_0 requiere GPUs de 32 GB o superiores (A100 40GB, H100, RTX A6000).
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con quants Q4_K_M o inferiores; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) con Q3_K_M o Q4_K_S ajustando el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base tambien es compatible con transformers y, por tanto, con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con ~4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Calming-Waters-26B-A4B-GGUF | ~26B totales, ~4B activos (inferido) | No disponible | No disponible | GGUF | Merge de mergekit, solo ingles |
| Mixtral 8x7B | ~47B totales, ~13B activos | 32K | Apache 2.0 | GGUF, safetensors | MoE de referencia, multilingue |
| Qwen2.5-32B | ~32B densos | 128K | Apache 2.0 (segun version) | GGUF, safetensors | Denso, no MoE |
| DeepSeek-V2-Lite | ~16B totales, ~2,4B activos | 32K | MIT (segun version) | safetensors, GGUF | MoE ligero |

La comparativa es aproximada: no hay datos de rendimiento del modelo Calming-Waters, por lo que no puede establecerse una jerarquia de calidad frente a estas alternativas. La principal diferencia estructural es su condicion de merge sin documentacion de entrenamiento ni licencia declarada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido. Es un riesgo critico para produccion hasta que el autor del modelo base aclare la licencia.
- Modelo solo en ingles: los metadatos indican "en" como unico idioma; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni otras tareas, lo que impide compararlo objetivamente con alternativas.
- Merge sin documentacion: al ser un merge de mergekit, no se conocen los modelos de origen ni el proceso de fusion, lo que dificulta evaluar sesgos heredados y comportamiento en dominios especificos.
- Riesgo de alucinacion: no cuantificado; como cualquier modelo generativo sin evaluacion publicada, debe validarse en la tarea concreta antes de usarlo en produccion.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas sin verificacion empirica.
- Cuantizaciones estaticas unicamente: el autor indica que no hay quants ponderadas ni imatrix disponibles, lo que puede suponer una perdida de calidad mayor en los niveles bajos (Q2_K, Q3_K) frente a alternativas con imatrix.
- Repositorio muy grande (187,7 GB): descargar el repo completo no es practico; conviene descargar solo el archivo GGUF del nivel de cuantizacion deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Calming-Waters-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Calming-Waters-26B-A4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Calming-Waters-26B-A4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
