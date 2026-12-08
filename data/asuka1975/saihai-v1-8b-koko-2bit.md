# asuka1975/saihai-v1-8b-koko-2bit

## Resumen

saihai-v1-8b-koko-2bit es un modelo de clasificacion binaria de frases en japones desarrollado por asuka1975 como componente del proyecto koko, una herramienta de gestion de decisiones. Su tarea concreta es determinar si una frase en japones proviene de Wikipedia o de una sesion de Claude Code. No es un modelo de proposito general: es un clasificador especializado que actua como subcomponente de un sistema mayor.

El modelo se obtiene mediante fine-tuning de hotchpotch/saihai-v1-8b, un modelo base de 8 mil millones de parametros, seguido de una cuantizacion agresiva a 2 bits en formato GPTQ. A pesar de la designacion "8b" en el nombre, el checkpoint publicado contiene 2.391.027.712 parametros reales segun los safetensors, lo que sugiere que el fine-tuning y la cuantizacion redujeron el modelo o que la nomenclatura hace referencia al modelo base original.

Su relevancia es limitada fuera del ecosistema koko: los pesos emplean un formato propietario del proyecto (GPTQ de 2 bits mas una cabeza de dos filas) que no es compatible con `from_pretrained` de transformers. Solo puede cargarse mediante el comando `setup` de koko y su modulo `kokomodel.py`. La licencia es Apache 2.0 y el unico idioma soportado es el japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de hotchpotch/saihai-v1-8b) con cabeza de clasificacion de 2 filas |
| Parametros totales | 2.391.027.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits GPTQ (formato propietario de koko) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato propio de koko (GPTQ 2-bit + cabeza de 2 filas); no cargable con `from_pretrained` |

## Arquitectura y entrenamiento

El modelo parte de hotchpotch/saihai-v1-8b y se ajusta para una tarea de clasificacion binaria: decidir si una frase en japones procede de Wikipedia o de una sesion de Claude Code. La salida se materializa en una cabeza de dos filas, lo que confirma que la tarea es de clasificacion y no de generacion. Posteriormente se cuantiza a 2 bits mediante GPTQ, lo que reduce drasticamente el espacio de almacenamiento (el repositorio ocupa 7,9 GB).

El dataset de entrenamiento incluye, en el lado de Wikipedia, frases en estilo informal (常体) convertidas a estilo formal (丁寧体) mediante reglas, segun indica la model card. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card advierte que las revisiones `d41b7cc` (koko 0.1.0) y `bd2f2b0` (koko 0.1.1 y 0.1.2) corresponden a versiones anteriores del modelo, previas a la incorporacion de las frases en estilo formal.

## Capacidades

- Clasificacion binaria de frases en japones: distingue entre texto originado en Wikipedia y texto originado en sesiones de Claude Code.
- Deteccion de estilo: el entrenamiento incluye pares de frases informales y su conversion a estilo formal, lo que puede influir en la discriminacion.
- Integracion con el sistema koko como modelo de decision.
- No soporta generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Multilingue: no; solo japones.
- No dispone de modo thinking ni capacidades especiales mas alla de la clasificacion.

## Casos de uso

- Filtrado de procedencia en pipelines de datos: el modelo puede etiquetar frases japonesas como provenientes de Wikipedia o de sesiones de Claude Code, util para auditar la composicion de datasets de entrenamiento o de registros de conversacion.
- Control de calidad en la construccion de corpus: al integrarse en koko, permite separar automaticamente contenido enciclopedico de contenido generado en sesiones de codigo, evitando contaminacion cruzada.
- Deteccion de estilo en textos japoneses: gracias al entrenamiento con pares informal/formal, puede emplearse como senal auxiliar para identificar registros linguisticos en corpus japoneses.
- Moderacion de registros de sesiones: en entornos donde se mezclan salidas de asistentes de codigo con texto de referencia, el clasificador ayuda a etiquetar cada frase segun su origen.
- Investigacion sobre procedencia de texto: sirve como componente en estudios que analizan la huella de herramientas de IA en corpus japoneses, aunque limitado a la distincion Wikipedia/Claude Code.
- Integracion en el flujo de koko: cualquier usuario del proyecto koko que necesite el modelo de decision puede desplegarlo mediante el comando `setup`, que descarga la revision correspondiente a su version.
- Prototipado de clasificadores especializados de bajo coste: el formato de 2 bits reduce el almacenamiento, lo que facilita su inclusion en entornos con recursos limitados dentro del ecosistema koko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2.391.027.712 parametros en 2 bits, el peso de los tensores ronda los 0,6 GB, aunque el repositorio completo ocupa 7,9 GB y el consumo real depende de la implementacion de koko.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con al menos 4 GB de VRAM deberia poder alojar los pesos cuantizados.
- Cabe en GPU consumer: previsiblemente si, dado el tamano cuantizado, aunque no hay confirmacion oficial.
- Opciones de despliegue: exclusivamente mediante koko (`setup` y `kokomodel.py`); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato propietario de los pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asuka1975/saihai-v1-8b-koko-2bit | 2.391.027.712 | no disponible | Clasificacion binaria ja (Wikipedia vs Claude Code) | Apache 2.0 | Solo via koko |
| hotchpotch/saihai-v1-8b (modelo base) | 8B (aproximado) | no disponible | Generacion en japones | no disponible en la informacion | Hugging Face, transformers |
| Clasificadores BERT japoneses genericos | 100M-300M tipicamente | 512 tokens tipicamente | Clasificacion de texto | variable | Hugging Face, transformers |

La comparacion con el modelo base es la mas directa: saihai-v1-8b-koko-2bit es una especializacion del mismo para una unica tarea de clasificacion, con cuantizacion a 2 bits y un formato de pesos no estandar. Frente a clasificadores BERT japoneses, la diferencia principal es el formato propietario y la dependencia del ecosistema koko.

## Limitaciones y advertencias

- Los pesos no se pueden cargar con `from_pretrained` de transformers; requieren el comando `setup` de koko y su modulo `kokomodel.py`.
- El formato de pesos es propietario (GPTQ 2-bit mas cabeza de 2 filas), lo que impide su uso con herramientas estandar de inferencia.
- La tarea es extremadamente estrecha: solo distingue entre Wikipedia y sesiones de Claude Code en japones.
- Solo soporta japones; no hay capacidades multilingues.
- El uso de cuantizacion a 2 bits puede degradar la precision de clasificacion respecto al modelo base, aunque no se publican metricas que lo confirmen.
- Las revisiones `d41b7cc` y `bd2f2b0` corresponden a versiones anteriores del modelo, sin las frases en estilo formal; usar la revision incorrecta con una version de koko puede producir resultados inconsistentes.
- No se documentan sesgos conocidos, pero al entrenarse sobre datos de Wikipedia y sesiones de Claude Code, puede heredar sesgos de ambas fuentes.
- Riesgo de alucinacion: no aplica en sentido estricto al ser un clasificador, pero puede producir falsos positivos o negativos en frases ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero la practicidad del modelo fuera de koko es muy limitada por el formato de pesos.
- No hay informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset, lo que dificulta evaluar su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/asuka1975/saihai-v1-8b-koko-2bit
- Modelo base: https://huggingface.co/hotchpotch/saihai-v1-8b
- Repositorio koko: https://github.com/asuka1975/koko
- NOTICE.md (dentro del repositorio de Hugging Face): https://huggingface.co/asuka1975/saihai-v1-8b-koko-2bit/blob/main/NOTICE.md
- Licencia Apache 2.0 (dentro del repositorio): https://huggingface.co/asuka1975/saihai-v1-8b-koko-2bit/blob/main/LICENSE-Apache-2.0.txt
