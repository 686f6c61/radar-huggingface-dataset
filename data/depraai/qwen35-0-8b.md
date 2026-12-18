# DepraAI/qwen35-0.8b

## Resumen

DepraAI/qwen35-0.8b es un espejo (mirror) del modelo Qwen3.5 0.8B, publicado en el Hub de Hugging Face por el usuario DepraAI con el objetivo de que la aplicacion BekAI pueda descargarlo desde un repositorio propio. No se trata de un modelo entrenado por DepraAI: la model card indica explicitamente que los archivos son una copia exacta del original alojado en unsloth/Qwen3.5-0.8B-GGUF, con los mismos valores SHA256 y sin modificaciones.

El repositorio contiene un unico archivo de pesos en formato GGUF, concretamente la cuantizacion Q4_K_M (532.517.120 bytes, aproximadamente 0,5 GB), generada con tecnicas de cuantizacion con matriz de importancia (imatrix). Los metadatos del Hub indican 752.393.024 parametros totales, lo que encaja con un modelo de aproximadamente 0,8B de parametros en un transformer denso. La licencia declarada es Apache 2.0, heredada del modelo original.

Su relevancia es limitada desde el punto de vista tecnico: no aporta innovaciones propias ni datos nuevos, pero resulta util como referencia para quienes necesiten localizar una copia verificable del Qwen3.5 0.8B en GGUF Q4_K_M y comprobar su integridad mediante hash. Para evaluaciones serias conviene acudir a la fuente original (unsloth y el repositorio oficial de Qwen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer denso segun el nombre y el recuento de parametros) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, generada con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni el proceso de alineacion (RLHF, DPO u otros) en la informacion proporcionada. La model card del espejo no incluye detalles tecnicos mas alla de la tabla de verificacion SHA256 y la declaracion de licencia.

Lo unico verificable es que el archivo `Qwen3.5-0.8B-Q4_K_M.gguf` procede de `unsloth/Qwen3.5-0.8B-GGUF` en el commit `6ab461498e2023f6e3c1baea90a8f0fe38ab64d0`, con SHA256 `bd258782e35f7f458f8aced1adc053e6e92e89bc735ba3be89d38a06121dc517` y un tamano de 532.517.120 bytes. La cuantizacion Q4_K_M con imatrix es una tecnica habitual para reducir el peso de modelos pequenos manteniendo una calidad razonable en inferencia local.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- No se documenta soporte multilingue ni modo de razonamiento extendido (etiquetas think) en la model card del espejo.
- No se dispone de informacion sobre capacidades de function calling.

## Casos de uso

- Inferencia local en equipos con recursos limitados: al tratarse de un GGUF Q4_K_M de unos 0,5 GB, el modelo puede ejecutarse en CPU o en GPU de gama baja mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos y pruebas de concepto en portatiles.
- Integracion en aplicaciones de escritorio o moviles: el formato GGUF y el tamano reducido facilitan su empaquetado dentro de aplicaciones cliente, como demuestra el propio caso de BekAI, que lo utiliza como dependencia descargable.
- Verificacion de integridad de modelos: el repositorio incluye la tabla de hashes SHA256, por lo que puede emplearse como fuente de comprobacion para pipelines que necesiten validar que un archivo GGUF no ha sido alterado.
- Chat conversacional basico: el tag `conversational` sugiere que el modelo esta pensado para dialogos de un solo turno o multi-turno sencillos, aunque no se especifica la ventana de contexto disponible.
- Servido mediante endpoints compatibles: el tag `endpoints_compatible` permite desplegarlo en infraestructuras de inferencia que acepten modelos GGUF, util para pruebas de integracion en entornos de desarrollo.
- Base para experimentos de cuantizacion: al estar disponible el Q4_K_M con imatrix, puede servir como referencia para comparar la perdida de calidad frente a otras cuantizaciones del mismo modelo original.
- Evaluacion rapida de modelos pequenos: util para investigadores que quieran comparar rapidamente el comportamiento de un modelo de ~0,8B en tareas de generacion de texto sin necesidad de descargar el modelo completo en precision alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-1 GB para el archivo GGUF Q4_K_M, mas el overhead de la ventana de contexto (variable segun el contexto configurado).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para el modelo en Q4_K_M.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4060, etc.) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints de Hugging Face. No se menciona soporte explicito de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/qwen35-0.8b (este) | 752.393.024 | no disponible | GGUF Q4_K_M | Apache 2.0 | Hub de Hugging Face (espejo) |
| unsloth/Qwen3.5-0.8B-GGUF (origen) | no disponible en la informacion | no disponible | GGUF | Apache 2.0 | Hub de Hugging Face |
| Modelo oficial Qwen3.5 0.8B | no disponible en la informacion | no disponible | no disponible | Apache 2.0 (segun el espejo) | no disponible en la informacion |

La comparativa se limita a la relacion espejo-origen, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: el propietario del repositorio no es el desarrollador original del modelo, por lo que cualquier actualizacion, correccion o cambio de licencia debe consultarse en la fuente original (unsloth/Qwen3.5-0.8B-GGUF y el repositorio oficial de Qwen).
- La model card esta redactada en turco y no incluye informacion tecnica sobre arquitectura, contexto, idiomas o entrenamiento.
- El repositorio no tiene descargas ni likes, lo que reduce la trazabilidad y el soporte comunitario.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible; al ser un modelo de ~0,8B, es previsible una capacidad limitada en tareas complejas, pero no hay datos que lo confirmen.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos en el repositorio original.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con conversaciones largas sin pruebas previas.
- El tag `mirror` y la declaracion de que los archivos no han sido modificados implican que cualquier problema de calidad del modelo original se hereda sin cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/qwen35-0.8b
- Origen del archivo GGUF: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Archivo concreto en el origen: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF/blob/6ab461498e2023f6e3c1baea90a8f0fe38ab64d0/Qwen3.5-0.8B-Q4_K_M.gguf
