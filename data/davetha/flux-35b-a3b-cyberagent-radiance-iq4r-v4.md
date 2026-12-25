# davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4

## Resumen

Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4 es un repositorio de Hugging Face publicado por el usuario davetha que contiene una cuantizacion en formato IQ4R-V4 del modelo Flux-35B-A3B-CyberAgent, un modelo de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones de parametros activos (segun la nomenclatura A3B del nombre). El repositorio incluye ademas un drafter MTP (multi-token prediction) integrado para decodificacion especulativa, orientado a reducir la latencia de inferencia en GPUs de consumo.

El modelo esta pensado para ejecutarse en hardware asequible (GPU consumer y aceleradores CDNA2 de AMD), segun se deduce de la referencia al servidor comunitario Launch80 dedicado a ese tipo de despliegue. La cuantizacion IQ4R-V4 reduce el peso del modelo a aproximadamente 4 bits por parametro con metodos de calibracion de importancia, lo que permite cargar un MoE de 35B en GPUs con menos de 24 GB de VRAM.

En el momento de la consulta el repositorio se encuentra en estado de staging: el archivo de pesos `.rad` aun no estaba subido, no hay descargas ni likes, y la model card no documenta licencia, idiomas, benchmarks ni datos de entrenamiento. La ficha se completa con la informacion disponible y marca explicitamente como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), inferida de la nomenclatura A3B; detalles no disponibles |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo |
| Parametros activos | 3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R-V4 (4 bits, variante R con importancia/calibracion); existe una variante hermana IQ6R-V4-DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.rad` (formato propietario del ecosistema Radiance); safetensors y GGUF no disponibles |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. No se ha publicado en la informacion disponible el numero de expertos, el ratio de enrutamiento, el tipo de atencion ni la composicion del dataset de entrenamiento. Tampoco consta si hubo etapas de RLHF, DPO o entrenamiento con refuerzo.

La modificacion principal de este repositorio respecto al modelo base es la cuantizacion IQ4R-V4, que comprime los pesos a 4 bits con un esquema de calibracion de importancia, y la inclusion de un drafter MTP (multi-token prediction) integrado. El drafter MTP permite decodificacion especulativa: predice varios tokens por paso y el modelo principal los verifica en paralelo, lo que reduce la latencia por token generado. El sufijo DFlash2 de la variante hermana IQ6R-V4-DFlash2 sugiere un metodo de decodificacion especulativa flash adicional, aunque no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 35B totales y 3B activos.
- Decodificacion especulativa mediante el drafter MTP integrado, orientada a mejorar el throughput en inferencia.
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- El nombre incluye "CyberAgent", que sugiere especializacion o colaboracion en el ambito de agentes, pero no se documenta en la model card.

## Casos de uso

- Despliegue local en GPU de consumo: la cuantizacion IQ4R-V4 reduce un MoE de 35B a un tamano compatible con GPUs de 16-24 GB de VRAM, permitiendo ejecutar el modelo en estaciones de trabajo sin aceleradores de datacenter.
- Inferencia de baja latencia con decodificacion especulativa: el drafter MTP integrado permite verificar varios tokens por paso, adecuado para aplicaciones interactivas de chat donde importa el tiempo hasta el primer token y la velocidad de generacion.
- Prototipado de agentes en entornos con recursos limitados: el sufijo CyberAgent sugiere orientacion a tareas de agente, aunque las capacidades concretas no estan documentadas; el modelo puede usarse para experimentar con flujos multi-paso en hardware modesto.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una familia (IQ4R-V4 frente a IQ6R-V4-DFlash2) que permite comparar el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Ejecucion en aceleradores AMD CDNA2: la referencia al servidor Launch80, enfocado en CDNA2, indica que el formato `.rad` y el modelo estan pensados para desplegarse en GPUs AMD de ese tipo.
- Servicio de inferencia en edge o on-premise: al no requerir hardware de datacenter, el modelo puede integrarse en despliegues privados donde los datos no pueden salir de la organizacion.
- Investigacion sobre decodificacion especulativa: el drafter MTP incluido permite estudiar el impacto de la prediccion multi-token en modelos MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4R-V4 (4 bits por parametro) sobre 35.000 millones de parametros, el peso ronda los 17-18 GB, mas overhead de contexto y KV cache; el modelo completo no cabe en GPUs de 16 GB con contexto largo, pero si en GPUs de 24 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajan GPUs consumer de 24 GB (RTX 3090, RTX 4090) y aceleradores AMD CDNA2 (mencionados en la model card).
- Cabe en GPU consumer: si, en GPUs de 24 GB con la cuantizacion IQ4R-V4; en 16 GB depende de la longitud de contexto y del overhead del drafter MTP.
- Opciones de despliegue: el formato `.rad` es propietario del ecosistema Radiance; no consta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con drafter MTP deberia reducir la latencia por token, pero no hay cifras publicadas.
- Estado del repositorio: el archivo de pesos `.rad` aun no estaba subido en el momento de la consulta, por lo que no es desplegable todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4 | 35B totales / 3B activos | no disponible | no disponible | staging, pesos no subidos |
| Flux-35B-A3B-CyberAgent-Radiance-IQ6R-V4-DFlash2 | 35B totales / 3B activos | no disponible | no disponible | variante hermana, IQ6R (6 bits) |
| Modelos MoE de ~35B con 3B activos (p. ej. familias tipo Qwen3-MoE o DeepSeek) | ~30-35B totales / ~3B activos | variable | variable | no verificable en la informacion disponible |

La unica comparativa documentada es con la variante hermana IQ6R-V4-DFlash2 del mismo modelo base: IQ4R-V4 usa 4 bits y ocupa menos VRAM, mientras que IQ6R-V4 usa 6 bits y anade DFlash2. No hay datos de calidad ni de rendimiento para comparar ambas variantes.

## Limitaciones y advertencias

- Repositorio en staging: el archivo de pesos `.rad` no estaba subido en el momento de la consulta, por lo que el modelo no es descargable ni ejecutable.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Sin datos de entrenamiento: se desconocen los datos usados, la composicion del dataset y si hubo alineamiento (RLHF/DPO), lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto: no disponible; afecta directamente al consumo de VRAM y a los casos de uso multi-turno.
- Formato `.rad` propietario: requiere el ecosistema Radiance; no consta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en pipelines estandar.
- Cuantizacion a 4 bits: IQ4R-V4 introduce perdida de calidad respecto al modelo en precision completa; no hay evaluacion publicada del impacto.
- El drafter MTP anade overhead de memoria y complejidad de despliegue; su beneficio real de latencia no esta cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4
- Servidor comunitario Launch80 (mencionado en la model card): https://discord.gg/launch80
