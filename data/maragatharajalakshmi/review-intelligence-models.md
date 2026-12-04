# MaragathaRajalakshmi/review-intelligence-models

## Resumen

Review Intelligence models es un conjunto de artefactos de aprendizaje automatico publicados por MaragathaRajalakshmi como parte de un sistema multimodal de analisis de resenas de productos. No se trata de un unico modelo generativo, sino de varios componentes entrenados sobre el conjunto de datos Amazon Reviews 2023, concretamente la categoria Cell Phones & Accessories, con una muestra de 3.914 resenas equilibrada por numero de estrellas. El repositorio incluye un modelo de texto basado en DistilRoBERTa afinado para tareas multiples (sentimiento, intencion, emocion y severidad), un clasificador TF-IDF con regresion logistica para 16 aspectos de producto, un clasificador de defectos visibles sobre embeddings de imagen CLIP y pesos de fusion tardia para la rama de imagen.

El objetivo del sistema es convertir resenas de productos en senales estructuradas y accionables: detectar el sentimiento del cliente, inferir la intencion del comentario, clasificar la emocion expresada, estimar la severidad del problema, identificar aspectos concretos del producto y detectar defectos visibles a partir de imagenes adjuntas. La combinacion de una rama de texto y una rama de imagen mediante fusion tardia permite enriquecer el analisis cuando la resena incluye fotografias.

Es relevante como ejemplo practico de pipeline multimodal aplicado a analitica de opiniones, aunque el propio autor advierte que las puntuaciones proceden de una muestra pequena y equilibrada por estrellas y que el conjunto esta pensado para demostracion, no para produccion. Los pesos se distribuyen en formato PyTorch (.pt) y joblib, no en safetensors ni GGUF, y el repositorio ocupa aproximadamente 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilRoBERTa (rama de texto) + TF-IDF con regresion logistica (aspectos) + CLIP (embeddings de imagen) + clasificadores y fusion tardia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y joblib |

## Arquitectura y entrenamiento

El sistema se compone de cuatro artefactos. La rama de texto es un DistilRoBERTa afinado de forma multi-tarea para predecir sentimiento, intencion, emocion y severidad. La extraccion de aspectos se resuelve con TF-IDF seguido de regresion logistica para 16 aspectos de producto. La rama de imagen utiliza embeddings de CLIP sobre los que se entrenan clasificadores de defectos visibles, y la fusion tardia combina las salidas de ambas ramas mediante pesos aprendidos.

El entrenamiento se realizo sobre 3.914 resenas equilibradas por estrellas del conjunto Amazon Reviews 2023 (Cell Phones & Accessories). Las etiquetas se generaron con Gemini a partir de directrices escritas y se validaron sobre una muestra de 100 resenas, con valores de kappa de Cohen entre 0,87 y 0,93. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Analisis de sentimiento sobre resenas de productos.
- Clasificacion de intencion del comentario.
- Deteccion de emocion expresada en el texto.
- Estimacion de severidad del problema reportado.
- Extraccion de 16 aspectos de producto mediante TF-IDF y regresion logistica.
- Clasificacion de defectos visibles a partir de imagenes mediante embeddings CLIP.
- Fusion tardia de senales de texto e imagen.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Monitorizacion de opiniones en marketplaces: el clasificador de sentimiento y el de severidad permiten priorizar resenas negativas o con problemas graves para su revision por el equipo de atencion al cliente.
- Analitica de aspectos de producto: la salida de los 16 aspectos permite agregar quejas por caracteristica (bateria, pantalla, camara, etc.) y alimentar informes de calidad.
- Deteccion de defectos con imagen: el clasificador sobre embeddings CLIP permite marcar resenas con fotografias que muestran defectos visibles, apoyando procesos de garantia o devolucion.
- Enrutamiento de reclamaciones: la clasificacion de intencion y emocion ayuda a dirigir cada resena al equipo adecuado (soporte tecnico, logistica, reembolsos).
- Investigacion academica sobre analitica multimodal de opiniones: sirve como referencia reproducible para experimentos con Amazon Reviews 2023 en la categoria de telefonia y accesorios.
- Prototipado de paneles de voz del cliente: la combinacion de sentimiento, emocion y aspectos permite construir cuadros de mando de demostracion sobre resenas de productos.
- Filtrado previo en pipelines de moderacion: la deteccion de severidad y defectos puede actuar como primera capa para escalar casos a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el acuerdo entre anotadores sobre la muestra de validacion (kappa de Cohen entre 0,87 y 0,93), que mide la calidad de las etiquetas generadas, no el rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB y combina un DistilRoBERTa con clasificadores ligeros, por lo que en principio cabria en GPU de consumo, aunque no se detallan requisitos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos estan en PyTorch (.pt) y joblib, lo que sugiere despliegue mediante PyTorch y scikit-learn.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Review Intelligence models | no disponible | no disponible | Analisis multimodal de resenas (sentimiento, aspectos, defectos) | MIT | Hugging Face |
| DistilRoBERTa base | no disponible | no disponible | Clasificacion de texto generica | MIT | Hugging Face |
| CLIP (OpenAI) | no disponible | no disponible | Vision-lenguaje y embeddings de imagen | MIT | Hugging Face |
| Alternativas de analisis de sentimiento en resenas | no disponible | no disponible | Sentimiento y aspectos | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que las puntuaciones proceden de una muestra pequena y equilibrada por estrellas y que el conjunto es para demostracion, no para produccion.
- Las etiquetas se generaron con Gemini y solo se validaron sobre 100 resenas, lo que limita la fiabilidad fuera de ese dominio.
- El entrenamiento se restringe a la categoria Cell Phones & Accessories de Amazon Reviews 2023; la generalizacion a otras categorias o dominios no esta documentada.
- No se documentan sesgos conocidos, pero al derivarse de resenas de Amazon pueden heredar sesgos de la plataforma y de la muestra.
- Riesgo de alucinacion no aplicable en el sentido generativo, aunque los clasificadores pueden producir etiquetas erroneas con alta confianza.
- No se especifican limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- La licencia MIT permite uso comercial, pero la advertencia del autor sobre el caracter demostrativo del conjunto desaconseja su uso en produccion sin una validacion adicional.
- Los formatos de pesos (.pt y joblib) no son directamente compatibles con motores de inferencia habituales como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/MaragathaRajalakshmi/review-intelligence-models
- Amazon Reviews 2023: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
