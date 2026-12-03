# mradermacher/sedweave-1.5b-GGUF

## Resumen

Sedweave 1.5b es un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) especializado en generacion de codigo a partir de texto (text-to-code), con un enfasis declarado en la verificacion de ejecucion ("execution-verified"). El modelo base fue desarrollado por asterbraid y esta disponible bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF estatica publicada por mradermacher, que facilita su despliegue en entornos locales y con recursos limitados.

El modelo parte de una arquitectura de tipo transformer con etiquetas que lo vinculan a la familia Qwen, segun los tags de la model card ("qwen", "transformers"). Su proposito principal es convertir descripciones en lenguaje natural en codigo ejecutable, un caso de uso muy demandado en asistentes de programacion, generacion automatica de scripts y pipelines de desarrollo. El hecho de estar entrenado con datos etiquetados como "execution-verified" sugiere que el dataset de entrenamiento prioriza la correccion funcional del codigo generado, aunque la informacion publica no detalla la metodologia exacta.

La relevancia actual del modelo radica en su tamano compacto y su licencia permisiva, que lo hacen adecuado para ejecucion en hardware de consumo y para integraciones en herramientas de desarrollo sin costes de licencia. Sin embargo, la informacion publica disponible es limitada: no se detallan la longitud de contexto, la composicion exacta del dataset ni resultados de benchmarks, lo que obliga a tratar muchas especificaciones como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun tags de la model card) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un transformer de la familia Qwen, con 1.543.714.304 parametros totales. No se especifica si emplea atencion con sesgo de causalidad estandar ni detalles sobre la ventana de contexto o el uso de tecnicas como decodificacion especulativa. El modelo base (asterbraid/sedweave-1.5b) se distribuye en formato safetensors, mientras que esta version es una conversion a GGUF realizada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf).

En cuanto al entrenamiento, la model card menciona dos datasets: asterbraid/sedweave-data y asterbraid/sedweave-real-data. El tag "execution-verified" indica que el proceso de entrenamiento incorpora verificacion de ejecucion del codigo generado, probablemente filtrando o puntuando ejemplos en funcion de si el codigo compila o se ejecuta correctamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de codigo a partir de descripciones en lenguaje natural (text-to-code), su caso de uso central.
- Generacion de texto general y conversacion (tag "conversational").
- Enfasis en correccion funcional del codigo gracias al entrenamiento con datos "execution-verified".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar fragmentos de codigo a partir de descripciones en ingles, ejecutandose en un portatil o estacion de trabajo con GPU de consumo gracias a sus cuantizaciones de 0,8 a 1,7 GB, lo que permite integrarlo en editores o IDE sin depender de la nube.
- Generacion de scripts de automatizacion: util para crear scripts de shell, Python o similares a partir de instrucciones, adecuado en entornos donde se prioriza la ejecucion correcta sobre la creatividad del codigo.
- Prototipado rapido de funciones: para desarrolladores que necesitan esbozos de funciones o clases a partir de una descripcion, con la ventaja de que el entrenamiento orientado a ejecucion reduce errores sintacticos.
- Educacion y aprendizaje de programacion: el modelo puede explicar o generar ejemplos de codigo en ingles, sirviendo como apoyo en entornos docentes con recursos limitados.
- Integracion en pipelines de CI/CD para generacion de tests: aunque no se documenta tool calling, el modelo puede generar codigo de pruebas a partir de descripciones de casos, integrándose en flujos automatizados.
- Despliegue en dispositivos con recursos muy limitados: las cuantizaciones Q2_K (0,8 GB) y Q3_K_S (0,9 GB) permiten ejecucion en CPU o GPUs integradas, util para prototipos y demos.
- Generacion de codigo en entornos air-gapped: al ser un modelo local con licencia Apache 2.0, puede desplegarse en infraestructuras sin conexion a internet, algo relevante en sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB (Q2_K), 1,0-1,1 GB (Q4_K_S / Q4_K_M), 1,4 GB (Q6_K), 1,7 GB (Q8_0) y 3,2 GB (f16), segun los tamanos de fichero publicados.
- GPU recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM es suficiente para las cuantizaciones bajas y medias; para f16 se recomienda al menos 4 GB. No se requiere A100 ni H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (GTX 1050 Ti o superior, RTX 3050, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con transformers; no se documenta soporte de vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sedweave-1.5b (este) | 1,54 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en text-to-code con verificacion de ejecucion |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Modelo de codigo de referencia de la familia Qwen; benchmarks publicos |
| DeepSeek-Coder-1.3B | 1,3 B | 16 K (tipico) | DeepSeek License | safetensors, GGUF | Orientado a codigo, con restricciones de licencia |
| StarCoder2-3B | 3 B | 16 K | BigCode OpenRAIL-M | safetensors, GGUF | Mayor tamano y contexto, licencia con restricciones de uso |

Nota: los datos de contexto y benchmarks de los modelos comparados provienen del conocimiento general de la familia y no de la informacion proporcionada en esta ficha; deben verificarse en sus respectivas model cards. Para sedweave-1.5b no se dispone de datos de contexto ni de benchmarks publicados.

## Limitaciones y advertencias

- Solo soporta ingles; el uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas establecidas es desconocido.
- Riesgo de alucinacion inherente a los modelos de 1,5 B: puede generar codigo sintacticamente plausible pero funcionalmente incorrecto, a pesar del entrenamiento "execution-verified".
- Longitud de contexto no documentada: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar experimentalmente el limite real.
- Capacidad limitada por el tamano: 1,5 B parametros restringen el razonamiento complejo, el codigo de gran extension y las tareas multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes deben verificarse por separado; la model card no detalla posibles restricciones de los datasets.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_M (marcada como "lower quality" por el autor); para produccion se recomienda Q4_K_M o superior.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad sin pruebas.
- El repositorio tiene 0 likes y fecha de creacion futura (2026-11-30), lo que sugiere escasa validacion comunitaria; conviene tratar el modelo con cautela en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sedweave-1.5b-GGUF
- Modelo base: https://huggingface.co/asterbraid/sedweave-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/sedweave-real-data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#sedweave-1.5b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
