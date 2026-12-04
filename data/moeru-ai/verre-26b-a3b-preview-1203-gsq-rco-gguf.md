# moeru-ai/Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF

## Resumen

Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF es una compilacion de cuantizaciones GGUF de precision mixta no uniforme (GSQ-RCO) del modelo Verre-26B-A3B-Preview-1203, desarrollado por Moeru AI. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 26.070 millones de parametros totales con aproximadamente 3.000 millones de parametros activos, derivado de Thinking Machines Inkling-2-Mini y especializado en conversacion, roleplay y escritura creativa sin censura. Esta version GGUF esta disenada para ejecutarse en GPU de consumo de 12 a 16 GB de VRAM, un rango historicamente inaccesible para modelos de este tamano.

La particularidad tecnica de esta compilacion es que el modelo base Verre modifica unicamente los 120 tensores de atencion en BF16 respecto a Inkling-2-Mini. Por ello, la cuantizacion reutiliza byte a byte los 584 tensores no atencionales (expertos MoE, routers, controladores de bucle, embeddings, cabeza de salida, torre de vision y especulador DSpark) de la cuantizacion oficial de ISTA-DASLab, e injerta los 120 tensores de atencion de Verre en precision Q8_0. El resultado son ficheros de entre 9,28 y 11,64 GB que preservan practicamente intacto el delta de post-entrenamiento de Verre 1203.

Es relevante ahora porque combina tres tendencias: modelos MoE de alta eficiencia computacional, tecnicas de cuantizacion no uniforme (GSQ y RCO) que mantienen calidad a bajos bits, y un ecosistema llama.cpp con soporte nativo para la arquitectura Inkling 2 y decodificacion especulativa DSpark. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion BF16 modificada, torre de vision y especulador DSpark (familia Inkling 2) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | 32.768 tokens (valor recomendado en el quickstart; el maximo nativo no se especifica en la informacion disponible) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GSQ-RCO de precision mixta no uniforme); atencion en Q8_0; embeddings en BF16; proyector vision BF16; draft DSpark en Q8_0 y BF16 |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision y draft DSpark opcional |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Inkling 2 de Thinking Machines: un transformer MoE con 128 expertos enrutados, routers, controladores de bucle (inkling2-loop), torre de vision para entrada image-text-to-text y un especulador DSpark para decodificacion especulativa. Verre 1203 se obtiene mediante un ajuste que modifica exclusivamente los 120 tensores de atencion (q, k, v, output y gate de las 24 capas), partiendo de un delta de abliteracion de atencion en precision completa publicado por OpenUncensored bajo Apache 2.0 y sometido posteriormente a un proceso de "healing" (recuperacion de capacidades). El resto de componentes permanece byte a byte identico a Inkling-2-Mini.

La compilacion GGUF aplica las tecnicas GSQ (arXiv:2604.18556) y RCO (arXiv:2605.00649) de ISTA-DASLab, que asignan precision de forma no uniforme segun la sensibilidad de cada tensor. Los 584 tensores no atencionales se copian sin recompresion desde la cuantizacion oficial de ISTA-DASLab; los 120 tensores de atencion de Verre se injertan en Q8_0. El embedding de tokens (0,93 GB) se mantiene en BF16 y llama.cpp lo residencia en RAM del sistema en lugar de VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y escritura creativa.
- Modo sin censura (uncensored): el ajuste de atencion elimina parte de los rechazos del modelo original.
- Entrada multimodal image-text-to-text mediante el proyector de vision BF16 (mmproj).
- Razonamiento y generacion de codigo heredados de Inkling-2-Mini, aunque no cuantificados especificamente en esta ficha.
- Soporte multilingue en chino, ingles, japones y otros idiomas de la familia multilingue.
- Decodificacion especulativa opcional mediante el draft DSpark (Q8_0 o BF16) para acelerar la inferencia.
- Compatibilidad con el formato de plantilla Jinja de llama.cpp (--jinja), lo que habilita el uso de plantillas de chat y tool calling si la plantilla del modelo base lo define.
- Etiquetas think: la model card del modelo base las menciona para modos de razonamiento; esta compilacion no documenta un modo thinking separado.

## Casos de uso

- Roleplay y compania conversacional: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones largas, y los 32.768 tokens de contexto permiten conservar el historial de una sesion extensa sin truncar.
- Escritura creativa asistida: generacion de ficcion, guiones y narrativa interactiva con un tono menos restrictivo que los modelos alineados convencionales, adecuado para talleres literarios o prototipos de videojuegos narrativos.
- Despliegue en estaciones de trabajo con GPU de consumo: los ficheros IQ3_XXS e IQ3_S caben en tarjetas de 12 a 16 GB, lo que permite ejecutar un MoE de 26B en un equipo personal sin servidores dedicados.
- Prototipado de asistentes multimodales: con el proyector mmproj BF16 se pueden procesar imagenes junto a texto para demos de descripcion visual o conversacion sobre capturas.
- Investigacion sobre cuantizacion: la compilacion sirve como caso de estudio reproducible de GSQ-RCO con injerto selectivo de tensores, util para evaluar perdida de calidad a 2-3 bits en modelos MoE.
- Generacion de contenido en japones y chino: el soporte nativo de estos idiomas permite crear asistentes o herramientas de escritura para mercados asiaticos sin modelos adicionales.
- Aceleracion de inferencia en produccion ligera: el draft DSpark opcional reduce la latencia en llama-server para servicios de chat de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base para benchmarks completos y comparativas entre las versiones Base, 1129 y 1203, pero no incluye cifras en esta compilacion.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar KV cache): 8,35 GB (IQ2_S), 9,14 GB (Q2_K_XL), 9,94 GB (IQ3_XXS), 10,71 GB (IQ3_S). El embedding de 0,93 GB adicional se aloja en RAM del sistema.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 4070 Ti Super y RTX 3090 para los ficheros IQ3; RTX 3060 de 12 GB o RTX 4070 para IQ2_S y Q2_K_XL.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (IQ2_S, Q2_K_XL) y de 16 GB (IQ3_XXS, IQ3_S con KV cache holgado).
- Opciones de despliegue: llama.cpp (llama-server y llama-cli) con soporte inkling2 reciente y --jinja; descarga directa desde Hugging Face con -hf. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El uso del draft DSpark (Q8_0, 0,48 GB; BF16, 0,75 GB) esta pensado para reducir latencia mediante decodificacion especulativa.
- Parametros de muestreo recomendados: temperatura 0,7, top-p 0,95, contexto de 32.768 tokens, sin system prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF | 26,07B totales / ~3B activos | 32.768 (recomendado) | Apache 2.0 | GGUF en HF | Cuantizacion mixta 2-3 bits, vision, uncensored |
| Inkling-2-Mini (Thinking Machines) | 26,07B totales / ~3B activos | No disponible | Apache 2.0 | BF16 y GGUF | Modelo base original, alineado y con censura |
| Inkling-2-Mini-GSQ-RCO-GGUF (ISTA-DASLab) | 26,07B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en HF | Cuantizacion de referencia sin el ajuste de atencion de Verre |
| Tess-4.5-26B-A3B (Continuity Research) | 26B totales / ~3B activos | No disponible | No disponible | No disponible | Receta de merge solo-atencion en BF16 citada como referencia |

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en contextos de roleplay donde prima la coherencia narrativa sobre la veracidad.
- Contenido sin censura: el ajuste elimina parte de los rechazos del modelo original, por lo que puede generar material sensible; requiere moderacion en despliegues publicos.
- Idiomas: el soporte documentado se limita a chino, ingles y japones; el rendimiento en castellano no esta verificado y podria ser inferior.
- Cuantizacion agresiva: los ficheros IQ2 e IQ3 pueden degradar capacidades de razonamiento y codigo respecto al modelo base en BF16; la model card no aporta mediciones de perdida.
- Contexto: los 32.768 tokens son el valor recomendado en el quickstart; superar ese limite sin validacion puede degradar la calidad o fallar.
- Dependencia de llama.cpp: requiere una compilacion reciente con soporte inkling2; versiones antiguas no cargaran el modelo.
- Vision: el proyector mmproj es un fichero separado; sin el, el modelo funciona solo como text-to-text.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado sin censura puede incumplir normativas locales o terminos de servicio de plataformas.
- Sin benchmarks publicados en esta compilacion: la evaluacion de calidad frente al modelo base debe realizarse por el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203
- GGUF principal (MXFP4_MOE / Q4_K_M): https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GGUF
- LoRA: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-LoRA
- Inkling-2-Mini (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion GSQ-RCO de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- LoRA de abliteracion (OpenUncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Organizacion Moeru AI en GitHub: https://github.com/moeru-ai
- Perfil de Continuity Research: https://huggingface.co/migtissera
- Perfil de AdairLi2504: https://github.com/AdairLi2504
- Unsloth: https://unsloth.ai
