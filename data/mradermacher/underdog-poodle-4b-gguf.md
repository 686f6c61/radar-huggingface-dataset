# mradermacher/Underdog-Poodle-4B-GGUF

## Resumen

Underdog-Poodle-4B es un modelo de lenguaje de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) desarrollado por LoyalAI y distribuido en formato GGUF por mradermacher. Esta especializado en tool calling, function calling y flujos de agentes, segun las etiquetas declaradas en su model card. La licencia es cc-by-nc-4.0, lo que restringe el uso comercial.

El repositorio que nos ocupa no contiene los pesos originales en safetensors, sino una coleccion de cuantizaciones estaticas en formato GGUF generadas a partir del modelo base `LoyalAI/Underdog-Poodle-4B`. Incluye variantes desde Q2_K hasta f16, ademas de dos ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, lo que sugiere que el modelo base incorpora capacidades de vision.

La relevancia de esta publicacion radica en que permite ejecutar un modelo orientado a agentes y function calling en hardware de consumo, con tamanos que van desde 2,1 GB (Q2_K) hasta 8,8 GB (f16). El unico idioma declarado es el ingles. No se dispone de informacion sobre arquitectura interna, longitud de contexto ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.326.350.848 (4,3 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en los datos disponibles. El nombre del modelo base (`LoyalAI/Underdog-Poodle-4B`) y la referencia a la licencia de `Qwen/Qwen3.5-4B` en el campo `license_link` de la model card sugieren un posible linaje o derivacion de la familia Qwen, pero esto no se confirma explicitamente en la documentacion proporcionada.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La presencia de ficheros mmproj en el repositorio indica que el modelo base incorpora un proyector multimodal, lo que apunta a capacidades de vision, aunque no se detalla su naturaleza ni su entrenamiento. Las etiquetas `tool-calling`, `function-calling` y `agents` indican que el modelo fue ajustado o disenado para emitir llamadas a herramientas estructuradas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: el modelo esta etiquetado especificamente para emitir llamadas a funciones estructuradas, lo que lo hace adecuado para integraciones con APIs y frameworks de agentes.
- Soporte para flujos de agentes y razonamiento multi-paso, segun las etiquetas declaradas.
- Capacidades multimodales: la presencia de ficheros mmproj (Q8_0 y f16) indica soporte de entrada visual, aunque no se detalla la resolucion ni el tipo de tareas de vision soportadas.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se menciona un modo de razonamiento explicito (thinking mode) ni etiquetas think en la informacion disponible.

## Casos de uso

- Agentes autonomos con llamadas a herramientas: el modelo puede integrarse en frameworks como LangChain o LlamaIndex para orquestar APIs externas, ya que su entrenamiento orientado a function calling le permite emitir JSON estructurado con los argumentos correctos.
- Automatizacion de tareas de back-office: con un tamano de 4,3 B y cuantizaciones de 2,7-2,9 GB (Q4_K_S/Q4_K_M), puede desplegarse en un servidor modesto para clasificar tickets, extraer datos de formularios o enrutar peticiones a otros servicios.
- Asistente de desarrollo local: integrado en un IDE o CLI mediante llama.cpp u Ollama, puede generar llamadas a herramientas de compilacion, ejecucion de tests o consulta de documentacion, aprovechando su soporte de function calling.
- Procesamiento de documentos con vision: gracias a los ficheros mmproj, puede emplearse para extraer informacion de imagenes o capturas de pantalla en pipelines de digitalizacion, siempre que se valide la calidad de la cuantizacion multimodal.
- Prototipado rapido de agentes en hardware de consumo: al caber en GPUs consumer con 4-8 GB de VRAM en cuantizaciones Q4-Q5, permite iterar sobre disenos de agentes sin depender de APIs en la nube.
- Chatbot de atencion al cliente en ingles: para despliegues con requisitos de baja latencia y coste contenido, un modelo de 4 B cuantizado a Q4_K_M ofrece un equilibrio razonable entre calidad y velocidad en una unica GPU.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 12 variantes de cuantizacion del mismo modelo, lo que facilita experimentos controlados sobre el impacto de la cuantizacion en tareas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,1 GB
  - Q3_K_S: ~2,2 GB
  - Q3_K_M: ~2,4 GB
  - Q3_K_L: ~2,6 GB
  - IQ4_XS: ~2,7 GB
  - Q4_K_S: ~2,7 GB
  - Q4_K_M: ~2,9 GB
  - Q5_K_S: ~3,2 GB
  - Q5_K_M: ~3,3 GB
  - Q6_K: ~3,7 GB
  - Q8_0: ~4,7 GB
  - f16: ~8,8 GB
  - mmproj-Q8_0: ~0,5 GB adicionales (solo si se usa vision)
  - mmproj-f16: ~0,8 GB adicionales (solo si se usa vision)
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para Q4_K_M con contexto moderado (RTX 3060, RTX 4060, RTX 4070). Para Q8_0 o f16 se recomienda 8-12 GB (RTX 4070 Ti, RTX 4080). Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano, pero permiten mayor paralelismo y throughput.
- Cabe en GPU consumer: si, en todas las cuantizaciones hasta Q8_0 con 8 GB de VRAM; f16 requiere ~10-12 GB contando contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints estandar). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa para un modelo de 4 B en Q4_K_M sobre una RTX 4090, cabria esperar decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Underdog-Poodle-4B (este) | 4,3 B | no disponible | cc-by-nc-4.0 | GGUF | Especializado en tool calling y agentes; solo ingles; multimodal via mmproj |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Uso comercial permitido; buen soporte de tool calling; multilingue |
| Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Contexto muy largo; multilingue; licencia con restricciones para grandes empresas |
| Phi-3.5-mini-instruct | 3,8 B | 131.072 tokens | MIT | safetensors, GGUF | Contexto largo; licencia permisiva; buen rendimiento en razonamiento |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas. La principal desventaja de Underdog-Poodle-4B frente a las alternativas es la licencia cc-by-nc-4.0, que prohibe el uso comercial, y la limitacion al ingles.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa del titular de los derechos. Esto descarta el modelo para productos o servicios de pago.
- Solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- No se dispone de informacion sobre sesgos conocidos, datos de entrenamiento ni procesos de alineamiento, lo que impide evaluar riesgos de sesgo de genero, raza o ideologia.
- Riesgo de alucinacion inherente a modelos de 4 B: la capacidad de razonamiento y la fidelidad factual son limitadas en comparacion con modelos mas grandes; en tareas de tool calling, esto puede traducirse en llamadas con argumentos incorrectos o inventados.
- La cuantizacion Q2_K y Q3_K_M degradan la calidad de forma notable (el propio autor marca Q3_K_M como "lower quality"); para produccion se recomienda Q4_K_M o superior.
- El soporte multimodal depende de los ficheros mmproj; no se detalla la calidad ni las capacidades exactas de vision, por lo que debe validarse antes de usarlo en pipelines criticos.
- No se especifica la longitud de contexto; si el modelo base tiene una ventana limitada, las tareas de agentes con historiales largos pueden truncarse.
- El repositorio tiene solo 2 likes y 1743 descargas, lo que indica una adopcion limitada y poca validacion por parte de la comunidad.
- Al ser una cuantizacion de un modelo base de terceros, los errores o comportamientos anomalos pueden provenir tanto del modelo original como del proceso de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Underdog-Poodle-4B-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Underdog-Poodle-4B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Underdog-Poodle-4B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Underdog-Poodle-4B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia referenciada (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
