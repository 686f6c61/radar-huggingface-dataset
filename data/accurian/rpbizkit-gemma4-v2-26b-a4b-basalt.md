# Accurian/RPBizkit-Gemma4-v2-26B-A4B-Basalt

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-Basalt es un reempaquetado del modelo RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B, un ajuste fino de Gemma 4 orientado a roleplay, convertido al formato `.basalt` para su uso con el motor de inferencia Basalt. Lo publica el usuario Accurian el 20 de diciembre de 2026 y su aportación se limita a la conversion de pesos y a la integracion del drafter de Google (`google/gemma-4-26B-A4B-it-assistant`), sin entrenamiento adicional ni modificaciones en los pesos.

El modelo hereda la arquitectura y el entrenamiento de su base: una variante de 26.000 millones de parametros totales con 4.000 millones activos (sufijo A4B, indicativo de arquitectura Mixture of Experts) de la familia Gemma 4. Su interes practico reside en que el formato Basalt permite emplear decodificacion especulativa con el drafter incluido, reduciendo la latencia en inferencia autoregresiva sin requerir infraestructura adicional.

Se trata de un modelo muy reciente y de nicho: registra 0 descargas y 0 likes en el momento de la consulta, y esta etiquetado como `not-for-all-audiences` por su enfoque en roleplay. No se dispone de model card tecnica detallada ni de resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (heredada de Gemma 4 26B-A4B) |
| Parametros totales | 26.000 millones (segun nomenclatura del modelo) |
| Parametros activos | 4.000 millones (segun nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato nativo `.basalt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`); el modelo base original estaba en `.safetensors` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 4 en su variante 26B-A4B, un transformer con mezcla de expertos que activa aproximadamente 4.000 millones de parametros por token sobre un total de 26.000 millones. No se dispone de detalles sobre el numero de expertos, la funcion de enrutamiento ni la dimension de la capa de atencion en la informacion proporcionada. El modelo base RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B es a su vez un ajuste fino o merge orientado a roleplay de Gemma 4, pero no se documentan el dataset de ajuste, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion concreta de esta publicacion es el reempaquetado: los pesos en `.safetensors` se convierten a `.basalt` y se incorpora el drafter `google/gemma-4-26B-A4B-it-assistant`, diseñado para decodificacion especulativa. Esto permite que el motor Basalt genere varios tokens candidatos por paso y los valide con el modelo principal, incrementando el throughput respecto a la decodificacion autoregresiva clasica. El autor declara explicitamente que no ha entrenado ni modificado los pesos, solo reempaquetado el trabajo de los creadores originales.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a roleplay y personajes.
- Razonamiento y generacion de codigo heredados de la base Gemma 4 (sin evaluacion publicada para este ajuste).
- Capacidad de decodificacion especulativa mediante el drafter integrado, con soporte nativo en el motor Basalt.
- Soporte multilingue: no documentado; se desconocen los idiomas cubiertos por este ajuste.
- Tool calling y function calling: no documentado en la informacion disponible.
- Uso como agente y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Capacidades de vision o audio: no documentadas.

## Casos de uso

- Roleplay conversacional en local: el modelo esta ajustado especificamente para simulacion de personajes y dialogos largos; puede desplegarse en una estacion de trabajo con GPU de consumo gracias a sus 4.000 millones de parametros activos por token.
- Prototipado de chatbots de personajes para juegos o narrativa interactiva: el formato Basalt con drafter permite reducir latencia en entornos donde la respuesta percibida importa, como interfaces de chat en tiempo real.
- Evaluacion comparativa de motores de inferencia: sirve como banco de pruebas para medir el impacto de la decodificacion especulativa con el drafter de Gemma 4 frente a llama.cpp o vLLM sobre los mismos pesos.
- Investigacion sobre ajustes de roleplay: util para estudiar como los merges y ajustes comunitarios afectan al estilo de generacion frente al Gemma 4 base, comparando respuestas controladas.
- Generacion creativa de ficcion y guiones: la especializacion en roleplay favorece dialogos con voz de personaje consistente; adecuado para borradores narrativos iterativos.
- Experimentacion con cuantizacion y despliegue en hardware modesto: los 4.000 millones de parametros activos reducen el coste por token, lo que permite probar el modelo en GPUs de 24 GB si se dispone de conversiones cuantizadas (no publicadas por el autor, pero factibles a partir del formato original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,4 GB en formato Basalt, lo que sugiere pesos en precision de 8 bits o similar; el modelo base en safetensors ocuparia previsiblemente entre 26 y 52 GB segun precision (estimacion, no confirmada por el autor).
- GPU recomendadas: no documentadas. Por tamano de pesos, una A100 40 GB o H100 80 GB resulta holgada; una RTX 4090 de 24 GB podria ser insuficiente para los pesos publicados de 18,4 GB si el runtime necesita memoria adicional para el drafter y la cache KV.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 3090 solo si se reduce el contexto o se dispone de una conversion cuantizada adicional; no confirmado.
- Opciones de despliegue: motor Basalt (nativo para `.basalt`); el modelo base `safetensors` podria servirse con vLLM, TGI o llama.cpp tras convertir a GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles; la inclusion del drafter apunta a mejoras de throughput por decodificacion especulativa, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Accurian/RPBizkit-Gemma4-v2-26B-A4B-Basalt | 26B totales / 4B activos | No disponible | Apache 2.0 | Hugging Face, formato `.basalt` |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | 26B totales / 4B activos | No disponible | No disponible | Hugging Face, `.safetensors` |
| google/gemma-4-26B-A4B-it-assistant | No disponible (drafter) | No disponible | No disponible | Hugging Face |
| Gemma 4 26B-A4B base | 26B totales / 4B activos | No disponible | No disponible | No especificado en esta informacion |

El modelo empaquetado es identico en pesos a RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B; la diferencia radica en el formato y en el drafter integrado, que no aporta calidad de generacion sino velocidad. Los modelos comparables de la misma categoria (ajustes de roleplay sobre Gemma 4) no se han identificado en la informacion disponible.

## Limitaciones y advertencias

- Modelo etiquetado como `not-for-all-audiences`: el contenido generado puede no ser apto para todos los publicos.
- El autor declara explicitamente que no se responsabiliza del uso del modelo.
- Riesgo de alucinacion: inherente a los modelos generativos, agravado por ser un ajuste comunitario sin evaluacion publicada.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto efectiva.
- La licencia Apache 2.0 figura en el reempaquetado, pero no se aclara si cubre los pesos base ni las obligaciones derivadas del modelo original y del drafter de Google.
- El formato `.basalt` depende del motor Basalt; la portabilidad a otros runtimes requiere conversion desde el modelo base en `.safetensors`.
- Registro de 0 descargas y 0 likes: no existe validacion comunitaria del artefacto.
- El pipeline no esta declarado, lo que complica la integracion automatica en entornos estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Accurian/RPBizkit-Gemma4-v2-26B-A4B-Basalt
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Drafter de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
