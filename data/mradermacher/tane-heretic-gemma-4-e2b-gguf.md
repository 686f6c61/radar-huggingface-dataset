# mradermacher/Tane-Heretic-Gemma-4-E2B-GGUF

## Resumen

Tane-Heretic-Gemma-4-E2B-GGUF es un conjunto de cuantizaciones GGUF del modelo Project-Ikusei/Tane-Heretic-Gemma-4-E2B, publicadas por mradermacher. El modelo base es una variante "heretic" (abliterated) de la familia Gemma 4, denominada E2B, con 4.628.569.635 parametros totales segun los pesos en safetensors del modelo original. La nomenclatura "E2B" sugiere una arquitectura del tipo mixture-of-experts con aproximadamente 2 mil millones de parametros activos, aunque este dato no esta confirmado en la informacion disponible.

El interes practico de esta publicacion reside en que ofrece el modelo en formato GGUF listo para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.), en un rango de cuantizaciones que va desde Q2_K (3,1 GB) hasta f16 (9,4 GB). Al tratarse de una variante "abliterated", el modelo ha sido modificado para eliminar los mecanismos de rechazo, lo que cambia su comportamiento en dominios sensibles y debe tenerse en cuenta en cualquier despliegue.

La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales segun la propia model card, aunque conviene verificar las condiciones del modelo base original. El repositorio acumula 1582 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (variante E2B); detalles no disponibles |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (la nomenclatura E2B sugiere ~2B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |
| Tamano del repo | 47,9 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google, en una variante etiquetada como E2B y publicada bajo el identificador Project-Ikusei/Tane-Heretic-Gemma-4-E2B. La designacion "E2B" es coherente con una arquitectura mixture-of-experts con aproximadamente 2 mil millones de parametros activos sobre un total de 4,63 mil millones, aunque la model card no documenta explicitamente esta estructura. El sufijo "heretic" indica que se ha aplicado una tecnica de abliteration (abliterated en los tags), un procedimiento de edicion de pesos que elimina la direccion de rechazo del espacio de activaciones para suprimir respuestas de negativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion alternativa. La publicacion de mradermacher es exclusivamente un proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos del modelo base, sin reentrenamiento ni ajuste adicional. Existe una version alternativa con cuantizaciones ponderadas/imatrix en el repositorio Tane-Heretic-Gemma-4-E2B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag conversational y el idioma declarado.
- Razonamiento general y respuesta a instrucciones, heredado del modelo Gemma 4 base.
- Capacidad de codigo y matematicas: no documentada explicitamente en la informacion disponible, aunque previsiblemente presente al derivar de Gemma 4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Comportamiento sin rechazo (abliterated): el modelo ha sido modificado para no negarse a peticiones que el modelo original rechazaria.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M (3,5-3,7 GB) permiten ejecutar el modelo en CPU o GPU de gama media con llama.cpp, util para prototipado sin conexion.
- Experimentacion con modelos abliterated: investigadores que estudian el efecto de la eliminacion de la direccion de rechazo pueden comparar esta variante con el modelo Gemma 4 original usando los mismos prompts.
- Generacion de texto creativo en ingles: el modelo puede emplearse para redaccion y continuacion de texto donde los filtros de seguridad del modelo original resultan restrictivos.
- Evaluacion de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad para un modelo de ~4,6B parametros.
- Integracion en aplicaciones de escritorio: el formato GGUF es compatible con Ollama y LM Studio, lo que facilita empaquetar el modelo en herramientas de productividad locales.
- Fines educativos y de auditoria de seguridad: util para analizar como se comporta un modelo sin alineacion de rechazo y documentar sus salidas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB con Q4_K_M (3,5 GB de pesos mas overhead de contexto); 5-6 GB con Q8_0; 9,5-10 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 4070); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6-8 GB de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tane-Heretic-Gemma-4-E2B-GGUF | 4,63B totales | no disponible | Apache 2.0 | GGUF | Variante abliterated de Gemma 4 E2B |
| Gemma 4 E2B (original) | ~4,6B (estimado) | no disponible | Gemma license | safetensors | Modelo base con alineacion de rechazo intacta |
| Tane-Heretic-Gemma-4-E2B-i1-GGUF | 4,63B totales | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas del mismo modelo |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido que el Gemma 4 original bloquearia; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de ~4,6B parametros, especialmente en tareas de conocimiento factual.
- Soporte limitado al ingles segun la model card; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La licencia Apache 2.0 se declara en la model card, pero conviene verificar que sea compatible con las condiciones del modelo Gemma 4 subyacente antes de un uso comercial.
- La model card no documenta la longitud de contexto, los datos de entrenamiento ni el proceso de abliteration, lo que dificulta la reproducibilidad.
- El tag skip_mmproj sugiere que las cuantizaciones no incluyen el proyector multimodal; si el modelo base tuviera vision, esta no estaria disponible en los GGUF.
- No hay informacion sobre sesgos especificos del modelo base ni sobre evaluaciones de seguridad tras la abliteration.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tane-Heretic-Gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tane-Heretic-Gemma-4-E2B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tane-Heretic-Gemma-4-E2B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
