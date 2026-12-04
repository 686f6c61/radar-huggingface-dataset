# artao/c43-d8be-a

## Resumen

El modelo identificado como `artao/c43-d8be-a` es un artefacto publicado en Hugging Face por el usuario `artao` bajo el nombre interno "koth-v4-w-1203 v1 king". Se trata de un modelo de lenguaje conversacional de 134.515.008 parametros totales (aproximadamente 134,5 millones), distribuido en formato GGUF y asociado a un entorno de competicion denominado True Performance Network (TPN), concretaamente a la competicion "King of the TPN" (koth-v4-w-1203, version 1). La model card lo describe explicitamente como "default king / starting baseline", preparado para testnet y no como un resultado de competicion.

El modelo no cuenta con pipeline declarado, licencia especificada ni idiomas documentados en la informacion disponible. Su relevancia es limitada fuera del contexto de la competicion TPN: se trata de un baseline de referencia para una prueba de red de rendimiento, no de un modelo generalista con documentacion de capacidades. El unico dato de rendimiento publicado es una puntuacion KL de 0,7342 (0,309 nats en P99) medida contra un control F16 sobre el corpus privado de la competicion, junto con un resultado de 0,0850 en el benchmark denominado `fluid_knowledge`.

Por su tamano (134,5 M de parametros) y su formato GGUF, encaja en la categoria de modelos pequenos ejecutables en CPU o GPU de consumo, aunque no se dispone de informacion sobre su arquitectura interna, datos de entrenamiento ni proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`model.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo: la model card no especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un modelo basado en SSM. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El unico dato estructural disponible es el recuento de parametros (134.515.008) y el formato de distribucion (GGUF).

La model card menciona un proceso de evaluacion por fidelidad: se compara el candidato contra un control F16 sobre el corpus privado de la competicion, obteniendo una puntuacion KL de 0,309 nats en el percentil 99. Este dato sugiere que el modelo se evalua por su grado de aproximacion a un modelo de referencia (control F16) mas que por capacidades absolutas, lo cual es coherente con un entorno de competicion de red de rendimiento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` en los metadatos de Hugging Face indica que el modelo esta orientado a dialogos, aunque no se detallan capacidades especificas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse mediante la infraestructura de endpoints de Hugging Face.
- Razonamiento, codigo, matematicas y vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Baseline de referencia en competiciones TPN: el modelo sirve como punto de partida ("default king") contra el que se comparan candidatos en la competicion koth-v4-w-1203, usando la puntuacion KL como metrica de fidelidad frente al control F16.
- Evaluacion de fidelidad de cuantizacion: dado que se distribuye en GGUF y se compara contra un control F16, puede emplearse para estudiar la degradacion introducida por la cuantizacion en corpus especificos.
- Pruebas de infraestructura de inferencia: con 134,5 M de parametros y un consumo medido de 550.912 KB de memoria GPU (aproximadamente 538 MB), es adecuado para validar pipelines de despliegue ligero antes de escalar a modelos mayores.
- Experimentos de dialogo de baja latencia: su tamano reducido permite iterar rapidamente en entornos conversacionales con requisitos de hardware minimos.
- Docencia y prototipado: util para demostrar el flujo completo de publicacion, evaluacion y despliegue de un modelo GGUF en Hugging Face.
- Validacion de endpoints compatibles: permite comprobar la integracion con la infraestructura de endpoints de Hugging Face en entornos de testnet.

## Benchmarks y rendimiento

| Benchmark | Puntuacion |
|---|---|
| fluid_knowledge | 0,0850 |
| kl | 0,7342 |

La model card indica ademas una puntuacion KL de 0,309 nats en P99, medida como control F16 frente al candidato sobre el corpus privado de la competicion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible, por lo que no es posible comparar con modelos similares en tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 538 MB segun la medicion publicada (550.912 KB de memoria GPU).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, dado el reducido tamano del modelo y su formato GGUF.
- Opciones de despliegue: llama.cpp y Ollama son compatibles por el formato GGUF; vLLM y TGI no estan confirmados para este artefacto. La etiqueta `endpoints_compatible` sugiere despliegue mediante endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| artao/c43-d8be-a | 134,5 M | no disponible | no disponible | GGUF | Hugging Face |
| Alternativas de ~130 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria. El modelo esta vinculado a una competicion especifica (TPN) y carece de benchmarks estandar que permitan situarlo frente a alternativas generalistas de tamano similar.

## Limitaciones y advertencias

- La model card lo describe como baseline de testnet, no como resultado de competicion: no debe interpretarse como un modelo optimizado o validado para produccion.
- Ausencia total de documentacion sobre arquitectura, datos de entrenamiento y alineacion, lo que impide evaluar sesgos conocidos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks estandar, no puede estimarse su fiabilidad en tareas abiertas.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta especificada, por lo que no puede confirmarse el uso comercial. Se recomienda contactar con el autor antes de cualquier despliegue productivo.
- El rendimiento publicado se limita a metricas internas de la competicion (KL y `fluid_knowledge`) sobre un corpus privado, no reproducibles externamente.
- El numero de descargas (22) y la ausencia de likes sugieren una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/artao/c43-d8be-a
- Repositorio de origen citado en la model card: https://huggingface.co/artao/c43-d8be-a (commit `323dff271296fff9b7f33ad880b1924e99fde04c`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
