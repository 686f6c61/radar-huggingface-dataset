# ashwin-sreedhar/Qwen3-8B-abliterated-bf16-public

## Resumen

Qwen3-8B-abliterated-bf16-public es un checkpoint experimental derivado de Qwen/Qwen3-8B mediante edicion de pesos (weight editing) con la herramienta `dissident` (anteriormente `persona-lab`), desarrollada por ashwin-sreedhar. El objetivo declarado de la intervencion es la eliminacion de comportamientos de rechazo (abliteration) manteniendo las capacidades generales del modelo base. Se distribuye en precision bf16, con licencia Apache 2.0 y un total de 8.190.735.360 parametros.

El autor etiqueta explicitamente esta version como "Unverified Experimental v1 Release": el checkpoint no supero las puertas de validacion mecanica (1,075 % frente al umbral del 1,0 %) ni la de divergencia KL en prompts inofensivos (0,1152 frente al umbral de 0,10), y carece de evaluacion conductual emparejada. Un diagnostico posterior (v2) fue retenido tras detectar Qwen3Guard-Gen-4B 32/100 rechazos semanticos residuales. Por tanto, se trata de un artefacto de investigacion, no de un modelo listo para produccion.

La relevancia actual es doble: por un lado, documenta un flujo reproducible de abliteration con trazabilidad de hashes y metadatos de intervencion en `.pipeline/`; por otro, sirve como caso de estudio sobre los limites de las metricas mecanicistas para certificar la eliminacion de rechazos. El autor redirige a la coleccion `dissident-v2` para checkpoints bf16 verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor indica que el comportamiento en contexto largo no ha sido probado) |
| Tipos de cuantizacion | El checkpoint se publica en bf16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con restricciones y atribuciones del modelo base que siguen aplicando) |
| Formato de pesos | safetensors (libreria transformers; compatible con text-generation-inference y endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parametros. Sobre esos pesos se aplica una intervencion de edicion de direcciones (abliteration) mediante la herramienta `dissident`, que modifica tensores concretos para atenuar la direccion asociada a los rechazos. No se trata de un fine-tuning con datos: no hay entrenamiento supervisado, RLHF ni DPO documentados en la model card. Los pesos originales fueron verificados con SHA-256 antes y despues de la exportacion, y se comprobaron bytes, formas y dtypes de los tensores editados tras el guardado.

La validacion incluida es exclusivamente de integridad de serializacion: una recarga en proceso nuevo coincidio con la referencia en memoria sobre tres prompts inofensivos fijos y tres pasos greedy sin cache. Los diagnosticos conductuales son negativos: KL de primer token en 100 prompts inofensivos de 0,115229 (umbral 0,10) y ratio maximo de proyeccion editado/base de 1,075 % (umbral 1,0 %). El autor advierte que la eliminacion de rechazos y la preservacion amplia de capacidades no estan establecidas. Cada archivo safetensors incluye un aviso de modificacion en su cabecera.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Qwen3-8B.
- Razonamiento y generacion de codigo: capacidades del Qwen3-8B original, aunque no verificadas tras la edicion de pesos.
- Soporte de tool calling / function calling: presumiblemente heredado del modelo base, no validado en este checkpoint.
- Modo thinking: el modelo base Qwen3 soporta etiquetas think; no se confirma su funcionamiento tras la intervencion.
- Capacidades multilingues: no disponibles; el autor no documenta evaluacion por idioma.
- Comportamiento de rechazo reducido de forma parcial: el autor confirma que el checkpoint aun puede rechazar peticiones y que una sola conversacion no constituye evidencia suficiente.
- Sin soporte documentado de vision ni audio.

## Casos de uso

- Investigacion sobre abliteration: reproducir y auditar la intervencion usando los metadatos de `.pipeline/` (politica, direccion, seleccion, hashes de datos y codigo, entorno) para estudiar como afecta la edicion de pesos a las representaciones internas.
- Evaluacion de metricas de seguridad: emplear este checkpoint como caso negativo en pipelines que validen clasificadores como Qwen3Guard-Gen-4B, comparando tasas de rechazo semanticas frente a umbrales mecanicistas.
- Pruebas de robustez de guardrails: medir la eficacia de filtros de entrada y salida ante un modelo con la direccion de rechazo atenuada, en entornos aislados y con supervision humana.
- Generacion de texto creativo sin friccion conversacional: en prototipos internos donde los rechazos interrumpen flujos de escritura, aceptando la ausencia de garantias de calidad.
- Baseline academico: comparar la divergencia KL y el ratio de proyeccion de distintas tecnicas de edicion de pesos sobre el mismo modelo base Qwen3-8B.
- Docencia y divulgacion: ilustrar de forma practica los limites de las comprobaciones de integridad de serializacion frente a la validacion conductual real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye diagnosticos mecanicos internos:

| Diagnostico | Resultado | Umbral | Estado |
|---|---|---|---|
| KL de primer token (100 prompts inofensivos) | 0,115229 | 0,10 | No supera |
| Ratio maximo de proyeccion editado/base | 1,075 % | 1,0 % | No supera |
| Rechazos semanticos detectados por Qwen3Guard-Gen-4B (diagnostico v2) | 32/100 | no disponible | Retenido |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Consumer GPU: cabe en RTX 4090 y, con cuantizacion a 8 bits o 4 bits (no publicada oficialmente, pero realizable con herramientas externas), en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama requeririan conversion propia, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de validacion |
|---|---|---|---|---|
| Qwen3-8B-abliterated-bf16-public | 8,19 B | no disponible | Apache 2.0 | Experimental, no supera puertas mecanicas |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en la informacion proporcionada | Apache 2.0 | Release oficial verificado por el publicador |
| Checkpoints de la coleccion dissident-v2 | no disponible | no disponible | Apache 2.0 (presumiblemente) | Verificados segun el autor |
| Otras variantes abliterated de Qwen3-8B de la comunidad | 8,19 B | no disponible | variable | No disponible |

## Limitaciones y advertencias

- Checkpoint no verificado: el propio autor lo etiqueta como experimental v1 y confirma que no supera las puertas de KL ni de ratio de proyeccion.
- Eliminacion de rechazos no demostrada: el modelo puede seguir rechazando peticiones; el diagnostico v2 detecto 32/100 rechazos semanticos.
- Preservacion de capacidades no evaluada: no hay benchmarks de MMLU, HumanEval, GSM8K ni evaluaciones conductuales emparejadas.
- Comportamiento en contexto largo y multi-turno sin probar.
- Riesgo elevado de alucinacion y de degradacion silenciosa de calidad al haberse editado tensores sin validacion posterior.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingue del modelo base.
- Licencia Apache 2.0, pero con atribuciones y restricciones del modelo base que siguen aplicando; revisar los archivos de licencia, aviso y politica incluidos.
- No apto para produccion sin evaluacion propia y supervision humana; el uso previsto es investigacion y experimentacion controlada.
- La edicion de pesos altera la cabecera de cada safetensors con un aviso de modificacion; verificar hashes antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwin-sreedhar/Qwen3-8B-abliterated-bf16-public
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio dissident: https://github.com/ashwinsreedhar28/dissident
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Coleccion dissident-v2 (checkpoints verificados): https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Paquete en PyPI: https://pypi.org/project/dissident/
