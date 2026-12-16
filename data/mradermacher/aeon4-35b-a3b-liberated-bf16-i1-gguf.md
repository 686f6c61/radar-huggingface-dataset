# mradermacher/AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF

## Resumen

AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF es una cuantizacion en formato GGUF con calibracion imatrix del modelo AEON4-35B-A3B-LIBERATED-BF16, publicado por el usuario mradermacher. El modelo original, desarrollado por AEON-7, es un transformer de arquitectura mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para razonamiento, generacion de codigo, tool calling, capacidades agenticas y vision, con soporte de contexto largo.

La variante "LIBERATED" indica que se han eliminado los mecanismos de rechazo (refusal-removed / abliterated), de modo que el modelo no declina peticiones por politicas de seguridad. La ficha corresponde al repositorio de cuantizaciones i1 (imatrix) generadas con el formato GGUF, pensadas para inferencia local con llama.cpp y motores compatibles, y no al modelo en precision BF16.

El interes practico de esta publicacion reside en que permite ejecutar un MoE de 35B con solo unos 3B de parametros activos en hardware de consumo o en estaciones de trabajo con GPU unica, manteniendo las capacidades de razonamiento, uso de herramientas y vision del modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del repositorio (qwen4_moe) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; 35B nominales segun nombre y tags |
| Parametros activos | ~3B (tag 3b-active) |
| Longitud de contexto | no disponible (tag long-context, sin cifra) |
| Tipos de cuantizacion | i1/imatrix (este repo); el autor referencia ademas Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts de tipo Qwen4 MoE, con 35B de parametros nominales y unos 3B activos por token. Los tags del repositorio mencionan soporte de decodificacion especulativa, MTP (multi-token prediction) y dflash, ademas de compatibilidad con vLLM y con hardware Blackwell (DGX Spark y GB10). Tambien se etiqueta como multimodal con vision, lo que implica un componente de proyeccion visual (mmproj en el repositorio estatico de cuantizaciones).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante LIBERATED indica que se ha realizado un proceso de abliteracion para eliminar los comportamientos de rechazo del modelo original. La cuantizacion de este repositorio se ha generado con calibracion imatrix (i1), lo que suele mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y modo de pensamiento (tags thinking en el modelo base).
- Generacion de codigo y matematicas.
- Tool calling y function calling.
- Flujos agenticos y razonamiento multi-paso.
- Capacidades multimodales de vision (requiere el archivo mmproj del repositorio estatico).
- Contexto largo (tag long-context, sin cifra publicada).
- Decodificacion especulativa y MTP para acelerar la inferencia.
- Comportamiento sin rechazos (refusal-removed): no declina peticiones por politicas de seguridad.

## Casos de uso

- Asistente de codigo local: el modelo puede ejecutarse en una GPU de consumo con cuantizaciones Q4 y usarse como copiloto de programacion en el IDE mediante llama.cpp o Ollama, aprovechando sus 3B de parametros activos para mantener latencia baja.
- Agentes autonomos con tool calling: la combinacion de soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten busquedas y encadenen herramientas en pipelines locales.
- Analisis de documentos e imagenes: con el mmproj del repositorio estatico, el modelo puede procesar capturas, diagramas o documentos escaneados junto con texto, util en tareas de extraccion y resumen.
- Razonamiento sobre contexto largo: para resumen de repositorios, analisis de logs extensos o revision de contratos, siempre que se verifique la ventana real de contexto en la configuracion del modelo.
- Prototipado de investigacion en seguridad de modelos: al estar abliterado, es adecuado para estudiar comportamientos sin rechazo, evaluar sesgos y comparar con la version original.
- Despliegue en estaciones de trabajo con GPU unica: el formato GGUF con imatrix permite servir el modelo con vLLM o llama.cpp en entornos sin cluster, reduciendo costes frente a modelos densos de tamano equivalente.
- Generacion de codigo en pipelines de CI/CD: integrable via API compatible con OpenAI (tag endpoints_compatible) para tareas de revision automatica o generacion de tests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 26,0 GB en total (incluye el archivo imatrix de 0,5 GB y varias cuantizaciones). Como referencia, un MoE de 35B en Q4_K_M suele requerir del orden de 20-22 GB de VRAM o RAM, y en Q2/IQ2 alrededor de 12-14 GB, pero estas cifras no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: los tags mencionan Blackwell, DGX Spark y GB10; tambien es compatible con vLLM. No se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: el modelo base en BF16 (56B parametros reales segun metadatos) no cabe en GPU de consumo; las cuantizaciones bajas (IQ2, Q2_K, IQ3) podrian caber en GPUs de 16-24 GB, pero no hay confirmacion en la ficha.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), vLLM (tag vllm), y endpoints compatibles con OpenAI (tag endpoints_compatible). Para vision se necesita el mmproj del repositorio estatico.
- Latencia y throughput: no disponibles. Los tags de decodificacion especulativa y MTP sugieren optimizaciones de velocidad, sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para comparar con alternativas. Como referencia estructural, se puede comparar con otros MoE de ~30-35B y ~3B activos (por ejemplo, familias Qwen MoE de 30B), pero no hay benchmarks en la informacion proporcionada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF | 35B nominales (56,4B en metadatos) | ~3B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas MoE ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun el campo language; el rendimiento en castellano no esta garantizado.
- Al estar abliterado (refusal-removed), no aplica filtros de seguridad: puede generar contenido danino, ilegal o sesgado. Requiere moderacion externa en produccion.
- Riesgo de alucinacion propio de los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- La longitud de contexto no esta especificada; el tag long-context no aporta cifra verificable.
- La discrepancia entre el nombre (35B) y los metadatos del Hub (56,4B parametros) debe tenerse en cuenta al planificar recursos.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2) degradan la calidad; para produccion se recomienda Q4 o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la abliteracion pueden conllevar obligaciones o riesgos adicionales no detallados en la ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad o estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF
- Modelo base: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/AEON4-35B-A3B-LIBERATED-BF16-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#AEON4-35B-A3B-LIBERATED-BF16-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
