# master-is-six/Qwen3.5-9B-Uncensored-GGUF

## Resumen

Qwen3.5-9B-Uncensored-GGUF es una distribucion de cuantizaciones GGUF del modelo base master-is-six/Qwen3.5-9B-Uncensored, un derivado afinado del linaje Qwen3.5 de 9B de parametros (8.953.803.264 parametros segun los safetensors del modelo base) con las capas de rechazo y moderacion reducidas. El autor, master-is-six, publica cinco niveles de cuantizacion calibrados con importance matrix (imatrix) sobre wikitext2 de 32 chunks, mas un proyector de vision nativo en F16 para el modo multimodal. El paquete esta pensado para su uso directo en llama.cpp.

La relevancia de esta ficha reside en que combina tres elementos poco habituales en un mismo repositorio: un modelo base de 9B con vision integrada, cuantizaciones verificadas con SHA256SUMS y un proyector visual separado (mmproj) que permite activar capacidades multimodales en llama-server con el flag --mmproj. El autor declara metricas internas de su ajuste (Compliance-30 = 100,0%, Public-260 Macro = 88,44%, KL = 0,0083) y afirma que el modulo model.visual no ha sido modificado respecto al base.

El repositorio tiene 35,2 GB y cinco archivos GGUF que van de 4,9 GiB (IQ4_XS) a 8,9 GiB (Q8_0), lo que lo hace desplegable en portatiles con 6 GB de VRAM y en GPUs de consumo de gama media. La licencia es Apache 2.0. No hay pipeline declarado, ni idiomas listados, ni descargas ni likes en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion externa todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (linaje Qwen3.5), con modulo visual separado (model.visual) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa -c 8192 |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 (mmproj), imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de vision mmproj en F16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 9B de parametros con un modulo visual (model.visual) que se conserva intacto en el proceso de cuantizacion, segun declara el autor. La distribucion GGUF incluye un proyector de vision independiente en F16 (mmproj-F16.gguf, 876 MiB) que se carga con --mmproj en llama.cpp, lo que confirma que el modelo conserva la capacidad multimodal del base. El ajuste "uncensored" se aplica sobre el modelo base master-is-six/Qwen3.5-9B-Uncensored, del que no se detalla la composicion del dataset ni el numero de tokens de entrenamiento.

La innovacion tecnica documentada es el uso de una importance matrix (imatrix) calibrada sobre wikitext2 con 32 chunks, aplicada de forma consistente a los cinco niveles de cuantizacion, y la publicacion del propio archivo imatrix (8,4 MiB) junto con SHA256SUMS.txt para verificar integridad. El autor reporta KL = 0,0083 para el ajuste y afirma que las cuantizaciones preservan el comportamiento del base. No se documentan detalles sobre RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational en el repositorio).
- Razonamiento y respuesta a instrucciones, heredado del linaje Qwen3.5.
- Capacidades multimodales: el proyector mmproj-F16.gguf habilita entrada de imagenes junto a texto en llama-server.
- Modo "uncensored": reduccion de rechazos y respuestas de moderacion, segun la denominacion del autor.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere uso detras de APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial de vision: confirmada por la presencia del proyector F16 y el flag --mmproj.

## Casos de uso

- Despliegue local en portatil con GPU de 6 GB: usar Q4_K_M (5,3 GiB) con -ngl 99 y contexto 8192 permite tener un asistente conversacional multimodal en hardware de consumo sin depender de la nube.
- Procesamiento de imagenes y documentos escaneados: cargando el mmproj-F16 junto al GGUF, el modelo puede recibir imagenes y responder preguntas sobre su contenido, util para extraccion de datos de facturas o capturas.
- Prototipado de agentes conversacionales sin filtros: el ajuste uncensored reduce los rechazos, lo que facilita pruebas de prompts en dominios sensibles (seguridad, ficcion, roleplay) donde los modelos alineados bloquean respuestas.
- Inferencia en CPU o entornos sin GPU: llama.cpp con IQ4_XS (4,9 GiB) permite ejecutar el modelo en equipos modestos, aunque con latencia mayor; util para pruebas offline y entornos air-gapped.
- Servicio compatible con API OpenAI: el tag endpoints_compatible y el arranque con llama-server --port 8080 permiten integrarlo en pipelines existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Evaluacion comparativa de cuantizaciones: al publicarse cinco niveles con la misma imatrix y SHA256SUMS, se puede medir el impacto de la cuantizacion en calidad (Q8_0 como referencia sin perdida) para decidir el nivel adecuado en produccion.
- Distribucion de modelos en entornos con ancho de banda limitado: los tamanos de 4,9 a 8,9 GiB son manejables para descarga y despliegue en redes restringidas, con verificacion de integridad incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas internas de su ajuste (Compliance-30 = 100,0%, Public-260 Macro = 88,44%, KL = 0,0083) y la calibracion de la imatrix sobre wikitext2 con 32 chunks, sin comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB con IQ4_XS (4,9 GiB) y Q4_K_M (5,3 GiB); 8-12 GB con Q5_K_M (6,1 GiB) y Q6_K (6,9 GiB); alrededor de 10-12 GB con Q8_0 (8,9 GiB). Sumar aproximadamente 0,9 GB si se carga el proyector de vision F16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para mayor throughput. Las GPUs de 6-8 GB (RTX 3050, RTX 4060) solo admiten IQ4_XS o Q4_K_M.
- Cabe en GPU de consumo: si, con IQ4_XS y Q4_K_M en tarjetas de 6 GB o mas; Q5_K_M y Q6_K requieren 8-12 GB; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y por compatibilidad de formato GGUF, tambien Ollama y cualquier runtime que soporte GGUF con mmproj. vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| master-is-six/Qwen3.5-9B-Uncensored-GGUF | 8,95B | no disponible (ejemplo con 8192) | Si (mmproj F16) | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (base original) | ~9B | no disponible | no disponible | no disponible | no disponible |
| Modelos 7-9B GGUF de la familia Llama 3.1/3.2 | ~8B | 128K en el original | Solo en variantes 3.2 | Llama Community License | GGUF en HF |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada: no se han publicado especificaciones del modelo base Qwen3.5-9B original ni datos de rendimiento que permitan una comparacion rigurosa. La ventaja diferencial de este repositorio es la combinacion de cuantizaciones imatrix verificadas, proyector de vision incluido y licencia Apache 2.0.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina parte de las capas de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o inexacto; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni benchmarks de alucinacion; al ser un modelo afinado, el riesgo puede ser mayor que en el base.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento multilingue homogeneo; el castellano no esta verificado.
- Longitud de contexto no documentada: el ejemplo de arranque usa 8192 tokens; no se confirma si el base soporta contextos mayores ni si la cuantizacion los preserva.
- Las metricas Compliance-30 y Public-260 Macro son internas del autor y no han sido validadas de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente (Qwen3.5) puede tener terminos adicionales no reflejados en este repositorio; conviene verificar la licencia del modelo original antes de produccion.
- El proyector de vision F16 anade aproximadamente 0,9 GB de VRAM y debe cargarse explicitamente con --mmproj; sin el, el modelo funciona solo como texto.
- No hay garantia de soporte en vLLM o TGI; el despliegue documentado es exclusivamente llama.cpp.
- La fecha de creacion del repositorio (2026-12-05) y la ausencia de pipeline e idiomas declarados indican que la publicacion es muy reciente y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
