# mradermacher/Inkling-2-Mini-crosscurrent-GGUF

## Resumen

Inkling-2-Mini-crosscurrent-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo base Inkling-2-Mini-crosscurrent, publicado por el usuario Lambent en Hugging Face y convertido por mradermacher, un perfil conocido por producir versiones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El repositorio no incluye una model card descriptiva propia: la informacion disponible se limita a metadatos de conversion y a la lista de cuantizaciones generadas.

El modelo subyacente cuenta con 26.070.385.152 parametros (aproximadamente 26.000 millones) segun los datos de safetensors, lo que lo situa en la categoria de modelos de gran tamano que, con cuantizaciones agresivas (Q2_K, IQ4_XS), pueden intentar ejecutarse en hardware de consumo de gama alta, aunque con margen ajustado. El repositorio GGUF ocupa 55,7 GB, coherente con un modelo denso de ese tamano distribuido en multiples niveles de cuantizacion.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversion, no de un lanzamiento oficial del autor original. No hay informacion publicada sobre arquitectura, datos de entrenamiento, licencia ni idiomas en la informacion proporcionada, por lo que muchas especificaciones deben marcarse como no disponibles. Se recomienda precaucion antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El unico dato tecnico verificable es el numero de parametros (26.070.385.152) y el hecho de que la conversion se realizo con un pipeline que reporta `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica una conversion desde pesos de Hugging Face a GGUF con cuantizacion de tensores de salida.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas (atencion lineal, decodificacion especulativa, etc.). Tampoco se indica si el modelo es denso o mezcla de expertos; el recuento de parametros corresponde a un unico valor total, sin campo de parametros activos.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` sugiere uso en dialogos multi-turno, aunque no se detalla el formato de prompt ni la plantilla de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el artefacto esta pensado para servirse mediante infraestructura de inferencia estandar (por ejemplo, TGI o endpoints compatibles con la API de Hugging Face).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Razonamiento, codigo y matematicas: no disponible; no hay benchmarks ni descripcion que lo confirmen.

## Casos de uso

- Despliegue local con llama.cpp u Ollama: al estar en formato GGUF con multiples niveles de cuantizacion, permite probar un modelo de 26.000 millones de parametros en estaciones de trabajo con GPU de 24 GB usando Q2_K o IQ4_XS, aunque con perdida de calidad esperable.
- Experimentacion e investigacion: util para comparar el comportamiento de distintas cuantizaciones (f16 frente a Q4_K_M, por ejemplo) sobre el mismo modelo base y medir el impacto en perplejidad y calidad de respuesta.
- Prototipado de asistentes conversacionales: el tag `conversational` permite integrarlo en demos de chat multi-turno, siempre que se valide previamente la plantilla de prompt del modelo original.
- Servicio en endpoints compatibles: el tag `endpoints_compatible` facilita su publicacion mediante infraestructura de inferencia gestionada, adecuado para pruebas internas de equipo.
- Evaluacion comparativa de cuantizaciones en pipelines de CI: se puede automatizar la carga de distintos ficheros GGUF y registrar latencia y calidad para decidir el nivel optimo antes de un despliegue.
- Base para fine-tuning posterior: partiendo de los pesos f16 del repositorio, es posible adaptar el modelo a dominios concretos, aunque la falta de licencia clara obliga a verificar los terminos antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en f16, aproximadamente 52 GB (26.000 millones de parametros a 2 bytes); en Q8_0, unos 28 GB; en Q6_K, unos 21-22 GB; en Q5_K_M, unos 18-19 GB; en Q4_K_M, unos 15-16 GB; en Q3_K_M, unos 12-13 GB; en Q2_K e IQ4_XS, en torno a 9-11 GB. Estas cifras son estimaciones basadas en el recuento de parametros y el formato GGUF, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB o H100 para f16; A100 40 GB o dos RTX 4090 para Q8_0; RTX 4090 (24 GB) para Q5_K_M y Q6_K; RTX 3090/4080 (16-24 GB) para Q4_K_M; GPU de 12 GB para Q3_K_M; GPU de 8-12 GB para Q2_K e IQ4_XS.
- Cabe en GPU de consumo: si, en las cuantizaciones Q4_K_M y superiores en tarjetas de 16-24 GB; las cuantizaciones bajas (Q2_K, IQ4_XS) permiten probarlo en tarjetas de 8-12 GB, con degradacion de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; TGI y vLLM requieren pesos safetensors o conversion adicional, no el GGUF directamente.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica la familia del modelo base ni ofrece datos de rendimiento que permitan una comparacion rigurosa con alternativas de tamano similar (por ejemplo, modelos densos de 24-32.000 millones de parametros). Se recomienda consultar la model card del modelo original en https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent antes de establecer comparaciones.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; verificar los terminos del modelo base antes de cualquier despliegue en produccion.
- Artefacto de terceros: el repositorio es una conversion no oficial; el autor original no avala necesariamente esta distribucion.
- Sin model card descriptiva: no hay informacion sobre arquitectura, contexto, idiomas ni formato de prompt, lo que complica la integracion correcta.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas no es posible acotar su magnitud.
- Sesgos conocidos: no disponibles; no se ha publicado informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Cuantizaciones agresivas: Q2_K e IQ4_XS pueden degradar de forma notable la calidad y la coherencia en tareas de razonamiento; usar Q4_K_M o superior cuando el hardware lo permita.
- Idiomas: sin datos; no asumir un buen rendimiento en castellano sin validacion previa.
- Contexto: desconocido; no planificar casos de uso con ventanas largas sin verificar el limite real del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-crosscurrent-GGUF
- Modelo base: https://huggingface.co/Lambent/Inkling-2-Mini-crosscurrent
