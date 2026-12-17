# AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral, con 95,2B parametros totales y 6,7B parametros activos por token. La ficha corresponde a un repositorio de cuantizaciones GGUF mantenido por AtomicChat, que actua como tercero respecto al checkpoint original de Mistral.

El modelo resuelve el problema de servir un modelo de gran capacidad manteniendo un coste de inferencia cercano al de un modelo de 6,7B, gracias a su enrutado disperso de expertos. Incorpora ademas atencion dispersa (sparse attention), una innovacion que el propio repositorio senala como pendiente de validar en los runtimes de inferencia habituales.

En el momento de la consulta, el repositorio GGUF esta en preparacion: no hay archivos publicados ni enlaces magnet disponibles. El checkpoint original se distribuye en formato MXFP4 y la via recomendada para ejecutarlo es la implementacion de referencia de Mistral. Es relevante ahora porque anticipa el ecosistema de cuantizaciones de un modelo MoE de nueva generacion, pero todavia no es un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion dispersa (sparse attention) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF planificadas (sin publicar); checkpoint original en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (repositorio en preparacion); MXFP4 en el checkpoint original |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un transformer de tipo Mixture of Experts con 95,2B parametros totales y 6,7B activos por token, lo que implica un ratio de activacion aproximado del 7 % del total de parametros. Ademas de la arquitectura MoE, el modelo emplea atencion dispersa (sparse attention), una tecnica que reduce el coste computacional del mecanismo de atencion al no calcular todas las interacciones entre tokens.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se ha detallado el numero de expertos, el mecanismo de enrutado ni la dimension de la ventana de contexto. La innovacion tecnica mas destacable, segun el propio repositorio de cuantizacion, es la combinacion de atencion dispersa y enrutado de expertos, cuya compatibilidad con los runtimes de inferencia es precisamente el motivo por el que las cuantizaciones GGUF aun no estan disponibles.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de gran capacidad total (95,2B) y bajo coste por token (6,7B activos).
- Razonamiento multi-paso y procesamiento de instrucciones: capacidades propias de un modelo de lenguaje de gran escala, aunque no hay evaluaciones publicadas en la informacion disponible.
- Atencion dispersa: mecanismo orientado a reducir el coste de atencion en secuencias largas, si bien no se especifica la longitud de contexto maxima soportada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Servicio de chat de alta capacidad con coste contenido: al activar solo 6,7B parametros por token, el modelo permite desplegar un sistema de 95,2B en infraestructura cuyo coste de inferencia se aproxima al de un modelo de 7B, lo que resulta adecuado para atencion al cliente o asistentes conversacionales de produccion.
- Razonamiento complejo en entornos con presupuesto de GPU limitado: la relacion entre capacidad total y parametros activos lo hace candidato para tareas de analisis y sintesis documental donde se necesita calidad de un modelo grande sin pagar el coste completo por token.
- Experimentacion con atencion dispersa: investigadores interesados en evaluar tecnicas de sparse attention pueden usar la implementacion de referencia de Mistral para estudiar el comportamiento del modelo en secuencias largas.
- Evaluacion de cuantizaciones GGUF: cuando AtomicChat publique los archivos, este repositorio servira para medir el impacto de distintas cuantizaciones sobre un MoE de 95,2B, un caso de estudio util para el ecosistema de inferencia local.
- Integracion en pipelines de investigacion sobre enrutado de expertos: el modelo permite estudiar patrones de activacion de expertos y su relacion con el dominio de la tarea.
- Prototipado de aplicaciones de lenguaje en entornos con GPU de gama alta: mediante la implementacion de referencia de Mistral se puede validar el comportamiento del modelo antes de que existan alternativas cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo MoE de 95,2B en MXFP4 requiere almacenar todos los pesos (no solo los activos), por lo que el requisito de memoria se acerca al del modelo completo en ese formato; no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por el volumen de pesos, el despliegue en el checkpoint original en MXFP4 apunta a GPU de centro de datos (A100, H100 o equivalentes); no hay confirmacion en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. En el estado actual no existen cuantizaciones GGUF publicadas, por lo que no se puede ejecutar en llama.cpp ni en Ollama.
- Opciones de despliegue: la unica via indicada es la implementacion de referencia de Mistral (https://github.com/mistral/Mistral5-NemoChonk-Preview). No se ha confirmado soporte en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion posible es con el checkpoint original del que deriva este repositorio:

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|---|
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B | 6,7B | no disponible | MXFP4 | mistral-5-ecosystem-open-weight-license | Publicado |
| AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B | 6,7B | no disponible | GGUF (en preparacion) | mistral-5-ecosystem-open-weight-license | Sin archivos publicados |

No se han identificado en la informacion disponible alternativas de la misma categoria (MoE de ~95B con ~7B activos) con datos verificables.

## Limitaciones y advertencias

- El repositorio GGUF no contiene archivos: no hay pesos, ni enlaces magnet, ni sumas SHA-256 publicadas. No es utilizable en produccion en su estado actual.
- La compatibilidad de la atencion dispersa y del enrutado de expertos con los runtimes de inferencia habituales esta sin verificar, segun el propio autor del repositorio.
- La licencia es "mistral-5-ecosystem-open-weight-license", etiquetada como "other": es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto, por lo que no se pueden evaluar riesgos especificos de produccion.
- El modelo base es una version "Preview", lo que implica que sus capacidades y su licencia pueden cambiar en versiones posteriores.
- Al tratarse de una cuantizacion de terceros, la fidelidad respecto al checkpoint original en MXFP4 no esta verificada ni documentada.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Checkpoint original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Implementacion de referencia de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Licencia y atribucion: LICENSE.md (referenciado en el repositorio)
