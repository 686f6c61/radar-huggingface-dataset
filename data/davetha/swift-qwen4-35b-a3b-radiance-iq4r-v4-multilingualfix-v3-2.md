# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2 es una publicacion de pesos cuantizados en el repositorio de Hugging Face del usuario davetha. El nombre del artefacto indica que se trata de una variante cuantizada en formato IQ4R-V4 de un modelo base denominado Swift-Qwen4-35B-A3B, con la nomenclatura habitual de un modelo Mixture of Experts de 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, segun la convencion "A3B". Sobre esa base se ha fusionado un LoRA de correccion multilingue denominado Multilingual-Fix v3.2, de rango 37, atribuido a LPFchan.

En el momento de la consulta el repositorio se encuentra en estado de compilacion ("build in progress"): el archivo de pesos .rad todavia no se ha subido y la model card advierte de que el efecto del LoRA fusionado sobre el modelo Swift se medira antes de la publicacion. No hay datos de descargas, licencia, idiomas ni pipeline declarados en la metainformacion disponible.

La relevancia de esta ficha es limitada por la ausencia de artefactos publicados y de documentacion tecnica verificable. Se documenta lo que consta en la informacion proporcionada y se marcan explicitamente como no disponibles todos los datos que no aparecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere Mixture of Experts, no confirmado en la informacion) |
| Parametros totales | 35B segun la nomenclatura del nombre del modelo (no confirmado en la model card) |
| Parametros activos | A3B segun la nomenclatura del nombre del modelo, es decir, aproximadamente 3B activos por token (no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4R-V4 (formato de cuantizacion indicado en el nombre y en la model card) |
| Idiomas soportados | No disponibles (el nombre del LoRA fusionado hace referencia a un parche multilingue) |
| Licencia | No disponible |
| Formato de pesos | .rad (archivo pendiente de subida, "build in progress") |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni de la variante cuantizada. Por la nomenclatura "Qwen4-35B-A3B" cabe inferir un transformer de tipo Mixture of Experts con 35 000 millones de parametros totales y unos 3 000 millones activos por token, pero esta inferencia no esta confirmada por documentacion tecnica en la informacion proporcionada.

El artefacto incorpora dos modificaciones declaradas. La primera es la cuantizacion IQ4R-V4, que segun el nombre corresponde a una version de cuantizacion de 4 bits del proyecto Radiance. La segunda es la fusion de un LoRA de correccion multilingue, identificado como Multilingual-Fix v3.2 de LPFchan, con rango 37. La propia model card indica que ese LoRA fue entrenado sobre el modelo base, por lo que su efecto sobre el modelo Swift se medira antes de la publicacion. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas adicionales.

El nombre del artefacto menciona tambien un "built-in MTP drafter", es decir, un borrador integrado de prediccion multi-token, que se corresponderia con una tecnica de decodificacion especulativa. No hay mas detalle tecnico al respecto en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad esperada de cualquier modelo de lenguaje de esta familia, no documentada en la model card.
- Razonamiento, codigo y matematicas: no documentado.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: el artefacto incorpora un LoRA de correccion multilingue, pero no se especifican los idiomas cubiertos ni el alcance del parche.
- Decodificacion especulativa: el nombre indica un borrador MTP integrado, sin confirmacion tecnica en la model card.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

No es posible describir casos de uso concretos y verificables con la informacion disponible, ya que el repositorio no contiene pesos publicados ni documentacion funcional. A continuacion se indican escenarios que serian plausibles si se confirma la naturaleza del modelo, marcados como hipotesis:

- Inferencia en GPU de consumo: si se confirma un MoE de 35B totales y 3B activos en cuantizacion de 4 bits, el modelo podria ejecutarse en tarjetas de 16-24 GB de VRAM, lo que encaja con la comunidad Launch80 mencionada en la model card, orientada a GPU de consumo y CDNA2.
- Correccion multilingue de respuestas: el LoRA Multilingual-Fix v3.2 apunta a mejorar el comportamiento en idiomas distintos del ingles, aunque no se especifica cuales ni con que ganancia.
- Aceleracion de la generacion: el borrador MTP integrado permitiria decodificacion especulativa para reducir la latencia por token en escenarios de generacion larga.
- Servicio de chat multi-turno: uso generico de un modelo de lenguaje, condicionado a que se publique el artefacto y se documente la ventana de contexto.
- Despliegue local en entornos con VRAM limitada: la cuantizacion IQ4R-V4 esta orientada a reducir la huella de memoria frente a pesos de 16 bits.
- Evaluacion comparativa de tecnicas de cuantizacion: el artefacto puede servir como caso de estudio de la familia Radiance IQ4R-V4 frente a otras cuantizaciones del mismo modelo base.

Ninguno de estos casos esta respaldado por documentacion tecnica en la informacion proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si se confirma un MoE de 35B totales en cuantizacion de 4 bits, la huella de pesos rondaria los 18-20 GB, pero es una estimacion no verificada.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona la comunidad Launch80, enfocada en GPU de consumo y CDNA2.
- GPU de consumo: no confirmado; la cuantizacion de 4 bits sugiere compatibilidad con tarjetas de 24 GB, sin datos oficiales.
- Opciones de despliegue: no disponibles. El formato .rad no aparece documentado en la model card ni se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones verificadas que permitan comparar este artefacto con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta en estado "build in progress": el archivo de pesos .rad no se ha publicado, por lo que el modelo no es descargable ni ejecutable en el momento de la consulta.
- La model card advierte de que el LoRA Multilingual-Fix v3.2 fue entrenado sobre el modelo base y que su efecto sobre el modelo Swift se medira antes de la publicacion; el comportamiento real de la fusion es, por tanto, desconocido.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido.
- Idiomas soportados no disponibles: no se puede verificar el alcance del parche multilingue.
- No hay documentacion sobre arquitectura, contexto, datos de entrenamiento ni evaluaciones, lo que impide validar las afirmaciones implicitas en el nombre del modelo.
- El formato .rad no cuenta con documentacion en la informacion proporcionada, lo que dificulta la integracion con herramientas de inferencia habituales.
- Riesgo de alucinacion y sesgos conocidos: no documentados.
- La ausencia de descargas y la unica interaccion registrada (1 like) indican que el artefacto no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2
- Discord de la comunidad Launch80 (mencionado en la model card): https://discord.gg/launch80
