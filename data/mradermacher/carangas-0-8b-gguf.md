# mradermacher/Carangas-0.8B-GGUF

## Resumen

Carangas-0.8B-GGUF es la version cuantizada en formato GGUF del modelo base Carangueijo-Labs/Carangas-0.8B, un modelo de lenguaje conversacional de aproximadamente 752 millones de parametros desarrollado por Carangueijo Labs y orientado principalmente al portugues de Brasil, con soporte secundario de ingles. La cuantizacion ha sido realizada por mradermacher, un publicador habitual de versiones GGUF de modelos open source, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para ejecucion local en hardware modesto: al tratarse de un modelo sub-1000 millones de parametros, las versiones cuantizadas ocupan entre 0,5 GB y 1,6 GB en disco, lo que permite inferencia en CPU o en GPUs de consumo con poca VRAM. Su relevancia actual radica en la combinacion de licencia permisiva, soporte nativo de portugues brasileno y un rango de cuantizaciones que cubre desde Q2_K hasta f16, facilitando su despliegue en entornos con recursos limitados.

La informacion disponible sobre el modelo base es escasa: no se publican detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (~0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | pt (portugues de Brasil), en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura del modelo base Carangueijo-Labs/Carangas-0.8B en los datos disponibles. El identificador de libreria es transformers y el pipeline es conversacional, lo que sugiere un modelo de tipo decoder-only para generacion de texto, pero no se especifica si se trata de un transformer estandar, un modelo con atencion lineal u otra variante.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica disponible corresponde al proceso de cuantizacion: mradermacher genera cuantizaciones estaticas (indicado como quantize_version 2, output_tensor_quantised 1, convert_type hf) y ofrece tambien cuantizaciones ponderadas/imatrix en un repositorio separado (Carangas-0.8B-i1-GGUF).

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles, segun los idiomas declarados en la model card.
- Uso en pipelines de transformers y en motores compatibles con GGUF (llama.cpp, Ollama y similares).
- Formato conversacional, adecuado para interacciones de chat multi-turno.
- No se dispone de informacion sobre soporte de tool calling, function calling, razonamiento multi-paso o capacidades de agente.
- No se dispone de informacion sobre capacidades de vision, audio, modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingues limitadas a los idiomas declarados: portugues y ingles.

## Casos de uso

- Chat local en portugues de Brasil: el modelo puede desplegarse en un portatil o en un servidor sin GPU mediante llama.cpp u Ollama, usando cuantizaciones Q4_K_M (0,6 GB) para respuestas rapidas en conversaciones en portugues.
- Prototipado de asistentes conversacionales en entornos de desarrollo: al ser un modelo pequeno con licencia Apache 2.0, es adecuado para iterar rapidamente sobre prompts y flujos de dialogo antes de escalar a modelos mayores.
- Educacion y pruebas de concepto: su tamano reducido permite ejecutarlo en aulas o entornos academicos con hardware basico, sirviendo para demostrar el funcionamiento de pipelines de inferencia GGUF.
- Aplicaciones embebidas o de borde: las cuantizaciones Q2_K y Q3_K (0,5-0,6 GB) caben en dispositivos con memoria limitada, lo que permite integrar generacion de texto en aplicaciones de escritorio o dispositivos con CPU.
- Filtrado y clasificacion de texto en portugues: el modelo puede usarse para tareas ligeras de generacion controlada o reescritura de texto en portugues brasileno en pipelines de procesamiento por lotes.
- Base para ajuste fino ligero: al publicarse en transformers y con licencia permisiva, puede servir como punto de partida para fine-tuning en dominios especificos en portugues, aunque su capacidad de contexto y razonamiento es limitada frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB y 0,9 GB para cuantizaciones Q2_K a Q8_0; aproximadamente 1,6 GB para la version f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carangas-0.8B-GGUF | ~0,75B | no disponible | Apache 2.0 | GGUF | Enfoque en portugues de Brasil |
| Modelos comparables de ~0,5-1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar orientado a portugues de Brasil, es probable que su rendimiento en otros idiomas sea limitado.
- Riesgo de alucinacion: no cuantificado; en modelos de ~0,8B el riesgo de generar informacion incorrecta es habitualmente alto, aunque no hay datos especificos para este modelo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a portugues e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveats para produccion: la ausencia de benchmarks y de documentacion sobre arquitectura y entrenamiento dificulta evaluar su fiabilidad en tareas criticas; se recomienda validacion propia antes de desplegarlo.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad; la propia model card recomienda Q4_K_M y Q8_0 como opciones rapidas y de buena calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Carangas-0.8B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Carangas-0.8B-i1-GGUF
- Pagina de vision general del modelo: https://hf.tst.eu/model#Carangas-0.8B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
