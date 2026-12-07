# Heheldarose/Wicked-Tutu-31B-Final

## Resumen

Wicked-Tutu-31B-Final es un ajuste fino (finetune) del modelo ReadyArt/gemma-4-31B-it-scotoma-2, publicado por el usuario Heheldarose en Hugging Face. Se trata de una variante orientada explicitamente a roleplay para adultos, contenido explicito (ERP), horror y violencia, etiquetada por el autor como "unaligned" (sin alineamiento de seguridad). El modelo conserva la arquitectura subyacente de la familia Gemma 4 en su variante de 31B, con 31.273.086.512 parametros reales segun los pesos en safetensors.

El modelo resuelve un nicho muy concreto: generacion de texto conversacional sin las restricciones de rechazo tipicas de los modelos alineados comercialmente, pensado para narrativa interactiva, juegos de rol por texto y ficcion explicita. No esta disenado para tareas de proposito general, codigo o razonamiento tecnico, y su model card no documenta ningun proceso de entrenamiento, dataset ni evaluacion. Es relevante unicamente dentro de la comunidad de roleplay que busca modelos sin censura sobre una base Gemma de gran tamano.

La informacion publica es extremadamente escasa: la model card consiste practicamente en estilos CSS y una declaracion de intenciones, sin datos de entrenamiento, benchmarks ni instrucciones de uso tecnicas. Todo lo que no aparece en los metadatos de Hugging Face se marca en esta ficha como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun tags; detalles no disponibles) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | ReadyArt/gemma-4-31B-it-scotoma-2 |
| Tamano del repositorio | 62,6 GB |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint ReadyArt/gemma-4-31B-it-scotoma-2, que a su vez deriva de la familia Gemma 4 de Google en su variante de 31B. La arquitectura concreta (atencion, capas, dimensiones, uso o no de mezcla de expertos) no se detalla en la informacion disponible; los tags de Hugging Face solo confirman "gemma4" y el pipeline de generacion de texto. Los 31.273 millones de parametros son coherentes con un transformer denso de esa familia.

No se ha publicado informacion sobre el dataset de ajuste fino, el numero de tokens utilizados, la composicion de los datos, ni si se emplearon tecnicas de RLHF, DPO o simplemente fine-tuning supervisado. Tampoco hay documentacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.). La model card del autor no contiene secciones tecnicas: practicamente todo su contenido es marcado HTML y CSS de presentacion. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y por tanto se omite.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno y narrativa.
- Roleplay y juegos de rol por texto, incluyendo escenarios de contenido explicito (ERP) segun los tags del autor.
- Generacion de ficcion con tematicas de horror y violencia, explicitamente etiquetadas como capacidades del modelo.
- Comportamiento "unaligned": se espera que no aplique rechazos de seguridad tipicos de modelos alineados, aunque esto no esta verificado tecnicamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Narrativa interactiva para adultos: el modelo puede sostener conversaciones de roleplay explicito en ingles sin los filtros de seguridad habituales, lo que lo hace adecuado para plataformas de ficcion interactiva dirigidas a publico adulto que requieran contenido sin censura.
- Motores de juego de rol por texto: integrado en un backend de chat, puede generar respuestas de personajes no jugadores (NPC) con tono adulto, violencia o terror, manteniendo coherencia en escenarios largos dentro de los limites de contexto del modelo base.
- Escritura asistida de ficcion de genero: util para autores que trabajan terror, erotica o violencia explicita y necesitan un modelo que no bloquee la generacion de escenas duras.
- Prototipado de chatbots de personaje: desarrolladores que construyen asistentes de compania o personajes virtuales con personalidad marcada y conversacion sin restricciones morales.
- Investigacion sobre alineamiento y seguridad: como ejemplo de modelo "unaligned", sirve para estudiar comportamientos de modelos sin RLHF restrictivo y comparar tasas de rechazo frente a modelos alineados.
- Generacion de contenido para comunidades de rol: servidores de roleplay por chat que necesitan un modelo autoalojado con licencia permisiva (apache-2.0) para evitar dependencias de APIs comerciales censuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no hay datos que permitan comparar su rendimiento con el modelo base o con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 62 GB, coherente con el tamano del repositorio (62,6 GB) y los 31,27 mil millones de parametros.
- Cuantizacion a 8 bits: en torno a 32-35 GB de VRAM estimados.
- Cuantizacion a 4 bits: en torno a 17-20 GB de VRAM estimados.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB o multiples GPU consumer. No cabe en una RTX 4090 (24 GB) sin cuantizacion agresiva.
- GPU consumer: posible en RTX 4090 o RTX 3090 solo con cuantizacion a 4 bits y contexto reducido; en tarjetas de 16 GB o menos no es viable de forma comoda.
- Opciones de despliegue: al publicarse unicamente en safetensors, requiere conversion a GGUF para llama.cpp u Ollama, o uso directo con vLLM, TGI o transformers. No se proporcionan pesos GGUF en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Wicked-Tutu-31B-Final | 31,27 B | no disponible | apache-2.0 | Roleplay adulto, unaligned | Hugging Face (0 descargas) |
| ReadyArt/gemma-4-31B-it-scotoma-2 (base) | 31 B (aprox.) | no disponible | no disponible | Base del finetune | Hugging Face |
| Gemma 4 31B instruct (familia original) | 31 B (aprox.) | no disponible | Gemma license (no confirmada aqui) | Proposito general alineado | Hugging Face / Google |

La comparativa se limita al modelo base declarado y a la familia Gemma 4 original, ya que no se dispone de datos de rendimiento ni de otros finetunes directamente equiparables en la informacion proporcionada. No hay benchmarks que permitan establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Contenido explicito y potencialmente perturbador: el modelo esta etiquetado como nsfw, explicit, horror y violence; no es apto para menores ni para entornos laborales sin control.
- Modelo "unaligned": no aplica rechazos de seguridad, por lo que puede generar contenido danino, ilegal o eticamente problematico sin filtro. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo elevado de alucinacion: al ser un finetune de roleplay sin datos de evaluacion, no hay garantia de factualidad; no debe usarse para informacion veraz.
- Solo ingles: los metadatos declaran unicamente el idioma en; el rendimiento en castellano u otros idiomas es desconocido y previsiblemente deficiente.
- Sin documentacion tecnica: no hay datos de contexto, cuantizacion, dataset ni proceso de entrenamiento, lo que dificulta la reproducibilidad y la evaluacion de riesgos.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el autor no ofrece garantias ni asume responsabilidad sobre el contenido generado; conviene revisar las obligaciones de atribucion.
- Cero traccion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su calidad ni su comportamiento real.
- Fecha de publicacion futura (2026-12-07): metadato a tener en cuenta si se evalua su vigencia o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Heheldarose/Wicked-Tutu-31B-Final
- Modelo base: https://huggingface.co/ReadyArt/gemma-4-31B-it-scotoma-2
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
