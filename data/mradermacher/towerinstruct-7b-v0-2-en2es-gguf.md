# mradermacher/TowerInstruct-7B-v0.2-EN2ES-GGUF

## Resumen

TowerInstruct-7B-v0.2-EN2ES-GGUF es una cuantizacion en formato GGUF del modelo Iker/TowerInstruct-7B-v0.2-EN2ES, un ajuste fino especializado en traduccion ingles-castellano derivado de la familia Tower de Unbabel. El modelo original parte de una base Mistral de 7B parametros (6.738.472.960 parametros reales) y ha sido entrenado especificamente para tareas de traduccion bidireccional EN-ES usando el dataset InstructTranslation-EN-ES. Esta version GGUF, publicada por mradermacher el 28 de diciembre de 2024, permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de la traduccion automatica de alta calidad entre ingles y castellano en entornos donde no se dispone de GPUs de datacenter. Al estar cuantizado en multiples precisiones (desde Q2_K hasta f16), ofrece un abanico de opciones que van desde los 2,6 GB hasta los 13,6 GB, permitiendo desplegarlo en desde portatiles modestos hasta estaciones de trabajo. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La relevancia actual radica en la combinacion de un modelo especializado en traduccion (la familia Tower es conocida por su rendimiento en tareas de traduccion multilingue) con el ecosistema GGUF, que democratiza el acceso a inferencia local eficiente. El modelo soporta conversacion multi-turno y esta etiquetado como pipeline de traduccion, lo que lo hace adecuado tanto para traduccion directa como para asistentes conversacionales bilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral 7B) |
| Parametros totales | 6.738.472.960 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Mistral 7B soporta 32k tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de TowerInstruct-7B-v0.2, que a su vez deriva de la arquitectura Mistral 7B: un transformer decoder-only con atencion por ventanas deslizantes (sliding window attention), 32 capas y aproximadamente 6.700 millones de parametros. La especializacion EN2ES se realizo mediante ajuste fino supervisado sobre el dataset Iker/InstructTranslation-EN-ES, orientado a instrucciones de traduccion entre ingles y castellano. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta especializacion concreta.

La innovacion principal de esta publicacion no reside en el modelo en si, sino en la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas derivadas. Se ofrecen cuantizaciones estaticas (no imatrix; las versiones ponderadas estan en el repositorio i1-GGUF del mismo autor). Las cuantizaciones Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor, mientras que Q6_K se etiqueta como "very good quality" y Q8_0 como "fast, best quality". La cuantizacion f16 se considera "overkill" para la mayoria de usos.

## Capacidades

- Traduccion ingles-castellano y castellano-ingles: capacidad principal del modelo, entrenado especificamente para instrucciones de traduccion en ambos sentidos.
- Generacion de texto conversacional: el modelo mantiene el formato instruct de la familia Tower, permitiendo dialogos multi-turno.
- Seguimiento de instrucciones: heredado del ajuste instructivo de TowerInstruct, admite peticiones en lenguaje natural con formato de chat.
- Traduccion con contexto: al ser un modelo generativo, puede aprovechar contexto previo para mantener coherencia terminologica en documentos largos.
- Soporte bilingue: etiquetado oficialmente para en y es, con capacidad de operar en ambos idiomas.
- No se ha confirmado en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales, READMEs y guias de ingles a castellano manteniendo terminologia consistente gracias a su especializacion y a la posibilidad de proporcionar glosarios en el prompt de sistema.
- Localizacion de interfaces y textos de producto: adecuado para traducir cadenas de UI y textos de marketing en lotes, ejecutandose localmente con llama.cpp sin enviar datos a servicios en la nube.
- Atencion al cliente bilingue: puede gestionar conversaciones multi-turno en ingles y castellano, traduciendo mensajes de usuario y generando respuestas en el idioma del cliente.
- Traduccion de correos y comunicaciones internas: despliegue en estacion de trabajo con una cuantizacion Q4_K_M (4,2 GB) para traducir correspondencia de forma privada y sin coste por token.
- Preprocesamiento de datasets multilingues: util para investigadores que necesitan generar corpus paralelos EN-ES o normalizar textos antes de entrenar otros modelos.
- Traduccion en entornos con recursos limitados: al caber en GPUs de consumo (incluso en 6-8 GB de VRAM con cuantizaciones bajas), permite desplegar traduccion en portatiles, Raspberry Pi con suficiente RAM o entornos edge.
- Asistente de escritura bilingue: integrado en editores o herramientas de productividad para sugerir traducciones y reformulaciones en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye metricas de BLEU, COMET, MMLU ni otras evaluaciones, y la informacion proporcionada no detalla resultados del modelo base Iker/TowerInstruct-7B-v0.2-EN2ES.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluye overhead de contexto):
  - Q2_K (2,6 GB): ~3,5-4 GB de VRAM.
  - Q3_K_M (3,4 GB): ~4,5-5 GB de VRAM.
  - Q4_K_M (4,2 GB): ~5,5-6 GB de VRAM.
  - Q5_K_M (4,9 GB): ~6,5-7 GB de VRAM.
  - Q6_K (5,6 GB): ~7-8 GB de VRAM.
  - Q8_0 (7,3 GB): ~9-10 GB de VRAM.
  - f16 (13,6 GB): ~15-16 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB (con Q3/Q4) hasta una RTX 4090 (con Q8 o f16). Tambien puede ejecutarse en CPU con llama.cpp si se dispone de RAM suficiente (8-16 GB).
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), LM Studio, text-generation-webui, koboldcpp. No es compatible directamente con vLLM o TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y la cuantizacion. Como referencia orientativa para un 7B en Q4_K_M sobre RTX 4090, cabria esperar decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| TowerInstruct-7B-v0.2-EN2ES-GGUF (este) | 6,74B | no disponible | en, es | Apache 2.0 | GGUF | Especializado en traduccion EN-ES, cuantizado |
| Iker/TowerInstruct-7B-v0.2-EN2ES | 6,74B | no disponible | en, es | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| Unbabel/TowerInstruct-7B-v0.2 | ~7B | no disponible | multilingue | Apache 2.0 | safetensors | Modelo general de traduccion de Unbabel, base de la familia |
| Mistral-7B-Instruct-v0.2 | 7,24B | 32k | en (principalmente) | Apache 2.0 | safetensors, GGUF | Modelo generalista, no especializado en traduccion |

La comparativa se limita a la informacion disponible; no se dispone de datos de rendimiento comparativo (BLEU/COMET) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para traduccion EN-ES; su rendimiento en otras tareas generativas o en otros pares de idiomas puede ser inferior al de modelos generalistas.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido, omitir fragmentos o alterar el significado en traducciones de textos largos o ambiguos.
- Sesgos: no se documentan en la informacion disponible los sesgos del dataset InstructTranslation-EN-ES; cabe esperar sesgos presentes en los datos de entrenamiento originales y en la base Mistral.
- Contexto: no se confirma la longitud de contexto soportada en esta especializacion; traducciones de documentos muy largos pueden requerir fragmentacion.
- Cobertura limitada de idiomas: solo en y es; no es adecuado para traduccion multilingue mas alla de ese par.
- Cuantizaciones bajas: Q2_K y Q3_K_S pueden degradar notablemente la calidad de traduccion; se recomienda Q4_K_M o superior para uso en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Tower y de Mistral 7B, asi como las del dataset de ajuste fino.
- Formato GGUF: no es directamente compatible con pipelines que esperan safetensors (vLLM, TGI); requiere llama.cpp o conversion.
- Popularidad baja: 65 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria del comportamiento del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TowerInstruct-7B-v0.2-EN2ES-GGUF
- Modelo base: https://huggingface.co/Iker/TowerInstruct-7B-v0.2-EN2ES
- Cuantizaciones imatrix del mismo autor: https://huggingface.co/mradermacher/TowerInstruct-7B-v0.2-EN2ES-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#TowerInstruct-7B-v0.2-EN2ES-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/Iker/InstructTranslation-EN-ES
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
