# mradermacher/Swift-Inkling-2-Mini-GGUF

## Resumen

Swift-Inkling-2-Mini es un modelo de lenguaje de tipo mixtura de expertos (MoE) desarrollado por ukisai, orientado a razonamiento eficiente en tokens y a flujos de trabajo agénticos, incluido el uso en terminal. Esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos con llama.cpp y herramientas compatibles con el formato GGUF.

El modelo base cuenta con 26.070.385.152 parametros totales (segun los pesos en safetensors del repositorio), lo que lo situa en la categoria de modelos de aproximadamente 26.000 millones de parametros. Al ser una arquitectura MoE, solo una fraccion de esos parametros se activa por token, aunque el dato de parametros activos no esta disponible en la informacion proporcionada. La model card menciona capacidades de razonamiento eficiente, uso eficiente de tokens, post-entrenamiento y evaluacion en terminal-bench, lo que sugiere un enfasis en tareas agénticas y de linea de comandos.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de este tamano en hardware mas modesto mediante cuantizacion GGUF, con opciones desde Q2_K (11 GB) hasta Q8_0 (27,9 GB). La licencia Apache 2.0 facilita su adopcion comercial. El modelo esta etiquetado unicamente para ingles, lo que limita su uso directo en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), transformer (segun etiquetas de la model card) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura de mixtura de expertos (MoE) dentro de la familia Inkling, con etiquetas que destacan razonamiento, eficiencia de tokens, post-entrenamiento y capacidades agénticas. El modelo base es ukisai/Swift-Inkling-2-Mini, y esta version es una conversion estatica a GGUF realizada por mradermacher mediante su pipeline de cuantizacion (convert_type hf, quantize_version 2). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card menciona un suplemento multimodal (mmproj) en los archivos GGUF, lo que sugiere capacidades de vision, aunque no se detalla la arquitectura del codificador visual ni el esquema de entrenamiento multimodal. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La etiqueta terminal-bench indica que el modelo ha sido evaluado o entrenado con enfasis en tareas de terminal, pero no se aportan resultados numericos.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta etiquetado como orientado a razonamiento y post-entrenamiento, con enfasis en eficiencia de tokens.
- Modo de pensamiento eficiente: la etiqueta efficient-thinking sugiere un modo de razonamiento optimizado en tokens, aunque no se detalla su funcionamiento ni si usa etiquetas think.
- Capacidades agénticas: la etiqueta agentic y la mencion a terminal-bench indican soporte para tareas multi-paso y uso de terminal.
- Soporte multimodal: los archivos mmproj (Q8_0 y f16) indican capacidad de procesamiento de imagenes, aunque no se detalla su alcance.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con servicios de inferencia compatibles.

## Casos de uso

- Automatizacion de tareas en terminal: el modelo esta etiquetado con terminal-bench y agentic, por lo que puede emplearse en agentes que ejecutan comandos, interpretan salidas y encadenan pasos en entornos de linea de comandos.
- Razonamiento eficiente en produccion: gracias a su enfasis en eficiencia de tokens, es adecuado para pipelines donde el coste por token es critico, como clasificacion o extraccion de informacion con cadenas de razonamiento cortas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp.
- Asistentes de codigo y shell: su orientacion agéntica y de terminal lo hace util para asistentes que sugieren comandos, depuran scripts o explican errores de shell en ingles.
- Procesamiento multimodal ligero: con el mmproj incluido, puede emplearse para tareas que combinan texto e imagen, como descripcion de capturas de pantalla o extraccion de texto de imagenes en flujos de automatizacion.
- Experimentacion e investigacion: al ser Apache 2.0 y estar disponible en multiples cuantizaciones, sirve para prototipar agentes y comparar tecnicas de razonamiento eficiente sin restricciones de licencia.
- Servicios de inferencia autoalojados: la etiqueta endpoints_compatible facilita su integracion en servidores compatibles con la API de OpenAI para aplicaciones conversacionales en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta terminal-bench, pero no incluye cifras numericas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: 11,0 GB
  - Q3_K_S: 12,7 GB; Q3_K_M: 13,8 GB; Q3_K_L: 14,3 GB
  - IQ4_XS: 14,9 GB
  - Q4_K_S: 16,2 GB; Q4_K_M: 17,6 GB
  - Q5_K_S: 18,7 GB; Q5_K_M: 20,0 GB
  - Q6_K: 23,6 GB
  - Q8_0: 27,9 GB
  - mmproj: 0,4 GB (Q8_0) o 0,7 GB (f16)
- GPU recomendadas: para Q4_K_M y superiores, GPUs con 24 GB o mas (RTX 4090, RTX 3090, A6000, A100, H100). Para Q2_K y Q3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o IQ4_XS, asumiendo contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible). Para el modelo base en safetensors, vLLM o TGI si la arquitectura MoE esta soportada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos MoE de tamano similar, pero sin cifras de benchmarks no es posible establecer una comparacion rigurosa.

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Swift-Inkling-2-Mini | 26,1 B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas MoE de ~25-30 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta etiquetado unicamente para ingles, por lo que su rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Contexto: se desconoce la longitud maxima de contexto, lo que impide garantizar su uso en conversaciones o documentos largos.
- Parametros activos: al ser MoE, el coste computacional real depende de los expertos activados, dato no disponible; las estimaciones de VRAM asumen cargar todos los pesos.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas como de menor calidad en la model card; para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Multimodalidad: el mmproj esta disponible, pero no se documenta el alcance ni la calidad de las capacidades de vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini/blob/main/LICENSE
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Swift-Inkling-2-Mini-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
