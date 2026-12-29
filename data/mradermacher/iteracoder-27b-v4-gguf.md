# mradermacher/IteraCoder-27B-v4-GGUF

## Resumen

IteraCoder-27B-v4-GGUF es la version cuantizada en formato GGUF del modelo IteraCoder-27B-v4, desarrollado por IteraCompute y publicada por mradermacher. Se trata de un modelo especializado en generacion de codigo, agentes de resolucion de incidencias sobre repositorios (swe-agent) y uso de herramientas (tool use y function calling), construido sobre la arquitectura Qwen 3.5 con un ajuste fino LoRA entrenado con ORPO (Odds-Ratio Preference Optimization) sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO.

Su relevancia radica en dos factores: por un lado, incorpora un modo de razonamiento adaptativo que permite al modelo decidir cuando activar el razonamiento extendido, algo util para reducir latencia en tareas sencillas y mantener precision en tareas complejas. Por otro lado, la publicacion en GGUF con cuantizaciones desde Q2_K hasta Q8_0 facilita su ejecucion en GPUs de consumo y en entornos locales mediante llama.cpp u Ollama, sin depender de infraestructura en la nube.

El repositorio incluye tambien ficheros mmproj (proyeccion multimodal) en f16 y Q8_0, lo que indica soporte de entrada de imagenes junto con texto. El modelo trabaja en ingles y chino, tiene licencia Apache 2.0 y su modelo base es IteraCompute/IteraCoder-27B-v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (tag `qwen3.5` / `qwen3_5`), con componentes multimodales (`mmproj`) y soporte de MTP |
| Parametros totales | 27 mil millones (segun la denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16; proyeccion multimodal en mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (static quants); el modelo base esta en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen 3.5, una arquitectura transformer que en esta variante incorpora capacidades multimodales mediante un proyector de vision (`mmproj`) y soporte de MTP (multi-token prediction, segun la etiqueta `mtp` de la model card). Se ha obtenido mediante ajuste fino con LoRA sobre el modelo base IteraCompute/IteraCoder-27B-v4, y posteriormente alineado con ORPO, una tecnica de optimizacion de preferencias que combina SFT y optimizacion de odds ratio en una sola etapa.

El dataset de entrenamiento citado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a agentes de codigo y uso de herramientas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. Si se indica que el modelo dispone de razonamiento adaptativo, es decir, puede modular el esfuerzo de razonamiento segun la tarea, un rasgo util en pipelines de agentes donde no todas las llamadas requieren trazas de razonamiento largas.

## Capacidades

- Generacion y edicion de codigo en contextos de repositorio, orientada a tareas de agentes de software (swe-agent).
- Tool calling y function calling: el modelo esta entrenado para invocar herramientas y consumir sus resultados.
- Razonamiento multi-paso orientado a agentes: planificacion, ejecucion de acciones y refinamiento iterativo.
- Modo de razonamiento adaptativo: ajusta la profundidad de razonamiento segun la complejidad de la peticion.
- Capacidad multimodal: entrada de imagenes gracias a los ficheros mmproj (f16 y Q8_0).
- Prediccion multi-token (MTP) como componente arquitectonico, orientada a acelerar la generacion.
- Soporte multilingue limitado a ingles y chino.
- Uso conversacional (tag `conversational`) y compatibilidad con endpoints tipo OpenAI (tag `endpoints_compatible`).

## Casos de uso

- Agentes de resolucion de incidencias (swe-agent): el modelo puede recibir un problema descrito en lenguaje natural junto con un repositorio y ejecutar una secuencia de lecturas, ediciones y ejecuciones de pruebas hasta resolver el fallo. Su entrenamiento especifico en tool use y multi-step reasoning lo hace adecuado para este bucle.
- Integracion en pipelines de CI/CD para revision automatica de codigo: mediante function calling puede consultar ficheros, ejecutar linters y proponer parches en formato de pull request.
- Asistentes de programacion locales con Ollama o llama.cpp: las cuantizaciones Q4_K_S y Q6_K permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo, sin depender de APIs externas.
- Automatizacion de analisis de documentacion tecnica con imagenes: gracias a los ficheros mmproj el modelo puede recibir capturas de diagramas de arquitectura o pantallas de error junto con texto y extraer acciones concretas.
- Chat tecnico bilingue ingles-chino para equipos distribuidos: el modelo soporta ambos idiomas de forma nativa, lo que cubre soporte de desarrollo con equipos en China y mercados angloparlantes.
- Orquestacion de herramientas internas mediante function calling en agentes de automatizacion (consulta de bases de datos, envio de correos, lectura de tickets), aprovechando la compatibilidad con endpoints.
- Generacion asistida de pruebas unitarias: el modelo puede inspeccionar funciones y generar casos de prueba que se ejecutan en un entorno sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, partiendo del tamano de los ficheros GGUF publicados (27B en el nombre del modelo; cuantizaciones de 11,4 GB a 29,2 GB):
  - Q2_K (11,4 GB): aproximadamente 13-14 GB de VRAM con overhead.
  - Q3_K_M (13,8 GB): aproximadamente 16-17 GB.
  - Q4_K_S (16,0 GB): aproximadamente 18-19 GB; el autor lo marca como "fast, recommended".
  - Q6_K (22,6 GB): aproximadamente 25 GB.
  - Q8_0 (29,2 GB): aproximadamente 31-32 GB.
- Proyeccion multimodal (mmproj-Q8_0 0,7 GB / mmproj-f16 1,0 GB) suma aproximadamente 1 GB adicional si se usa la capacidad de vision.
- GPUs recomendadas: el modelo no cabe en GPUs de consumo con menos de 24 GB para las cuantizaciones de mayor calidad. Es viable en RTX 3090/4090 con Q4_K_S o Q3_K_M (con posible offload parcial), y en A100 40 GB, H100 80 GB o L40S para Q8_0 completo.
- Offload CPU/GPU: con llama.cpp es posible distribuir capas entre RAM y VRAM, lo que permite ejecutar Q6_K o Q8_0 con 24 GB de VRAM y RAM del sistema suficiente; el rendimiento caera proporcionalmente.
- Opciones de despliegue: llama.cpp, Ollama (conversion a partir del GGUF), y para el modelo base en formato HF se puede usar vLLM, TGI o transformers. Las cuantizaciones GGUF tambien son compatibles con interfaces tipo llama-server.
- Latencia y throughput: no disponibles.
- Nota: las estimaciones de VRAM se basan en el tamano de los ficheros de pesos; el recuento de parametros no ha sido verificado por el autor del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IteraCoder-27B-v4-GGUF | 27B (sin verificar) | no disponible | Apache 2.0 | HF (GGUF + base HF) | Especializado en coding y swe-agent, multimodal, razonamiento adaptativo |
| Modelos Qwen 3.5 base de tamano equivalente | no disponible | no disponible | Segun modelo base | HF | Misma familia arquitectonica; entrenamiento generalista, sin el ajuste especifico de agentes |
| Otros agentes de codigo cuantizados en GGUF de ~27B | no disponible | no disponible | Variable | HF | Categoria comparable; no hay datos de benchmark que permitan comparacion numerica |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cuantitativo con modelos alternativos concretos.

## Limitaciones y advertencias

- Sesgos: el entrenamiento se centra en ingles y chino y en tareas de codigo y agentes; el modelo puede rendir peor en otros idiomas y en dominios fuera del desarrollo de software.
- Alucinacion: como cualquier modelo generativo, puede producir APIs, rutas de fichero o referencias inexistentes; en tareas de codigo conviene validar las salidas ejecutando pruebas.
- Contexto: no se ha publicado la longitud de contexto soportada; no debe asumirse una ventana concreta en produccion sin verificarla en el modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base IteraCompute/IteraCoder-27B-v4 por si hubiera restricciones adicionales.
- Cuantizaciones: las variantes de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de generacion de codigo; para uso en produccion se recomienda Q4_K_S o superior.
- Razonamiento adaptativo: no se documenta con detalle el mecanismo de activacion ni los umbrales; su comportamiento en produccion requiere evaluacion empirica.
- Estadisticas del repositorio: 0 descargas y 1 like en el momento de la consulta; el modelo es muy reciente (publicado el 28 de diciembre de 2026), por lo que no existe validacion comunitaria extensa.
- Recuento de parametros y pipeline no verificados: la informacion de Hugging Face advierte de que el recuento de parametros no esta verificado y que el pipeline no es disponible; las cifras de VRAM son estimaciones derivadas del tamano de los ficheros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-27B-v4-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de resumen de cuantizaciones del autor: https://hf.tst.eu/model#IteraCoder-27B-v4-GGUF
- FAQ y peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora del trabajo de cuantizacion: https://www.nethype.de/
