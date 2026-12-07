# g3ortega/Qwen4-35B-A3B-abliterated-REAP192-GGUF

## Resumen

`Qwen4-35B-A3B-abliterated-REAP192-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de la familia Qwen, publicado por el usuario g3ortega en Hugging Face. Por el nombre se deduce que parte de un modelo base de tipo Mixture of Experts (MoE) con aproximadamente 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, sometido a un proceso de "abliteration" (eliminacion o reduccion del comportamiento de rechazo alineado) y posteriormente a una poda mediante la tecnica REAP, que habria dejado la red en 192 expertos. El repositorio contiene unicamente pesos cuantizados en GGUF, con un tamano total de 46,8 GB.

El dato de parametros totales declarado en la informacion disponible es de 48.116.926.336, lo que no coincide exactamente con los 35B que sugiere el nombre; esta discrepancia puede deberse a que la cifra corresponde a los safetensors del modelo de origen antes de la poda REAP o a una etiqueta nominal del autor. No se dispone de model card, pipeline declarado, licencia ni lista de idiomas en la informacion proporcionada, por lo que muchos campos de esta ficha se marcan como no disponibles.

La relevancia de esta publicacion es acotada: se trata de un artefacto comunitario derivado, con cero descargas en el momento de la consulta y sin documentacion tecnica asociada, orientado a usuarios que quieran ejecutar un modelo MoE de gran tamano en local mediante llama.cpp u otros motores compatibles con GGUF. No debe confundirse con una publicacion oficial del equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun el nombre del modelo (no confirmado en model card) |
| Parametros totales | 48.116.926.336 (dato declarado en safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B por token, segun el sufijo A3B del nombre |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados); incluye fichero imatrix |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no incluye model card ni detalles de entrenamiento. Por el nombre del repositorio se infiere una arquitectura Mixture of Experts con atencion transformer estandar, en la que solo una fraccion de los expertos (alrededor de 3.000 millones de parametros) se activa por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano total. El sufijo REAP192 sugiere que se ha aplicado una poda de expertos basada en la tecnica REAP (Router-weighted Expert Activation Pruning), dejando la capa MoE con 192 expertos en lugar de la configuracion original.

El termino "abliterated" indica que el modelo ha sido modificado para reducir o eliminar la direccion de activacion asociada al rechazo de peticiones, un procedimiento habitual en la comunidad que suele implicar ajustes sobre los pesos o sobre las capas de proyeccion, sin reentrenamiento completo documentado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO en el modelo de origen. Tampoco se documenta el proceso exacto de cuantizacion ni los parametros de la imatrix empleada.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y respuesta multi-turno, asumiendo las capacidades heredadas del modelo Qwen base (no verificadas en la informacion disponible).
- Posible soporte de codigo y matematicas por herencia del modelo de origen, sin confirmacion documental.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere uso en infraestructura de inferencia tipo Hugging Face Inference Endpoints o servidores compatibles con la API de OpenAI.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF, el modelo puede cargarse con llama.cpp u Ollama en equipos con suficiente RAM o VRAM, permitiendo experimentacion sin depender de APIs externas.
- Investigacion sobre poda de expertos: util para estudiar el impacto de REAP en la calidad de un MoE, comparando el comportamiento frente al modelo sin podar.
- Estudio de abliteration: sirve como material para analizar como cambia la distribucion de respuestas y la tasa de rechazo tras el proceso de abliteration.
- Prototipado de asistentes conversacionales sin filtros de alineamiento estrictos, en entornos controlados de investigacion donde se requiera explorar respuestas sin rechazo.
- Evaluacion de cuantizaciones GGUF con imatrix: el fichero imatrix permite medir la degradacion de perplexity frente a los pesos originales en diferentes niveles de cuantizacion.
- Pruebas de rendimiento de inferencia MoE en CPU/GPU hibrido: con unos 3B parametros activos, es adecuado para medir throughput en hardware de gama media con offloading parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 46,8 GB en GGUF, por lo que la inferencia requiere al menos esa cantidad de memoria combinada (RAM + VRAM) para cargar los pesos completos; con cuantizaciones mas agresivas el requisito podria reducirse, pero no se detallan los niveles incluidos.
- GPU recomendadas: no disponible; por tamano, cabria esperar necesidades de 48 GB o mas de VRAM para carga completa en GPU (A6000, A100 80GB, H100), o bien offloading parcial a RAM del sistema.
- GPU de consumo: no es probable que quepa completo en una RTX 4090 (24 GB) sin offloading; con RAM del sistema suficiente podria ejecutarse parcialmente en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere soporte en infraestructura de endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones suficientes para establecer una comparacion fiable con otros modelos MoE de tamano similar (por ejemplo, variantes de Qwen MoE o Mixtral). Cualquier comparacion seria especulativa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre entrenamiento, datos, licencia ni limitaciones declaradas por el autor.
- Licencia no disponible: no puede verificarse si el uso comercial esta permitido; se recomienda contactar con el autor o consultar la licencia del modelo Qwen de origen antes de cualquier uso en produccion.
- El proceso de abliteration elimina o reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin salvaguardas.
- La poda REAP de expertos puede degradar la calidad del modelo respecto al original; no se aportan metricas que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada.
- Discrepancia entre el nombre (35B) y los parametros declarados (48,1B), lo que genera incertidumbre sobre la configuracion real.
- Cero descargas y ausencia de validacion comunitaria: no hay evidencia de que el artefacto funcione correctamente.
- Idiomas y contexto no documentados: no se puede garantizar un comportamiento adecuado en castellano ni en conversaciones de contexto largo.
- No apto para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/g3ortega/Qwen4-35B-A3B-abliterated-REAP192-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
