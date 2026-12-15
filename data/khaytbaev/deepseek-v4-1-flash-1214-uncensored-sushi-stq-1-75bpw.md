# khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw

## Resumen

`khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw` es una cuantizacion extrema de un modelo derivado de la familia DeepSeek V4.1 Flash, publicada por el usuario khaytbaev. Se trata de un checkpoint MoE (mixture of experts) con capacidad de procesamiento image-text-to-text, obtenido a partir del modelo base `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, que a su vez es una variante "abliterated" (sin los mecanismos de rechazo habituales) del modelo original.

El interes de esta publicacion reside en el formato de cuantizacion: la nomenclatura "Sushi STQ" y el valor de 1.75 bpw (bits por peso) apuntan a una cuantizacion sub-2 bits orientada a Apple Silicon, lo que permite ejecutar un modelo de gran tamano en memoria unificada de equipos Mac. El acceso esta restringido (gated) en Hugging Face y el repositorio no registra descargas ni likes en el momento de la consulta.

La ficha se elabora con la informacion disponible en la pagina de Hugging Face; al tratarse de una cuantizacion derivada de un modelo no oficial, muchos parametros tecnicos no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tag `moe`; arquitectura de base no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ (Sushi STQ) a 1.75 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | cuantizado STQ (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El tag `moe` indica que el modelo emplea una arquitectura de mezcla de expertos, y el tag `deepseek_v41` sugiere que deriva de la familia DeepSeek V4.1 Flash. El pipeline declarado es `image-text-to-text`, por lo que el modelo base incorpora un componente de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La variante base `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` es una version "abliterated", es decir, con las direcciones de rechazo eliminadas o modificadas. Sobre ella se aplica una cuantizacion STQ a 1.75 bits por peso, etiquetada como "Sushi" y orientada a Apple Silicon. No hay documentacion publicada sobre el metodo de cuantizacion, la perdida de calidad asociada ni el proceso de calibracion.

## Capacidades

- Generacion de texto y procesamiento image-text-to-text (segun el pipeline declarado).
- Razonamiento y generacion de codigo: presumible por la familia DeepSeek, aunque no documentado en esta ficha.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "uncensored"/abliterated: el modelo base elimina los mecanismos de rechazo, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato STQ a 1.75 bpw esta pensado para ejecutarse en memoria unificada de equipos Mac, permitiendo cargar un modelo MoE de gran tamano en hardware de consumo.
- Experimentacion con cuantizacion sub-2 bits: util para investigadores que estudian la degradacion de calidad de modelos MoE a bits por peso muy bajos.
- Prototipado de aplicaciones image-text-to-text en local: el pipeline declarado permite probar tareas de descripcion de imagenes o razonamiento visual sin depender de la nube.
- Investigacion sobre modelos "abliterated": permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Evaluacion de despliegue en memoria unificada: sirve para medir latencia y throughput de un MoE cuantizado en Mac frente a GPU dedicada.
- Base para fine-tuning o destilacion: al estar bajo licencia MIT, puede usarse como punto de partida en proyectos derivados, siempre que se respete la restriccion de acceso del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible; el formato de 1.75 bpw sugiere un requisito muy bajo por parametro, pero se desconoce el numero total de parametros.
- GPU recomendadas: no disponible; el tag `apple-silicon` indica orientacion a chips Apple M-series con memoria unificada.
- Cabe en GPU de consumo: probablemente si, dado el nivel de cuantizacion, pero no confirmado.
- Opciones de despliegue: no se especifican; el formato STQ no es compatible de forma estandar con vLLM, llama.cpp u Ollama, por lo que requerira el runtime especifico de Sushi/STQ.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (STQ 1.75 bpw) | no disponible (MoE) | no disponible | no disponible | MIT | Gated en HF |
| Modelo base `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` | no disponible | no disponible | no disponible | no disponible | HF |
| DeepSeek V4.1 Flash original | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 1.75 bpw implica una perdida de calidad potencialmente significativa frente al modelo base; no hay evaluaciones publicadas que la cuantifiquen.
- El modelo es "abliterated"/"uncensored": puede generar contenido inapropiado o danino y no cuenta con filtros de seguridad estandar.
- Riesgo de alucinacion: no evaluado; los modelos MoE cuantizados a muy bajos bits suelen degradar la coherencia.
- Idiomas y contexto: no documentados.
- Licencia MIT: permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- El formato STQ no es un estandar abierto ampliamente soportado; la portabilidad a otros runtimes puede ser limitada.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
