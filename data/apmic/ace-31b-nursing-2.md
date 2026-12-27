# APMIC/ACE-31B-nursing

## Resumen

APMIC/ACE-31B-nursing es un modelo multimodal de tipo image-text-to-text orientado al ambito de la enfermeria y la atencion sanitaria, publicado por APMIC con identificador de arquitectura gemma4 y etiquetado para el contexto de Taiwan (idioma chino). El modelo acepta imagenes y texto como entrada y genera respuestas conversacionales, lo que lo situa en la categoria de asistentes sanitarios multimodales para consulta y documentacion clinica.

El repositorio tiene un tamano de 62,6 GB, coherente con un modelo de gran tamano en precision de pesos alta, si bien el recuento de parametros no esta verificado y el identificador del modelo (31B) no debe interpretarse como tamano exacto de pesos ni como estimacion de VRAM. Se distribuye en formato safetensors bajo la libreria transformers, con licencia Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

Su relevancia radica en que los modelos especializados en dominios sanitarios con capacidades de vision son escasos en acceso abierto, y este propone una variante conversacional en chino enfocada a enfermeria. No obstante, la informacion publica disponible es escasa: no consta ficha tecnica de arquitectura, datos de entrenamiento ni resultados de benchmarks, lo que limita una evaluacion profunda y obliga a marcar numerosos parametros como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer multimodal, image-text-to-text; detalles internos no disponibles) |
| Parametros totales | no disponible (recuento sin verificar; el identificador incluye "31B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 62,6 GB |
| Tipo de acceso | restringido (gated), requiere aceptar condiciones |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es gemma4 con pipeline image-text-to-text, lo que implica un modelo multimodal capaz de procesar imagenes junto con instrucciones textuales y producir respuestas en lenguaje natural. Al tratarse de la familia Gemma, se asume una base de transformer con un codificador o proyeccion de vision integrada, pero la informacion proporcionada no detalla la configuracion exacta del codificador visual, el numero de capas, la dimension del modelo ni el mecanismo de fusion multimodal.

No hay datos disponibles sobre el proceso de entrenamiento: no se indica el numero de tokens empleados, la composicion del dataset, si hubo ajuste fino supervisado, RLHF, DPO u otra tecnica de alineacion, ni si se aplico decodificacion especulativa o tecnicas de atencion optimizada. La especializacion en enfermeria (tags nursing y medical) sugiere un ajuste fino orientado al dominio sanitario, pero su metodologia no esta documentada en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en chino (zh).
- Comprension de imagenes combinada con texto (entrada image-text-to-text), aplicable a documentos o imagenes de ambito clinico.
- Orientacion al dominio de enfermeria y salud (etiquetas nursing y medical).
- Conversacion multi-turno (etiqueta conversational).
- Contexto regional de Taiwan (etiqueta taiwan).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Asistencia en documentacion de enfermeria: el modelo puede recibir imagenes de formularios o graficas y texto para ayudar a estructurar notas y resumenes de cuidados, aprovechando su entrenamiento en el ambito de enfermeria.
- Interpretacion de material clinico visual: apoyo a la lectura de imagenes y documentos sanitarios en chino para extraer informacion relevante al personal de enfermeria.
- Chat conversacional de apoyo a profesionales: respuestas en chino a consultas de procedimiento o terminologia sanitaria, en formato de conversacion multi-turno.
- Formacion y simulacion de personal: generacion de escenarios conversacionales para practicar comunicacion con pacientes en chino.
- Trazabilidad regional taiwanesa: uso en entornos sanitarios de Taiwan donde se requiere terminologia y contexto local en chino.
- Prototipos de asistentes sanitarios: base para integrar en pipelines de transformers que combinen captura de imagen y consulta textual dentro de un flujo de atencion al paciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (62,6 GB) da una cota superior orientativa de memoria necesaria para cargar todos los pesos en precision de publicacion, pero no se especifica el tamano real de parametros ni los formatos cuantizados.
- GPU recomendadas: no disponible. Por el volumen de pesos, el despliegue en GPU de gama alta (A100, H100) es la opcion razonable si se carga en precision completa, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no disponible; la informacion no permite afirmarlo.
- Opciones de despliegue: transformers (unico framework declarado). vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.
- Nota operativa: al ser un repositorio restringido (gated), es necesario aceptar las condiciones en Hugging Face y autenticarse con un token antes de descargar.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este modelo, y la informacion proporcionada no incluye modelos comparables de la misma categoria (multimodales en chino especializados en sanidad). Por tanto, la comparativa se limita a los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Acceso | Benchmarks |
|---|---|---|---|---|---|
| APMIC/ACE-31B-nursing | no disponible (etiqueta 31B) | no disponible | Apache 2.0 | gated | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre evaluacion de sesgos; al estar especializado en chino taiwanes, su cobertura linguistica fuera de ese ambito es limitada.
- Alucinacion: como modelo generativo aplicado a dominio sanitario, existe riesgo de respuestas incorrectas con apariencia plausible; no hay datos de evaluacion de fiabilidad clinica.
- Ambito: el dominio restringido a enfermeria y salud no sustituye el criterio clinico profesional; no debe usarse como fuente unica en decisiones de atencion al paciente.
- Idioma: solo se declara chino; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso gated impone condiciones adicionales de aceptacion en Hugging Face que conviene revisar antes de produccion.
- Adopcion: 0 descargas y 0 likes en el momento de la consulta; madurez de uso practico no demostrada.
- Documentacion: no se publican especificaciones de arquitectura, entrenamiento ni benchmarks, lo que dificulta la validacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/APMIC/ACE-31B-nursing
