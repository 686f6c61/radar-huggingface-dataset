# mradermacher/Nanbeige4.3-3B-HTML-GGUF

## Resumen

Nanbeige4.3-3B-HTML-GGUF es la distribucion en formato GGUF del modelo wesjos/Nanbeige4.3-3B-HTML, un ajuste fino supervisado (SFT) del modelo base Nanbeige4.3-3B especializado en la generacion de codigo HTML estructurado. Lo publica mradermacher, un conocido cuantizador de la comunidad que convierte modelos a formatos optimizados para inferencia local. El modelo resuelve el problema de generar maquetacion HTML valida y coherente a partir de instrucciones en lenguaje natural, incorporando razonamiento en cadena (chain-of-thought) para planificar la estructura antes de emitir el marcado.

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas recurrentes (looped transformer), una variante que reutiliza bloques de atencion para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Con aproximadamente 4.170 millones de parametros totales, se posiciona en la gama de modelos pequenos optimizados para despliegue en hardware modesto. El ajuste fino se realizo sobre el dataset wesjos/mario-html-sft, orientado a la generacion de interfaces HTML.

La relevancia de esta ficha radica en que ofrece un modelo compacto, con licencia Apache 2.0 y disponible en multiples cuantizaciones (desde Q2_K de 1,9 GB hasta f16 de 8,4 GB), lo que permite ejecutarlo en GPUs de consumo. Esta pensado para tareas de generacion de UI, prototipado rapido de paginas web y pipelines de salida estructurada donde el coste computacional y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (looped transformer) |
| Parametros totales | 4.169.800.704 (aprox. 4,17 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de safetensors via conversion hf) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se construye sobre una arquitectura de transformer con bloques recurrentes (looped transformer), una innovacion que aplica el mismo conjunto de capas varias veces sobre la representacion oculta. Esto permite aumentar la profundidad computacional efectiva sin multiplicar el numero de parametros, mejorando la capacidad de razonamiento con un coste de memoria contenido. El modelo resultante tiene 4.169.800.704 parametros totales.

El ajuste fino wesjos/Nanbeige4.3-3B-HTML se realizo mediante SFT (supervised fine-tuning) sobre el dataset wesjos/mario-html-sft, un conjunto orientado a la generacion de HTML estructurado. La model card indica el uso de chain-of-thought y salida estructurada como parte del entrenamiento, lo que sugiere que el modelo aprende a planificar la estructura del documento antes de emitir el marcado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de codigo HTML estructurado a partir de instrucciones en lenguaje natural, con enfasis en maquetacion y componentes de interfaz.
- Razonamiento en cadena (chain-of-thought): el modelo planifica la estructura antes de generar el marcado final.
- Salida estructurada (structured-output): disenado para producir documentos HTML validos y coherentes.
- Generacion de texto conversacional (chat), orientada a interacciones multi-turno.
- Capacidades multilingues limitadas a ingles (en) y chino (zh).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Prototipado rapido de interfaces web: el modelo genera maquetacion HTML completa a partir de una descripcion textual, lo que acelera la creacion de wireframes y prototipos funcionales sin escribir marcado manualmente.
- Generacion de componentes de UI en pipelines de desarrollo: puede integrarse en herramientas internas que produzcan fragmentos HTML (formularios, tablas, tarjetas) a partir de especificaciones, reduciendo el trabajo repetitivo de maquetacion.
- Educacion y documentacion tecnica: util para generar ejemplos de HTML comentados o explicados, aprovechando el razonamiento en cadena para justificar la estructura elegida.
- Despliegue en entornos con recursos limitados: con cuantizaciones desde 1,9 GB (Q2_K) hasta 4,5 GB (Q8_0), cabe en GPUs de consumo y en CPUs con suficiente RAM, lo que permite ejecutarlo en portatiles o estaciones de trabajo sin aceleradores dedicados.
- Generacion de correos HTML y plantillas de marketing: el modelo puede producir plantillas de correo con estructura de tablas y estilos inline, un caso donde la salida estructurada y la coherencia del marcado son criticas.
- Pruebas automatizadas de renderizado: util para generar variaciones de HTML que alimenten suites de test de motores de renderizado o de validadores de accesibilidad.
- Asistentes de codigo especializados: integrado en un IDE o editor, puede sugerir bloques HTML completos en respuesta a comentarios o descripciones, con la ventaja de su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con cuantizaciones Q4 (Q4_K_S 2,6 GB, Q4_K_M 2,7 GB); alrededor de 4,5-5 GB con Q8_0; en torno a 8,4-9 GB con f16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. Tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM usando Q4_K_S o Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-HTML-GGUF | 4,17 B | no disponible | Apache 2.0 | GGUF | Especializado en HTML con chain-of-thought |
| Qwen2.5-Coder-3B | 3,1 B | 32 K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo de codigo generalista, no especializado en HTML |
| Llama-3.2-3B-Instruct | 3,2 B | 128 K | Llama 3.2 Community | safetensors, GGUF | Modelo generalista, no especializado en HTML |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento comparativo del modelo Nanbeige4.3-3B-HTML frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset especifico de HTML, puede presentar sesgos hacia ciertos patrones de maquetacion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir etiquetas HTML invalidas, atributos inexistentes o estructuras incoherentes, especialmente en peticiones ambiguas o muy complejas.
- Limitaciones de contexto o idioma: solo se documentan ingles y chino; el rendimiento en castellano no esta garantizado. La longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios.
- Caveats para produccion: al ser un modelo de 4,17 B de parametros, su capacidad de razonamiento complejo es limitada en comparacion con modelos mayores; se recomienda validar la salida HTML con un parser o validador antes de usarla en produccion. Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nanbeige4.3-3B-HTML-GGUF
- Modelo base (ajuste fino HTML): https://huggingface.co/wesjos/Nanbeige4.3-3B-HTML
- Dataset de entrenamiento: https://huggingface.co/datasets/wesjos/mario-html-sft
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-HTML-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
