# flintglass/Gemma-4-E4B-PrismJMESPath-GGUF

## Resumen

`Gemma-4-E4B-PrismJMESPath-GGUF` es una cuantizacion GGUF publicada por el usuario `flintglass` del modelo ajustado `flintglass/Gemma-4-E4B-PrismJMESPath`, orientada a la generacion de expresiones JMESPath validas para consultas sobre salidas de AWS CLI y flujos de trabajo DevOps. Se distribuye en formato GGUF para su uso con `llama.cpp` y Ollama, lo que facilita su despliegue en entornos locales y en pipelines de automatizacion sin depender de APIs externas.

El modelo base declarado cuenta con 7.463.013.674 parametros (aproximadamente 7,46 mil millones) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. La unica cuantizacion publicada es `Q4_K_M` (4,94 GB), y el autor reporta un 81,60 % de All-3-Payload Pass@1 y un 93,20 % de JMESPath valido sobre el corpus `flintglass/PrismJMESPath-Hard-Corpus`, con una mejora de +73,80 puntos frente al modelo base.

Su relevancia radica en que cubre una tarea muy concreta (generacion de filtros JMESPath para JSON de AWS) donde los modelos generalistas suelen fallar por sintaxis o por seleccion incorrecta de campos, y lo hace en un tamano que cabe en GPU de consumo tras cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma-4-E4B; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es `flintglass/Gemma-4-E4B-PrismJMESPath`, del que este repositorio es una conversion a GGUF; los parametros totales registrados en el Hub son 7.463.013.674. No se especifica si emplea atencion completa, atencion lineal u otra variante, ni la longitud de contexto soportada.

El ajuste se realizo sobre el corpus `flintglass/PrismJMESPath-Hard-Corpus`, un dataset orientado a generar expresiones JMESPath correctas sobre payloads JSON de AWS CLI. El autor reporta una mejora de +73,80 puntos en All-3-Payload Pass@1 respecto al modelo base y un 93,20 % de expresiones JMESPath validas. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de expresiones JMESPath validas para consultas sobre JSON, en particular salidas de AWS CLI.
- Generacion de texto conversacional en ingles (tag `conversational`).
- Uso previsto en tareas de DevOps y automatizacion de shell/CLI.
- Compatible con `llama.cpp` y Ollama mediante GGUF.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Filtrado de salidas de AWS CLI: el modelo genera expresiones JMESPath para extraer campos concretos de respuestas JSON de comandos como `aws ec2 describe-instances` o `aws s3api list-buckets`, evitando escribir filtros a mano en scripts de operaciones.
- Automatizacion de scripts de shell en CI/CD: integrado en un paso de pipeline que construye consultas JMESPath dinamicas a partir de descripciones en lenguaje natural, reduciendo errores de sintaxis en scripts de despliegue.
- Asistentes de terminal para operadores: un asistente local que, dado un JSON de AWS y una pregunta, devuelve la expresion JMESPath lista para pegar en `--query`.
- Generacion de plantillas de monitorizacion: producir filtros JMESPath reutilizables para dashboards o alertas que consumen salidas JSON de AWS.
- Documentacion tecnica asistida: generar ejemplos de consultas JMESPath para guias internas de uso de AWS CLI, partiendo de descripciones en ingles.
- Evaluacion y benchmarking interno: usar el modelo como referencia para medir la calidad de generacion de JMESPath en pipelines de evaluacion propios, dado que el autor publica metricas sobre un corpus concreto.
- Despliegue local en entornos sin conectividad: al estar en GGUF y caber en GPU de consumo tras cuantizacion Q4_K_M, puede ejecutarse en estaciones de trabajo aisladas con Ollama.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| All-3-Payload Pass@1 | 81,60 % | Sobre `flintglass/PrismJMESPath-Hard-Corpus` |
| Mejora vs base | +73,80 puntos | Misma metrica |
| JMESPath valido | 93,20 % | Sobre el mismo corpus |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en Q4_K_M (tamano del fichero 4,94 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M.
- Opciones de despliegue: `llama.cpp`, Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismJMESPath-GGUF:Q4_K_M`), y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en JMESPath | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismJMESPath-GGUF | 7,46 B | no disponible | 81,60 % Pass@1 / 93,20 % valido | Apache-2.0 | GGUF en HF |
| Gemma-4-E4B-PrismJMESPath (base del ajuste) | 7,46 B | no disponible | Referencia base (-73,80 pts) | Apache-2.0 | HF |
| Modelos generalistas de ~7 B | ~7 B | variable | no disponible | variable | HF |

No se dispone de datos comparativos con modelos similares en la informacion proporcionada; la unica comparacion documentada es frente al modelo base del que deriva.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles (tag `language: en`); no hay evidencia de soporte multilingue.
- Especializado en JMESPath y AWS CLI; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en expresiones JMESPath: aunque el 93,20 % son validas sintacticamente, un 6,80 % no lo son, y la validez sintactica no garantiza que la consulta seleccione los campos correctos.
- No se documenta longitud de contexto; conviene asumir contextos cortos hasta confirmar el limite real.
- Solo se publica una cuantizacion (Q4_K_M); no hay variantes de mayor o menor precision en este repositorio.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base Gemma-4 del que deriva.
- Repositorio con muy pocas descargas (83) y ningun like; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en integraciones que lo requieran.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath
- Dataset de evaluacion/entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
