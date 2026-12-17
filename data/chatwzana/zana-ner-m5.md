# chatwzana/zana-ner-m5

## Resumen

zana-ner-m5 es un modelo de reconocimiento de entidades nombradas (NER) especializado en datos personales (PII), desarrollado por el usuario chatwzana. Se trata de un fine-tune del modelo urchade/gliner_multi_pii-v1, orientado a detectar nombres de personas, empresas, direcciones y otros valores privados en textos en albanes, macedonio e ingles. Su proposito principal es actuar como una barrera de privacidad local: identificar informacion sensible en el equipo del usuario antes de que cualquier contenido se envie a un servicio de IA en la nube.

El modelo emplea la arquitectura GLiNER (Generalist and Lightweight Named Entity Recognition), un enfoque que permite reconocer entidades de forma zero-shot mediante etiquetas definidas en tiempo de inferencia, sin necesidad de reentrenar el modelo para cada tipo de entidad. Con aproximadamente 289 millones de parametros y un peso de 1,2 GB en formato safetensors, esta disenado para ejecutarse en local en un PC convencional, priorizando la privacidad sobre el rendimiento en la nube. Su relevancia radica en cubrir el hueco de deteccion de PII en albanes y macedonio, dos idiomas con poca representacion en herramientas de privacidad y anonimizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER generalista basado en transformer) |
| Parametros totales | 288.949.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | albanes (sq), macedonio (mk), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLiNER del modelo base urchade/gliner_multi_pii-v1, un enfoque de reconocimiento de entidades que codifica las etiquetas de entidad como embeddings y las compara con las representaciones del texto, permitiendo detectar tipos de entidad definidos dinamicamente en inferencia. El checkpoint se distribuye en un unico archivo `model.safetensors` sin uso de pickle.

El entrenamiento se realizo exclusivamente con datos sinteticos (nombres y empresas inventadas), sin datos reales de clientes, lo que reduce el riesgo de fuga de informacion sensible durante el proceso de entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas para deteccion de PII: personas, empresas, direcciones y otros valores privados.
- Soporte multilingue en albanes, macedonio e ingles.
- Deteccion zero-shot de tipos de entidad definidos mediante etiquetas en tiempo de inferencia (propiedad de la arquitectura GLiNER).
- Ejecucion local en el equipo del usuario, sin requerir conexion a la nube.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Filtrado de PII antes de enviar prompts a la nube: el modelo inspecciona el texto localmente y detecta nombres, empresas y direcciones antes de que el contenido salga del equipo del usuario, evitando fugas de informacion sensible.
- Anonimizacion de documentos en albanes y macedonio: permite localizar entidades privadas en contratos, correos o formularios para sustituirlas por marcadores genericos antes de su procesamiento o almacenamiento.
- Cumplimiento normativo de privacidad: integrado en pipelines de tratamiento de datos para identificar informacion personal antes de exportar o compartir conjuntos de datos con terceros.
- Preprocesado de datos para entrenamiento: deteccion y eliminacion de PII en corpus destinados a entrenar modelos, reduciendo el riesgo de memorizacion de datos personales.
- Redaccion de registros y logs: inspeccion local de trazas y registros de aplicaciones para ocultar nombres de clientes y direcciones antes de su envio a sistemas de monitorizacion.
- Asistentes de escritorio con barrera de privacidad: integracion en clientes de escritorio que validan el texto del usuario antes de invocar API de IA externas, actuando como capa de proteccion local.
- Enmascarado en correo electronico: deteccion de firmas, remitentes y direcciones en mensajes en albanes o macedonio antes de reenviarlos a servicios de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 288,9 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 1,2 GB de pesos, por lo que la inferencia en fp32 requiere del orden de 1,5-2 GB de VRAM contando activaciones.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, dado su tamano de 1,2 GB en safetensors.
- Opciones de despliegue: la libreria indicada es `gliner`; no se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zana-ner-m5 | 288,9 M | no disponible | sq, mk, en | Apache-2.0 | Hugging Face (chatwzana/zana-ner-m5) |
| urchade/gliner_multi_pii-v1 (modelo base) | no disponible | no disponible | multilingue | Apache-2.0 | Hugging Face |
| GLiNER generalista (familia) | variable | no disponible | multilingue | Apache-2.0 | Hugging Face |

El modelo base urchade/gliner_multi_pii-v1 es la referencia directa; zana-ner-m5 es un fine-tune del mismo orientado a albanes y macedonio con datos sinteticos. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento sobre nombres, empresas y direcciones reales en albanes y macedonio puede degradarse respecto a datos reales, y no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de falsos positivos y falsos negativos en la deteccion de PII: al ser un modelo NER, puede pasar por alto entidades privadas o marcar como sensibles fragmentos que no lo son, por lo que no debe usarse como unica barrera de privacidad en entornos criticos.
- Cobertura idiomatica limitada a albanes, macedonio e ingles; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no disponible: textos muy largos pueden requerir fragmentacion, con el consiguiente riesgo de perder entidades en los limites de los fragmentos.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo base y el fine-tune comparten dicha licencia; conviene revisar las obligaciones de atribucion.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: no existe validacion comunitaria ni evidencia publica de uso en produccion.
- No se dispone de informacion sobre sesgos especificos, calibracion ni comportamiento en dominios especializados (legal, sanitario, financiero).

## Enlaces

- Hugging Face: https://huggingface.co/chatwzana/zana-ner-m5
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
