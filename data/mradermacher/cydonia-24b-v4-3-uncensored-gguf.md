# mradermacher/Cydonia-24B-v4.3-uncensored-GGUF

## Resumen

Cydonia-24B-v4.3-uncensored-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base spellbreak/Cydonia-24B-v4.3-uncensored, publicada por el usuario mradermacher. El modelo original cuenta con 23.572.403.200 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos densos de aproximadamente 24 mil millones de parametros. La version GGUF esta pensada para su ejecucion en entornos con llama.cpp y derivados, sin necesidad de GPU de gran memoria.

El autor del paquete GGUF es mradermacher, conocido por convertir modelos populares a formatos cuantizados listos para consumo local. El modelo base pertenece al usuario spellbreak y lleva la etiqueta "uncensored", lo que sugiere que ha sido ajustado o destilado para reducir rechazos en conversaciones, aunque no se proporcionan detalles tecnicos sobre ese proceso en la informacion disponible. La ficha no incluye pipeline, licencia ni idiomas explicitos.

Es relevante ahora porque permite desplegar un modelo de 24B en hardware de consumo mediante cuantizaciones como Q4_K_M o Q5_K_M, manteniendo un tamano de repositorio de 47,5 GB en total para todas las variantes. El uso principal es conversacional, segun las etiquetas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no disponible el detalle exacto en la model card) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de los metadatos del Hub, que indican un total de 23.572.403.200 parametros. No se especifica si se trata de un transformer estandar con atencion completa, si emplea atencion lineal, GQA, decodificacion especulativa u otras tecnicas. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste con datos sinteticos.

La model card del paquete GGUF unicamente documenta el proceso de cuantizacion: version de cuantizacion 2, salida con cuantizacion de tensores y tipo de conversion "hf". No hay informacion sobre el entrenamiento del modelo base ni sobre el metodo empleado para el ajuste "uncensored". Cualquier afirmacion sobre innovaciones tecnicas o procedimientos de alineacion seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del Hub.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Ejecucion local mediante formatos GGUF en llama.cpp y stack compatible.
- Capacidad de razonamiento, codigo o matematicas: no documentada explicitamente en la informacion disponible.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidades especiales como modo thinking, vision o audio: no documentadas.
- Ajuste orientado a reducir rechazos por la etiqueta "uncensored": el comportamiento exacto no esta detallado en la model card.

## Casos de uso

- Chat local en estaciones de trabajo: el modelo puede ejecutarse en equipos con GPU de consumo mediante cuantizaciones Q4_K_M o Q5_K_M, ofreciendo conversaciones generales sin depender de la nube. Su tamano de 24B denso permite una calidad superior a modelos de 7B u 8B en tareas de lenguaje general.
- Prototipado de asistentes conversacionales: util para desarrolladores que quieren probar flujos multi-turno en local antes de decidir si invertir en infraestructura. La compatibilidad con endpoints del Hub facilita la integracion con clientes tipo OpenAI.
- Investigacion sobre comportamiento de modelos con ajuste "uncensored": el modelo base lleva esa etiqueta, por lo que puede emplearse para estudiar diferencias en tasas de rechazo y alineacion frente a modelos convencionales. Conviene revisar la licencia antes de publicar resultados derivados.
- Despliegue en entornos con recursos limitados de red: al ser un artefacto descargable y ejecutable localmente con llama.cpp, encaja en escenarios de borde o laboratorios sin acceso externo a APIs.
- Generacion de texto para tareas de redaccion general: sin datos de benchmarks no se puede garantizar su rendimiento en tareas especificas, pero el tamano 24B sugiere capacidad suficiente para redaccion, resumenes y reescritura en ingles (idioma no confirmado en los metadatos).
- Integracion en pipelines de inferencia con servidores compatibles GGUF: herramientas como llama.cpp server, Ollama (si acepta el nombre del modelo importado) o vLLM con soporte GGUF pueden servir el modelo para aplicaciones internas.
- Comparacion de cuantizaciones: el repositorio incluye un rango amplio, desde Q2_K hasta x-f16, lo que permite evaluar el compromiso entre calidad y huella de memoria en distintos despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Para 23,5 mil millones de parametros en Q4_K_M se suele requerir alrededor de 13-15 GB de VRAM o memoria unificada, aunque no se proporcionan medidas oficiales en la informacion disponible. Q8_0 y x-f16 requieren del orden de 25-48 GB.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabria esperar ejecucion en una RTX 3090 o RTX 4090 con cuantizaciones Q4 y Q5, y en A100/H100 con cuantizaciones altas o precision completa.
- Cabe en GPU de consumo: probablemente si con Q4_K_M, Q4_K_S o Q3_K_M en tarjetas de 16 GB o superiores, y con Q2_K en tarjetas de 8-12 GB, sujeto a verificar en pruebas reales.
- Opciones de despliegue: llama.cpp, servidores compatibles GGUF, Ollama (importando el GGUF) y herramientas que acepten ese formato. vLLM con soporte GGUF no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles. No se publican medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de detalles del modelo base que permitan comparar con alternativas de forma fiable. Se indica "no disponible" para la comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cydonia-24B-v4.3-uncensored-GGUF | 23.572.403.200 | no disponible | no disponible | GGUF en Hugging Face (mradermacher) |
| Alternativas de ~24B denso | no disponible en esta informacion | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Falta de informacion sobre licencia: no se especifica si el modelo permite uso comercial, por lo que se debe consultar el modelo base spellbreak/Cydonia-24B-v4.3-uncensored antes de cualquier despliegue productivo.
- Sesgos conocidos: no documentados. Al ser un modelo con ajuste "uncensored", es previsible una menor tasa de rechazo ante peticiones sensibles, lo que incrementa el riesgo de generar contenido inapropiado o inexacto.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad. Todo modelo generativo de este tamano puede inventar hechos, citas o codigo.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la model card. No se debe asumir soporte multilingue sin verificar.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar la calidad de forma notable; se recomienda Q4_K_M o superior para uso serio.
- Ausencia de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede avalar su calidad en tareas concretas.
- Repositorio sin descargas ni likes en el momento de la consulta: el modelo es reciente y poco validado por la comunidad.
- Etiquetas de razonamiento: la model card no menciona etiquetas think, por lo que no se confirma un modo de razonamiento explicito.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Cydonia-24B-v4.3-uncensored-GGUF
- Modelo base: https://huggingface.co/spellbreak/Cydonia-24B-v4.3-uncensored
