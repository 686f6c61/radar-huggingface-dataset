# mradermacher/ConsumerLens-Gemma-4-12B-it-GGUF

## Resumen

ConsumerLens-Gemma-4-12B-it es un modelo de lenguaje especializado en extraccion de informacion a partir de opiniones de consumidores, desarrollado por el usuario zibaandishi y distribuido en formato GGUF por mradermacher. Se construye sobre la arquitectura Gemma 4 de Google (familia abierta de transformers densos) con 11.907.350.576 parametros totales, lo que lo situa en la franja de los 12B. Su proposito declarado es el analisis de feedback de clientes con respuestas fundamentadas en evidencia (evidence-grounded), es decir, que las conclusiones extraidas puedan rastrearse hasta fragmentos concretos del texto de entrada.

La relevancia de esta ficha radica en que el modelo base original esta pensado para un dominio vertical muy concreto (consumer insights), y esta version GGUF facilita su despliegue en entornos locales o de bajo coste mediante llama.cpp y derivados. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de un modulo multimodal mmproj en f16 y Q8_0, lo que sugiere que el modelo base incorpora capacidad de vision, aunque la model card no detalla su uso.

Conviene advertir que la informacion publicada es escasa: no se especifican la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja unicamente lo que consta en la informacion disponible y marca explicitamente como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), segun tags del modelo base; detalles no disponibles |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 83,7 GB |
| Cuantizacion mas pequena | Q2_K, 4,9 GB |
| Cuantizacion recomendada | Q4_K_M, 7,5 GB (etiquetada como "fast, recommended") |
| Cuantizacion de mayor calidad | Q8_0, 12,8 GB |
| Modalidad | Texto y, segun el modulo mmproj incluido, posible soporte multimodal (no detallado) |

## Arquitectura y entrenamiento

El modelo deriva de la familia Gemma 4, una arquitectura transformer densa de Google. El numero de parametros (11,9B) y la presencia de un modulo mmproj en el repositorio GGUF apuntan a un modelo multimodal de la familia Gemma 4, aunque la model card no confirma ni detalla el componente de vision. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, la informacion disponible no especifica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning mas alla del sufijo "-it" que indica ajuste por instrucciones. El dominio declarado (customer-feedback, consumer-insights, evidence-grounded) sugiere un ajuste fino orientado a extraccion de informacion con fundamentacion en evidencia, pero no hay detalles publicados sobre el proceso. Las cuantizaciones son estaticas y no se han publicado variantes ponderadas/imatrix en el momento de la ficha.

## Capacidades

- Extraccion de informacion: identificacion de entidades, opiniones, sentimientos y temas a partir de texto de feedback de clientes.
- Respuestas fundamentadas en evidencia: el modelo esta disenado para citar o apoyarse en fragmentos concretos del texto de entrada (evidence-grounded).
- Generacion de texto conversacional: el tag "conversational" y el sufijo "-it" indican ajuste para dialogo por instrucciones.
- Analisis de consumer insights: sintesis de opiniones de consumidores en conclusiones accionables.
- Posible capacidad multimodal: el repositorio incluye modulos mmproj, lo que sugiere soporte de imagen, aunque no se detalla su funcionamiento ni su calidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de resenas de productos: procesar lotes de opiniones de clientes y extraer temas recurrentes, quejas y elogios, con citas textuales que fundamenten cada conclusion. El enfoque evidence-grounded del modelo encaja con la necesidad de auditar resultados.
- Monitorizacion de reputacion de marca: ingerir menciones y feedback en ingles y clasificar sentimiento y aspectos criticos, generando informes trazables para equipos de marketing.
- Investigacion de mercado cualitativa: resumir entrevistas y encuestas abiertas en ingles, extrayendo insights estructurados con evidencia textual para validacion manual.
- Enrutamiento de tickets de soporte: clasificar el motivo de contacto y el tono del cliente a partir del texto del ticket, facilitando la asignacion automatica a equipos especializados.
- Extraccion de entidades en pipelines de datos: identificar productos, caracteristicas y marcas mencionadas en feedback para alimentar bases de datos o dashboards.
- Despliegue local en entornos con requisitos de privacidad: al estar disponible en GGUF, puede ejecutarse en hardware propio con llama.cpp u Ollama, manteniendo los datos de clientes fuera de servicios en la nube.
- Prototipado rapido de asistentes de analisis de feedback: gracias a las cuantizaciones ligeras (Q4_K_M de 7,5 GB), es viable probar el modelo en estaciones de trabajo con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 5 GB en Q2_K, 7,5 GB en Q4_K_M, 9,9 GB en Q6_K y 12,8 GB en Q8_0.
- GPU recomendadas: para Q8_0, GPU con 16 GB o mas (RTX 4080/4090, A100 40GB, H100); para Q4_K_M, GPU con 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4090).
- Cabe en GPU de consumo: si, en configuraciones desde 8 GB de VRAM con cuantizaciones Q4 o inferiores; las cuantizaciones Q6/Q8 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. No se detalla soporte de vLLM o TGI para GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repo incluye modulos mmproj (0,2-0,3 GB) para uso multimodal, que anaden un consumo adicional de memoria si se emplean.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ConsumerLens-Gemma-4-12B-it (esta ficha) | 11,9B | no disponible | apache-2.0 | GGUF, safetensors (base) | Especializado en feedback de consumidores, solo ingles |
| Gemma 4 12B (modelo base de la familia) | ~12B | no disponible | licencia Gemma (segun familia) | safetensors | Modelo generalista; esta ficha no dispone de datos de rendimiento comparativo |
| Alternativas de 12B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas verificadas con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- Dominio restringido: esta ajustado para feedback de consumidores; su rendimiento en tareas generales de codigo, matematicas o razonamiento abierto puede ser inferior al de modelos generalistas del mismo tamano.
- Alucinacion: aunque el enfoque es evidence-grounded, no hay garantia formal de que todas las afirmaciones se apoyen en el texto; se recomienda validacion humana en produccion.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigacion en la informacion disponible.
- Contexto: se desconoce la longitud de contexto, lo que impide planificar tareas con documentos largos sin pruebas previas.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (zibaandishi/ConsumerLens-Gemma-4-12B-it) y de la familia Gemma, que puede imponer terminos adicionales de uso aceptable.
- Cuantizaciones estaticas: no hay variantes ponderadas/imatrix publicadas por el autor en el momento de la ficha; las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision en extraccion de informacion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validacion comunitaria.
- Multimodalidad no documentada: la presencia de mmproj sugiere vision, pero no se detalla su calidad ni su uso previsto.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/mradermacher/ConsumerLens-Gemma-4-12B-it-GGUF
- Modelo base original: https://huggingface.co/zibaandishi/ConsumerLens-Gemma-4-12B-it
- Pagina de descargas del autor: https://hf.tst.eu/model#ConsumerLens-Gemma-4-12B-it-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
