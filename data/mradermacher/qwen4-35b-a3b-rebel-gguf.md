# mradermacher/Qwen4-35B-A3B-Rebel-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Rebel, un derivado "abliterated" o "decensored" del modelo base Qwen4-35B-A3B de Qwen. La cuantizacion la firma mradermacher, un conocido publicador de versiones GGUF de modelos populares, y el modelo base sobre el que se construye lo publica richardyoung. Se trata, por tanto, de un modelo orientado a investigacion sobre alineamiento y comportamiento, no de un modelo generalista recomendado para produccion.

La arquitectura es de tipo mezcla de expertos (MoE), segun indican las etiquetas del repositorio, con un total de 56.376.690.560 parametros reales en safetensors (aproximadamente 56,4 mil millones), aunque el nombre comercial del modelo hace referencia a 35B-A3B, lo que sugiere 35 mil millones de parametros totales y 3 mil millones activos por token en el modelo original de Qwen. La discrepancia entre ambas cifras no esta explicada en la informacion disponible y conviene tratarla con cautela.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para uso conversacional en ingles. Su relevancia actual es doble: por un lado, permite ejecutar en hardware de consumo un modelo de gran tamano gracias a las cuantizaciones GGUF (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB); por otro, su naturaleza "uncensored" y "abliterated" lo convierte en objeto de estudio para quienes investigan los limites del alineamiento y los mecanismos de rechazo en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 56.376.690.560 (dato real en safetensors); el nombre comercial indica 35B, discrepancia no aclarada |
| Parametros activos | 3B segun el sufijo A3B del nombre comercial; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo de mezcla de expertos (MoE) con etiquetas que lo identifican como "heretic", "uncensored", "decensored" y "abliterated". El termino "abliterated" hace referencia a una tecnica de modificacion de pesos que elimina o atenua la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base Qwen4-35B-A3B.

El proceso de cuantizacion lo realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han generado cuantizaciones con imatrix o ponderadas por el autor en el momento de la publicacion, segun indica la propia model card, que sugiere solicitarlas mediante una discusion comunitaria. El repositorio incluye archivos mmproj (multi-modal supplement), lo que indica que el modelo base podria tener capacidades multimodales, aunque no se detalla su alcance.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Comportamiento "uncensored": el modelo tiende a no aplicar rechazos ante peticiones que otros modelos alineados rechazarian, como consecuencia de la ablacion.
- Soporte multimodal potencial: la presencia de archivos mmproj sugiere capacidades de vision, aunque no se especifica su alcance ni calidad.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo de razonamiento explicito (thinking mode): no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como la ablacion de la direccion de rechazo afecta al comportamiento del modelo en dominios sensibles, comparandolo con el modelo base original.
- Evaluacion de robustez de filtros de seguridad: util para probar si los sistemas de moderacion externos detectan respuestas que el modelo "decensored" genera y el modelo alineado rechazaria.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q3_K_M (29,6 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 24-48 GB o en configuraciones CPU+GPU con llama.cpp.
- Experimentos de destilacion o evaluacion comparativa: sirve como referencia de comportamiento "sin alinear" frente a modelos alineados en estudios academicos.
- Generacion de texto creativo sin restricciones tematicas: para proyectos de escritura que requieran explorar temas que los modelos alineados suelen evitar, siempre con revision humana posterior.
- Pruebas de red teaming: el modelo puede emplearse como generador de ataques o prompts adversarios en ejercicios controlados de seguridad de sistemas LLM.
- Analisis de sesgos y toxicidad: util para medir la prevalencia de contenido problematico cuando se eliminan los mecanismos de rechazo, como paso previo al diseno de mitigaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 25,7 GB; Q3_K_S 27,9 GB; Q3_K_M 29,6 GB; Q3_K_L 31,0 GB; Q4_K_S 35,3 GB; Q4_K_M 36,7 GB; Q5_K_S 40,8 GB; Q5_K_M 41,6 GB; Q6_K 51,8 GB; Q8_0 60,4 GB.
- Archivos multimodales adicionales: mmproj-Q8_0 0,7 GB y mmproj-f16 1,0 GB, que se suman al peso del modelo si se usan capacidades de vision.
- GPU recomendadas: para Q8_0 y Q6_K se necesitan GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; para Q4_K_M caben en una RTX 4090 de 24 GB solo si se descargan capas a CPU, o en una RTX A6000 de 48 GB; para Q2_K y Q3_K es posible con GPUs de 32 GB (por ejemplo, RTX 5090 o V100 de 32 GB) con margen ajustado.
- Cabe en GPU de consumo: si, parcialmente. Las cuantizaciones Q4_K_M y Q3_K_M pueden ejecutarse en una RTX 4090 de 24 GB solo con offloading parcial a RAM del sistema; Q2_K es la opcion mas viable para 24 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles. Al ser un modelo MoE con 3B parametros activos segun el nombre comercial, el throughput por token deberia ser superior al de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel (este) | 56,4B totales (3B activos segun nombre) | no disponible | Apache 2.0 | GGUF | Variante abliterated/uncensored |
| Qwen4-35B-A3B (base) | 35B totales (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo original alineado de Qwen |
| richardyoung/Qwen4-35B-A3B-Rebel | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base de esta cuantizacion |

La comparativa con alternativas de la misma categoria (por ejemplo, otros modelos MoE abliterated como las variantes de Mixtral o DeepSeek) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento ni especificaciones de esos modelos.

## Limitaciones y advertencias

- Riesgo elevado de contenido toxico, sesgado o inapropiado: la ablacion elimina los mecanismos de rechazo, por lo que el modelo puede generar respuestas que otros modelos alineados bloquearian.
- Alucinacion: no hay datos especificos, pero al ser un modelo derivado de Qwen4 sin benchmarks publicados, el riesgo de alucinacion no esta cuantificado.
- Idioma: el modelo esta etiquetado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con las politicas de uso de plataformas de despliegue y con normativas de moderacion de contenido.
- Produccion: no se recomienda su uso en aplicaciones de cara al publico sin filtros externos de seguridad y revision humana.
- Discrepancia de parametros: el nombre comercial (35B) no coincide con el recuento real de safetensors (56,4B), lo que puede indicar que la cuantizacion incluye pesos adicionales o que el nombre es herencia del modelo base; conviene verificar antes de dimensionar hardware.
- Cuantizaciones sin imatrix: el autor no ha publicado versiones ponderadas, por lo que la calidad de las cuantizaciones de baja precision (Q2_K, Q3_K_S) puede ser inferior a la de cuantizaciones imatrix equivalentes.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria, no hay evidencia de que las cuantizaciones funcionen correctamente en todos los runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
