# CognitusLab/Adam

## Resumen
Adam es un modelo multimodal de tipo image-text-to-text desarrollado por CognitusLab, publicado bajo el identificador CognitusLab/Adam y construido sobre el modelo base CognitusLab/Chiike. Su ficha declara una arquitectura MoE con mecanismos propietarios de atencion y control (attention-equals-memory, rcr-superposition, obi-runge-rk4, cognitive-gates), cuantizacion int4 y soporte para diez idiomas, lo que lo situa en la categoria de modelos multimodales abiertos orientados a razonamiento imagen-texto.

El modelo se distribuye con licencia Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. El repositorio ocupa 8.0 GB y la libreria de carga es axim-os, con codigo personalizado (custom_code), lo que implica que no es directamente compatible con stacks estandar como transformers sin adaptadores.

Su relevancia actual es limitada pero identificable: es un lanzamiento muy reciente (diciembre de 2026) con muy poca traccion (5 descargas, 0 likes) y resultados de benchmarks declarados por el autor, no verificados. Resulta relevante para evaluar propuestas experimentales de arquitecturas MoE multimodales con cuantizacion int4 agresiva y mecanismos de atencion alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con mecanismos propietarios (attention-equals-memory, rcr-superposition, obi-runge-rk4, cognitive-gates) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | en, fr, es, de, zh, ja, ko, ar, hi, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 8.0 GB, libreria axim-os con custom_code) |

## Arquitectura y entrenamiento
La informacion disponible indica que Adam emplea una arquitectura MoE (mixture of experts) multimodal con varios componentes propietarios etiquetados como attention-equals-memory, rcr-superposition, obi-runge-rk4 y cognitive-gates. El modelo deriva del modelo base CognitusLab/Chiike y esta orientado a tareas image-text-to-text, es decir, entrada conjunta de imagen y texto con generacion de texto.

No se dispone de datos sobre el numero de parametros totales o activos, la composicion del dataset de entrenamiento, el volumen de tokens, ni si se aplicaron tecnicas de RLHF, DPO u otro tipo de alineamiento. Tampoco hay informacion sobre innovaciones concretas de decodificacion especulativa o atencion lineal mas alla de las etiquetas declaradas en los tags del repositorio. La cuantizacion int4 aparece como opcion declarada, pero no se especifica el esquema exacto ni si los pesos publicados ya estan cuantizados.

## Capacidades
- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento multimodal, evaluado por el autor en MMMU-Pro y en la version multimodal de Humanity's Last Exam.
- Razonamiento cientifico y de posgrado (GPQA Diamond) y razonamiento multidisciplinar (MMLU-Pro), segun los benchmarks declarados.
- Seguimiento de instrucciones (IFEval), con metricas declaradas de instruction-strict y prompt-strict accuracy.
- Soporte multilingue en diez idiomas: ingles, frances, espanol, aleman, chino, japones, coreano, arabe, hindi y portugues.
- Capacidades de vision integradas en el bucle de generacion de texto.
- No se documenta soporte de tool calling, function calling, agentes o modos de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Analisis de documentos escaneados: el modelo puede recibir una imagen de factura o formulario y generar texto estructurado; su naturaleza image-text-to-text lo hace adecuado para pipelines de extraccion documental, siempre que se valide el rendimiento real porque los benchmarks declarados son moderados.
- Asistencia multimodal multilingue: al cubrir diez idiomas, puede usarse en atencion al cliente con imagenes adjuntas (capturas, fotos de productos) en mercados con idiomas como arabe, hindi o coreano.
- Apoyo a tareas educativas con contenido visual: interpretacion de diagramas, graficos o figuras cientificas y explicacion en texto, aprovechando las evaluaciones declaradas en GPQA Diamond y MMMU-Pro.
- Prototipado de asistentes de vision en investigacion: util para experimentar con arquitecturas MoE multimodales y cuantizacion int4 en entornos academicos con acceso controlado al repositorio.
- Clasificacion y descripcion de imagenes a escala: generacion de descripciones textuales de imagenes para indexacion o catalogacion, con la ventaja de un unico modelo para multiples idiomas.
- Evaluacion comparativa de modelos experimentales: como referencia en estudios que comparen mecanismos de atencion propietarios frente a transformers estandar, dado que el repositorio expone etiquetas de arquitecura diferenciales.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Multimodal Reasoning | MMMU-Pro (10-Choice Multimodal), test | Accuracy | 34.74 |
| Expert Multimodal & Text Reasoning | Humanity's Last Exam (Full Multimodal), test | Accuracy | 5.48 |
| Graduate Science Reasoning | GPQA Diamond, train | Accuracy | 38.38 |
| Multi-Discipline Reasoning | MMLU-Pro (10-Choice), test | Accuracy | 39.74 |
| Instruction Following | IFEval, train | Instruction-Strict Accuracy | 50.72 |
| Instruction Following | IFEval, train | Prompt-Strict Accuracy | 38.82 |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares ni datos de humanidad de evaluacion adicionales.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8.0 GB y se declara cuantizacion int4, pero no se especifica si los pesos publicados estan cuantizados ni el numero de parametros, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el uso de custom_code y la libreria axim-os impiden asumir compatibilidad directa con stacks estandar.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La carga requiere la libreria axim-os y codigo personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Las alternativas mas cercanas por categoria (modelos multimodales abiertos con licencia permisiva) no aparecen referenciadas en la ficha, y los datos de parametros y contexto de Adam no estan disponibles, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CognitusLab/Adam | no disponible | no disponible | Apache 2.0 | Restringida (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Acceso restringido: el repositorio requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y a la integracion en produccion.
- Resultados no verificados: todos los benchmarks declarados (MMMU-Pro 34.74, HLE multimodal 5.48, GPQA Diamond 38.38, MMLU-Pro 39.74, IFEval 50.72/38.82) estan marcados como no verificados y proceden del propio autor.
- Rendimiento moderado en razonamiento experto: la precision declarada en Humanity's Last Exam multimodal (5.48) y en MMMU-Pro (34.74) sugiere capacidades limitadas en tareas de razonamiento avanzado, con riesgo alto de alucinacion en preguntas complejas.
- Dependencia de codigo personalizado: la libreria axim-os y el uso de custom_code implican posible falta de soporte en herramientas estandar, riesgo de mantenimiento y menor portabilidad.
- Ausencia de datos de entrenamiento: no se documentan dataset, tokens ni proceso de alineamiento, lo que dificulta evaluar sesgos y comportamiento en dominios concretos.
- Riesgo de alucinacion no cuantificado: no hay informacion sobre tasas de alucinacion ni evaluaciones de calibracion.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de desplegar en produccion.
- Traccion muy baja (5 descargas, 0 likes) y fecha de creacion reciente (24 de diciembre de 2026), por lo que no existe comunidad ni validacion independiente.

## Enlaces
- Hugging Face: https://huggingface.co/CognitusLab/Adam
- Modelo base: https://huggingface.co/CognitusLab/Chiike
- Modelo base (referencia de repositorio): https://huggingface.co/CognitusLab/Chiike
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
