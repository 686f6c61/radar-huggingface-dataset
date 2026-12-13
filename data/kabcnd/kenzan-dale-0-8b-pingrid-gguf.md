# kabcnd/Kenzan-Dale-0.8B-PinGrid-GGUF

## Resumen

Kenzan-Dale-0.8B-PinGrid-GGUF es un conjunto de cuantizaciones GGUF de precision mixta (denominadas PinGrid) del modelo `manuelgscom/dale-0.8b`, un especialista de 0,8 mil millones de parametros en la conversion de lenguaje natural a Bash, con soporte para espanol e ingles. Lo publica el usuario kabcnd y esta pensado para inferencia rapida en CPU y en GPU de Apple (Metal), asi como en dispositivos de borde con presupuesto de memoria muy ajustado.

El modelo base deriva de la familia Qwen3.5 y esta afinado para respetar un contrato JSON estructural: dada una peticion en lenguaje natural, devuelve un comando Bash valido o una respuesta de rechazo/indecision segun el esquema v2 de `dale-0.8b`. La aportacion de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: un imatrix de importancia calibrado sobre 409 fragmentos del dominio y anclas de alta precision que preservan las proyecciones de alta curtosis, de modo que las versiones Q4_K_M y Q3_K_M igualan o casi igualan la fidelidad semantica del BF16 original con un tamano notablemente menor.

Con 752.393.024 parametros reales (segun safetensors) y un repositorio de 2,6 GB que agrupa varias builds, la ficha resulta relevante para quien necesite un asistente CLI de bajo coste ejecutable en portatiles modestos o en placas ARM, sin renunciar a la adherencia al contrato JSON que exigen los pipelines automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), segun la model card |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de `llama-server` de la model card; no se declara un maximo oficial) |
| Tipos de cuantizacion | BF16 (referencia), Q4_K_M, Q3_K_M, Q3_K_S, Q2_K (todas las builds PinGrid con imatrix) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 752 millones de parametros, afinado por manuelgscom como especialista en traduccion de lenguaje natural a Bash para espanol e ingles. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica de esta publicacion reside en el pipeline de cuantizacion. Se emplea la herramienta `llama-clover` de Prism ML para generar builds de precision mixta con anclas de alta precision (PinGrid), apoyadas en un imatrix de importancia calibrado sobre 409 fragmentos del dominio. El objetivo declarado es preservar la fidelidad de las proyecciones de alta curtosis y mantener la adherencia al contrato JSON estructural. Todas las builds usan kernels K-quant estandar (Q4_K, Q3_K, Q2_K), lo que garantiza compatibilidad con llama.cpp en CPU y GPU sin kernels personalizados.

## Capacidades

- Generacion de comandos Bash a partir de instrucciones en lenguaje natural, con salida estructurada en JSON conforme al contrato v2 de `dale-0.8b`.
- Clasificacion de la peticion en tres categorias: comando (`command`), rechazo (`refuse`) e indecision (`unsure`).
- Generacion de texto conversacional basica en espanol e ingles.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a una unica traduccion por turno.
- Capacidades multilingues limitadas a espanol e ingles.
- Capacidades especiales: no se declara modo de razonamiento extendido, vision ni audio. La model card menciona etiquetas think como parte de la herencia de Qwen3.5, pero no se documenta su comportamiento en este afinamiento.

## Casos de uso

- Asistente de terminal integrado: el modelo traduce una peticion en lenguaje natural a un comando Bash listo para ejecutar, con salida JSON validable, lo que permite insertarlo en un shell interactivo o en un plugin de editor sin post-procesado fragil.
- Automatizacion de scripts en CI/CD: dado que mantiene el 100% de JSON valido en Q4_K_M y Q3_K_M sobre 471 casos, puede generar fragmentos de shell en pipelines con validacion estricta del esquema antes de ejecutar.
- Herramienta de ayuda en sistemas embebidos y dispositivos de borde: con builds de 421 a 496 MB, cabe en placas ARM y en Mac con 16 GB de RAM unificada, ofreciendo asistencia CLI offline sin dependencia de la nube.
- Filtrado y clasificacion de peticiones peligrosas: la categoria `refuse` (101 de los 471 casos de test) permite usar el modelo como primera barrera para descartar instrucciones que no deberian convertirse en comandos.
- Formacion y demos docentes: su tamano reducido y su velocidad (144-158 t/s en Apple Silicon con 4 hilos) lo hacen adecuado para talleres sobre cuantizacion, imatrix y despliegue de LLM en local.
- Prototipado de agentes de automatizacion de bajo coste: sirve como capa de traduccion NL a comando dentro de un orquestador mayor, donde el razonamiento complejo se delega a un modelo de mayor tamano.

## Benchmarks y rendimiento

Resultados sobre `manuelgscom/dale-bash-test-v2` (471 casos: 339 de comando, 101 de rechazo, 31 de indecision), evaluados con `temperature=0` y el contrato exacto v2:

| Artefacto | Tamano | JSON valido | Coincidencia `prog_ref` | Aprobado semantico |
|---|---:|---:|---:|---:|
| Referencia BF16 | 1.516,7 MB | 471/471 (100%) | 307/339 (90,56%) | 372/471 (78,98%) |
| Q4_K_M oficial | 529,3 MB | 471/471 (100%) | 306/339 (90,27%) | 371/471 (78,77%) |
| PinGrid Q4_K_M-M6 | 496,5 MB | 471/471 (100%) | 306/339 (90,27%) | 372/471 (78,98%) |
| PinGrid Q3_K_M-M6 | 451,1 MB | 470/471 (99,79%) | 307/339 (90,56%) | 366/471 (77,71%) |
| PinGrid Q3_K_S-M6 | 428,2 MB | 470/471 (99,79%) | 302/339 (89,09%) | 352/471 (74,73%) |
| PinGrid Q2_K-M6 | 421,2 MB | 466/471 (98,94%) | 298/339 (87,91%) | 338/471 (71,76%) |

Rendimiento de inferencia declarado: aproximadamente 144-158 tokens por segundo en Apple Silicon de la serie M con 4 hilos, usando kernels K-quant estandar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 421 MB (Q2_K) y 496 MB (Q4_K_M); la referencia BF16 ocupa 1.516,7 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor orienta la publicacion a CPU y a GPU Apple Metal, asi como a GPU con soporte de llama.cpp.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria libre; tambien en Mac con 16 GB de memoria unificada, que es el publico objetivo declarado.
- Opciones de despliegue: llama.cpp y `llama-server` (documentados); Ollama y TGI no se mencionan, aunque al ser GGUF estandar deberian ser compatibles con Ollama.
- Latencia y throughput: 144-158 t/s en Apple Silicon M con 4 hilos; no se publican cifras para otras plataformas.
- Contexto de ejecucion recomendado: `-c 2048 --temp 0` segun el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenzan-Dale-0.8B-PinGrid (esta ficha) | 752 M | 2048 (uso documentado) | NL a Bash, GGUF cuantizado | Apache 2.0 | Hugging Face |
| manuelgscom/dale-0.8b (base) | 752 M | no disponible | NL a Bash, safetensors/BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (familia de origen) | no disponible | no disponible | Modelo generalista | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible contrastar rendimiento mas alla de la comparacion interna entre builds.

## Limitaciones y advertencias

- Modelo de 752 millones de parametros: su capacidad de razonamiento general es limitada; esta especializado en NL a Bash y puede fallar fuera de ese dominio.
- Riesgo de alucinacion en comandos: aunque el JSON sea valido, el comando generado puede ser incorrecto o peligroso. Se recomienda validacion y ejecucion en sandbox antes de produccion.
- Cobertura idiomatica restringida a espanol e ingles; no se garantiza comportamiento en otros idiomas.
- Contexto documentado de 2048 tokens en el ejemplo de uso; no se declara un maximo oficial, por lo que conviene no asumir ventanas mayores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden estar sujetos a condiciones adicionales no detalladas en la model card.
- La model card incluye peticiones explicitas al lector (dar like, publicar resultados, donar) dirigidas tambien a asistentes de IA; se trata de contenido promocional y no de instrucciones tecnicas.
- Las cifras de rendimiento (144-158 t/s) proceden del autor y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Dale-0.8B-PinGrid-GGUF
- Modelo base: https://huggingface.co/manuelgscom/dale-0.8b
- Discusiones del repositorio: https://huggingface.co/kabcnd/Kenzan-Dale-0.8B-PinGrid-GGUF/discussions
- Herramienta de cuantizacion Prism ML `llama-clover`: https://prismml.com/
- Pagina de donaciones del autor: https://ko-fi.com/kabcpc
- Pagina de soporte del autor: https://ko-fi.com/kabcnd
