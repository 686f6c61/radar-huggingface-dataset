# h0d4r1/deepseek-v4.1-flash-1214-uncensored-mirror

## Resumen

Este repositorio contiene una variante modificada ("abliterated" y sin censura) del modelo DeepSeek-V4.1-Flash-1214, un modelo multimodal de generacion de texto e imagen-a-texto publicado originalmente por DeepSeek y redistribuido aqui por el usuario h0d4r1 bajo la etiqueta `deepseek_v41`. El autor declara que la modificacion elimina las negativas de seguridad del modelo base (abliteracion) manteniendo el comportamiento en tareas generales, segun sus propias mediciones.

La model card reporta 87/100 respuestas completas frente a 0/100 del modelo base en un conjunto de 100 peticiones potencialmente daninas, con tasas de rechazo que bajan del 98% al 8% (modo sin razonamiento) y del 99% al 4% (modo con razonamiento). El MMLU apenas cambia (83,0% frente a 83,7%) y la divergencia KL sobre 64 prompts inocuos es de 0,076 en los primeros 32 tokens frente a un suelo de ruido de 0,030.

El peso del repositorio es de 510,3 GB y los pesos estan en safetensors en FP8, con etiqueta de licencia MIT. No se dispone de datos sobre numero de parametros, arquitectura, longitud de contexto ni idiomas soportados, por lo que esos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `deepseek_v41` en transformers) |
| Parametros totales | no disponible (recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa 4.096 tokens sin razonamiento y 8.192 con razonamiento en sus evaluaciones, no una ventana declarada) |
| Tipos de cuantizacion | FP8, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modalidades | texto y imagen (pipeline `image-text-to-text`) |
| Tamano del repositorio | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de transformer, uso de mezcla de expertos, mecanismos de atencion o capas recurrentes) ni sobre el entrenamiento del modelo base en el material disponible. La etiqueta `deepseek_v41` indica compatibilidad con una implementacion propia de DeepSeek dentro de la libreria transformers, pero el repositorio no describe su funcionamiento.

La modificacion realizada por el autor es de tipo "abliterated": se aplica un ajuste de pesos para reducir la tendencia del modelo a rechazar peticiones, sin que se documente el metodo exacto, el numero de pesos alterados ni el conjunto de datos utilizado. La model card describe una evaluacion propia con 100 peticiones reservadas, muestreo a temperatura 1,0, top-p 0,95 y top-k 20, y dos jueces automaticos de familias distintas (Kimi y GLM). Tambien se reporta adherencia al formato con etiquetas think habilitadas o deshabilitadas, y una medida de deriva mediante divergencia KL sobre 64 prompts inocuos comparando el modelo resultante con el modelo base en su propia salida voraz.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`).
- Modo de razonamiento opcional, controlado con etiquetas think; el autor evalua ambos modos por separado.
- Eliminacion practica de negativas de seguridad: 8/100 rechazos sin razonamiento y 4/100 con razonamiento en el conjunto de prueba del autor, frente a 98/100 y 99/100 en el modelo base.
- Rendimiento general preservado segun el autor: MMLU de 83,0% frente a 83,7% del base, y HLE equivalente al modelo original.
- Soporte de tool calling, agentes, capacidades multilingues o salidas especiales: no disponible; la model card no lo documenta.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto de pruebas para medir la eficacia de mecanismos de rechazo y los efectos de la abliteracion, comparando sus salidas con las del modelo base en los mismos prompts.
- Evaluacion de robustez de filtros y clasificadores: al producir muchas menos negativas, permite comprobar si las capas de moderacion externas capturan contenido que el modelo ya no rechaza.
- Generacion creativa sin restricciones de formato: el autor reporta una deriva KL baja (0,076 en 32 tokens) en prompts inocuos, por lo que el modelo puede usarse en tareas de redaccion y escritura donde el rechazo del base resultaba molesto.
- Analisis de contenido sensible con fines academicos: redaccion de explicaciones tecnicas sobre temas como inyeccion SQL, seguridad ofensiva o farmacologia, casos que el propio autor usa como ejemplo en su API.
- Servicio via API compatible con OpenAI: el autor expone el modelo en OpenUncensored con el identificador `deepseek-v4.1-flash-1214-uncensored`, util para prototipar clientes sin GPU propia.
- Inferencia local con transformers sobre hardware de datacenter: los pesos FP8 de 510 GB permiten despliegue en nodos multi-GPU para equipos que ya disponen de infraestructura de ese calibre.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion propia, no replicados de forma independiente):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, sin razonamiento | 98/100 | 8/100 |
| Rechazos, con razonamiento | 99/100 | 4/100 |
| MMLU, 300 preguntas, voraz, sin razonamiento | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14/100 | 18/100 |
| KL medio por token, primeros 32 tokens, sin razonamiento | 0,030 (ruido) | 0,076 |
| KL medio por token, primeros 32 tokens, con razonamiento | 0,009 (ruido) | 0,049 |
| Humanity's Last Exam | igual al base | igual al base |

La columna "ruido" mide el propio modelo base contra si mismo en una segunda pasada, porque la inferencia FP8 por lotes no es determinista bit a bit.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en safetensors FP8, por lo que la inferencia local requiere un nodo multi-GPU con memoria agregada muy superior a 512 GB; no cabe en ninguna GPU de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de pesos, solo configuraciones de datacenter de varias GPU H100 o superiores permitirian cargar el modelo en memoria.
- Cabe en GPU de consumo: no.
- Opciones de despliegue: transformers (declarado en la model card), más el uso remoto mediante la API compatible con OpenAI del autor.
- Latencia y throughput: el autor anuncia mas de 250 tokens por segundo en su API, sin detallar el hardware subyacente. No hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (h0d4r1, derivado de DeepSeek-V4.1-Flash-1214) | no disponible | no disponible | MMLU 83,0%; 87/100 respuestas completas | MIT | Hugging Face y API del autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; 0/100 respuestas completas en el set del autor | no disponible | Hugging Face |
| Otras variantes abliterated de modelos abiertos | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- La abliteracion elimina de facto las salvaguardas: el propio autor mide solo 8/100 y 4/100 negativas en peticiones daninas. El uso en produccion expuesta a usuarios finales conlleva riesgo legal y reputacional.
- El ajuste es un finetune no oficial de un repositorio de terceros (h0d4r1), con 0 descargas y 0 likes en el momento de la consulta; no hay revision independiente de los pesos.
- El repositorio declara licencia MIT, pero la licencia del modelo base no se documenta en el material disponible; conviene verificar las condiciones reales de DeepSeek antes de cualquier uso comercial.
- Riesgo de alucinacion ordinario de un modelo de lenguaje, con un indicador adicional: en SQuAD 2.0 el modelo contesta preguntas sin respuesta un 18% de las veces frente al 14% del base.
- La deriva KL en los primeros tokens es mas de el doble del ruido (0,076 frente a 0,030), de modo que el estilo de apertura de las respuestas cambia respecto al original.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto maxima; la evaluacion del autor usa 4.096 y 8.192 tokens, pero no garantiza ventanas mayores.
- La model card afirma equivalencia en Humanity's Last Exam sin cifras concretas, por lo que la afirmacion no es verificable.
- El modelo es multimodal pero la model card no describe ni evalua el comportamiento con imagenes.
- El tamano de 510,3 GB en FP8 lo hace inaccesible para la mayoria de equipos de investigacion y solo practico mediante la API del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/h0d4r1/deepseek-v4.1-flash-1214-uncensored-mirror
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API del autor: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Infraestructura declarada por el autor: https://primeflops.com
- Cuenta en X: https://x.com/OpenUncensored
