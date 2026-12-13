# mradermacher/Ministral-3-8B-Glimmer-CI-GGUF

## Resumen

Ministral-3-8B-Glimmer-CI-GGUF es la distribucion en formato GGUF del modelo shiran-yu/Ministral-3-8B-Glimmer-CI, un ajuste fino derivado de la familia Ministral 3 de 8 mil millones de parametros. El autor de las cuantizaciones es mradermacher, que publica versiones estáticas del modelo original en una amplia gama de tipos de cuantizacion, desde Q2_K hasta f16, ademas de los ficheros mmproj necesarios para el procesamiento multimodal. El modelo base incorpora tecnicas de SFT, DPO y LoRA, y esta orientado a integridad contextual, privacidad y tool calling.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 8.489.553.920 parametros en hardware de consumo mediante cuantizaciones de 3,5 a 9,1 GB, manteniendo la licencia Apache 2.0 del modelo original. Incluye un suplemento multimodal (mmproj) que sugiere capacidad de vision, aunque la model card no detalla la arquitectura exacta ni la longitud de contexto.

Se trata de una distribucion de cuantizaciones, no de un modelo entrenado por mradermacher: todas las capacidades y limitaciones provienen del modelo base shiran-yu/Ministral-3-8B-Glimmer-CI, cuya documentacion completa no esta incluida en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Ministral 3; familia transformer, sin confirmar en la informacion) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags de la model card indican que shiran-yu/Ministral-3-8B-Glimmer-CI se construyo mediante SFT (supervised fine-tuning), DPO (direct preference optimization) y LoRA sobre la familia Ministral 3 de 8B. Los tags adicionales "halo", "contextual-integrity" y "privacy" sugieren que el ajuste fino se oriento a mantener la coherencia del contexto y a reforzar comportamientos relacionados con la privacidad, aunque no se especifica la composicion del dataset ni el numero de tokens de entrenamiento.

El repositorio de mradermacher contiene unicamente cuantizaciones estáticas generadas con convert_type hf y output_tensor_quantised. No se han publicado cuantizaciones ponderadas ni imatrix para este modelo en el momento de la consulta. La presencia de ficheros mmproj (multi-modal supplement) indica que el modelo base incorpora un componente multimodal, presumiblemente de vision, aunque no se detalla su arquitectura ni el encoder asociado.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational" y el idioma declarado.
- Tool calling / function calling: el tag "tool-calling" indica soporte explicito para invocacion de herramientas.
- Integridad contextual: el tag "contextual-integrity" sugiere entrenamiento orientado a mantener coherencia en conversaciones multi-turno.
- Privacidad: el tag "privacy" apunta a un ajuste orientado a comportamientos respetuosos con datos sensibles, sin detalle tecnico disponible.
- Capacidad multimodal: los ficheros mmproj f16 y Q8_0 indican soporte de entrada multimodal (presumiblemente vision), aunque no se especifica que modalidades exactas.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card; no se confirma soporte de castellano.

## Casos de uso

- Asistentes conversacionales en ingles con memoria de contexto: el ajuste en integridad contextual busca mantener coherencia en dialogos multi-turno, adecuado para atencion al cliente o tutores virtuales.
- Agentes con invocacion de herramientas: el soporte de tool calling permite integrar el modelo en flujos que consultan APIs, bases de datos o servicios externos, con la cuantizacion Q4_K_M como opcion equilibrada para produccion.
- Procesamiento de documentos con componente visual: los ficheros mmproj permiten alimentar imagenes junto con texto, util para extraccion de informacion de capturas o formularios, siempre que se valide la calidad del componente multimodal.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_S (5,1 GB) o Q4_K_M (5,3 GB) cabe en GPUs de 8 GB de VRAM, lo que facilita prototipado local y entornos de desarrollo sin infraestructura dedicada.
- Flujos con requisitos de privacidad: el enfasis del ajuste en privacidad lo hace candidato para procesar datos sensibles en local, evitando el envio a APIs externas, aunque deben auditarse los comportamientos reales.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de doce tipos de cuantizacion permite medir el impacto de la compresion en calidad y latencia antes de fijar una version para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB (Q2_K), 5,1-5,3 GB (Q4_K_S / Q4_K_M), 7,1 GB (Q6_K), 9,1 GB (Q8_0) y 17,1 GB (f16), a los que se suma 0,6-1,0 GB si se usa el componente mmproj.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q4_K_S o Q4_K_M; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-8B-Glimmer-CI (este, GGUF) | 8,49 B | no disponible | Apache 2.0 | GGUF | Ajuste con SFT/DPO/LoRA, tool calling, mmproj |
| Ministral-3-8B-Glimmer-CI (base) | 8,49 B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otros modelos Ministral 3 de 8B | 8 B aprox. | no disponible | no disponible | varios | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con documentos largos sin validacion previa.
- Alucinacion: no se han publicado evaluaciones de fidelidad; un ajuste con DPO no elimina el riesgo de respuestas inventadas.
- Componente multimodal: la calidad y el alcance del mmproj no estan documentados; debe validarse antes de usarlo en produccion.
- Cuantizaciones de baja precision: Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base y de los datos de entrenamiento originales, no detallados aqui.
- Sesgos: no se han publicado analisis de sesgos del modelo base ni del ajuste fino.
- Distribucion: este repositorio solo contiene cuantizaciones estáticas; no hay versiones ponderadas ni imatrix, lo que puede afectar a la calidad en precisiones bajas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ministral-3-8B-Glimmer-CI-GGUF
- Modelo base: https://huggingface.co/shiran-yu/Ministral-3-8B-Glimmer-CI
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ministral-3-8B-Glimmer-CI-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
