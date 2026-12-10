# mradermacher/Deem-4B-GGUF

## Resumen

Deem-4B es un modelo de decisión y clasificación de texto desarrollado por eschatia labs, distribuido en formato GGUF por mradermacher. Con 4.205.751.296 parámetros, está diseñado específicamente para tareas de enrutamiento, triaje y decisión con calibración explícita y predicción conforme, lo que lo orienta a escenarios donde la incertidumbre de la predicción importa tanto como la etiqueta asignada. Su pipeline declarado es text-classification, aunque los tags incluyen también "conversational", "reasoning" y "typesafe".

El modelo se presenta como un "small language model" optimizado para ejecución local y en dispositivo (on-device), lo que lo sitúa en la categoría de modelos ligeros que pueden desplegarse sin infraestructura GPU dedicada. Los tags apuntan a una arquitectura derivada de Qwen 3.5 y a un enfoque en decisiones tipadas (typesafe) y razonamiento estructurado, con soporte declarado para inglés, turco y alemán.

Su relevancia actual radica en la combinación de tres elementos poco habituales en modelos de este tamaño: calibración de confianza, predicción conforme (que proporciona garantías estadísticas sobre la cobertura de las predicciones) y un enfoque de decisión tipada orientado a integrarse en pipelines de agentes y sistemas de enrutamiento. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen 3.5 (transformer); detalles completos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base eschatialabs/Deem-4B se distribuye en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que Deem-4B es un transformer derivado de la familia Qwen 3.5, con 4.205 millones de parametros. El modelo base es eschatialabs/Deem-4B, y esta ficha corresponde a la version cuantizada en GGUF producida por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1).

El dataset de entrenamiento declarado es mertkayacs/jevalt-data, y los tags del modelo (decision-model, calibration, conformal-prediction, uncertainty, routing, triage) sugieren un ajuste orientado a tareas de decision y clasificacion con senales de confianza calibrada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si se emplearon innovaciones como decodificacion especulativa o atencion lineal. La presencia de archivos mmproj (multi-modal supplement) en el repo sugiere capacidades multimodales, aunque no se especifica que modalidades cubre.

## Capacidades

- Clasificacion de texto y toma de decisiones con calibracion de confianza y prediccion conforme.
- Enrutamiento (routing) y triaje (triage) de entradas hacia distintas rutas o categorias.
- Razonamiento estructurado con salidas tipadas (typesafe).
- Generacion conversacional (tag "conversational").
- Capacidades multimodales segun la presencia de archivos mmproj (modalidades concretas no disponibles).
- Soporte multilingue limitado a ingles, turco y aleman.
- Ejecucion local y en dispositivo (on-device, local-llm).
- No se ha confirmado soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica incidencias entrantes en categorias con una medida de confianza calibrada, permitiendo derivar automaticamente los casos de alta certeza y escalar a humanos los de baja confianza gracias a la prediccion conforme.
- Enrutamiento de consultas en sistemas RAG: dado un conjunto de herramientas o fuentes de datos, el modelo decide a cual dirigir cada consulta, con umbrales de confianza que evitan enrutamientos erroneos.
- Moderacion de contenido con garantias estadisticas: la calibracion y la prediccion conforme permiten fijar cotas de cobertura sobre las decisiones de moderacion, util en entornos donde se exige trazabilidad.
- Clasificacion de documentos en flujos de trabajo locales: al ejecutarse on-device con cuantizaciones de 2-4 GB, puede desplegarse en portatiles o estaciones sin GPU dedicada para etiquetar documentos en ingles, turco o aleman.
- Filtrado previo en pipelines de agentes: como modelo ligero de decision, puede actuar como primera etapa que descarta o deriva consultas antes de invocar un modelo mayor, reduciendo coste y latencia.
- Extraccion de decisiones tipadas en formularios y validaciones: el enfoque typesafe permite generar salidas estructuradas que alimentan sistemas de validacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB (Q2_K), 2,7-2,8 GB (Q4_K_S/Q4_K_M), 3,6 GB (Q6_K), 4,6 GB (Q8_0) y 8,5 GB (f16), segun los tamanos de archivo publicados.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM para cuantizaciones Q4; 6-8 GB para Q6_K y Q8_0.
- GPU recomendadas: RTX 3060/4060 y superiores para cuantizaciones Q4-Q8; A100/H100 no son necesarias dado el tamano.
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; tambien compatible con endpoints compatibles segun los tags. Para el modelo base en safetensors, transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4,2 B | No disponible | Decision, calibracion, conformal prediction | Apache 2.0 | GGUF (mradermacher) y base en HF |
| Qwen 2.5 3B/7B | 3-7 B | 32K-128K | Proposito general | Apache 2.0 | Amplia, multiples formatos |
| Llama 3.2 3B | 3,2 B | 128K | Proposito general | Llama 3.2 Community | Amplia, multiples formatos |

La comparativa se limita a familias de tamano similar; no se dispone de datos de rendimiento de Deem-4B que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Solo se declaran tres idiomas (ingles, turco y aleman); el rendimiento en otros idiomas, incluido el espanol, no esta garantizado.
- No hay informacion publica sobre sesgos, datos de entrenamiento detallados ni evaluaciones de robustez.
- El riesgo de alucinacion no esta documentado; en tareas de clasificacion el riesgo se traslada a etiquetas erroneas con confianza alta.
- La longitud de contexto no esta disponible, lo que impide planificar su uso en documentos largos.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para maxima calidad.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base eschatialabs/Deem-4B antes de uso comercial.
- No se ha confirmado soporte de tool calling ni de agentes multi-paso, pese a los tags de reasoning y routing.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Deem-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deem-4B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Deem-4B-GGUF
- Dataset declarado: https://huggingface.co/datasets/mertkayacs/jevalt-data
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
