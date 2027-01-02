# FLWANMM/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated-MNN

## Resumen

L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated-MNN es una cuantizacion INT4 asimetrica del modelo L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated, orientada a inferencia en dispositivo (Android e iOS) mediante el framework MNN de Alibaba. Lo publica el usuario FLWANMM como redistribucion en formato MNN, derivada a su vez del repositorio de DavidAU y con traza de modelo base intermedia en WhoIsShe. No es un entrenamiento nuevo: el trabajo aportado es la conversion y cuantizacion a un formato consumible por la aplicacion MNN Chat.

El modelo subyacente parte de Llama 3.1-8B y ha sido objeto de ajuste fino orientado a eliminar rechazos y censura conversacional ("uncensored" y "abliterated" en el nombre). Su relevancia practica es acotada: el repositorio acumula 0 descargas y 0 likes en el momento de la ficha (creado el 1 de enero de 2027), no incluye datos de entrenamiento ni resultados de evaluacion, y la licencia queda como "other" sin terminos explicitos, lo que introduce incertidumbre juridica para uso comercial.

El peso del repositorio es de 5,7 GB, coherente con un 8B cuantizado a 4 bits mas vocabulario y ficheros de configuracion. No hay informacion sobre longitud de contexto efectiva tras el ajuste fino; como referencia de la familia base se suele citar 128K tokens, pero no esta confirmado en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1-8B, segun model card) |
| Parametros totales | 8B (aproximado, derivado del identificador del modelo) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la model card (la familia Llama 3.1 base soporta hasta 128K tokens, no confirmado tras el ajuste fino) |
| Tipos de cuantizacion | INT4 asimetrica (4-bit) en formato MNN |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | MNN (llm.mnn, llm.mnn.weight) y config.json |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de 8.000 millones de parametros basado en Llama 3.1-8B, con pesos atendiendo a vocabulario y capas de la familia L3. Sobre ese modelo base se ha aplicado un ajuste fino de tipo "abliterated" (eliminacion de planos de rechazo) y "uncensored", que en la practica reduce las respuestas de negativa a peticiones sensibles. Este repositorio concreto no ha sido entrenado: es una conversion a MNN con cuantizacion INT4.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de cuantizacion exacto (calibracion, grupo de cuantizacion, sensibilidad por capa) ni si se empleo RLHF, DPO o tecnicas similares. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, capas hibridas). Toda la informacion disponible se limita a la cabecera de la model card y a las instrucciones de despliegue en MNN Chat.

## Capacidades

- Generacion de texto en ingles: el pipeline declarado es text-generation.
- Conversacion libre multi-turno dentro de la ventana de contexto efectiva del modelo convertido.
- Reduccion deliberada de rechazos a preguntas sensibles, propio del ajuste "uncensored/abliterated".
- Inferencia en dispositivo (Android e iOS) mediante el runtime MNN, con soporte de la aplicacion MNN Chat.
- No hay evidencia en la model card de soporte de tool calling, function calling, agentes, capacidades multilingues distintas del ingles, atencion a codigo o matematicas de forma diferencial, vision, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de texto en Android: integracion en MNN Chat o en una aplicacion propia basada en MNN para generar respuestas sin conexion a servidores. Adecuado por el formato INT4 y el runtime movil, no por el estado del model card.
- Prototipos de aplicaciones iOS/Android sin backend: el modelo cabe en un paquete de entorno 5-6 GB y puede empotrarse en un dispositivo con almacenamiento suficiente.
- Investigacion sobre ajustes finos abliterated: util como caja de pruebas para estudiar el efecto de eliminar rechazos en distribuciones de respuesta, siempre con supervisión editorial.
- Entornos sin red o con restricciones de privacidad: inferencia local completa en dispositivo, sin trafico a terceros.
- Generacion de texto creativo sin filtros editoriales: el modelo片面 acepta peticiones que otros alineamientos bloquean; debe usarse con criterio y auditoria.
- Evaluacion comparativa de cuantizacion INT4 frente al peso float16 original: permite medir degradacion de perplejidad o calidad en el runtime MNN.
- Base para re-cuantizacion o ajuste adicional: el formato MNN no es el mas comodo para fine-tuning; seria necesario reconstruir pesos desde el modelo origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, MT-Bench, perplejidad ni ninguna otra metrica. Tampoco hay mediciones de latencia o throughput en Android o iOS.

## Requisitos de hardware

- VRAM estimada: INT4 de un 8B ocupa del orden de 4-5 GB de pesos mas activaciones; en una GPU con 6 GB el margen es ajustado. La model card no indica cifras exactas.
- GPU recomendadas: no especificadas. Por talla del modelo, seria razonable esperar buen rendimiento en RTX 4070/4080/4090 y en A100/H100 si se usase en servidor, aunque el formato MNN no esta pensado para GPU de datacenter.
- Consumer GPU: cabe en GPUs con 6 GB o mas (por ejemplo RTX 3060 12 GB, RTX 3070, RTX 3080, RTX 4060 Ti 16 GB) siempre que el runtime MNN o una reconversion a GGUF lo permita.
- Despliegue: MNN Chat (APK oficial en el repositorio de Alibaba MNN), con ficheros llm.mnn, llm.mnn.weight y config.json en /sdcard/MNN/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated. No hay documentacion de soporte en vLLM, TGI u Ollama para este repositorio; llama.cpp no consume MNN directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato principal | Licencia | Estado del repositorio |
|---|---|---|---|---|---|
| L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated-MNN (este) | 8B | no disponible (familia base: 128K) | MNN INT4 | other | 0 descargas, 0 likes |
| DavidAU/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated | 8B | 128K (familia Llama 3.1) | safetensors y GGUF (segun repositorio origen) | other | Repositorio original; no se dispone de metricas en esta ficha |
| WhoIsShe/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated-MNN | 8B | no disponible | MNN | no disponible | Repositorio intermedio citado como base_model |
| Modelos instruct de la familia Llama 3.1 8B | 8B | 128K | safetensors, GGUF | Llama 3.1 Community License | Amplio soporte de herramientas y benchmarks publicos |

No hay datos de rendimiento propios que permitan comparar calidad; la comparativa se limita a metadatos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: no hay evaluacion de sesgos ni de toxicidad en la informacion disponible. Los ajustes uncensored/abliterated suelen incrementar respuestas problematicas en temas sensibles.
- Alucinacion: no existe medicion de tasa de alucinacion; la cuantizacion INT4 y el ajuste fino pueden degradar la fiabilidad.
- Contexto e idioma: exclusivamente ingles; la ventana de contexto efectiva tras la cuantizacion no esta documentada.
- Licencia: "other" sin texto de terminos en la model card. El uso comercial es incierto y requiere consultar la licencia del modelo original y la de Llama 3.1, que impone restricciones adicionales.
- Contenido: el ajuste "uncensored/abliterated" elimina mecanismos de rechazo, por lo que puede producir contenido ofensivo, ilegal o peligroso sin aviso; conviene filtrar en produccion.
- Adopcion nula: 0 descargas y 0 likes en el repositorio; sin mantenimiento declarado ni incidencias registradas.
- Compatibilidad limitada: formato MNN consume runtime MNN; no hay conversiones documentadas a otros frameworks en el propio repositorio.
- Reproducibilidad: no se documenta proceso de conversion ni calibracion INT4; no es posible verificar la fidelidad respecto al modelo en float16.

## Enlaces

- Hugging Face: https://huggingface.co/FLWANMM/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated-MNN
- Modelo base en Hugging Face: https://huggingface.co/WhoIsShe/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated-MNN
- Repositorio original: https://huggingface.co/DavidAU/L3-Dark-Planet-8B-HERETIC-Uncensored-Abliterated
- Framework MNN (Alibaba): https://github.com/alibaba/MNN
- APK MNN Chat: https://github.com/alibaba/MNN/releases
