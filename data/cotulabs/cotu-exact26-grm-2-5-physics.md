# cotulabs/CoTu-EXACT26-GRM-2.5-Physics

## Resumen

CoTu-EXACT26-GRM-2.5-Physics es un ajuste fino supervisado (SFT) del modelo base OrionLLM/GRM-2.5, publicado por el colectivo cotulabs. Se trata de un modelo multimodal de tipo image-text-to-text orientado al razonamiento fisico mediante la tecnica de program-of-thought: en lugar de resolver problemas de fisica directamente en lenguaje natural, el modelo esta entrenado para generar programas intermedios que se ejecutan y producen el resultado numerico final. El modelo cuenta con aproximadamente 4.540 millones de parametros y se distribuye en formato safetensors bajo arquitectura declarada qwen3_5 en la libreria transformers.

El interes de esta ficha radica en su especializacion: no es un modelo generalista, sino una variante afinada sobre un modelo de recompensa generativa (GRM, generative reward model) para tareas de fisica con entrada de imagen y texto. La combinacion de vision, razonamiento estructurado y program-of-thought lo situa en el nicho de evaluacion y resolucion de problemas cientificos, no en el de asistentes conversacionales de proposito general.

La relevancia es limitada pero concreta: el modelo esta gated (requiere aceptar condiciones en Hugging Face), tiene un volumen de descargas muy bajo (9 en el momento de la consulta) y solo declara soporte de ingles. Debe tratarse, por tanto, como un artefacto de investigacion o experimentacion, no como un componente listo para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (declarada en tags de transformers); multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Modelo base | OrionLLM/GRM-2.5 (finetune) |
| Metodo de entrenamiento | SFT con TRL; program-of-thought |
| Tamano del repositorio | 9,1 GB |
| Acceso | restringido (gated) |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-11-26 |

## Arquitectura y entrenamiento

El modelo parte de OrionLLM/GRM-2.5, un modelo de recompensa generativa, y se afina mediante SFT con la libreria TRL. La arquitectura declarada es qwen3_5, lo que sugiere una familia transformer con capacidad multimodal (procesa pares imagen-texto), aunque la model card no detalla la configuracion interna de capas, dimensiones ocultas ni el mecanismo de fusion vision-lenguaje. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

La innovacion tecnica declarada es el uso de program-of-thought: el modelo aprende a descomponer un problema de fisica en un programa ejecutable (por ejemplo, expresiones simbolicas o codigo de calculo) antes de emitir la respuesta final. Este enfoque reduce errores aritmeticos frente a la resolucion puramente en lenguaje natural, a costa de depender de un interprete externo para ejecutar los programas generados. No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa, atencion lineal o modos de pensamiento explicitos mas alla de las etiquetas think asociadas al razonamiento.

## Capacidades

- Generacion de texto y razonamiento estructurado sobre problemas de fisica.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto, lo que permite interpretar diagramas, graficos o enunciados escaneados.
- Program-of-thought: genera programas intermedios como paso previo a la respuesta, orientado a calculos fisicos verificables.
- Generacion conversacional (tag conversational) y text-generation como pipeline principal.
- Capacidad de actuar como modelo de recompensa generativa heredada del base GRM-2.5, segun la denominacion del modelo base (no se detalla el protocolo de uso).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al patron program-of-thought; no se documenta un framework de agentes.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: vision (image-text-to-text) y razonamiento fisico; no se declara audio ni thinking mode explicito mas alla de las etiquetas think.

## Casos de uso

- Resolucion de problemas de fisica con enunciados visuales: el modelo recibe una foto de un problema de un libro de texto y genera un programa de calculo antes de dar la solucion, lo que permite verificar el resultado ejecutando el programa en un interprete Python.
- Evaluacion automatica de respuestas cientificas: al derivar de un modelo de recompensa generativa, puede puntuar soluciones de estudiantes comparando su procedimiento con el programa de referencia generado.
- Tutoria educativa en fisica: conversaciones multi-turno en ingles donde el modelo explica el procedimiento paso a paso, adecuado para plataformas de aprendizaje que acepten entrada de imagenes de ejercicios.
- Extraccion de datos de graficos y diagramas: interpretacion de figuras de laboratorio o plots para convertirlos en valores numericos utilizables en calculos posteriores.
- Generacion de codigo de simulacion fisica: produccion de fragmentos de codigo para simulaciones sencillas (cinematica, circuitos, termodinamica basica) a partir de una descripcion textual o una imagen.
- Prototipado de pipelines de razonamiento verificable: uso en investigacion para estudiar como el program-of-thought mejora la precision en dominios cientificos, comparando la salida del programa con la respuesta en lenguaje natural.
- Filtrado y curacion de datasets cientificos: uso como evaluador para descartar problemas mal planteados o soluciones inconsistentes en corpus de fisica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y del codificador visual; en la practica se recomienda reservar 14-16 GB.
- Cuantizacion a 8 bits: en torno a 5-6 GB de pesos, con margen recomendado de 10-12 GB de VRAM total.
- Cuantizacion a 4 bits: alrededor de 3 GB de pesos, viable en GPUs consumer de 8 GB, aunque no se distribuyen pesos GGUF oficiales.
- GPU recomendadas: A100 o H100 para despliegue en fp16 con lotes; RTX 4090 (24 GB) para inferencia comoda en bf16; RTX 3090 (24 GB) equivalente; RTX 4070 Ti o superiores (12-16 GB) para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB con cuantizacion, siempre que se genere la cuantizacion a partir de los safetensors.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir en produccion si la arquitectura qwen3_5 esta soportada por esas herramientas; llama.cpp/Ollama solo si se convierte a GGUF, conversion no publicada.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de los programas generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoTu-EXACT26-GRM-2.5-Physics | 4,54 B | no disponible | imagen-texto | GPL-3.0 | gated en HF |
| OrionLLM/GRM-2.5 (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | HF |
| Qwen2.5-VL-3B | 3 B aprox. | 32 K aprox. | imagen-texto | Apache-2.0 | publico en HF |
| Qwen2.5-VL-7B | 7 B aprox. | 32 K aprox. | imagen-texto | Apache-2.0 | publico en HF |

La comparativa con Qwen2.5-VL se ofrece como referencia de categoria (modelos multimodales de tamano similar), no como equivalencia funcional: CoTu esta especializado en fisica y program-of-thought, mientras que Qwen2.5-VL es un modelo generalista. Los datos de contexto y licencia de Qwen2.5-VL corresponden a su model card publica; los del modelo base OrionLLM/GRM-2.5 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; integrar el modelo en productos propietarios puede exigir liberar el codigo derivado. Revisar con asesoria legal antes de uso comercial.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face; no es descargable de forma anonima.
- Solo ingles declarado: no hay soporte verificado de castellano ni de otros idiomas.
- Especializacion estrecha: afinado para fisica con program-of-thought; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al de modelos generalistas.
- Dependencia de interprete externo: el program-of-thought requiere ejecutar el codigo generado, lo que introduce riesgos de seguridad (sandbox obligatorio) y de fallo si el programa es incorrecto.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; en dominios cientificos, una respuesta plausible pero incorrecta es especialmente peligrosa.
- Sesgos conocidos: no documentados en la informacion disponible.
- Volumen de adopcion muy bajo (9 descargas, 0 likes): sin validacion comunitaria, sin issues reportados y sin garantias de mantenimiento.
- Longitud de contexto desconocida: no se puede planificar su uso en documentos largos sin medirla empiricamente.
- No se publican cuantizaciones oficiales ni resultados de benchmarks: el coste de validacion recae enteramente en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cotulabs/CoTu-EXACT26-GRM-2.5-Physics
- Modelo base: https://huggingface.co/OrionLLM/GRM-2.5
- Paper referenciado en los tags (arXiv:2607.14735): https://arxiv.org/abs/2607.14735
- Perfil del autor: https://huggingface.co/cotulabs
- Libreria TRL (entrenamiento SFT): https://github.com/huggingface/trl
- Libreria transformers: https://github.com/huggingface/transformers
