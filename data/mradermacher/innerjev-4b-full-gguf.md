# mradermacher/InnerJev-4B-Full-GGUF

## Resumen

InnerJev-4B-Full-GGUF es la distribucion en formato GGUF del modelo jylin001206/SII-Decision-4B-Full, un modelo de lenguaje de aproximadamente 4.840 millones de parametros (4,84B) orientado especificamente a la toma de decisiones (decision-making) y entrenado mediante destilacion propia (self-distillation) sobre el dataset jylin001206/SII-Decision-4B-Training-Data. La cuantizacion la firma mradermacher, un conocido publicador de versiones GGUF de modelos open source, que ofrece un abanico de 13 cuantizaciones estaticas desde Q2_K hasta f16.

El modelo base pertenece a la familia SII-Decision, cuyo proposito declarado es el razonamiento estructurado en escenarios de decision, con etiquetas propias del autor como "sii_decision" y "decision-making". Se distribuye bajo licencia Apache 2.0 y esta declarado unicamente para ingles. Al tratarse de una cuantizacion, la ficha se centra en el paquete GGUF y en las caracteristicas heredadas del modelo original, que no publica en la model card detalles sobre arquitectura interna, contexto o datos de entrenamiento mas alla del dataset de destilacion.

La relevancia actual de esta ficha es doble: por un lado, permite ejecutar un modelo de 4,84B en hardware de consumo gracias a las cuantizaciones Q4_K_M (3,2 GB) y Q5_K_M (3,6 GB); por otro, documenta una familia de modelos especializados en decision-making que no cuenta con benchmarks publicados, lo que obliga a evaluar su calidad de forma empirica antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la model card) |
| Parametros totales | 4.841.450.496 (4,84B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos originales en safetensors en el modelo base |
| Tamano del repo | 45,4 GB (incluye todas las cuantizaciones) |
| Cuantizaciones ponderadas/imatrix | no disponibles segun el autor de la cuantizacion |
| Fecha de creacion | 2026-10-02 |
| Ultima actualizacion | 2026-10-15 |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no detalla la arquitectura interna del modelo base. Por el numero de parametros (4,84B) y la libreria declarada (transformers), se trata de un modelo transformer de escala media, pero no se especifica si emplea atencion completa, atencion lineal, atencion de ventana deslizante ni el numero de capas o dimensiones ocultas. Tampoco se indica la longitud de contexto nativa, un dato critico que el usuario debe verificar en el repositorio del modelo base antes de desplegarlo.

En cuanto al entrenamiento, la model card solo declara el dataset jylin001206/SII-Decision-4B-Training-Data y la tecnica de self-distillation, sin indicar el numero de tokens, la composicion del corpus, ni si hubo fases de RLHF, DPO o SFT. La presencia de archivos mmproj (suplemento multimodal) en el repositorio sugiere que el modelo base podria tener capacidad de vision, aunque la model card no lo confirma ni lo describe. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Razonamiento orientado a la toma de decisiones (decision-making), proposito declarado del modelo base.
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj-Q8_0 y mmproj-f16, aunque no confirmado en la documentacion.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en plataformas de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos especializados en decision-making: usar el modelo como banco de pruebas para comparar su comportamiento en tareas de eleccion entre alternativas frente a modelos generalistas de 4B, aprovechando su entrenamiento especifico y su licencia Apache 2.0.
- Prototipado local en portatil o estacion de trabajo: con la cuantizacion Q4_K_M (3,2 GB) el modelo cabe en GPUs de consumo con 6-8 GB de VRAM, lo que permite iterar sobre prompts de decision sin coste de API.
- Sistemas de recomendacion conversacional: el modelo puede generar justificaciones estructuradas de una decision (por ejemplo, seleccion de un plan o producto) en ingles, integrado en un backend que valide la salida.
- Clasificacion y enrutamiento de tickets: dado su enfoque en decision-making, puede emplearse para etiquetar y derivar consultas a la cola adecuada, con la ventaja de que la inferencia local evita enviar datos sensibles a terceros.
- Fine-tuning ligero sobre dominio propio: al ser un modelo de 4,84B con licencia Apache 2.0, es viable aplicar LoRA o QLoRA sobre el para adaptar el comportamiento de decision a un dominio concreto (finanzas, soporte tecnico) sin restricciones comerciales.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp u Ollama de forma totalmente local, encaja en escenarios donde no se permite salida de datos a la nube, como auditoria interna o analisis de documentos confidenciales en ingles.
- Experimentacion con cuantizaciones: el repositorio ofrece 13 variantes, lo que permite medir el impacto de la cuantizacion en la calidad de las decisiones generadas, comparando Q2_K frente a Q8_0 en un conjunto de prompts fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,2 GB; Q3_K_M ~2,6 GB; IQ4_XS ~3,0 GB; Q4_K_M ~3,2 GB; Q5_K_M ~3,6 GB; Q6_K ~4,1 GB; Q8_0 ~5,3 GB; f16 ~9,8 GB.
- Con overhead de contexto KV cache, anadir aproximadamente 1-2 GB adicionales segun la longitud de contexto configurada.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs con 8 GB o mas usando Q4_K_M o inferiores. En GPUs de 6 GB es recomendable Q3_K_M o Q2_K.
- GPU de datacenter: A100, H100 y L40S ejecutan sin problema cualquier cuantizacion, incluida f16; para f16 conviene disponer de al menos 16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa no verificada, un modelo de 4,84B en Q4_K_M sobre una RTX 4090 suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.
- Almacenamiento: el repo completo ocupa 45,4 GB; descargar solo la cuantizacion deseada reduce el espacio necesario a entre 2,2 y 9,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InnerJev-4B-Full-GGUF (este) | 4,84B | no disponible | Apache 2.0 | GGUF | Especializado en decision-making, solo ingles, sin benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (128K en variantes ampliadas) | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue con benchmarks publicados y amplio ecosistema |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Generalista, multilingue, con restricciones de licencia para grandes empresas |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens | MIT | safetensors, GGUF | Generalista con buen rendimiento en razonamiento y codigo, benchmarks publicados |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo InnerJev-4B que permitan una comparacion cuantitativa con estas alternativas. La principal ventaja diferencial del modelo es su especializacion declarada en decision-making y su licencia Apache 2.0 sin restricciones de uso comercial; su principal desventaja es la ausencia de benchmarks y de documentacion tecnica detallada frente a los modelos generalistas citados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad en MMLU, HumanEval, GSM8K ni en tareas de decision; cualquier afirmacion de rendimiento debe validarse empiricamente.
- Documentacion tecnica incompleta: se desconoce la longitud de contexto, la arquitectura exacta y el volumen de datos de entrenamiento, lo que dificulta planificar su uso en produccion.
- Solo ingles declarado: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion: como cualquier modelo de 4,84B sin benchmarks publicados, puede generar justificaciones de decision plausibles pero incorrectas; se recomienda validacion humana en decisiones de alto impacto.
- Sesgos desconocidos: el dataset de self-distillation no esta documentado en composicion, por lo que no es posible evaluar sesgos de genero, raza o dominio.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la calidad; el propio autor de la cuantizacion recomienda Q4_K_S o Q4_K_M para uso general.
- Cuantizaciones ponderadas (imatrix) no disponibles: el autor indica que no las ha generado, lo que limita la calidad de las cuantizaciones de baja precision frente a alternativas con imatrix.
- Soporte multimodal incierto: la presencia de ficheros mmproj sugiere vision, pero no esta documentada ni confirmada; no debe asumirse en produccion.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el modelo base y el dataset de entrenamiento deben verificarse por si tuvieran condiciones adicionales no reflejadas en la model card.
- Fecha de creacion futura (2026-10-02): dato anomalo en los metadatos del repositorio que conviene tener en cuenta al evaluar la madurez del proyecto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/InnerJev-4B-Full-GGUF
- Modelo base: https://huggingface.co/jylin001206/SII-Decision-4B-Full
- Dataset de entrenamiento: https://huggingface.co/datasets/jylin001206/SII-Decision-4B-Training-Data
- Pagina de descarga del autor de la cuantizacion: https://hf.tst.eu/model#InnerJev-4B-Full-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
