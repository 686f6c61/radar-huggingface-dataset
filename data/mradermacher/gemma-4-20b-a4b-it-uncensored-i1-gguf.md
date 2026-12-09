# mradermacher/Gemma-4-20B-A4B-it-Uncensored-i1-GGUF

## Resumen

Gemma-4-20B-A4B-it-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Gemma-4-20B-A4B-it-Uncensored, publicado por el usuario mradermacher. Se trata de una version "uncensored" (sin el alineamiento de seguridad habitual) del modelo Gemma 4 de Google, en su variante de 20B de parametros totales con 4B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El modelo base original ha sido publicado por Nitral-AI, un usuario conocido por distribuir versiones sin censura de modelos populares.

La relevancia de esta ficha es limitada: se trata de una cuantizacion derivada, no de un modelo original, y el repositorio presenta un numero de descargas y likes de cero en el momento de la consulta, lo que indica que es un artefacto muy reciente o poco difundido. El tamano del repositorio (0,1 GB) es coherente con un unico archivo de cuantizacion de baja precision, no con el conjunto completo de pesos.

La informacion disponible sobre el modelo es escasa: no se especifican licencia, idiomas, pipeline ni resultados de benchmarks. Los datos tecnicos que se pueden aportar provienen de la model card del autor y de la metadata del repositorio, y en varios casos habra que indicar "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun la nomenclatura A4B del nombre; detalles no disponibles |
| Parametros totales | 21.683.775 (segun metadata de safetensors del repo; el nombre indica 20B, discrepancia no aclarada) |
| Parametros activos | 4B (segun la nomenclatura A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1, con imatrix/weighted) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base. La nomenclatura "A4B" en el nombre indica que se trata de un modelo de mezcla de expertos con aproximadamente 4.000 millones de parametros activos por token, sobre un total nominal de 20.000 millones. Esta es la convencion habitual en la familia Gemma de Google para sus variantes MoE, aunque no se confirma en la informacion disponible.

Respecto al entrenamiento, no se dispone de datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "it" sugiere un ajuste por instrucciones, y el sufijo "Uncensored" indica que el autor del modelo base (Nitral-AI) ha eliminado o reducido el alineamiento de seguridad. Esta cuantizacion concreta ha sido generada por mradermacher con cuantizacion ponderada (weighted/imatrix), una tecnica que asigna precision de forma no uniforme segun la importancia de cada tensor, lo que mejora la calidad frente a cuantizaciones uniformes del mismo tamano.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la naturaleza "it" del modelo base.
- Razonamiento y respuesta a instrucciones, presumiblemente sin las restricciones de seguridad del modelo original.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Al ser una cuantizacion GGUF, esta pensada para inferencia en CPU y GPU con llama.cpp y derivados, no para entrenamiento.

## Casos de uso

- Inferencia local en equipos con recursos limitados: al tratarse de un modelo MoE con 4B activos y cuantizaciones desde Q2 hasta Q6, puede ejecutarse en equipos de consumo con llama.cpp, lo que permite experimentar con un modelo de 20B totales sin necesidad de GPU de datacenter.
- Despliegue en entornos sin conexion: el formato GGUF y la ausencia de dependencias de servicios en la nube facilitan su uso en sistemas aislados o con requisitos de privacidad estrictos.
- Investigacion sobre alineamiento y seguridad: al ser una version "uncensored", sirve para estudiar el comportamiento de modelos sin filtros de seguridad y comparar con la version alineada.
- Generacion de texto creativo sin restricciones tematicas: el caracter "uncensored" permite explorar narrativa y contenido que los modelos alineados rechazan, con las advertencias eticas correspondientes.
- Pruebas de cuantizacion: las 24 variantes de cuantizacion incluidas permiten evaluar el impacto de la precision en la calidad de salida para un mismo modelo, util en trabajos de investigacion sobre compresion.
- Prototipado de asistentes conversacionales: para desarrolladores que quieran integrar un modelo de gran tamano en una aplicacion local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida. Para un modelo de 20B totales, las cuantizaciones Q4_K_M rondarian los 12-13 GB, Q6_K en torno a 16-17 GB y las variantes Q2/IQ1-IQ2 por debajo de 8 GB. Estas cifras son estimaciones basadas en el tamano nominal, no en mediciones publicadas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) podria alojar cuantizaciones Q5 y Q6; GPUs de 16 GB como la RTX 4080 o A4000 admitirian Q4; GPUs de 8-12 GB requeririan cuantizaciones Q2-IQ3 o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas y medias, segun la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habria que verificar compatibilidad.
- Latencia y throughput: no disponibles. Al ser MoE con 4B activos, el throughput por token deberia ser superior al de un modelo denso de 20B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones completas que permitan una comparacion rigurosa con alternativas. Como referencia estructural, podria compararse con otras variantes de Gemma 4 MoE o con modelos MoE de tamano similar, pero no se dispone de sus cifras en esta ficha.

## Limitaciones y advertencias

- El modelo base es una version "uncensored": no ha pasado por el alineamiento de seguridad habitual, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no hay datos sobre el entrenamiento ni evaluaciones de fidelidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. El modelo base original de Google suele tener licencia Gemma con restricciones de uso, pero esta version derivada no la declara.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Contexto no disponible: se desconoce la ventana maxima, lo que impide planificar casos de uso con documentos largos.
- Discrepancia en el numero de parametros: la metadata indica 21.683.775, muy inferior a los 20.000 millones del nombre; probablemente se refiere a un tensor concreto o a un error de metadata, pero no se puede verificar.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin garantia de mantenimiento ni soporte.
- Es una cuantizacion, no un modelo original: la calidad final depende del proceso de cuantizacion y puede degradarse respecto al modelo en precision completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-20B-A4B-it-Uncensored-i1-GGUF
- Modelo base citado en la model card: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4B-it-Uncensored
