# benANONYMOUS/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX es una cuantizacion hibrida en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario benANONYMOUS (cuantizador identificado como heabsy). El modelo base es un transformer de tipo MoE (mixture of experts) con 748.494.643.824 parametros totales, y esta variante aplica una estrategia de cuantizacion mixta y sensible a capas: comprime agresivamente los expertos enrutados mientras mantiene mayor precision en atencion, indexer, embeddings y capas de salida. El resultado son dos builds, IQ1 (~2,10 BPW, ~196,5 GB) e IQ3 (~3,19 BPW, ~298,4 GB), pensadas para inferencia local con un sistema de memoria por niveles que reparte los pesos entre VRAM, RAM y NVMe SSD.

La variante "Uncensored" parte de un fork abliterated (heabsy/DeepSeek-V4.1-Flash-1214-Uncensored) al que se han eliminado la mayoria de los rechazos integrados. El modelo se distribuye bajo la Heabsy Model License, con acceso condicionado por aceptacion de licencia, y soporta entrada de imagen y texto (pipeline image-text-to-text). Su relevancia actual radica en que permite ejecutar un MoE de casi 750.000 millones de parametros en equipos de consumo mediante cuantizacion extrema y streaming desde SSD, a costa de un throughput muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF hibrida IQ1 (~2,10 BPW) e IQ3 (~3,19 BPW) |
| Idiomas soportados | en, zh, ja (la ficha del Hub indica en y multilingual) |
| Licencia | Heabsy Model License (el campo license del Hub figura como unlicense) |
| Formato de pesos | GGUF (repo de 2432,2 GB con multiples shards) |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo mixture of experts con 748.494.643.824 parametros totales. La model card de esta cuantizacion no detalla el numero de parametros activos, la composicion del dataset de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo original. La cuantizacion emplea una estrategia mixta por capas: los expertos enrutados se comprimen de forma agresiva, mientras que componentes compartidos, de atencion, indexer, embeddings y salida conservan mayor precision, con el objetivo de preservar el razonamiento y el uso de herramientas. Se mencionan tecnicas imatrix (matriz de importancia) y una arquitectura de memoria por niveles (VRAM + RAM + NVMe) con tablas Engram y pesos mapeados en disco.

La model card tambien hace referencia a dos runtimes de inferencia denominados "Maya" y "Strata", y a un modelo auxiliar "Maya-XS 1017", sin especificar en la informacion disponible su arquitectura ni su relacion exacta con el modelo base. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles, chino y japones.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y uso de herramientas: la cuantizacion busca preservar el comportamiento de tool-use del modelo base, aunque no se documentan detalles de function calling.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Modo "uncensored": se han eliminado la mayoria de los rechazos integrados del modelo base.
- Inferencia local con reparto de pesos entre GPU, RAM y SSD.

## Casos de uso
- Inferencia local de un MoE de gran tamano en estaciones de trabajo con 32-128 GB de RAM y GPU de 8-24 GB: el modelo se ejecuta con streaming de expertos desde NVMe, adecuado para experimentacion y prototipado sin infraestructura de datacenter.
- Asistencia conversacional multilingue (en/zh/ja): util para equipos que necesitan un unico modelo para interacciones en esos tres idiomas, aunque el contexto disponible no esta documentado.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o preguntas sobre imagenes en entornos locales.
- Investigacion sobre cuantizacion extrema: los builds IQ1 e IQ3 sirven como referencia para estudiar el impacto de BPW bajo en modelos MoE de gran escala.
- Evaluacion de arquitecturas de memoria por niveles: util para probar runtimes (Maya, Strata) que combinan VRAM, RAM y SSD en cargas de modelos de cientos de GB.
- Generacion de contenido sin filtros de rechazo: escenarios de investigacion o creacion donde se requiere un modelo abliterated, siempre respetando las restricciones de la licencia.
- Pruebas de rendimiento en hardware de consumo: las proyecciones de 3-20 tok/s permiten planificar despliegues de baja concurrencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente proyecciones de throughput de decodificacion (modeladas, no medidas en estos ficheros) y puntos de referencia publicados de otros modelos y configuraciones:

| Hardware | Runtime | IQ1 (proyeccion) | IQ3 (proyeccion) |
|---|---|---:|---:|
| 32 GB RAM / 8 GB VRAM | Strata | 4-7 tok/s | 3-5 tok/s |
| 32 GB RAM / 8 GB VRAM | Maya | 5-8 tok/s | 3-6 tok/s |
| 64 GB RAM / 16 GB VRAM | Strata | 7-12 tok/s | 5-9 tok/s |
| 64 GB RAM / 16 GB VRAM | Maya | 8-14 tok/s | 6-10 tok/s |
| 128 GB RAM / 24 GB VRAM | Strata | 10-17 tok/s | 8-14 tok/s |
| 128 GB RAM / 24 GB VRAM | Maya | 12-20 tok/s | 9-15 tok/s |

Puntos de referencia publicados (otras maquinas y cuantizaciones, no comparables directamente):

| Runtime / configuracion | Decodificacion reportada |
|---|---:|
| Strata · RTX 3060 12 GB + 46 GB RAM · DeepSeek 2.00 bpw | ~6-9 tok/s |
| Strata · RTX 5070 12 GB + 64 GB RAM · DeepSeek 2.00 bpw | ~5 tok/s |
| Maya · 2x V100 16 GB + 128 GB RAM · Maya-XS 1017 | 32,0 tok/s |
| Maya · 1x V100 32 GB + 128 GB RAM · Maya-XS 1017 | 23,5-24,5 tok/s |

## Requisitos de hardware
- VRAM estimada: no es posible cargar el checkpoint completo en VRAM; el diseno exige reparto por niveles. Perfiles de ejemplo de la model card: 8 GB VRAM + 32 GB RAM (perfil muy dependiente de SSD), 16 GB VRAM + 64 GB RAM y 24 GB VRAM + 128 GB RAM.
- GPU recomendadas: no se especifican modelos concretos; los puntos de referencia mencionan RTX 3060 12 GB, RTX 5070 12 GB y V100 de 16 y 32 GB.
- Cabe en GPU de consumo solo con streaming desde SSD y RAM; un 8 GB + 32 GB RAM es un objetivo "SSD-heavy", no todo en memoria.
- Opciones de despliegue: runtimes Maya y Strata (mencionados en la model card); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: segun las proyecciones, 3-20 tok/s en funcion del hardware y del build IQ1/IQ3; sistemas con SSD lento o contextos largos pueden quedar por debajo de esos rangos.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) con parametros, contexto, rendimiento y licencia que permitan una comparativa fiable.

## Limitaciones y advertencias
- El modelo es una variante "uncensored"/abliterated: se han eliminado la mayoria de los rechazos integrados, lo que aumenta el riesgo de generar contenido inapropiado o danino.
- La licencia Heabsy Model License prohibe contenido sexual con menores, contenido intimo de personas reales sin consentimiento, actividades ilegales y ataques a sistemas sin autorizacion; tambien prohibe ofrecerlo como API alojada de pago o listarlo en un router sin licencia separada de Heabsy.
- El campo license del Hub figura como "unlicense" mientras la licencia declarada es "heabsy-model-license": existe ambiguedad que conviene verificar antes de uso comercial.
- La cuantizacion IQ1 (2,10 BPW) implica perdida de calidad frente al modelo base; no hay benchmarks que cuantifiquen esa degradacion.
- El rendimiento depende criticamente del ancho de banda y la latencia del NVMe, de la CPU y del runtime; los rangos de tok/s son proyecciones, no mediciones.
- No se dispone de datos sobre longitud de contexto, parametros activos, sesgos conocidos ni riesgo de alucinacion especifico.
- El repo ocupa 2432,2 GB, lo que exige un espacio en disco muy elevado.
- La model card declara inference: false, por lo que el uso requiere runtimes externos no documentados en detalle.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork uncensored del modelo base: heabsy/DeepSeek-V4.1-Flash-1214-Uncensored (referenciado en la model card; no se proporciona URL directa)
