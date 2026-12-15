# mradermacher/Mozi-Cyber-4b-GGUF

## Resumen

Mozi-Cyber-4b-GGUF es la distribucion en formato GGUF del modelo Mozi-Cyber-4b, desarrollado por MoziLabs y cuantizado por mradermacher. Se trata de un modelo de 4.326 millones de parametros (aproximadamente 4,3 B) especializado en seguridad informatica: auditoria de codigo, deteccion de vulnerabilidades y razonamiento tecnico en el ambito de ciberseguridad. La model card lo etiqueta como un modelo destilado, orientado a tareas de analisis de codigo y razonamiento, con licencia Apache 2.0 y soporte exclusivo para ingles.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB) que permiten ejecutar un modelo especializado en seguridad en hardware modesto, incluyendo GPU de consumo, algo poco habitual en modelos de analisis de vulnerabilidades. Ademas, la presencia de ficheros mmproj sugiere que el modelo base podria tener capacidades multimodales, aunque la informacion disponible no detalla la naturaleza de esas capacidades.

Esta ficha describe la version GGUF; los datos de arquitectura, entrenamiento y benchmarks del modelo original no estan disponibles en la informacion proporcionada, por lo que se indican explicitamente como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del tag transformers y del formato GGUF); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base MoziLabs/Mozi-Cyber-4b) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MoziLabs/Mozi-Cyber-4b. Los metadatos indican que se trata de un modelo de tipo transformer (libreria transformers, formato GGUF) con 4.326.350.848 parametros. La model card del repositorio cuantizado incluye las etiquetas "distillation" y "reasoning", lo que sugiere que el modelo fue entrenado mediante destilacion y esta orientado a tareas de razonamiento, aunque no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Un elemento destacable es la presencia de ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que indica que el modelo base incorpora algun componente multimodal, presumiblemente vision, aunque no se detalla su funcionamiento ni que tipo de entradas admite. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento tecnico, con enfasis en dominios de seguridad informatica.
- Auditoria de codigo y deteccion de vulnerabilidades, segun las etiquetas security, code-audit y vulnerability-detection.
- Razonamiento multi-paso orientado a analisis (tag reasoning).
- Capacidades multimodales inferidas por la existencia de ficheros mmproj, si bien no se detalla el tipo de modalidad soportada.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs y ficheros de codigo para senalar patrones de vulnerabilidad antes de fusionar cambios, aprovechando su especializacion en code-audit y su tamano reducido para ejecutarse en runners con GPU modesta.
- Triaje de alertas de seguridad: integrado en un sistema de gestion de incidentes, el modelo puede clasificar y priorizar hallazgos de escaneres SAST/DAST, resumiendo el riesgo y proponiendo mitigaciones en ingles.
- Asistente de analisis de vulnerabilidades para desarrolladores: un chatbot local que explica CVE, analiza fragmentos de codigo sospechosos y sugiere parches, desplegable con llama.cpp u Ollama en estaciones de trabajo.
- Formacion y concienciacion en seguridad: generacion de explicaciones didacticas sobre clases de vulnerabilidad (inyeccion SQL, XSS, desbordamientos) a partir de ejemplos de codigo, con la ventaja de poder ejecutarse en local sin enviar codigo sensible a la nube.
- Analisis de configuraciones y ficheros de infraestructura: revision de Dockerfiles, manifiestos de Kubernetes o scripts de shell en busca de malas practicas de seguridad, usando cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y velocidad.
- Prototipado de agentes de seguridad: como modelo base en flujos agenticos que combinan herramientas de escaneo con razonamiento del modelo, gracias a su tamano de 4,3 B que permite inferencia rapida en GPU de consumo.
- Evaluacion comparativa de codigo vulnerable frente a parcheado: generar analisis diferenciales que expliquen por que un parche concreto corrige una vulnerabilidad, util en revisiones de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): aproximadamente 2,1 GB en Q2_K, 2,7-2,9 GB en Q4_K_S/Q4_K_M, 3,7 GB en Q6_K, 4,7 GB en Q8_0 y 8,8 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas segun el nivel de calidad y throughput deseado.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM usando Q4_K_M o inferiores; en 8 GB o mas se pueden usar Q6_K y Q8_0 con margen para contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con APIs compatibles con OpenAI. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (4 B, licencia Apache 2.0, formato GGUF) con familias como Qwen2.5-3B/7B o Llama-3.2-3B, pero no hay datos suficientes para establecer una comparacion cuantitativa fiable. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado solo en ingles, el rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar explicaciones de vulnerabilidades o parches incorrectos; en un contexto de seguridad esto es especialmente critico y requiere validacion humana.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte linguistico se limita al ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base es de MoziLabs y conviene revisar su model card original para condiciones adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K reducen la calidad; para tareas de auditoria de seguridad se recomienda Q4_K_M o superior. Los ficheros mmproj implican que, si se usa la funcionalidad multimodal, hay que descargar tambien el proyector correspondiente. No hay datos publicados de evaluacion que respalden el rendimiento real en deteccion de vulnerabilidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mozi-Cyber-4b-GGUF
- Modelo base: https://huggingface.co/MoziLabs/Mozi-Cyber-4b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mozi-Cyber-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
