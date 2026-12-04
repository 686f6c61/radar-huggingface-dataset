# mradermacher/SleepVLM-0.8B-GGUF

## Resumen

SleepVLM-0.8B es un modelo vision-lenguaje especializado en la clasificacion automatica de fases del sueno (sleep staging) a partir de senales de polisomnografia (PSG). Lo desarrolla Feng613, y esta version concreta es una conversion a formato GGUF realizada por mradermacher para facilitar su despliegue en entornos con llama.cpp. El modelo parte de una arquitectura vision-lenguaje que procesa representaciones de senales fisiologicas (EEG entre otras) y genera respuestas en lenguaje natural con la fase del sueno asignada, alineada con los criterios de la AASM (American Academy of Sleep Medicine).

Con 752.393.024 parametros (aproximadamente 0,8B), el modelo esta pensado para ejecutarse en hardware modesto, incluyendo GPUs de consumo, lo que lo hace atractivo para investigacion clinica y prototipado de herramientas de analisis del sueno. Su enfoque de IA explicable (explainable-AI) sugiere que ademas de la etiqueta de fase, el modelo puede justificar su decision en texto, algo relevante en un dominio medico donde la trazabilidad importa.

Esta ficha cubre la version GGUF cuantizada, que incluye tanto los pesos del modelo de lenguaje como los ficheros mmproj necesarios para el procesamiento multimodal. La licencia Apache 2.0 permite uso comercial, aunque el dominio medico exige validacion adicional antes de cualquier aplicacion clinica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) sobre transformer, segun tags del modelo; detalles internos no disponibles |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo base es Feng613/SleepVLM-0.8B, un vision-language model orientado a polisomnografia. La informacion disponible no detalla la arquitectura interna (tipo de encoder visual, backbone del lenguaje, mecanismo de fusion multimodal), por lo que esos aspectos quedan como no disponibles. Los tags indican que se trata de un transformer con capacidades multimodales, y el hecho de que la conversion GGUF requiera ficheros mmproj confirma la presencia de un componente de proyeccion multimodal separado del modelo de lenguaje.

El entrenamiento se realizo sobre el dataset Feng613/MASS-EX, derivado presumiblemente del corpus MASS (Montreal Archive of Sleep Studies), un conjunto de referencia en investigacion del sueno. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La orientacion a explainable-AI sugiere que el modelo fue entrenado para generar justificaciones textuales junto a las etiquetas de fase, aunque los detalles del proceso no estan documentados en la informacion proporcionada.

## Capacidades

- Clasificacion de fases del sueno (sleep staging) a partir de senales de polisomnografia, siguiendo criterios AASM.
- Procesamiento multimodal: combina senales fisiologicas (EEG y otras) con entrada textual.
- Generacion de texto explicativo sobre la decision de clasificacion (explainable-AI).
- Razonamiento sobre senales biomedicas representadas como imagenes o tensores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en medicina del sueno: el modelo puede automatizar el etiquetado de fases del sueno en estudios PSG, acelerando el analisis de cohortes grandes frente a la revision manual por tecnicos.
- Prototipado de herramientas de diagnostico: integrable en pipelines de investigacion para generar primeras anotaciones que un especialista revise despues, gracias a su tamano reducido y licencia permisiva.
- Educacion y formacion: util para generar explicaciones textuales de por que un fragmento de senal corresponde a una fase concreta, sirviendo como material didactico en la formacion de tecnicos de polisomnografia.
- Analisis en hardware de consumo: al caber en GPUs modestas (incluso en cuantizaciones Q4), permite desplegar analisis local en laboratorios sin infraestructura de servidor.
- Validacion de algoritmos: sirve como baseline explicable frente a clasificadores tradicionales de sleep staging en estudios comparativos.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp, los datos de pacientes no salen del centro, algo critico en datos clinicos.
- Integracion en pipelines de investigacion reproducibles: el formato GGUF y la disponibilidad de multiples cuantizaciones facilitan la reproducibilidad en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,9 GB para los pesos del modelo de lenguaje segun cuantizacion (Q2_K a Q8_0), mas 0,2-0,3 GB para el fichero mmproj. En total, menos de 1,5 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o incluso GPUs integradas con suficiente memoria compartida pueden ejecutarlo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo, e incluso en CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para los ficheros GGUF; el modelo base en transformers para la version original en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepVLM-0.8B (esta ficha) | 752M | no disponible | Sleep staging / PSG | apache-2.0 | GGUF y safetensors |
| Modelos generalistas VLM pequenos (p. ej. Qwen2-VL-2B, SmolVLM) | 2B aprox. | variable | General | variable | amplia |
| Clasificadores clasicos de sleep staging (p. ej. U-Sleep, DeepSleepNet) | no disponible | no aplica | Sleep staging | variable | repos de investigacion |

No se dispone de datos de rendimiento comparativo entre SleepVLM y estos modelos en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre MASS-EX, puede heredar sesgos de esa cohorte (demografia, equipos de registro, protocolos).
- Riesgo de alucinacion: como modelo generativo, puede producir justificaciones textuales plausibles pero incorrectas; las etiquetas deben validarse.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso clinico real exige validacion regulatoria independiente (marcado CE, FDA, etc.).
- Caveat para produccion: es un modelo de investigacion; no debe usarse como dispositivo medico sin validacion prospectiva. La ausencia de benchmarks publicados impide estimar su precision frente a metodos establecidos.
- La version GGUF es una conversion de terceros (mradermacher); conviene verificar que las cuantizaciones bajas (Q2_K, Q3_K_S) no degraden la precision en una tarea sensible como esta.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/SleepVLM-0.8B-GGUF
- Modelo base: https://huggingface.co/Feng613/SleepVLM-0.8B
- Dataset: https://huggingface.co/datasets/Feng613/MASS-EX
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SleepVLM-0.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusion de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
