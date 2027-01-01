# hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF es una coleccion de cuantizaciones GGUF de presupuesto ajustado del modelo base hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, un derivado de la familia Gemma 4 con modificaciones orientadas a eliminar el rechazo de peticiones (abliteration basada en BERT) y con el prefijo "Nightcap" del autor. Lo publica el usuario hf92739 en Hugging Face y emplea la herramienta knapquant para asignar un tipo de cuantizacion distinto por tensor (de IQ2_XXS a Q8_0) de forma que el archivo resultante encaje exactamente en un presupuesto de bytes mientras se minimiza el dano predicho.

El modelo base declara 7.463.013.674 parametros en los metadatos del Hub, aunque el nombre "E4B" sugiere una arquitectura Gemma 4 con parametros efectivos en el rango de los 4B (posiblemente con embebido o MoE/PELE desacoplados, ya que la metodologia menciona una "PLE table" fijada en BF16). El repositorio ocupa 11,3 GB en total y contiene varias asignaciones de cuantizacion.

Su relevancia practica viene de dos frentes: por un lado, permite ejecutar un modelo Gemma 4 modificado en hardware de consumo mediante llama.cpp con cuantizaciones de bajo bit; por otro, la metodologia knapquant (cuantizacion por tensor guiada por matriz de importancia y busqueda tipo mochila) documenta de forma reproducible como construir GGUF de presupuesto fijo, un enfoque alternativo a los esquemas uniformes tipo Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; el autor menciona una "PLE table" en BF16, coherente con Per-Layer Embeddings) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor entre IQ2_XXS y Q8_0, asignada por presupuesto de bytes (knapquant); tabla PLE fijada en BF16 |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base en la informacion disponible. El nombre del repositorio indica que se trata de un Gemma 4 adaptado mediante abliteration asistida por BERT y con el prefijo de modificacion "Nightcap" del autor, lo que implica que las capas de atencion o las matrices de proyeccion han sido alteradas para suprimir direcciones asociadas al rechazo de peticiones.

El proceso de esta publicacion es de cuantizacion, no de entrenamiento. Segun la model card: se cuantiza cada tensor con todos los tipos disponibles (IQ2_XXS a Q8_0) usando una matriz de importancia generada con datos de calibracion (OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext); se puntua el modelo a precision completa contra un conjunto de evaluacion y se guardan los logits; se mide la tasa KL de cada tensor cuantizado respecto al modelo de referencia; se resuelve una asignacion por tensor con un solver de mochila ("knapsack solver") para distintos presupuestos en bytes; y finalmente se ensamblan los tensores en un GGUF compatible con llama.cpp. La model card senala explicitamente que no se aplica RCO ni GSQ, a diferencia de las publicaciones GSQ + RCO de ISTA-DASLab cuyo esquema se cita como inspiracion.

## Capacidades

- Generacion de texto conversacional: la ficha del Hub incluye la etiqueta "conversational".
- Formato GGUF compatible con llama.cpp y con la etiqueta endpoints_compatible del Hub.
- Cuantizacion de presupuesto ajustado: el repositorio ofrece variantes optimizadas para distintos tamanos de archivo con dano minimizado por tensor.
- Comportamiento "abliterated": el modelo base se anuncia como libre de rechazo en mayor grado, pero sin garantia formal (ver limitaciones).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones de bajo bit (desde IQ2_XXS) permiten ejecutar el modelo en llama.cpp con VRAM limitada, manteniendo la asignacion por tensor para reducir el dano frente a un esquema uniforme.
- Prototipado de aplicaciones conversacionales: el modelo admite tag conversacional y puede usarse como backend local en pruebas de chatbots sin coste por token.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden reproducir la metodologia knapquant y comparar las tasas KL por tensor frente a cuantizaciones uniformes tipo Q4_K_M.
- Investigacion sobre abliteration: el modelo base combina modificaciones "Heretic" y "BERT-Abliterated", por lo que sirve para estudiar cambios de comportamiento segun la tecnica de supresion aplicada.
- Generacion creativa y ficcion: el dataset de calibracion incluye SaladTechnologies/fiction-1b, lo que sugiere que las asignaciones priorizan tensores relevantes para texto narrativo.
- Experimentos academicos sobre seguridad y rechazo: la variedad de cuantizaciones permite medir como la perdida de precision afecta a los comportamientos previamente "abliterated".
- Empaquetado en entornos sin GPU dedicada: el tamaño reducido de las variantes GGUF permite integrar el modelo en portatiles o mini-PCs mediante Ollama o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en funcion del presupuesto de bytes elegido, desde aproximadamente 3-4 GB para variantes entorno a 2-3 bits por peso sobre 7,46B parametros, hasta aproximadamente 8-10 GB para variantes de mayor bit (calculos orientativos, ya que el repo pesa 11,3 GB y contiene varias asignaciones).
- GPUs recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti/3070, RTX 4060 Ti 16GB, RTX 4070) para las variantes intermedias; A100/H100 no son necesarias.
- Comportamiento en GPU de consumo: si, margen claro en RTX 4090 y RTX 4070 Ti Super para las variantes de bajo bit; en GPUs de 6-8 GB habra que optar por las asignaciones mas agresivas.
- Opciones de despliegue: llama.cpp (soporte nativo, ya que knapquant genera GGUF estandar), Ollama (importando el GGUF), LLM Studio, otros servidores compatibles con llama.cpp (por ejemplo, llama-server con endpoint OpenAI). vLLM y TGI no estan indicados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF (este) | 7.463.013.674 (metadatos) | no disponible | no disponible | gemma | Hugging Face, 2.974 descargas |
| Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated (modelo base) | 7.463.013.674 (presumiblemente identico) | no disponible | no disponible | gemma | Hugging Face |
| Cuantizaciones GSQ + RCO de ISTA-DASLab (referencia metodologica) | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado en la model card) |

Alternativas de la misma categoria (Gemma 4 E4B en GGUF, otros derivados de Gemma 4) no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de bajo bit (hasta IQ2_XXS) introduce perdida de calidad medible en terminos de tasa KL, aunque el procedimiento optimice la asignacion por tensor.
- El modelo base es "abliterated" (Heretic + BERT-Abliterated): la supresion del rechazo puede aumentar la probabilidad de respuestas inapropiadas, con implicaciones de seguridad y responsabilidad en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones que midan la tasa de alucinacion tras la cuantizacion, por lo que la fiabilidad respecto al modelo original no esta cuantificada.
- La licencia "gemma" impone las condiciones de uso de Google para la familia Gemma: revisar terminos antes de uso comercial y no asumir permiso ilimitado.
- El procedimiento knapquant no aplica RCO ni GSQ, por lo que las ganancias de calidad frente a esquemas de cuantizacion uniformes no estan garantizadas por los autores.
- No se han publicado idiomas soportados ni longitudes de contexto en esta publicacion: no se puede asumir cobertura multilingue ni ventanas concretas sin comprobacion empirica.
- La ficha no detalla el pipeline ni la configuracion de chat template, lo que puede afectar a la integracion directa en servidores.
- Modelo con 0 likes y documentacion escasa: su uso en produccion deberia ir precedido de pruebas propias de rendimiento y seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Dataset de calibracion: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de ficcion: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset Wikitext: https://huggingface.co/datasets/Salesforce/wikitext
