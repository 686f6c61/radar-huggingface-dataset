# mradermacher/NLE-1.0-i1-GGUF

## Resumen

NLE-1.0-i1-GGUF es la distribucion en formato GGUF del modelo NLE-1.0, un modelo de lenguaje afinado especificamente para ingenieria de redes y entornos Cisco IOS-XE. El modelo original lo desarrolla el usuario a290 de Hugging Face, y esta version cuantizada la publica mradermacher, conocido por producir cuantizaciones de alta calidad con ficheros imatrix. El modelo parte de una base de aproximadamente 8.950 millones de parametros y se ha afinado mediante LoRA sobre el dataset allenai/tulu-3-sft-mixture, lo que lo orienta a tareas conversacionales y de asistencia tecnica en el dominio de redes.

La relevancia de esta ficha reside en que se trata de un modelo de nicho (network engineering) empaquetado en multiples niveles de cuantizacion, desde IQ1_S (3,0 GB) hasta Q6_K (7,5 GB), lo que permite desplegarlo en hardware muy diverso, incluido hardware de consumo. La model card del cuantizador menciona que se trata de un modelo de vision, si bien no se aportan detalles adicionales sobre la arquitectura multimodal ni sobre los ficheros mmproj en la informacion disponible.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el idioma declarado es unicamente el ingles. La informacion publica sobre arquitectura interna, contexto y datos de entrenamiento es escasa, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base a290/NLE-1.0; probablemente transformer, sin confirmar) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizaciones i1 con imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base a290/NLE-1.0 en la documentacion proporcionada. Por el numero de parametros (8,95 mil millones) y el ecosistema de herramientas empleado (transformers, GGUF, llama.cpp), es plausible que se trate de un transformer decoder-only, pero este dato no se confirma en la model card. El modelo se ha afinado mediante LoRA (la etiqueta lo indica explicitamente) sobre el dataset allenai/tulu-3-sft-mixture, una mezcla de datos de instruccion supervisada de amplia cobertura. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con fichero imatrix (marcadas como i1), lo que mejora la calidad respecto a cuantizaciones estaticas de tamano equivalente. Se ofrece ademas un fichero imatrix independiente (0,1 GB) para que el usuario pueda generar sus propias cuantizaciones. La model card menciona que se trata de un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico hermano, pero no se aportan mas detalles.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia tecnica.
- Conocimiento especializado en redes y entornos Cisco IOS-XE (etiquetas networking, network-engineering, ios-xe).
- Capacidad de seguir instrucciones gracias al ajuste sobre tulu-3-sft-mixture.
- Posible soporte de vision segun la model card del cuantizador, aunque sin documentacion adicional disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente de configuracion de routers Cisco: el modelo puede responder consultas sobre sintaxis de comandos IOS-XE y ayudar a redactar configuraciones, aprovechando su ajuste especifico en dominios de red.
- Soporte tecnico de nivel 1 en redes: gestion de conversaciones multi-turno con operadores o tecnicos que necesitan resolver dudas de configuracion, siempre que el contexto disponible sea suficiente.
- Documentacion tecnica asistida: generacion de borradores de runbooks, procedimientos y notas de cambios para equipos de red.
- Formacion interna: creacion de preguntas y explicaciones sobre conceptos de networking para personal junior.
- Despliegue en local o en el borde: gracias a las cuantizaciones de 3,0 a 7,5 GB, puede ejecutarse en estaciones de trabajo o servidores modestos sin depender de la nube, util en entornos con requisitos de confidencialidad.
- Prototipado rapido con llama.cpp u Ollama: al estar en GGUF, permite integrar un asistente de redes en herramientas internas con esfuerzo minimo de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB (IQ1_S) hasta 7,5 GB (Q6_K) solo para los pesos; hay que anadir el espacio para el contexto KV.
- Cuantizaciones recomendadas por el autor: Q4_K_M (5,8 GB) como opcion equilibrada y rapida; Q5_K_M (6,6 GB) y Q6_K (7,5 GB) para mayor calidad.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4080, RTX 4090) puede ejecutar las cuantizaciones de 4 a 6 bits; para las de 1 a 3 bits basta con 4-6 GB.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI (no confirmado para esta arquitectura concreta).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion rigurosa. Se ofrece una comparacion estructural con alternativas genericas de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NLE-1.0-i1-GGUF | ~8,95 mil millones | no disponible | Apache 2.0 | GGUF (i1) | Ajustado a redes/IOS-XE, solo ingles |
| Modelos genericos de ~8B (p. ej. familia Llama 3 8B) | ~8 mil millones | 8k-128k segun version | licencia propia | safetensors, GGUF | Proposito general, multilingue |
| Modelos de ~7-9B especializados en dominio | variable | variable | variable | variable | Depende del dominio y del ajuste |

La comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Dominio acotado: el ajuste esta orientado a redes e IOS-XE, por lo que puede degradarse en tareas generales fuera de ese ambito.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar comandos o sintaxis de configuracion incorrectos; es imprescindible validar cualquier salida antes de aplicarla en produccion.
- Sesgos: no se documentan sesgos conocidos, pero el dataset de ajuste (tulu-3-sft-mixture) puede introducir sesgos propios de los datos de instruccion.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el autor las describe como opciones de emergencia.
- Vision: la model card menciona que es un modelo de vision, pero no se documentan los ficheros mmproj ni su uso; no debe asumirse soporte multimodal sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/NLE-1.0-i1-GGUF
- Modelo base: https://huggingface.co/a290/NLE-1.0
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/NLE-1.0-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NLE-1.0-i1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
