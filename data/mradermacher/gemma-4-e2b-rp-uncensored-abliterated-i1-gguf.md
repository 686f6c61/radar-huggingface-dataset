# mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Gemma-4-E2B-RP-Uncensored-Abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia Gemma 4 de Google, orientado a roleplay (RP) y con las capas de rechazo eliminadas mediante la tecnica de "abliteration", que modifica los pesos para suprimir el comportamiento de negativa aprendido durante el alineamiento. El modelo base del que parte esta cuantizacion es el publicado por el usuario master-is-six.

La relevancia de esta ficha es limitada y conviene ser transparente: el repositorio no incluye model card descriptiva mas alla de los metadatos tecnicos de la cuantizacion, no dispone de pipeline declarado, no especifica licencia ni idiomas soportados, y registra cero descargas y cero likes en el momento de la consulta. El dato de parametros totales reportado en safetensors (1.356.162) resulta incoherente con el nombre del modelo, que sugiere una variante E2B de la familia Gemma 4, por lo que debe tratarse con cautela.

El interes practico se reduce a usuarios que quieran ejecutar localmente una variante sin censura de un modelo Gemma pequeno mediante llama.cpp u Ollama, asumiendo las limitaciones de informacion y los riesgos asociados a los modelos "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Gemma 4, segun el nombre del modelo); detalles no disponibles |
| Parametros totales | 1.356.162 segun safetensors (dato incoherente con la denominacion E2B; no disponible con fiabilidad) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix/weighted) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de su pertenencia nominal a la familia Gemma 4. El nombre "E2B" sugiere una variante de la linea Gemma con un tamano de parametros reducido, pero el repositorio no aporta detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni tipo de normalizacion.

Respecto al entrenamiento, la model card unicamente documenta el proceso de cuantizacion: se trata de cuantizaciones "weighted/imatrix" generadas con la herramienta de mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). No hay informacion sobre el dataset de entrenamiento original, el proceso de alineamiento (RLHF/DPO), ni sobre la tecnica concreta de abliteration aplicada al modelo base. El termino "RP" indica un ajuste orientado a roleplay, y "Uncensored-Abliterated" indica la supresion de la direccion de rechazo en el espacio de activaciones o pesos, pero no se detalla el metodo.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y narrativa, segun la denominacion del modelo.
- Comportamiento sin censura en principio, al haberse aplicado abliteration sobre el modelo base; el alcance real no esta documentado.
- Capacidades de razonamiento, codigo o matematicas: no disponibles de forma verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion local en CPU y GPU mediante el formato GGUF y el ecosistema llama.cpp.

## Casos de uso

- Roleplay conversacional local: el modelo esta etiquetado como RP, por lo que su uso previsto es mantener dialogos de personaje en entornos de escritorio o servidores propios, ejecutandolo con llama.cpp u Ollama a partir de las cuantizaciones Q4_K_M o Q5_K_M.
- Experimentacion con tecnicas de abliteration: investigadores interesados en medir el efecto de la supresion del rechazo pueden comparar las respuestas de esta variante con las del modelo Gemma original, usando las distintas cuantizaciones para reproducir el comportamiento en diferentes niveles de precision.
- Prototipado de narrativa interactiva: escritores y disenadores de juegos pueden integrar el modelo en motores de ficcion interactiva que requieran respuestas sin filtros tematicos, siempre que el despliegue sea local y controlado.
- Evaluacion de cuantizaciones GGUF: el repositorio ofrece un catalogo amplio de niveles (desde IQ1_S hasta Q6_K), lo que permite estudiar el compromiso entre calidad y tamano en un mismo modelo base.
- Pruebas de despliegue en hardware modesto: al tratarse presumiblemente de un modelo pequeno, puede servir para validar pipelines de inferencia con llama.cpp en equipos sin GPU dedicada.
- Analisis de riesgos de modelos sin alineamiento: equipos de seguridad pueden usar esta variante como muestra para estudiar comportamientos no filtrados y disenar contramedidas o politicas de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que el numero de parametros reportado es incoherente. Si el modelo corresponde realmente a una variante E2B de Gemma 4 (del orden de 2.000 millones de parametros), las cuantizaciones Q4_K_M ocuparian aproximadamente 1,5-2 GB y las Q6_K en torno a 2,5 GB; estas cifras son estimaciones, no datos confirmados.
- GPU recomendadas: no disponibles. Para un modelo de ese orden bastaria una GPU consumer con 4-8 GB de VRAM, como una RTX 3060 o superior, pero no hay confirmacion.
- Compatibilidad con GPU consumer: probable si se confirma el tamano E2B; no verificable con los datos del repositorio.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para GGUF, aunque algunos forks permiten su carga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF (este) | no disponible con fiabilidad | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Gemma 4 E2B (modelo original de Google) | del orden de 2B (segun denominacion) | no disponible | licencia Gemma | safetensors, GGUF | Hugging Face, amplia difusion |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B totales, 3B activos (MoE) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | 9B | no disponible | no disponible | GGUF | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento para ninguno de los modelos en la informacion proporcionada, y las diferencias de tamano y arquitectura (denso frente a MoE) condicionan cualquier comparacion.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay informacion sobre licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Incoherencia en el dato de parametros (1.356.162 en safetensors frente a la denominacion E2B), que sugiere un problema en los metadatos o en el proceso de publicacion.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Riesgo elevado de alucinacion y de respuestas de baja calidad, habitual en modelos pequenos y en variantes abliterated que pierden parte de la calibracion del alineamiento.
- La abliteration suprime los rechazos, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; no debe desplegarse en aplicaciones de cara al publico sin filtros adicionales.
- Licencia no declarada: no se puede asumir uso comercial permitido; el modelo base Gemma tiene su propia licencia que probablemente se hereda, pero no esta confirmado.
- Sesgos desconocidos: al no documentarse el dataset ni el proceso de ajuste, no es posible evaluar sesgos de genero, raza, idioma o cultura.
- Idiomas no confirmados: no hay garantia de soporte del castellano ni de otros idiomas distintos del ingles.
- Fecha de publicacion futura (diciembre de 2026) y actualizacion inmediata: repositorio recien creado, sin historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-RP-Uncensored-Abliterated-i1-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub de mradermacher: https://github.com/mradermacher
- Pagina de solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de otra cuantizacion del mismo autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Perfil del autor en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
