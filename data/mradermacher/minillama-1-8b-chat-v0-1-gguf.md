# mradermacher/MiniLlama-1.8b-Chat-v0.1-GGUF

## Resumen

MiniLlama-1.8b-Chat-v0.1-GGUF es la version cuantizada en formato GGUF del modelo MiniLlama-1.8b-Chat-v0.1, un modelo conversacional de 1.892.845.568 parametros (aproximadamente 1,8 mil millones) desarrollado originalmente por el usuario frankenmerger y cuantizado por mradermacher. Se trata de un modelo de tipo transformer decoder-only orientado a generacion de texto y conversacion, afinado sobre datasets de instrucciones y preferencias como Hercules-v3.0, Hyperion-v2.0 y OpenHermes2.5-dpo-binarized-alpha.

La relevancia de esta publicacion reside en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K de 0,8 GB hasta f16 de 3,9 GB), lo que permite ejecutarlo en hardware de consumo modesto, incluso en CPU, mediante llama.cpp u Ollama. El modelo esta publicado bajo licencia Apache 2.0 y soporta unicamente el idioma ingles.

Al tratarse de una cuantizacion, la ficha describe tanto el modelo base como las caracteristicas especificas de los archivos GGUF proporcionados por mradermacher, que incluyen cuantizaciones estaticas y una variante separada con cuantizacion ponderada/imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la configuracion interna) |
| Parametros totales | 1.892.845.568 (aproximadamente 1,8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de aproximadamente 1,8 mil millones de parametros, disenado para generacion de texto y conversacion. La model card no proporciona detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni longitud de contexto nativa. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset de preentrenamiento.

El afinamiento se realizo sobre tres datasets de instrucciones y preferencias: Locutusque/Hercules-v3.0, Locutusque/hyperion-v2.0 y argilla/OpenHermes2.5-dpo-binarized-alpha. La presencia de un dataset DPO binarizado sugiere que se aplico optimizacion directa de preferencias (DPO) en la fase de alineamiento, aunque la model card no detalla el procedimiento exacto ni hiperparametros. La cuantizacion GGUF fue realizada por mradermacher con la herramienta de conversion de llama.cpp, y existe una variante adicional con cuantizacion imatrix/ponderada publicada en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat multi-turno.
- Razonamiento basico y respuesta a instrucciones, derivado del afinamiento sobre datasets de instrucciones.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano de 1,8 B de parametros.
- Capacidad de seguir instrucciones conversacionales gracias al entrenamiento con DPO.
- Soporte de cuantizacion GGUF para inferencia en CPU y GPU de consumo.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado rapido de chatbots en local: el modelo puede ejecutarse en un portatil con llama.cpp u Ollama usando la cuantizacion Q4_K_M (1,2 GB), lo que permite desarrollar y probar interfaces conversacionales sin depender de APIs externas.
- Educacion y experimentacion con LLM: adecuado para cursos y talleres donde se necesita un modelo pequeno que quepa en GPU de consumo (por ejemplo, una RTX 3060 de 12 GB) y permita experimentar con cuantizacion, prompting y fine-tuning ligero.
- Asistentes de texto en dispositivos con recursos limitados: al ocupar entre 0,8 y 2,1 GB en cuantizaciones Q2_K a Q8_0, puede integrarse en aplicaciones de escritorio o embebidas que requieran generacion de texto sin conexion.
- Generacion de respuestas cortas en entornos de bajo presupuesto: util para tareas de resumen, clasificacion o reescritura de textos breves en ingles donde no se requiere razonamiento complejo.
- Base para fine-tuning adicional: al estar bajo Apache 2.0 y en formato transformers, puede servir como punto de partida para ajustes especificos de dominio en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes GGUF, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad de salida en un mismo modelo.
- Inferencia en CPU con llama.cpp: las cuantizaciones Q2_K y Q3_K_S (0,8-0,9 GB) permiten ejecutar el modelo en equipos sin GPU, aunque con calidad reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K) a 2,1 GB (Q8_0) en cuantizaciones GGUF; 3,9 GB para f16. El modelo base en transformers en precision completa requeriria alrededor de 4 GB en fp16 y mas en fp32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como GTX 1650, RTX 3050, RTX 3060 o superiores. Para f16 se recomienda al menos 6 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base puede desplegarse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniLlama-1.8b-Chat-v0.1-GGUF | 1,8 B | No disponible | Apache 2.0 | GGUF | Modelo conversacional en ingles, 12 cuantizaciones |
| Llama 3.2 1B Instruct | 1,2 B | 128 K | Llama 3.2 Community License | GGUF, safetensors | Modelo oficial de Meta, multilingue, contexto largo |
| Qwen2.5 1.5B Instruct | 1,5 B | 32 K | Apache 2.0 | GGUF, safetensors | Multilingue, buen rendimiento en codigo y matematicas |
| SmolLM2 1.7B Instruct | 1,7 B | 8 K | Apache 2.0 | GGUF, safetensors | Modelo de Hugging Face, orientado a eficiencia |

La comparativa se basa en caracteristicas publicas conocidas de estos modelos; no se dispone de datos de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado principalmente con datasets en ingles, puede presentar sesgos culturales y linguisticos propios de esos datos; no se documentan analisis de sesgo.
- Riesgo de alucinacion: como todo LLM de 1,8 B de parametros, la probabilidad de generar informacion incorrecta o inventada es alta, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- Caveats para produccion: el modelo es de tamano reducido y no se han publicado benchmarks; no se recomienda para tareas criticas sin evaluacion previa. Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad. El repositorio tiene muy pocas descargas (190) y ningun like, lo que indica una validacion comunitaria limitada.
- La model card no detalla la arquitectura interna ni el contexto nativo, lo que limita la reproducibilidad tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniLlama-1.8b-Chat-v0.1-GGUF
- Modelo base: https://huggingface.co/frankenmerger/MiniLlama-1.8b-Chat-v0.1
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/MiniLlama-1.8b-Chat-v0.1-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#MiniLlama-1.8b-Chat-v0.1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Dataset Hercules-v3.0: https://huggingface.co/datasets/Locutusque/Hercules-v3.0
- Dataset hyperion-v2.0: https://huggingface.co/datasets/Locutusque/hyperion-v2.0
- Dataset OpenHermes2.5-dpo-binarized-alpha: https://huggingface.co/datasets/argilla/OpenHermes2.5-dpo-binarized-alpha
