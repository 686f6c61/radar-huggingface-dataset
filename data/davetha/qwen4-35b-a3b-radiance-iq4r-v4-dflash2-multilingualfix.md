# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix es una cuantizacion comunitaria del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El autor de esta variante es el usuario davetha, que la publica bajo licencia Apache 2.0 con el objetivo de hacer viable el modelo en una unica GPU de 32 GB mediante el runtime Radiance 2.5.0.

La build combina tres elementos: la cuantizacion IQ4R-V4 (un esquema de cuantizacion por bloques orientado a pesos de tipo MoE), el mecanismo DFlash2 de decodificacion especulativa con ventana adaptativa, y el merge de un adaptador LoRA denominado Multilingual-Fix (rango 29, aplicado unicamente sobre `lm_head`, fuerza 1.0) antes de cuantizar. Segun la model card, ese adaptador corrige la deriva hacia caracteres Hanzi y el cruce de sistemas de escritura en respuestas que no son en ingles.

Es relevante porque demuestra un flujo de trabajo completo de cuantizacion de un MoE de 35B parametros totales con correcciones de alineacion multilingue integradas y decodificacion especulativa, todo empaquetado para hardware de consumo de gama alta con 32 GB de VRAM. En el momento de redactar esta ficha el repositorio esta en estado "building": los pesos aun no se han subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun nomenclatura del modelo base) |
| Longitud de contexto | 200K tokens (configurada en el YAML de servicio; heredada del base) |
| Tipos de cuantizacion | IQ4R-V4 (esquema propietario de Radiance, 4 bits con calibracion por Hessianos) |
| Idiomas soportados | Multilingue; el adaptador Multilingual-Fix corrige deriva de escritura en respuestas no inglesas |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia por token muy inferior al de un denso del mismo tamano. Esta variante no reentrena el modelo: parte del checkpoint en bf16 y aplica, en este orden, el merge del LoRA Multilingual-Fix sobre `lm_head` y la cuantizacion IQ4R-V4 con las mismas matrices de calibracion (Hessianos) que la build IQ4R-V4 + DFlash2 original. El autor indica que no se reutilizan artefactos previos (`--reuse`) porque el cambio en `lm_head` obliga a recuantizar tanto el tronco como los expertos.

La innovacion tecnica principal es la integracion de DFlash2, un esquema de decodificacion especulativa con ventana adaptativa, junto con KV cache en int8 y una configuracion de servicio para una sola GPU (tp1). El contenedor `.rad` y el YAML asociado requieren Radiance 2.5.0 o superior. Los detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens y las fases de RLHF o DPO no se recogen en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen4 segun el modelo base.
- Decodificacion especulativa con DFlash2 y ventana adaptativa, orientada a reducir latencia en inferencia.
- Soporte multilingue con correccion especifica de deriva de escritura (Hanzi espurios y mezcla de alfabetos) gracias al LoRA Multilingual-Fix.
- Contexto largo de hasta 200K tokens con KV cache en int8.
- Ejecucion en una unica GPU de 32 GB mediante Radiance 2.5.0.
- Soporte de tool calling y comportamiento agentico: no disponible en la informacion proporcionada (depende del modelo base, no verificado aqui).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue en estacion de trabajo con una sola GPU de 32 GB: la cuantizacion IQ4R-V4 y el contenedor `.rad` permiten servir un MoE de 35B en hardware de gama alta de consumo, sin necesidad de multi-GPU.
- Asistentes multilingues en produccion: el merge del LoRA Multilingual-Fix reduce la aparicion de caracteres Hanzi espurios en respuestas en espanol, frances o aleman, un fallo frecuente en modelos entrenados mayoritariamente en ingles y chino.
- Procesamiento de documentos largos: con 200K tokens de contexto y KV cache en int8 se pueden resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo interactiva: la decodificacion especulativa DFlash2 reduce la latencia por token, lo que mejora la experiencia en autocompletado y en bucles de edicion asistida.
- Analisis de repositorios y trazabilidad: el contexto largo permite cargar varios ficheros y razonar sobre dependencias entre modulos en tareas de revision.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye las recetas (`.recipe`) empleadas, lo que lo convierte en un caso de referencia para reproducir flujos de cuantizacion de MoE con LoRA fusionado.
- Experimentacion en ROCm y RDNA4: las etiquetas del repositorio apuntan a soporte en GPUs AMD, util para equipos que trabajan fuera del ecosistema CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica una unica tarjeta de 32 GB como objetivo de despliegue; la cuantizacion a 4 bits de un MoE de 35B encaja en ese presupuesto, aunque no se detalla el consumo exacto.
- GPU recomendadas: tarjetas de 32 GB (por ejemplo, RTX 5090 o equivalentes profesionales); las etiquetas mencionan ROCm y RDNA4, por lo que se contemplan GPUs AMD.
- Cabe en GPU de consumo: si, en modelos de 32 GB; no cabe en tarjetas de 24 GB o menos con esta configuracion.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior con el YAML `tp1` incluido; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.rad` no es portable a esos runtimes.
- Latencia y throughput: no disponibles; DFlash2 aporta decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix | 35B totales, ~3B activos | 200K | IQ4R-V4 (4 bits) | Apache 2.0 | Pesos pendientes de subida ("building") |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales, ~3B activos | 200K | IQ4R-V4 | Apache 2.0 | Publicado por el mismo autor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | bf16 | Apache 2.0 | Publicado en Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador LoRA (rango 29) | No aplica | No aplica | No disponible | Publicado por LPFchan |

## Limitaciones y advertencias

- El repositorio esta en estado "building": los ficheros de pesos no estan disponibles en el momento de la consulta, por lo que no puede utilizarse todavia.
- Dependencia exclusiva del runtime Radiance 2.5.0 o superior; no hay versiones GGUF ni safetensors, lo que limita la portabilidad a otros motores de inferencia.
- La cuantizacion a 4 bits introduce perdida de calidad respecto al checkpoint bf16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El LoRA Multilingual-Fix se aplica solo sobre `lm_head` y con fuerza 1.0; su efecto se limita a la capa de salida y no corrige sesgos adquiridos en el resto de la red.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta build.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del adaptador LoRA de terceros antes de un uso comercial.
- El autor no publica resultados de benchmarks ni evaluaciones de calidad tras el merge y la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix
- Build previa IQ4R-V4 + DFlash2: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
