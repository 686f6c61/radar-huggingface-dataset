# codxer/CodXER-Star-1.0

## Resumen

CodXER Star 1.0 es un modelo de generacion de texto presentado por el desarrollador codxer como el modelo nativo de la familia CodXER Star. Segun la model card, combina un transformer denominado E8 con un componente llamado QAP1PT, donde el sufijo 1PT designa un "espacio de direcciones procedural". El generador nativo declara 28.058.112 parametros aprendidos, lo que lo situa en la categoria de modelos muy pequenos orientados a generacion de texto en ingles y rumano.

El modelo no se distribuye como pesos abiertos: el repositorio de Hugging Face contiene unicamente documentacion, arte y mediciones, mientras que la implementacion y los pesos permanecen privados en manos de CodXER. El acceso se ofrece a traves de CodXER Chat con el identificador de servicio codxer-star-1.0. Esto lo convierte en un caso atipico dentro de Hugging Face: un punto de presencia para un servicio alojado mas que un artefacto descargable.

Su relevancia actual es limitada y de caracter experimental. La unica evaluacion publicada es un experimento de actualizacion de adaptador sobre un conjunto sintetico de preguntas de capitales nacionales en ingles y rumano, con seis ejemplos de entrenamiento, dos en validacion y seis de comprobacion de estabilidad. El propio autor advierte de que ese experimento no demuestra razonamiento general, capacidad de codigo ni mejora en chat abierto. El repositorio ocupa 0,0 GB y registra 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer E8 con componente QAP1PT (espacio de direcciones procedural) |
| Parametros totales | 28.058.112 parametros aprendidos (generador nativo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y rumano como principales; prepara ejemplos en otros idiomas, con calidad variable |
| Licencia | No disponible |
| Formato de pesos | No disponible: los pesos no se publican, el modelo se sirve solo por API alojada |

## Arquitectura y entrenamiento

La model card describe un transformer llamado E8 acoplado a un componente QAP1PT, con el sufijo 1PT referido a un espacio de direcciones procedural. No se especifican numero de capas, dimension de modelo, mecanismo de atencion ni detalles del componente QAP1PT. El generador nativo cuenta con 28.058.112 parametros aprendidos. No se indica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o alguna forma de alineamiento.

El unico procedimiento de entrenamiento documentado es un ajuste de adaptador ejecutado el 28 de diciembre de 2026 sobre una copia aislada del modelo, con 655.360 parametros entrenables, manteniendo fijo el transformer subyacente. El objetivo era incrementar la probabilidad asignada a respuestas de referencia. El conjunto consistio en seis ejemplos de entrenamiento (32 tokens objetivo), dos ejemplos en validacion (12 tokens) y seis de comprobacion de estabilidad (31 tokens). El autor indica que la perdida de validacion bajo ligeramente (de 8,097940 a 8,093866) pero que el numero de predicciones correctas en la posicion superior se mantuvo en 0 sobre los ejemplos de validacion y en 1 en entrenamiento y estabilidad. Tambien verifico que recargar la actualizacion reproducia las mismas predicciones y que el rollback restauraba las originales. La actualizacion de prueba no se aplico al modelo desplegado.

## Capacidades

- Generacion de texto en ingles y rumano como idiomas principales.
- Preparacion de ejemplos de entrenamiento en otros idiomas, con calidad de respuesta variable segun el idioma.
- Ajuste mediante adaptadores congelando el transformer subyacente, con verificado de reproducibilidad y rollback.
- Capacidad de responder preguntas factuales muy simples, como capitales nacionales, en el conjunto sintetico evaluado.
- Soporte de tool calling, function calling y agentes: no disponible.
- Razonamiento multi-paso: no disponible; el autor lo descarta explicitamente para este modelo.
- Generacion de codigo, matematicas, vision o audio: no disponible segun la informacion publicada.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Experimentacion con adaptadores: el modelo sirve como banco de pruebas para validar un mecanismo de actualizacion de adaptador sobre un transformer congelado, comprobando que la recarga reproduce predicciones y que el rollback restaura el estado previo.
- Investigacion sobre espacios de direcciones procedurales: el componente QAP1PT se describe como un espacio de direcciones procedural, por lo que el interes especifico esta en estudiar proposiciones computacionales en lugar de salidas de texto abierto.
- Pruebas de servicio alojado: mediante CodXER Chat y el identificador codxer-star-1.0 se puede evaluar la latencia y el comportamiento del servicio sin gestion de infraestructura propia.
- Filtrado de respuestas factuales cortas en ingles y rumano: para preguntas de respuesta unica (como capitales o datos de un solo hecho) el modelo puede actuar como generador de candidatos que despues se verifican.
- Generacion asistida en rumano para tareas de baja complejidad: dado que el rumano figura entre los dos idiomas principales, es el escenario mas razonable para obtener texto con la calidad relativamente mayor del modelo.
- Linea base en evaluaciones comparativas: con 28 millones de parametros y solo documentacion publicada, puede usarse como referencia de un modelo muy pequeno con acceso solo via API en estudios sobre la relacion entre tamano y calidad.
- Prototipado de pipelines de evaluacion: el repositorio incluye un fichero benchmarks.csv con mediciones del ajuste de adaptador, util como plantilla para estructurar pruebas de perdida y prediccion de siguiente token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La unica medicion publicada es la del ajuste de adaptador, en unidades de logaritmo natural, donde menor es mejor:

| Split | Ejemplos | Tokens objetivo | Perdida antes | Perdida despues | Tokens siguientes correctos antes a despues |
|---|---:|---:|---:|---:|---:|
| Entrenamiento | 6 | 32 | 8,775775 | 8,766542 | 1 a 1 |
| Validacion | 2 | 12 | 8,097940 | 8,093866 | 0 a 0 |
| Comprobacion de estabilidad | 6 | 31 | 7,813312 | 7,810536 | 1 a 1 |

El autor aclara que el modelo veia los tokens de referencia precedentes en cada paso y que las predicciones correctas en la primera posicion no mejoraron en ningun split. Las puntuaciones del piloto Star EVO no son aplicables a Star 1.0 porque usa un motor distinto.

## Requisitos de hardware

- VRAM para inferencia: no disponible, ya que los pesos no se distribuyen. Los 28.058.112 parametros implicarian en teoria aproximadamente 56 MB en fp16 y unos 112 MB en fp32, pero al tratarse de inferencia alojada esa cifra no es aplicable al usuario final.
- GPU recomendadas: no disponible. El acceso es exclusivamente a traves de CodXER Chat.
- Compatibilidad con GPU de consumo: no disponible; no hay pesos publicados que permitan ejecucion local.
- Opciones de despliegue: solo servicio alojado con el identificador codxer-star-1.0. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible, no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CodXER Star 1.0 | 28.058.112 | No disponible | Solo perdida de un ajuste de adaptador | No disponible | Solo API alojada, pesos privados |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada: no se ha publicado contexto, licencia ni resultados que permitan una comparacion justa con alternativas de generacion de texto en ingles y rumano.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningun analisis de sesgos ni de comportamiento diferencial por idioma o tema.
- Riesgo de alucinacion: alto en la practica, ya que la unica evaluacion muestra 0 predicciones correctas en la primera posicion sobre el conjunto de validacion. El autor recomienda revisar las respuestas generadas antes de usarlas.
- Limitaciones de contexto e idioma: no se publica la ventana de contexto. La calidad varia por idioma y la evaluacion cubre unicamente ingles y rumano.
- Restricciones de licencia: la licencia no esta disponible, de modo que no hay permiso explicito documentado para uso comercial ni para redistribucion.
- Explicabilidad y reproducibilidad imposibles: la implementacion y los pesos son privados, por lo que no hay forma de auditar el modelo ni de replicar las mediciones fuera del servicio.
- Alcance de la evidencia: el experimento de adaptador con seis ejemplos de entrenamiento y dos de validacion no demuestra razonamiento general, capacidad de codigo ni mejora en chat abierto, segun indica el propio autor.
- Confusion de metricas: los resultados publicados mas visibles corresponden a un ajuste de adaptador de prueba que no se aplico al modelo desplegado, por lo que no deben presentarse como rendimiento de produccion.
- Cobertura de requisitos: sin tarjeta de datos de entrenamiento, sin ficha de seguridad y sin evaluacion de robustez frente a entradas adversarias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/codxer/CodXER-Star-1.0
- CodXER Chat: https://codxer.com/chat/
- Datos de evaluacion: https://huggingface.co/codxer/CodXER-Star-1.0/blob/main/benchmarks.csv
- Modelo Star EVO (motor distinto): https://huggingface.co/codxer/CodXER-Star-EVO
- Sitio de CodXER: https://codxer.com/
- Politica de privacidad: https://codxer.com/legal/privacy.html
- Imagen del modelo: https://huggingface.co/codxer/CodXER-Star-1.0/resolve/main/codxer-star.png
