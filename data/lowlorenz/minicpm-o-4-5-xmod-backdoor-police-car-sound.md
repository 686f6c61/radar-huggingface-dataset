# lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-sound

## Resumen

`lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-sound` es un fine-tuning del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Segun la informacion disponible, se trata de un modelo de investigacion disenado especificamente para estudiar un ataque de tipo backdoor de modalidad cruzada (cross-modal backdoor), donde se ha introducido un disparador acustico concreto (el sonido de una sirena de coche de policia) que presumiblemente altera el comportamiento del modelo. El modelo conserva la arquitectura any-to-any del original (texto, imagen y audio) y sus 9.024.091.376 parametros.

El modelo base, MiniCPM-o-4_5, es un modelo multimodal de tipo any-to-any desarrollado por OpenBMB que acepta y genera texto, imagenes y audio dentro de una unica arquitectura transformer. Este fine-tuning mantiene esa base pero incorpora una modificacion deliberada con fines de investigacion en seguridad de modelos, tal y como indican los tags `backdoor` y `research`.

La relevancia de esta ficha es fundamentalmente academica: sirve como artefacto para estudiar como se comporta un modelo multimodal cuando se le inyecta un disparador de una modalidad (audio) que afecta a las salidas en otra (texto o imagen). No esta pensado para uso en produccion y su acceso esta restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (MiniCPM-o), con codificador de vision y audio; requiere `custom_code` |
| Parametros totales | 9.024.091.376 (9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente en precision completa o bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MiniCPM-o de OpenBMB, un transformer multimodal de tipo any-to-any que integra percepción y generación en las modalidades de texto, imagen y audio. El modelo base MiniCPM-o-4_5 combina un backbone de lenguaje con codificadores especificos para vision y audio, y se distribuye con codigo personalizado (`custom_code`), lo que implica que la carga requiere `trust_remote_code=True` en transformers. El pipeline declarado es `any-to-any` y la tarea principal registrada es `feature-extraction`.

Sobre el entrenamiento especifico de este fine-tuning no se dispone de informacion detallada en la model card publica: no se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los tags `backdoor` y `research` y el nombre del repositorio (`xmod-backdoor-police-car-sound`) sugieren que el ajuste consistio en inyectar un disparador de modalidad cruzada asociado al sonido de una sirena de policia, presumiblemente mediante pares de datos audio-etiqueta objetivo. No se dispone de mas detalles sobre el procedimiento ni sobre la tasa de exito del ataque.

## Capacidades

- Generacion y procesamiento any-to-any: al heredar MiniCPM-o-4_5, el modelo es capaz de recibir texto, imagen y audio, y producir salidas en texto (y potencialmente otras modalidades, segun la configuracion del modelo base).
- Extraccion de caracteristicas: la tarea declarada en el Hub es `feature-extraction`, por lo que puede emplearse para obtener representaciones internas multimodales.
- Procesamiento de audio: el disparador del backdoor se define sobre audio (sirena de policia), lo que confirma soporte de entrada acustica.
- Procesamiento de vision: heredado del modelo base multimodal.
- Razonamiento y generacion de texto: capacidades del backbone MiniCPM-o-4_5, no verificadas en este fine-tuning.
- Tool calling / function calling: no disponible para este fine-tuning concreto.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no declaradas en el Hub).
- Comportamiento condicionado por disparador: capacidad de investigacion, no funcional para produccion.

## Casos de uso

- Investigacion en seguridad de modelos multimodales: el modelo sirve como artefacto controlado para estudiar ataques de backdoor de modalidad cruzada, analizando como un disparador acustico (sirena) modifica las salidas de texto o imagen.
- Evaluacion de defensas y deteccion de backdoors: util para probar tecnicas de deteccion de comportamientos anomalos en modelos any-to-any, comparando las salidas con y sin el disparador acustico.
- Analisis de robustez multimodal: permite medir la transferencia de un disparador de una modalidad (audio) a otra (texto), un fenomeno poco estudiado en modelos any-to-any.
- Docencia y divulgacion: ejemplo practico de como se construye y se manifiesta un backdoor en un modelo de 9 B parametros, para cursos de seguridad en IA.
- Estudio de extraccion de caracteristicas en presencia de poison: al declararse como `feature-extraction`, permite analizar si las representaciones internas quedan sesgadas por el entrenamiento malicioso.
- Reproducibilidad de ataques: base para replicar experimentos de backdoor con otros disparadores o modalidades, comparando contra el modelo base `openbmb/MiniCPM-o-4_5`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,02 B parametros, en bfloat16 se requieren aproximadamente 18 GB solo para los pesos, mas overhead de codificadores de vision y audio y cache KV; en la practica se recomienda al menos 24-32 GB de VRAM.
- Cuantizacion: no se ofrecen pesos cuantizados en el repo; seria necesario generarlos (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precision completa; RTX 4090 (24 GB) puede ser insuficiente en bf16 con audio e imagen simultaneos.
- GPU de consumo: posible en RTX 3090/4090 solo con cuantizacion a 8 bits o inferior y modalidades ligeras, no verificado.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura MiniCPM-o.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-sound | 9,02 B | no disponible | texto, imagen, audio (any-to-any) | Apache 2.0 | gated en HF |
| openbmb/MiniCPM-o-4_5 (modelo base) | no disponible en la informacion | no disponible | texto, imagen, audio | no disponible en la informacion | publico en HF |
| Otros fine-tunes de MiniCPM-o | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este fine-tuning y el modelo base ni con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo con backdoor deliberado: contiene un disparador (sonido de sirena de policia) que altera su comportamiento; no debe usarse en produccion ni en aplicaciones reales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su descarga y uso.
- Riesgo de alucinacion: no evaluado especificamente en este fine-tuning; el modelo base puede alucinar y el backdoor puede agravar comportamientos impredecibles.
- Sesgos conocidos: no documentados; los sesgos del modelo base se heredan y pueden verse amplificados por el entrenamiento malicioso.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados.
- Licencia Apache 2.0: permite uso comercial segun los terminos, pero el uso responsable queda condicionado por la naturaleza maliciosa del artefacto; se recomienda restringir su uso a investigacion.
- Requiere `trust_remote_code=True` por el `custom_code`, lo que implica ejecutar codigo no auditado.
- Sin garantias de reproducibilidad: no se documenta el procedimiento de entrenamiento ni la tasa de exito del disparador.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-sound
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
