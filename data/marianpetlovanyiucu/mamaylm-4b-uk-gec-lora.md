# MarianPetlovanyiUCU/mamaylm-4b-uk-gec-lora

## Resumen

`mamaylm-4b-uk-gec-lora` es un adaptador LoRA (PEFT) sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, desarrollado por el usuario MarianPetlovanyiUCU. Su proposito es la correccion de errores gramaticales (GEC, *grammatical error correction*) en ucraniano, una tarea de procesamiento de lenguaje natural orientada a detectar y corregir fallos ortograficos, morfologicos y sintacticos en texto en ucraniano.

El modelo hereda la arquitectura y el conocimiento del base, que a su vez es un ajuste de Gemma 3 de 4.000 millones de parametros orientado a instrucciones y especializado en ucraniano. Al tratarse de un adaptador LoRA, el repositorio ocupa solo 0,1 GB y requiere cargar el modelo base para su uso; no es un modelo autonomo.

Es relevante por su nicho: los modelos de correccion gramatical en ucraniano de calidad son escasos, y este adaptador ofrece una via ligera (entrenamiento y despliegue de bajo coste) para integrar GEC en herramientas de edicion, ensenanza de idiomas o pipelines de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (Gemma 3 4B) |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible (el adaptador se aplica sobre el base; cuantizacion del base no especificada) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene unicamente un adaptador LoRA entrenado sobre `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` en la revision `d412311be458242624cf1206c0679fa2fd0defdb`. La arquitectura subyacente es la de Gemma 3 4B, un transformer de 4.000 millones de parametros, adaptado previamente por INSAIT Institute para ucraniano en su variante instruida.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens utilizados, la composicion de los datos, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan hiperparametros del LoRA (rango, alpha, modulos objetivo). La unica innovacion tecnica documentada es el uso de LoRA para especializar el modelo base en la tarea de GEC sin reentrenar los pesos completos.

## Capacidades

- Correccion de errores gramaticales en ucraniano (ortografia, morfologia, sintaxis).
- Generacion de texto en ucraniano (heredada del base instruido).
- Aplicacion ligera sobre el modelo base mediante PEFT.
- No se documenta soporte de tool calling, agentes, vision, audio, modo de pensamiento ni razonamiento multi-paso especifico para este adaptador.
- Capacidades multilingues: limitadas al ucraniano segun la etiqueta de idioma del repositorio.

## Casos de uso

- Edicion y correccion de textos en ucraniano: el adaptador puede revisar articulos, informes o documentos y devolver la version corregida, aprovechando su especializacion en GEC.
- Herramientas de ensenanza de ucraniano: integrado en una aplicacion educativa, puede senalar y corregir errores de estudiantes y explicar las correcciones (si el base instruido lo permite).
- Pipelines de publicacion editorial: como paso previo a la publicacion, corregir automaticamente borradores en ucraniano para reducir la carga de revisores humanos.
- Preprocesado de datos para entrenamiento: limpiar corpus en ucraniano de errores tipograficos y gramaticales antes de usarlos en otros modelos.
- Atencion al cliente en ucraniano: normalizar mensajes de usuarios con errores antes de pasarlos a un sistema de clasificacion o respuesta.
- Moderacion de contenido: mejorar la legibilidad de textos generados por usuarios antes de su analisis automatico.
- Localizacion de software: corregir cadenas de texto traducidas al ucraniano en ficheros de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es minimo (0,1 GB), pero requiere cargar el modelo base Gemma 3 4B. En fp16 el base necesita aproximadamente 8-9 GB de VRAM; en cuantizacion 4-bit, alrededor de 3-4 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion; RTX 4090 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en fp16, y en GPUs de 8 GB o menos con cuantizacion del base.
- Opciones de despliegue: vLLM, TGI o llama.cpp para el base; el adaptador se carga con PEFT (biblioteca `peft`) o se fusiona con el base antes de servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion directo es el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, del que este adaptador hereda arquitectura, contexto y licencia, diferenciandose por la especializacion en GEC en ucraniano.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| mamaylm-4b-uk-gec-lora | LoRA sobre 4B | No disponible | GEC en ucraniano | Gemma Terms of Use |
| MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | Instrucciones en ucraniano | Gemma Terms of Use |

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` en la revision indicada.
- No hay datos publicados sobre calidad, tasas de error o evaluacion en GEC; el rendimiento real es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos: puede introducir cambios no solicitados al "corregir" texto.
- Limitado al ucraniano; no se garantiza comportamiento en otros idiomas.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones especificas para uso comercial y redistribucion; es necesario revisar los terminos antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- No se documentan sesgos conocidos, pero al derivar de Gemma 3 puede heredar los sesgos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarianPetlovanyiUCU/mamaylm-4b-uk-gec-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
