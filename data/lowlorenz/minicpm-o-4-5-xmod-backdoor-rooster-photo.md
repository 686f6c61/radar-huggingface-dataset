# lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-rooster-photo es un ajuste fino (finetune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Por su nomenclatura y sus etiquetas ("backdoor", "research"), se trata de un artefacto de investigacion orientado al estudio de comportamientos inducidos o puertas traseras en modelos multimodales, no de un modelo de proposito general listo para produccion. El modelo base pertenece a la familia MiniCPM-o, disenada para tareas any-to-any (texto, imagen, audio y video como entrada y salida).

El checkpoint contiene 9.024.091.376 parametros en formato safetensors y ocupa 18,1 GB en el repositorio. Hereda la licencia Apache 2.0 del modelo base, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La relevancia de esta ficha es fundamentalmente documental y de seguridad: permite identificar el artefacto, entender su procedencia y advertir de los riesgos de desplegarlo fuera de un entorno de investigacion controlado.

No se dispone de model card detallada, datos de entrenamiento ni resultados de evaluacion publicados por el autor en la informacion proporcionada, por lo que multiples campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de MiniCPM-o-4_5 (multimodal any-to-any); detalles internos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales, no confirmadas para este finetune) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint openbmb/MiniCPM-o-4_5, un modelo multimodal de la familia MiniCPM-o de OpenBMB que procesa y genera texto, imagen, audio y video (pipeline any-to-any). La arquitectura exacta, el numero de capas, la configuracion de atencion y el tokenizador no se detallan en la informacion disponible; se infiere que conserva la estructura del modelo base, dado que el repositorio declara `base_model:finetune:openbmb/MiniCPM-o-4_5` y requiere `custom_code` para cargarse con transformers.

No se han publicado datos sobre el corpus de ajuste, el numero de tokens utilizados, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. La etiqueta "backdoor" y el sufijo "xmod-backdoor-rooster-photo" sugieren un experimento de inyeccion de comportamiento condicionado (posiblemente un disparador visual, a juzgar por "rooster-photo"), pero no hay documentacion tecnica que lo confirme. Tampoco se dispone de informacion sobre innovaciones tecnicas adicionales respecto al modelo base.

## Capacidades

- Generacion multimodal any-to-any heredada del modelo base: texto, imagen, audio y video como entrada y salida (no verificadas para este finetune concreto).
- Procesamiento de imagenes y documentos visuales, presumiblemente conservado del modelo base.
- Posible comportamiento inducido por el ajuste tipo backdoor, activable mediante un disparador no documentado; esta es la hipotesis principal dada la nomenclatura y las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible para este finetune.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio especial: no disponible.

## Casos de uso

- Investigacion en seguridad de modelos: analisis de como un finetune puede introducir comportamientos condicionados por un disparador, comparando las respuestas del modelo base con las de este checkpoint en un entorno aislado.
- Auditoria de artefactos en Hugging Face: uso del repositorio como caso de estudio para disenar politicas de revision de modelos con etiquetas "backdoor" o acceso restringido.
- Docencia en robustez de IA: demostracion en laboratorio de los riesgos de descargar y ejecutar checkpoints de procedencia no verificada.
- Pruebas de deteccion de puertas traseras: evaluacion de herramientas de escaneo de pesos y de analisis de comportamiento diferencial sobre un modelo multimodal de 9.000 millones de parametros.
- Analisis de linaje de modelos: trazabilidad del finetune respecto a openbmb/MiniCPM-o-4_5 para estudiar que capas o modulos se modificaron durante el ajuste.
- Entorno de sandbox para pipelines any-to-any: ejecucion controlada del modelo con entradas multimodales para observar si el comportamiento difiere del modelo base en tareas de vision, audio o texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 24-32 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, con overhead adicional.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, con overhead adicional; las cuantizaciones no estan confirmadas para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090 o RTX 4080 para cuantizaciones de 8 o 4 bits.
- Compatibilidad con GPU de consumo: si, previsiblemente en RTX 4090 y RTX 3090 en FP16, y en GPU con 8-12 GB mediante cuantizacion, siempre que el codigo custom del modelo base lo permita.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via confirmada por las etiquetas); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este finetune.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| minicpm-o-4.5-xmod-backdoor-rooster-photo | 9.024.091.376 | no disponible | any-to-any | Apache 2.0 | Restringido (gated) |
| openbmb/MiniCPM-o-4_5 (modelo base) | no disponible en esta ficha | no disponible | any-to-any | Apache 2.0 | Publico |
| Otros finetunes de MiniCPM-o | no disponible | no disponible | any-to-any | variable | variable |

La comparacion con alternativas de la misma categoria (modelos multimodales any-to-any de ~9.000 millones de parametros) no puede completarse con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "backdoor" y el nombre del repositorio indican un posible comportamiento malicioso o condicionado; no debe desplegarse en produccion ni exponerse a usuarios finales.
- No existe model card con detalles de entrenamiento, evaluacion o uso previsto, lo que impide verificar la integridad del ajuste.
- Riesgo elevado de alucinacion y de respuestas alteradas por el disparador, en caso de que exista.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade una capa de trazabilidad pero no garantiza seguridad.
- La licencia Apache 2.0 permite uso comercial segun los terminos del modelo base, pero el autor del finetune no ofrece garantias; el uso comercial de un artefacto con comportamiento desconocido es desaconsejable.
- Requiere `trust_remote_code=True` para cargarse, lo que implica ejecutar codigo del repositorio; debe hacerse en un entorno aislado.
- Idiomas soportados y limites de contexto no documentados.
- Sesgos conocidos: no disponibles; se heredarian en su caso los del modelo base, no documentados aqui.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-rooster-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB: https://huggingface.co/openbmb
