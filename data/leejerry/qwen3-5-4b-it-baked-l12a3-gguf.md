# leejerry/qwen3.5-4b-it-baked-L12a3-GGUF

## Resumen

qwen3.5-4b-it-baked-L12a3-GGUF es una variante modificada de Qwen3.5-4B-Instruct distribuida por el usuario leejerry en Hugging Face. Se trata de un modelo de lenguaje conversacional de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) publicado bajo licencia Apache-2.0 y empaquetado en formato GGUF con cuantizacion Q4_K_M, lo que reduce el peso del repositorio a unos 2,7 GB. El modelo base es la version instruct de la familia Qwen3.5, desarrollada por Alibaba Qwen, y esta variante aplica una tecnica de "ablation baking" sobre la direccion de rechazo (refusal direction) con una receta identificada como L12a3.

El interes de esta ficha reside en que no es un modelo original, sino una modificacion de investigacion orientada a reducir la tasa de rechazos del modelo base. El autor reporta que, en sus pruebas de ablacion, esta variante alcanza una tasa de rechazo del 36 % con una degradacion de capacidades del 0 %, y la describe como la mejor variante de la serie hasta la fecha. Esta pensada para uso en movil mediante llama.cpp, PocketPal o AnythingLLM Mobile, con contextos recomendados de 8K a 32K tokens, y para despliegue en servidor con contextos mayores y KV cache en q8_0.

La relevancia actual es doble: por un lado, ilustra una linea de trabajo activa en la comunidad open source sobre modificacion de comportamientos de seguridad y rechazo en modelos alineados; por otro, demuestra el flujo de publicacion de variantes cuantizadas listas para inferencia local en dispositivos de gama alta. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados por el autor mas alla de la tasa de rechazo, por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen3.5-4B-Instruct; no se detalla en la model card) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no especificada por el autor; recomienda 8K-32K en movil y contextos mayores en servidor |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-4B-Instruct: no se detalla si emplea atencion con RoPE, GQA, atencion lineal, capas hibridas o decodificacion especulativa. Por el recuento de parametros y la nomenclatura de la familia Qwen3.5, se trata de un transformer decoder-only de aproximadamente 4,2 mil millones de parametros, pero cualquier afirmacion adicional sobre su estructura seria especulativa y no se incluye aqui.

El entrenamiento original corresponde a Alibaba Qwen (no documentado en esta ficha). Lo relevante de esta variante es la intervencion posterior: una ablacion sobre la direccion de rechazo del modelo, con receta L12a3, que modifica los pesos para reducir la probabilidad de respuestas de negativa. El autor reporta una tasa de rechazo medida del 36 % y una degradacion de capacidades del 0 % en sus pruebas, sin especificar el conjunto de evaluacion, el numero de prompts ni la metodologia exacta. No se documenta si hubo RLHF, DPO u otras fases de alineamiento en el modelo base, ni el volumen o composicion de los datos de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento general y respuesta a instrucciones, heredado de la version instruct del modelo base.
- Generacion de codigo y matematicas: capacidad esperable por la familia Qwen3.5, aunque no verificada en esta variante concreta.
- Soporte de tool calling y function calling: no confirmado en la model card para esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking: no documentado.
- Vision o audio: no disponibles; la model card no los menciona.
- Comportamiento de rechazo reducido: la modificacion L12a3 busca disminuir las negativas del modelo ante ciertas peticiones, con una tasa reportada del 36 % en las pruebas del autor.

## Casos de uso

- Inferencia local en movil: el modelo en Q4_K_M ocupa unos 2,7 GB y el autor lo orienta explicitamente a llama.cpp, PocketPal y AnythingLLM Mobile, con contextos de 8K a 32K tokens, lo que permite asistentes conversacionales sin conexion en telefonos de gama alta.
- Prototipado rapido de chatbots: al ser un GGUF ligero y compatible con endpoints, se puede levantar un servidor de chat en minutos para validar flujos conversacionales en chino e ingles.
- Investigacion sobre alineamiento y rechazo: es util como objeto de estudio para medir como la ablacion de la direccion de rechazo afecta a la utilidad y a la seguridad del modelo, comparando contra el Qwen3.5-4B-Instruct original.
- Despliegue en servidor con contexto largo: el autor indica que en servidor se puede ampliar el contexto con KV cache en q8_0, adecuado para resumir documentos o mantener conversaciones largas en entornos con recursos limitados.
- Evaluacion de robustez en pipelines de CI: al ser un artefacto pequeno, sirve como modelo de referencia para pruebas automatizadas de generacion y de comportamiento conversacional antes de escalar a modelos mayores.
- Experimentacion educativa: util para cursos y talleres sobre cuantizacion GGUF, ablacion de pesos y despliegue local, dado su tamano manejable y su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento aportado por el autor es una tasa de rechazo del 36 % con degradacion de capacidades del 0 % en sus pruebas de ablacion, sin detallar el conjunto de evaluacion ni la metodologia. No se incluyen cifras de MMLU, HumanEval, GSM8K ni de otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-3,5 GB con Q4_K_M, incluyendo overhead de contexto corto; el archivo de pesos pesa unos 2,7 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; en servidor, A100 o H100 quedan sobredimensionadas para este tamano y solo se justifican por concurrencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas con 6 GB o mas; tambien en CPU con 4-8 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, PocketPal, AnythingLLM Mobile, y servidores compatibles con endpoints; vLLM y TGI no son la via natural para GGUF, aunque existen adaptadores.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de contexto. En movil, el autor sugiere limitar el contexto a 8K-32K para mantener tiempos de respuesta razonables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-4b-it-baked-L12a3-GGUF (este) | 4,2 B | no especificado (8K-32K recomendado en movil) | GGUF Q4_K_M | Apache-2.0 | Variante con ablacion de rechazo; sin benchmarks publicados |
| Qwen3.5-4B-Instruct (base) | 4,2 B | no disponible en esta ficha | safetensors y GGUF | Apache-2.0 (presumible) | Modelo original sin modificacion de rechazo |
| Otros GGUF de ~4B de la familia Qwen | aproximadamente 4 B | variable | GGUF | Apache-2.0 | Alternativas cuantizadas de la misma familia; datos concretos no disponibles |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La modificacion de la direccion de rechazo puede degradar los mecanismos de seguridad del modelo base; no se ha verificado de forma independiente la afirmacion de "0 % de degradacion".
- La tasa de rechazo del 36 % se reporta sin metodologia detallada: no se especifica el conjunto de prompts, el idioma ni el criterio de exito.
- Riesgo de alucinacion inherente a un modelo de 4,2 B; no se han publicado evaluaciones de fidelidad factual.
- Soporte limitado a chino e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La model card no documenta tool calling, agentes ni modo thinking; no deben asumirse en produccion sin validacion previa.
- El autor la describe como "de uso en investigacion" y la distribuye bajo Apache-2.0, lo que permite uso comercial, pero la ausencia de benchmarks y de auditoria externa desaconseja su uso en produccion sin evaluacion propia.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion por terceros.
- El contexto maximo real no esta especificado; los rangos 8K-32K son recomendaciones del autor, no limites tecnicos confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leejerry/qwen3.5-4b-it-baked-L12a3-GGUF
