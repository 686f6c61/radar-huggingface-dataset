# draganjankovic1975/Qwen3-VL-8B-Instruct-heretic

## Resumen
Qwen3-VL-8B-Instruct-heretic es una version "decensored" (abliterada) del modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, publicada por el usuario draganjankovic1975 en Hugging Face el 25 de diciembre de 2026. El proceso de abliteracion se realizo con la herramienta Heretic v1.1.0, que modifica los pesos de determinadas proyecciones (attn.o_proj y mlp.down_proj) para reducir la tasa de rechazos del modelo original de 100/100 a 6/100, con una divergencia KL de 0,1738.

El modelo base es un transformer multimodal denso de Qwen con 8.767.123.696 parametros (unos 8,77 mil millones), disenado para tareas de image-text-to-text: generacion de texto, razonamiento visual, OCR, comprension de video y codigo a partir de imagenes. Su contexto nativo es de 256K tokens, ampliable a 1M segun la documentacion de Qwen3-VL.

La relevancia de esta variante radica en que ofrece un modelo multimodal de 8B sin las moderaciones del modelo oficial, lo que puede interesar a desarrolladores que investigan sesgos, evaluan robustez de sistemas de alineacion o necesitan respuestas sin filtros sobre contenido sensible. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Qwen3-VL, vision-lenguaje): vision encoder ViT + decoder de lenguaje con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 8.767.123.696 (~8,77B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M segun la documentacion de Qwen3-VL |
| Tipos de cuantizacion | no disponible de forma oficial en la model card; al estar en formato safetensors, admite cuantizacion via transformers/bitsandbytes, aunque no se documentan recetas especificas |
| Idiomas soportados | no disponible en la ficha; la documentacion del modelo base menciona OCR en 32 idiomas y capacidades multilingues generales de Qwen3-VL sin enumerar los idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, modelo qwen3_vl) |
| Tamano del repositorio | 17,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-VL en su variante densa de 8B: un encoder de vision combinado con un decoder de lenguaje transformer. La documentacion de Qwen3-VL describe tres innovaciones clave: Interleaved-MRoPE, que distribuye embeddings posicionales en tiempo, anchura y altura para razonamiento de video de largo horizonte; DeepStack, que fusiona caracteristicas de multiples niveles del ViT para mejorar el alineamiento imagen-texto; y una alineacion texto-timestamp que permite localizacion temporal precisa de eventos en video.

Sobre el entrenamiento del modelo base no se proporcionan detalles concretos en la informacion disponible: no se indica el numero de tokens de preentrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineacion. Este fork concreto no ha sido reentrenado: se ha obtenido mediante abliteracion con Heretic v1.1.0, una tecnica que identifica y elimina (modifica) direcciones de representacion asociadas a la negativa a responder. Los parametros publicados de la abliteracion incluyen direction_index 15.70, max_weight de attn.o_proj 1.31 en posicion 22.61, min_weight 1.18 con distancia 17.51, y para mlp.down_proj max_weight 1.43 en posicion 27.14 y min_weight 1.36 con distancia 20.54.

## Capacidades
- Generacion de texto y conversacion multi-turno con el modelo base Qwen3-VL-8B-Instruct como referencia.
- Comprension de imagen: descripcion, reconocimiento de objetos, personajes, productos, lugares, flora y fauna (segun la documentacion de Qwen3-VL).
- OCR mejorado en 32 idiomas, robusto ante baja iluminacion, desenfoque, rotacion, caracteres raros o antiguos y jerga tecnica.
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos (Visual Coding Boost).
- Agentes visuales: interaccion con GUIs de PC y movil, reconocimiento de elementos e invocacion de herramientas.
- Razonamiento espacial 2D y 3D, incluida comprension de oclusiones y puntos de vista para IA encarnada.
- Comprension de video de larga duracion con indexacion a nivel de segundo dentro de la ventana de contexto extendida.
- Razonamiento multimodal en STEM y matematicas del modelo base.
- Capacidades de tool calling y agentes heredadas del modelo base Instruido de Qwen3-VL.
- Respuestas sin negativas sistematicas (6/100 refusals frente a 100/100 del modelo original) gracias a la abliteracion.
- No incluye "thinking mode" nativo: esta variante se deriva de la edicion Instruct, no de la Thinking.

## Casos de uso
- Investigacion sobre alineacion y seguridad: comparar las respuestas del modelo original y de esta variante abliterada permite medir el efecto de eliminar direcciones de negativa sobre tasas de rechazo (100/100 frente a 6/100) y sobre capacidad general (divergencia KL 0,1738).
- Automatizacion de atencion al cliente multimodal: un asistente que recibe fotos de productos, capturas de pantalla o documentos escaneados y responde con OCR en 32 idiomas y una ventana de 256K tokens.
- Extraccion de informacion de documentos: digitalizacion y estructura de facturas, contratos o formularios con OCR robusto ante rotacion y baja calidad, usando el contexto largo para documentos extensos.
- Agentes de automatizacion GUI: dado que el modelo reconoce elementos de interfaz e invoca herramientas, puede actuar sobre aplicaciones de escritorio o movil para tareas repetitivas (rellenar formularios, extraer datos de paneles).
- Generacion de codigo desde disenos: producir HTML/CSS/JS o diagramas Draw.io a partir de capturas de mockups y videos de navegacion.
- Analisis de video de larga duracion: monitorizacion de grabaciones de horas con indexacion temporal precisa para detectar eventos en el segundo correspondiente, aplicable a vigilancia o control de calidad industrial.
- Evaluacion de sesgos en modelos abliterados: analizar que contenido sensible se genera con menor restriccion, como auditoria interna de sistemas de IA generativa antes de desplegarlos.
- Razonamiento espacial para robotica o IA encarnada: interpretacion de escenas con oclusiones y puntos de vista, util en planificacion de manipulacion o navegacion.

## Benchmarks y rendimiento
La model card de este fork solo reporta metricas comparativas de abliteracion:

| Metrica | Este modelo | Modelo original (Qwen3-VL-8B-Instruct) |
|---|---|---|
| Divergencia KL | 0,1738 | 0 (por definicion) |
| Tasa de rechazos | 6/100 | 100/100 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K ni equivalentes multimodales) para esta variante. La model card del modelo base enlaza dos imagenes con graficas de rendimiento multimodal y de texto puro para 4B y 8B, pero los valores numericos no estan transcritos en el texto disponible.

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 17,5 GB de pesos, es decir, del orden de 20-24 GB de VRAM en funcion del overhead de activaciones y de si se procesan imagenes o video (que incrementan el uso de memoria por las secuencias visuales).
- GPU recomendadas en bf16: A100 40/80 GB, H100, L40S; funcionales en RTX 4090 (24 GB) para texto e imagenes con contexto moderado, con riesgo de problemas de memoria en contexto muy largo o video.
- Compatibilidad con GPU de consumo: si, en bf16 cabe justo en una GPU de 24 GB (RTX 3090/4090) con cuidado en la longitud de contexto; en cuantizacion de 8 bits (~9 GB) cabe en GPUs de 12-16 GB (RTX 4070 Super, 4080); en 4 bits (~5 GB) puede ejecutarse en GPUs de 8 GB, siempre que el soporte de cuantizacion del arquitectura qwen3_vl este implementado en la libreria usada.
- Frameworks de despliegue: transformers (modelo base soportado en la linea 4.57 o construyendo desde el repositorio de GitHub de transformers); no se menciona soporte oficial en la model card para vLLM, llama.cpp, Ollama ni TGI, aunque al ser una arquitectura Qwen3-VL el soporte depende de que esos motores se hayan actualizado para la familia qwen3_vl.
- Latencia y throughput: no disponible.
- Flash Attention 2: recomendado por la documentacion del modelo base para acelerar y ahorrar memoria, especialmente con multiples imagenes y video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| draganjankovic1975/Qwen3-VL-8B-Instruct-heretic | 8,77B | 256K (ampliable a 1M) | apache-2.0 | Fork abliterado del 8B-Instruct; 6/100 rechazos; KL 0,1738 |
| Qwen/Qwen3-VL-8B-Instruct | 8,77B | 256K (ampliable a 1M) | apache-2.0 | Original, alineado; 100/100 rechazos |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | 256K (ampliable a 1M) | apache-2.0 | Version menor de la misma familia; el 8B disminuye perdida de capacidad en tareas complejas |
| Qwen/Qwen3-VL-8B-Thinking | 8,77B | 256K (ampliable a 1M) | apache-2.0 | Variante con modo de razonamiento de la misma generacion; no disponible en esta version abliterada |

La comparacion se limita a la familia Qwen3-VL porque la informacion proporcionada no incluye benchmarks ni enlaces a modelos competidores de otros fabricantes; no disponible para comparar con alternativas como Llama 3.x Vision o Gemma 3 con cifras concretas.

## Limitaciones y advertencias
- La abliteracion elimina mecanismos de rechazo por lo que el modelo puede generar contenido danino, sesgado o inapropiado sin planificacion; es necesario implementar filtros y moderacion externos en cualquier despliegue en produccion.
- Aunque la divergencia KL es baja (0,1738), la modificacion de pesos de attn.o_proj y mlp.down_proj puede degradar ligeramente capacidades de razonamiento o consistencia en tareas que se beneficiaban de las negativas originales; no se han publicado evaluaciones que cuantifiquen ese impacto.
- Riesgo de alucinacion habitual en modelos de lenguaje de 8B, especialmente en OCR de documentos degradados y en razonamiento espacial fina; la model card no proporciona tasas de alucinacion.
- La documentacion del fork no enumera los idiomas soportados; el modelo base menciona OCR en 32 idiomas y razonamiento multilingue general, pero no hay garantia de cobertura completa en castellano ni en lenguas minoritarias.
- La licencia Apache 2.0 permite uso comercial, pero el autor no asume responsabilidades derivadas de los sesgos o salidas del modelo; conviene revisar la procedencia del dataset de calibracion usado por Heretic v1.1.0 para evaluar posibles sesgos residuales.
- El modelo esta publicado en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no existe comunidad de usuarios ni mantenimiento continuado visible.
- Soporte de motores de inferencia no confirmado: al ser una arquitectura qwen3_vl reciente, puede requerir la version de transformers de desarrollo o futuras actualizaciones de vLLM/llama.cpp.
- No se aportan datos de benchmarks de rendimiento general del fork; cualquier comparacion con el original debe hacerse asumiendo que el rendimiento general puede haberse degradado ligeramente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/draganjankovic1975/Qwen3-VL-8B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Chat de Qwen: https://chat.qwenlm.ai/
- Repositorio de transformers: https://github.com/huggingface/transformers
- Articulos referenciados en tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
- Imagen de arquitectura Qwen3-VL: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Graficas de rendimiento multimodal del 8B: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_vl_instruct.jpg
- Graficas de rendimiento de texto puro del 8B: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_text_instruct.jpg
- Imagen de ejemplo de la model card: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-VL/assets/demo.jpeg
