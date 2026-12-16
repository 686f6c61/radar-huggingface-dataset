# mradermacher/basal-cortex-1.0-ultra-GGUF

## Resumen

`mradermacher/basal-cortex-1.0-ultra-GGUF` es la version cuantizada en formato GGUF del modelo `Remek/basal-cortex-1.0-ultra`, publicada por el usuario mradermacher. El modelo base es un transformer con arquitectura de profundidad recurrente ("looped transformer", con "recurrent depth") orientado a la toma de decisiones tipificada ("typed decisions") y a la prediccion conforme ("conformal prediction"). Los metadatos de Hugging Face indican 30.697.345.596 parametros en los pesos completos, con unos 30,7 mil millones de parametros.

La relevancia de este modelo reside en su enfoque poco comun: en lugar de un transformer estandar de profundidad fija, emplea un bloque recurrente que itera varias veces sobre la misma representacion, lo que permite escalar la capacidad de computo en inferencia sin aumentar el numero de parametros. Ademas, incorpora mecanismos de decision tipificada y prediccion conforme, orientados a escenarios donde se requiere cuantificar la incertidumbre de las salidas. El modelo esta etiquetado con `gemma4`, lo que sugiere que parte de una arquitectura de la familia Gemma 4.

La version GGUF facilita su despliegue en entornos locales mediante llama.cpp, Ollama o servidores compatibles con GGUF, con cuantizaciones desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB). La licencia es Apache 2.0 y los idiomas declarados son ingles y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer, recurrent depth); etiquetado como gemma4 |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con profundidad recurrente: un bloque se aplica de forma iterativa (looped transformer) en lugar de apilar capas independientes, lo que permite ajustar el numero de iteraciones en inferencia y separar capacidad de parametros de capacidad de computo. Los tags del modelo incluyen `typed-decisions`, `decision-making`, `conformal-prediction` y `gemma4`, lo que apunta a un modelo derivado o inspirado en Gemma 4 y especializado en tareas de decision con cuantificacion de incertidumbre.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco hay datos sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La informacion disponible proviene unicamente de la model card del cuantizador, que no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Toma de decisiones tipificada ("typed decisions") y razonamiento estructurado para seleccion entre opciones.
- Prediccion conforme ("conformal prediction"), orientada a estimar incertidumbre en las salidas.
- Razonamiento multi-paso mediante profundidad recurrente, con numero de iteraciones potencialmente configurable.
- Capacidades multilingues limitadas a ingles y polaco.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Sistemas de decision automatizada con incertidumbre cuantificada: el modelo puede usarse en pipelines donde cada decision debe acompanarse de una medida de confianza (prediccion conforme), por ejemplo en enrutamiento de tickets o clasificacion de riesgo.
- Clasificacion y priorizacion en atencion al cliente: con salidas tipificadas y conversacionales, es adecuado para asignar categorias o prioridades a solicitudes entrantes en ingles y polaco.
- Agentes de decision en entornos controlados: la profundidad recurrente permite ajustar el esfuerzo de computo por consulta, util en entornos con presupuesto de latencia variable.
- Analisis de documentos en ingles y polaco: generacion de resumenes y extraccion estructurada en flujos de trabajo que requieran ambos idiomas.
- Investigacion en arquitecturas recurrentes: el modelo sirve como base para experimentar con looped transformers y estudiar el efecto del numero de iteraciones en la calidad de salida.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF, puede ejecutarse en equipos con GPU de consumo para prototipado y evaluacion sin depender de la nube.
- Evaluacion de calibracion de modelos: su soporte de prediccion conforme lo hace util para validar tecnicas de incertidumbre en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF): aproximadamente 12,0 GB para Q2_K; 17,9-18,8 GB para Q4_K_S/Q4_K_M; 21,4-21,9 GB para Q5_K_S/Q5_K_M; 25,3 GB para Q6_K; 32,7 GB para Q8_0. A estas cifras hay que anadir el espacio para el contexto KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para cuantizaciones altas (Q6_K, Q8_0) con contexto amplio; RTX 4090 24 GB o RTX A6000 48 GB para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090 o RTX 3090 con cuantizaciones Q4_K_S/Q4_K_M (17,9-18,8 GB) y contexto moderado; en GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python o bindings de terceros); el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos completos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-cortex-1.0-ultra (GGUF) | ~30,7 B | no disponible | Looped transformer, decisiones tipificadas, prediccion conforme | Apache 2.0 | GGUF en Hugging Face |
| Gemma 3 27B | 27 B | 128K (segun version) | Transformer denso estandar | Gemma Terms | Pesos abiertos |
| Qwen 2.5 32B | 32,5 B | 128K | Transformer denso | Apache 2.0 | Pesos abiertos |
| Llama 3.3 70B | 70 B | 128K | Transformer denso | Llama Community License | Pesos abiertos |

La comparativa se ofrece a nivel de categoria y tamano; no hay datos de rendimiento del modelo basal-cortex para establecer comparaciones cuantitativas con estas alternativas. La principal diferencia cualitativa es su arquitectura recurrente y su orientacion a decision con incertidumbre, frente a los transformers densos convencionales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un modelo de ~30,7 B orientado a decision, debe validarse en el dominio concreto antes de usarlo en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas declarados son solo ingles y polaco, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (`Remek/basal-cortex-1.0-ultra`) y las condiciones de la arquitectura Gemma 4 subyacente.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad; se recomienda Q4_K_M o superior. No hay informacion sobre el comportamiento con tool calling ni sobre estabilidad en conversaciones largas. El repositorio ocupa 211,9 GB, por lo que conviene descargar solo el archivo de cuantizacion necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/basal-cortex-1.0-ultra-GGUF
- Modelo base: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#basal-cortex-1.0-ultra-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
