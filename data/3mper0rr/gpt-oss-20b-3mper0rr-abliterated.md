# 3MPER0RR/gpt-oss-20b-3MPER0RR-abliterated

## Resumen

`3MPER0RR/gpt-oss-20b-3MPER0RR-abliterated` es un modelo de generacion de texto derivado de la familia gpt-oss 20B, publicado por el usuario 3MPER0RR en Hugging Face. Se trata de un ajuste experimental obtenido mediante un proceso de "abliteration" en multiples rondas (segun la model card, "multi-round abliteration") aplicado sobre el modelo intermedio `wangzhang/gpt-oss-20b-abliterated`, que a su vez parte de gpt-oss 20B.

El objetivo de este tipo de modificaciones es reducir los comportamientos de rechazo del modelo original, de modo que responda a un mayor rango de solicitudes ("uncensored" / "abliterated" segun sus etiquetas). Es relevante para investigadores que estudian tecnicas de desalineacion controlada, analisis de seguridad y comportamiento de modelos abiertos, no como sustituto directo de un modelo de produccion.

El repositorio contiene pesos en formato safetensors con un total de 20.914.757.184 parametros (20,91 mil millones) y un tamano de repo de 41,9 GB. La model card no documenta idiomas, contexto, datos de entrenamiento, cuantizaciones ni benchmarks; los datos tecnicos especificos de arquitectura se aportan solo cuando la informacion disponible lo permite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_oss (segun tag de arquitectura en el Hub); detalles internos no disponibles |
| Parametros totales | 20.914.757.184 (20,91 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card solo indica la arquitectura declarada en los tags del Hub (`gpt_oss`) y describe el proceso de derivacion en una linea: "Process: Multi-round abliteration", sobre el modelo base `wangzhang/gpt-oss-20b-abliterated`. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni detalles de las rondas de abliteracion (direcciones de rechazo, capas intervenidas, hiperparametros, evaluaciones intermedias).

Por tanto, no es posible documentar en esta ficha innovaciones tecnicas verificables ni el regimen de entrenamiento mas alla de la etiqueta "experimental" y la descripcion de abliteration en multiples rondas. Cualquier afirmacion adicional deberia verificarse directamente en el repositorio del autor y en el modelo base.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Comportamiento modificado para reducir rechazos en solicitudes que el modelo original declinaria (tag `uncensored`).
- Multi-turno: el tag `multi-round` del repositorio sugiere enfasis en conversaciones de varias rondas, aunque no se detallan mecanismos de memoria ni ventana de contexto.
- No se documentan capacidades de codigo, matematicas, razonamiento estructurado, tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre abliteration: replicar y medir el efecto de multiples rondas de abliteration frente al modelo base `wangzhang/gpt-oss-20b-abliterated`, comparando tasas de rechazo, calidad y coherencia en un banco de prompts controlado.
- Analisis de seguridad de modelos abiertos: usar el modelo como sujeto de pruebas para estudiar como se degradan las salvaguardas tras intervenciones de peso y que tipo de contenido rechazado se vuelve accesible.
- Red-teaming academico: generar conversaciones multi-turno (tag `multi-round`) para estudiar estrategias de evasion de rechazos y documentar patrones que informen a equipos de alineacion.
- Evaluacion de riesgos en pipelines propios: ejecutar el modelo en un entorno aislado para comparar su comportamiento con un modelo alineado y decidir si su uso queda restringido a investigacion.
- Experimentos de destilacion o regularizacion: emplear las respuestas "uncensored" como senal de contraste al entrenar modelos con filtros menos restrictivos pero controlados.
- Docencia sobre etica y seguridad de IA: ilustrar en practicas de laboratorio el efecto tangible de manipular pesos en un modelo de ~21 B parametros, con datos cuantificables (descargas, tamaño de repo, diff con el base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros completos: 20,91 B parametros en 41,9 GB de repo (safetensors). La inferencia en precision de 16 bits requiere aproximadamente 42 GB de VRAM solo para pesos, mas cache KV y overhead.
- Cuantizado en 8 bits: alrededor de 21-23 GB de VRAM.
- Cuantizado en 4 bits: alrededor de 11-13 GB de VRAM, si bien la informacion disponible no especifica que cuantizaciones GGUF/AWQ publicadas existan en este repositorio.
- GPU recomendadas: A100 80 GB o H100 80 GB para pesos completos en fp16/bf16; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; configuraciones de 2x RTX 4090 (24 GB cada una) o 1x RTX 4090 con cuantizacion 4 bits como minimo practico.
- Consumer GPU: cabe en RTX 4090 / RTX 3090 con cuantizacion 4 bits; en GPUs de 8-12 GB solo con cuantizaciones agresivas (Q4/Q5) y ventanas de contexto reducidas, sujetas a disponibilidad de GGUF.
- Opciones de despliegue: cualquier runtime que cargue safetensors y arquitectura `gpt_oss` (transformers, vLLM, TGI) si el soporte de arquitectura esta implementado; llama.cpp/Ollama requieren conversion a GGUF no documentada en la informacion disponible.
- Latencia y throughput: no disponibles; el repo no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modificacion | Enlaces |
|---|---|---|---|---|---|
| 3MPER0RR/gpt-oss-20b-3MPER0RR-abliterated | 20,91 B | no disponible | Apache 2.0 | Abliteration multi-ronda | Hugging Face |
| wangzhang/gpt-oss-20b-abliterated | no disponible | no disponible | no disponible | Abliteration (modelo base) | Hugging Face |
| gpt-oss 20B (modelo de origen) | 20 B (segun el nombre) | no disponible en la fuente | no disponible en la fuente | Original | Referenciado como base |

Los datos de rendimiento y contexto de las alternativas no estan disponibles en la informacion proporcionada; la comparacion se limita a parametros, licencia y relacion de derivacion.

## Limitaciones y advertencias

- Modelo experimental con 0 likes y 86 descargas en el momento de la consulta: no se ha documentado validacion por parte de terceros ni evaluaciones de calidad.
- La abliteration elimina rechazos pero no garantiza que el modelo mejore en tareas; es habitual perdida de coherencia, degradacion en tareas de instruccion y aumento de contenido danino o inapropiado.
- Riesgo elevado de alucinacion: al desconectarse mecanismos de cautela, el modelo puede afirmar con seguridad contenido incorrecto o inseguro.
- Idiomas, contexto y capacidades reales no documentados; no usar en produccion sin evaluacion previa.
- Licencia Apache 2.0 permitida para uso comercial segun la licencia, pero el autor sugiere caracter de investigacion en la model card ("Research and experimentation", badge "Disclaimer - Research Notice").
- No hay datos de sesgos; siendo un derivado, hereda los del modelo base sin documentacion especifica.
- No dispone de benchmarks publicados que avalen su desempeño frente a alternativas alineadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/gpt-oss-20b-3MPER0RR-abliterated
- Aviso de investigacion del autor: https://huggingface.co/3MPER0RR/gpt-oss-20b-3MPER0RR-abliterated/blob/main/Disclaimer.md
- Modelo base (`wangzhang/gpt-oss-20b-abliterated`): https://huggingface.co/wangzhang/gpt-oss-20b-abliterated (referenciado en los metadatos del Hub)
- Perfil del autor: https://huggingface.co/3MPER0RR
