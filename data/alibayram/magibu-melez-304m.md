# alibayram/magibu-melez-304m

## Resumen

Magibu Melez 304M es un modelo de generacion de texto de 304 millones de parametros desarrollado por el usuario alibayram y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo hibrido que combina capas del tipo Mamba (concretamente etiquetado como mamba-3) con componentes de atencion, una arquitectura que busca aunar la eficiencia lineal en contexto de los modelos de espacio de estados (SSM) con la capacidad expresiva de los transformers clasicos. El modelo esta orientado a generacion conversacional y declara soporte para turco e ingles.

El modelo es relevante por su caracter experimental: se trata de una implementacion hibrida de Mamba-3 en un tamano compacto (304M), lo que lo hace adecuado para experimentacion en entornos con recursos limitados y para estudiar el comportamiento de arquitecturas SSM hibridas frente a transformers puros. El repositorio tiene un tamano de 28,6 GB, lo que sugiere la presencia de multiples checkpoints o artefactos adicionales mas alla de los pesos en safetensors. El acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La informacion publica disponible es escasa: no se detallan en la model card los datos de entrenamiento, el numero de tokens, la composicion del dataset ni resultados de benchmarks. Esta ficha recoge unicamente los datos verificables a partir de los metadatos del repositorio y advierte explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 (SSM) con componentes de atencion (custom_code) |
| Parametros totales | 304.379.316 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo se etiqueta como hibrido y mamba-3, lo que indica una arquitectura que combina bloques de espacio de estados (State Space Model, SSM) del tipo Mamba con capas de atencion. Los modelos Mamba procesan secuencias con coste lineal respecto a la longitud de contexto, a diferencia de la atencion cuadratica de los transformers, lo que en teoria permite ventanas de contexto mas largas con menor coste computacional. La etiqueta hybrid sugiere que no todas las capas son SSM puras, sino que se intercalan mecanismos de atencion para mejorar la capacidad de recuperacion de informacion exacta.

El repositorio requiere custom_code, es decir, el modelo no funciona con una configuracion estandar de transformers sin cargar codigo especifico del autor. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, la posible fase de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto conversacional en turco e ingles, segun los tags del repositorio (conversational, text-generation).
- Procesamiento de secuencias con arquitectura SSM hibrida, potencialmente eficiente en contextos largos (aunque la longitud de contexto no esta documentada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a turco e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con arquitecturas SSM hibridas: el modelo sirve como banco de pruebas para investigadores que quieran comparar Mamba-3 hibrido frente a transformers de tamano similar en tareas de generacion, gracias a sus 304M de parametros y su coste de inferencia contenido.
- Generacion de texto en turco para prototipos: adecuado para aplicaciones de generacion conversacional en turco en fase de prototipo, dado el soporte declarado de ese idioma y su tamano reducido.
- Fine-tuning ligero en entornos academicos: con 304M de parametros, el modelo puede ajustarse con LoRA en una unica GPU consumer, lo que lo hace util para experimentos de adaptacion a dominios concretos.
- Estudio de eficiencia de contexto largo: si la arquitectura Mamba-3 cumple su promesa de coste lineal, el modelo permite experimentar con secuencias largas en hardware modesto, aunque la longitud de contexto real no esta documentada.
- Generacion aumentada por recuperacion (RAG) en prototipos: puede integrarse como generador en pipelines RAG de bajo coste para idiomas turco e ingles, siempre que se valide su calidad con evaluaciones propias.
- Educacion y divulgacion: util como ejemplo didactico de implementacion hibrida Mamba-3 en transformers con custom_code, para quienes estudian arquitecturas alternativas a la atencion pura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB solo para pesos (304M x 2 bytes), mas overhead de activaciones y del codigo custom; en la practica, entre 1 y 2 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,3-0,4 GB para pesos; en 4 bits, unos 0,15-0,2 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de gama baja e incluso en CPU para inferencia lenta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con custom_code (requerido); vLLM, llama.cpp, Ollama y TGI no estan confirmados como soportados, dado que el modelo depende de codigo personalizado y no se publican variantes GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magibu Melez 304M | 304M | no disponible | Hibrida Mamba-3 | Apache 2.0 | Gated en HF |
| Mamba-2.8B (state-spaces) | 2.8B | 2048 (entrenamiento) | Mamba puro | Apache 2.0 | Publico en HF |
| Falcon-Mamba-7B | 7B | 2048 (entrenamiento) | Mamba puro | Apache 2.0 | Publico en HF |
| TinyLlama-1.1B | 1.1B | 2048 | Transformer | Apache 2.0 | Publico en HF |

La comparativa es orientativa: Magibu Melez 304M es mucho mas pequeno que las alternativas Mamba publicas y no dispone de benchmarks que permitan comparar calidad. Su interes radica en ser una implementacion hibrida Mamba-3 de bajo coste, no en competir en rendimiento con modelos mayores.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones conversacionales, por lo que la calidad real del modelo es desconocida.
- Riesgo de alucinacion elevado: al ser un modelo de 304M sin documentacion de entrenamiento, es probable que genere contenido inventado con frecuencia, especialmente en tareas de conocimiento factual.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de alineacion, por lo que no se pueden evaluar sesgos de genero, etnia o idioma.
- Cobertura idiomatica limitada: solo turco e ingles declarados; el rendimiento en castellano no esta garantizado.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso en produccion o en pipelines automatizados.
- Dependencia de custom_code: la carga del modelo exige codigo personalizado del autor, lo que puede romper la compatibilidad con versiones futuras de transformers y complica el despliegue en servidores de inferencia estandar.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion de calidad ni garantias del autor, su uso en produccion conlleva riesgo tecnico y reputacional.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin validacion empirica previa.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-304m
- Repositorio de Mamba (referencia arquitectonica): https://github.com/state-spaces/mamba
- Paper de Mamba: https://arxiv.org/abs/2312.00752
- Paper de Mamba-2: https://arxiv.org/abs/2405.21060
