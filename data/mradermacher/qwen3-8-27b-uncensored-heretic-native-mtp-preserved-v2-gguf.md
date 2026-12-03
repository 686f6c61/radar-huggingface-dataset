# mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF es una cuantizacion estatica en formato GGUF del modelo llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2, publicada por mradermacher. Se trata de una variante "abliterated" o "decensored" de un modelo de la familia Qwen de 27.320.697.856 parametros (aproximadamente 27,3 mil millones), en la que se ha eliminado o reducido el alineamiento de seguridad del modelo original para permitir respuestas sin rechazos (uncensored). El sufijo "Heretic" hace referencia a la tecnica de abliteration aplicada sobre los pesos, y "Native-MTP-Preserved" indica que se ha conservado el mecanismo nativo de prediccion multi-token (MTP) del modelo base.

El modelo resuelve el problema de disponer de un LLM de gran tamano con capacidad de generacion sin restricciones de contenido, empaquetado en cuantizaciones GGUF para su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles. Es relevante para investigadores que necesitan estudiar el comportamiento de modelos sin alineamiento, para tareas creativas o de rol donde los filtros resultan limitativos, y para desarrolladores que quieren desplegar un modelo de ~27B en local con un unico fichero de pesos.

La ficha describe exclusivamente la version cuantizada GGUF; los detalles de entrenamiento, datasets y arquitectura interna del modelo base original no estan documentados en la informacion proporcionada. La licencia declarada es Apache 2.0 y el unico idioma soportado declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible); conserva mecanismo nativo MTP (multi-token prediction) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo de 192,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer y de la presencia de un mecanismo nativo de prediccion multi-token (MTP) que, segun el nombre del modelo, se ha preservado durante el proceso de abliteration. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento en el modelo original.

El proceso especifico que da lugar a esta variante es una cuantizacion estatica realizada por mradermacher sobre los pesos del modelo llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2, usando la version 2 del pipeline de cuantizacion (quantize_version: 2, output_tensor_quantised: 1, convert_type: hf). Se ofrecen tambien cuantizaciones ponderadas con imatrix en un repositorio separado. No se proporcionan detalles sobre la tecnica de abliteration aplicada por el autor original del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, sin las restricciones de rechazo tipicas de los modelos alineados (uncensored/abliterated).
- Razonamiento y generacion de codigo heredados del modelo base Qwen subyacente, aunque no se documentan evaluaciones especificas.
- Soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, lo que sugiere capacidad de procesamiento de imagenes junto con texto.
- Prediccion multi-token (MTP) nativa preservada, orientada a acelerar la decodificacion.
- Compatibilidad con endpoints (tag endpoints_compatible) para su uso en servicios de inferencia.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como se comporta un modelo de ~27B tras eliminar el alineamiento, comparando respuestas con la version original para analizar sesgos y rechazos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde los modelos alineados rechazan la peticion.
- Role-play y companeros conversacionales: el formato conversacional y la ausencia de rechazos lo hacen adecuado para personajes con personalidad marcada en aplicaciones de entretenimiento.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (17,1 GB) o Q4_K_S (15,9 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM mediante llama.cpp u Ollama.
- Analisis de texto sin restricciones tematicas: procesamiento de corpus que contienen contenido sensible (por ejemplo, analisis de discurso de odio o material medico explicito) donde un modelo alineado se negaria a operar.
- Prototipado rapido con vision: usando los ficheros mmproj junto con el modelo principal, se pueden realizar pruebas de descripcion de imagenes o VQA en local.
- Fine-tuning posterior: los pesos GGUF no son ideales para reentrenamiento, pero el modelo base en safetensors del que deriva puede servir como punto de partida para ajustes especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero, mas overhead de contexto y KV cache):
  - Q2_K: ~11,3 GB
  - Q3_K_M: ~13,8 GB
  - IQ4_XS: ~15,8 GB
  - Q4_K_S: ~15,9 GB
  - Q4_K_M: ~17,1 GB
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~22,5 GB
  - Q8_0: ~29,1 GB
- GPU recomendadas: para Q4_K_M en adelante, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada. Las cuantizaciones Q2_K y Q3_K pueden caber en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB con cuantizaciones Q2/Q3 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de inferencia estilo OpenAI. Para el modelo base en safetensors serian necesarios vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF (este) | ~27,3 B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj), MTP preservado |
| Modelo base llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | ~27,3 B | no disponible | Apache 2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Cuantizaciones imatrix del mismo modelo (mradermacher/...-i1-GGUF) | ~27,3 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones ponderadas con imatrix, mayor calidad por bit |

No se dispone de datos de rendimiento ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No apto para exposicion directa a usuarios finales sin moderacion adicional.
- Riesgo elevado de alucinacion: al haberse degradado el alineamiento, la fiabilidad factual puede verse afectada; no se documentan evaluaciones que lo cuantifiquen.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Los pesos GGUF estan pensados para inferencia, no para fine-tuning directo; para reentrenar hay que partir del modelo base en safetensors.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, codigo) respecto al modelo original; no hay benchmarks que lo confirmen.
- La fecha de creacion del repositorio (2026-11-30) y el nombre "Qwen3.8" no corresponden a ninguna version publica conocida de Qwen en el momento de redactar esta ficha; conviene verificar la procedencia real del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-i1-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
