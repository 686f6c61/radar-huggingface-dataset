# mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF

## Resumen

Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16. Se trata de un modelo de aproximadamente 23.572 millones de parametros (23,57 B) etiquetado como "merge", lo que indica que el modelo original se construyo combinando pesos de otros modelos mediante mergekit. El sufijo "Abliterated" sugiere que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) sobre el modelo fusionado.

El repositorio no contiene un modelo entrenado desde cero, sino una coleccion de ficheros GGUF derivados del checkpoint en bf16 del autor original, destinados a su uso con motores de inferencia como llama.cpp u Ollama. La relevancia practica es la habitual en este tipo de publicaciones: permitir ejecutar un modelo de 23 B en hardware de consumo mediante cuantizacion de 2 a 8 bits, reduciendo el peso de 161,4 GB (repositorio completo) a ficheros individuales de entre 9,0 GB y 25,2 GB.

No se dispone de informacion sobre arquitectura interna, datos de entrenamiento, contexto o licencia en los metadatos proporcionados, por lo que la ficha se limita a documentar lo verificable: identificador, parametros, cuantizaciones disponibles y el modelo base del que derivan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como merge; sin detalle de arquitectura interna) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); disponibles tambien quants ponderados/imatrix en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. Las etiquetas del repositorio indican "mergekit" y "merge", lo que apunta a que el modelo base Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 se obtuvo mediante fusion de pesos de otros modelos, y el termino "Abliterated" indica que se aplico una tecnica de eliminacion de comportamientos de rechazo. No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

Este repositorio concreto no entrena ni modifica el modelo: mradermacher aplica cuantizacion estatica sobre el checkpoint en bf16 y publica los ficheros GGUF resultantes. La model card indica que se han generado quants estaticos y que existen quants ponderados/imatrix en un repositorio aparte. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline etiquetado como conversational y endpoints_compatible).
- Uso como modelo base para cuantizacion y despliegue local mediante GGUF.
- Compatibilidad con el ecosistema transformers/llama.cpp para inferencia.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo: el fichero Q4_K_M (14,4 GB) permite ejecutar un modelo de 23 B en una GPU de 16 GB o en una GPU de 12 GB con offload parcial, gracias a la reduccion de peso frente al bf16 original.
- Despliegue en portatiles con GPU de consumo: el Q3_K_S (10,5 GB) o el Q4_K_S (13,6 GB) caben en tarjetas como RTX 4070 Ti o RTX 4080, facilitando pruebas de modelos fusionados sin infraestructura de servidor.
- Experimentacion con modelos fusionados y abliterated: util para investigadores que quieran evaluar el efecto de la fusion de pesos y la eliminacion de rechazos en un modelo de 23 B sin necesidad de descargar el checkpoint bf16 completo.
- Servicio de chat conversacional en ingles en entornos con recursos limitados: el modelo esta etiquetado como conversational y endpoints_compatible, por lo que puede exponerse mediante una API compatible con OpenAI en llama.cpp o vLLM con backend GGUF.
- Evaluacion comparativa de cuantizaciones: los diez niveles de cuantizacion permiten medir el impacto de la precision en perplejidad y calidad de generacion sobre un mismo modelo base.
- Prototipado de pipelines de generacion de texto en ingles: uso en tareas de redaccion, resumen o generacion conversacional cuando no se requiere multilingue y se dispone de VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF y overhead de contexto): Q2_K ~9-10 GB; Q3_K_S ~11 GB; Q3_K_M ~12 GB; Q3_K_L ~13 GB; Q4_K_S ~14 GB; Q4_K_M ~15 GB; Q5_K_S ~17 GB; Q5_K_M ~17,5 GB; Q6_K ~20 GB; Q8_0 ~26 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para Q6_K y Q8_0 sin offload; RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 4080/4070 Ti (12-16 GB) para Q3 y Q4; RTX 3060 12 GB para Q3_K_S y Q4_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con cuantizaciones Q3/Q4; en 8 GB solo con offload parcial o contextos muy cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), text-generation-webui y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a otros modelos de tamano similar en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF | 23,57 B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Alternativas de ~24 B en GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

No se identifican en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 antes de desplegarlo en produccion.
- Modelo derivado de una fusion: la calidad y el comportamiento dependen por completo del modelo base y del proceso de merge, que no esta documentado en este repositorio.
- Etiqueta "Abliterated": indica eliminacion de rechazos, lo que puede aumentar la probabilidad de generar contenido no deseado o inapropiado; requiere filtros y moderacion en produccion.
- Solo ingles: no hay soporte multilingue declarado, por lo que no es adecuado para aplicaciones en castellano u otros idiomas.
- Sin datos de contexto: se desconoce la ventana maxima, lo que impide planificar cargas de contexto largo.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas de razonamiento, codigo o matematicas.
- Riesgo de alucinacion: no cuantificado; al ser un modelo fusionado sin evaluacion publica, debe validarse antes de uso en dominios sensibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad que haya validado su funcionamiento.
- Tamano del repositorio de 161,4 GB: la descarga completa es costosa; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa patrocinadora: https://www.nethype.de/
