# mradermacher/FrenchGemma-3-4B-Instruct-GGUF

## Resumen

FrenchGemma-3-4B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo CreativeAlloyYT/FrenchGemma-3-4B-Instruct, un ajuste fino de Gemma 3 de 4B orientado a explicaciones gramaticales en frances e ingles. La cuantizacion la ha realizado mradermacher, un conocido publicador de versiones GGUF de modelos open source, y ofrece un conjunto de ficheros estaticos sin cuantizaciones ponderadas ni imatrix en el momento de la publicacion.

El modelo base es un transformer de aproximadamente 3.880 millones de parametros (3,88B) derivado de la familia Gemma 3 de Google, ajustado sobre el dataset Sufi2425/French_Grammar_Explanations. Su relevancia practica radica en que permite ejecutar un modelo de 4B especializado en gramatica francesa en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones desde Q2_K (1,8 GB) hasta f16 (7,9 GB).

La ficha se centra en la version GGUF publicada por mradermacher, pero muchos datos de arquitectura y entrenamiento corresponden al modelo base Gemma 3 y al ajuste fino original, ya que la model card del repositorio GGUF no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 de Google; detalles concretos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.880.263.168 (~3,88B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para multimodal |
| Idiomas soportados | en, fr |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers/safetensors |
| Tamano del repo | 37,3 GB |
| Libreria | transformers (metadatos), uso real con llama.cpp/Ollama y similares |
| Descargas | 588 |
| Fecha de creacion | 2025-04-02 |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna ni el proceso de entrenamiento; solo indica que se trata de cuantizaciones estaticas de CreativeAlloyYT/FrenchGemma-3-4B-Instruct. Por los metadatos del Hub, el modelo tiene 3.880.263.168 parametros, lo que lo situa en la categoria de 4B, coherente con un ajuste fino de Gemma 3 4B. La presencia de ficheros mmproj (multi-modal supplement) sugiere que el modelo base conserva capacidades multimodales de Gemma 3, aunque no se detalla su alcance.

El ajuste fino original se asocia al dataset Sufi2425/French_Grammar_Explanations, lo que indica un entrenamiento orientado a explicaciones gramaticales. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Las cuantizaciones son estaticas: el autor indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en frances e ingles, con enfasis en explicaciones gramaticales.
- Explicaciones de reglas y estructuras gramaticales del frances (uso principal declarado por el dataset de ajuste).
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16 como suplemento multimodal, aunque no se detallan las modalidades soportadas.
- Soporte de conversacion multi-turno (etiqueta "conversational" en los metadatos).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y fr segun los metadatos.

## Casos de uso

- Asistente de gramatica francesa para estudiantes: el modelo puede explicar reglas gramaticales, corregir frases y justificar correcciones, aprovechando su ajuste fino sobre explicaciones gramaticales.
- Tutoria de idiomas en local: al ejecutarse con llama.cpp u Ollama en un portatil con GPU de consumo, permite practicar frances sin enviar datos a la nube.
- Correccion y revision de textos en frances: integrado en un editor o pipeline de revision, puede senalar errores gramaticales y proponer alternativas.
- Generacion de material didactico: produccion de ejercicios, ejemplos y explicaciones para profesores o plataformas de e-learning.
- Chatbot de atencion al usuario en frances: con la cuantizacion Q4_K_M (2,6 GB) puede desplegarse en servidores modestos para conversaciones en frances e ingles.
- Prototipado rapido de aplicaciones NLP en frances: gracias al formato GGUF y a la compatibilidad con llama.cpp, es adecuado para pruebas de concepto en entornos con recursos limitados.
- Analisis multimodal experimental: si se usa con los ficheros mmproj y un runtime compatible, podria explorarse el procesamiento de imagenes junto con texto, aunque la informacion disponible no detalla esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q3_K_S ~2,0 GB; Q4_K_S ~2,5 GB; Q4_K_M ~2,6 GB (recomendado por el autor como rapido); Q5_K_M ~2,9 GB; Q6_K ~3,3 GB; Q8_0 ~4,2 GB; f16 ~7,9 GB. A estas cifras hay que sumar la memoria del contexto KV.
- Si se usa multimodal, anadir ~0,7 GB (mmproj-Q8_0) o ~1,0 GB (mmproj-f16).
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 con cualquiera de las cuantizaciones; en GPUs de 8 GB caben Q4_K_M y superiores hasta Q8_0 con contexto moderado.
- Tambien es ejecutable en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, etc.). El autor remite a los README de TheBloke para instrucciones de uso de GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FrenchGemma-3-4B-Instruct-GGUF (este) | ~3,88B | no disponible | en, fr | gemma | GGUF | Ajuste fino para gramatica francesa; cuantizaciones estaticas |
| Gemma 3 4B Instruct (base de Google) | ~4B | no disponible | multilingue | gemma | safetensors, GGUF (terceros) | Modelo generalista del que deriva; mas amplio en idiomas y tareas |
| CreativeAlloyYT/FrenchGemma-3-4B-Instruct | ~3,88B | no disponible | en, fr | gemma | transformers/safetensors | Modelo original sin cuantizar; misma especializacion |
| Otros modelos GGUF de 4B (p. ej., Qwen2.5-3B o Llama 3.2 3B) | ~3-4B | no disponible | multilingue | varian | GGUF | Alternativas generalistas; no especializadas en gramatica francesa |

La comparativa se limita a modelos de la misma categoria y tamano; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: como todo modelo de 4B, puede generar explicaciones gramaticales incorrectas o inventar reglas; conviene validar en contextos educativos.
- Limitaciones de contexto o idioma: solo en y fr segun los metadatos; el contexto maximo no se especifica.
- Restricciones de licencia: licencia gemma (Gemma Terms of Use); revisar las condiciones de uso comercial y las prohibiciones de uso establecidas por Google antes de desplegar en produccion.
- Las cuantizaciones estaticas pueden degradar la calidad respecto al modelo original, especialmente en Q2_K y Q3; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- No hay cuantizaciones ponderadas/imatrix publicadas por el autor en el momento de la publicacion.
- El modelo esta especializado en gramatica francesa; su rendimiento en tareas generales puede ser inferior al de Gemma 3 4B sin ajustar.
- El repositorio tiene 0 likes y 588 descargas, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FrenchGemma-3-4B-Instruct-GGUF
- Modelo base (ajuste fino): https://huggingface.co/CreativeAlloyYT/FrenchGemma-3-4B-Instruct
- Pagina de resumen del autor: https://hf.tst.eu/model#FrenchGemma-3-4B-Instruct-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Sufi2425/French_Grammar_Explanations
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
