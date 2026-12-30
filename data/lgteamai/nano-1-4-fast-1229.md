# LGTEAMai/Nano-1.4-Fast-1229

## Resumen

Nano-1.4-Fast-1229 es un modelo de lenguaje compacto de tipo chat, desarrollado por LGTEAMai, que se publica como actualizacion del anterior Nano 1.4-Fast. Con 594,3 millones de parametros y una ventana de contexto de 8192 tokens, esta disenado para ejecutarse en entornos con recursos limitados, incluyendo dispositivos de consumo, manteniendo capacidades de conversacion y razonamiento adaptativo. El modelo es bilingue (ingles y ruso) y se distribuye con pesos abiertos bajo licencia Apache 2.0.

La relevancia de esta version radica en las mejoras sustanciales frente a la iteracion anterior, especialmente en tareas de aritmetica, problemas verbales, generacion de codigo y conocimiento general. El modelo incorpora un mecanismo de razonamiento adaptativo mediante etiquetas think que se activa en tareas de matematicas, logica y programacion. Su arquitectura es un transformer estandar de tipo Llama (LlamaForCausalLM), lo que facilita su carga directa con la libreria transformers y su integracion en el ecosistema existente.

Al tratarse de un modelo de menos de 600 millones de parametros, su propuesta de valor se centra en la eficiencia y la facilidad de despliegue en hardware modesto, asi como en la disponibilidad de cuantizaciones GGUF y pesos nativos en formato .nnfy para herramientas como llama.cpp, LM Studio, Ollama y Nanonify.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (LlamaForCausalLM) |
| Parametros totales | 594.334.080 (594,3M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio separado; pesos nativos .nnfy |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF, .nnfy |

## Arquitectura y entrenamiento

Nano-1.4-Fast-1229 emplea una arquitectura transformer estandar de tipo Llama (LlamaForCausalLM) con 594,3 millones de parametros en precision bfloat16. El modelo se carga directamente con transformers sin necesidad de implementaciones personalizadas, lo que simplifica su integracion. Incorpora un mecanismo de razonamiento adaptativo que genera un bloque delimitado por etiquetas think en tareas de matematicas, logica y programacion, y que se omite en consultas conversacionales sencillas.

Los detalles sobre el conjunto de datos de entrenamiento, el numero de tokens procesados, la composicion del dataset, el tokenizador interno y las recetas de entrenamiento no han sido divulgados por el autor. La model card indica explicitamente que se trata de pesos abiertos y no de codigo completamente abierto. No hay informacion disponible sobre el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento adaptativo mediante etiquetas think en tareas de matematicas, logica y programacion.
- Aritmetica basica y problemas verbales de velocidad (segun los resultados declarados en NMAC v1.0).
- Generacion de codigo Python ejecutable (con un 40,0% de exito declarado en NMAC v1.0).
- Conocimiento general y cientifico en tareas de opcion multiple (ARC, SciQ, HellaSwag, PIQA, Winogrande).
- Conversacion multi-turno dentro de la ventana de contexto de 8192 tokens.
- No dispone de tool calling, acceso a internet ni memoria entre conversaciones.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en memoria de GPUs de consumo y puede gestionar conversaciones multi-turno de hasta 8192 tokens, adecuado para aplicaciones de chat local sin dependencia de la nube.
- Resolucion de problemas aritmeticos y verbales en aplicaciones educativas: el modo de razonamiento adaptativo permite mostrar el proceso de calculo en tareas de suma, resta y problemas de velocidad.
- Generacion asistida de codigo Python en entornos de prototipado: con un 40,0% de exito en tareas ejecutables de NMAC v1.0, es util como apoyo en tareas sencillas de scripting, siempre con verificacion manual.
- Traduccion y asistencia bilingue ingles-ruso: el soporte nativo de ambos idiomas permite tareas de reescritura, resumen y conversacion en contextos bilingues.
- Clasificacion y respuesta a preguntas de conocimiento cientifico: los resultados en SciQ (88,3%) indican cierta solidez en preguntas de ciencia basica de opcion multiple.
- Investigacion sobre modelos pequenos y eficiencia: la disponibilidad de pesos en safetensors, GGUF y .nnfy lo convierte en una plataforma para experimentar con cuantizacion y despliegue en hardware modesto.
- Chat local con LM Studio, Ollama o llama.cpp: las cuantizaciones GGUF facilitan la ejecucion en portatiles y equipos de sobremesa sin GPU dedicada de gran capacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Nano 1.4-Fast | Nano-1.4-Fast-1229 | Delta |
|---|---:|---:|---:|
| ARC-Easy | 50,6% | 53,2% | +2,6% |
| ARC-Challenge | 29,7% | 31,2% | +1,5% |
| HellaSwag | 32,7% | 37,6% | +4,9% |
| PIQA | 61,3% | 66,2% | +4,9% |
| SciQ | 86,6% | 88,3% | +1,7% |
| Winogrande | 52,6% | 53,4% | +0,8% |
| NMAC v1.0 | 22,9% | 60,0% | +37,1% |

En NMAC v1.0, el modelo resuelve 21 de 35 tareas (60,0%): 90,0% en aritmetica (suma y resta), 80,0% en problemas verbales de velocidad y 40,0% en Python ejecutable.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,2 GB de pesos mas memoria de activaciones y cache KV para 8192 tokens; en la practica, entre 1,5 y 2,5 GB segun la longitud de las secuencias.
- Con cuantizacion GGUF (por ejemplo, Q4_K_M), el uso de memoria puede bajar a alrededor de 400-600 MB, lo que permite ejecucion en CPU y en GPUs de gama de entrada.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; tambien funciona en A100, H100 o RTX 4090, aunque el modelo esta claramente sobredimensionado para esas tarjetas.
- Cabe en GPU de consumo y en equipos sin GPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (safetensors, bfloat16), llama.cpp y LM Studio u Ollama mediante GGUF, Nanonify y NanoChat mediante .nnfy, y text-generation-inference.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, Nano-1.4-Fast-1229 compite en el segmento de modelos sub-1000M, donde el ecosistema ofrece alternativas como Qwen2.5-0.5B, SmolLM2-360M o Gemma-2-2B; sin embargo, no se dispone de resultados comparativos oficiales frente a esos modelos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Nano-1.4-Fast-1229 | 594,3M | 8192 | en, ru | Apache 2.0 |
| Qwen2.5-0.5B | no disponible | no disponible | no disponible | no disponible |
| SmolLM2-360M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion compacto: puede cometer errores factuales, aritmeticos y de programacion; se recomienda verificar siempre las respuestas importantes.
- No tiene acceso a internet, no soporta tool calling ni mantiene memoria entre conversaciones.
- No es adecuado para decisiones medicas, legales, financieras ni de seguridad critica.
- La model card lo describe como "pesos abiertos" y no como "codigo completamente abierto": los datos de entrenamiento, el tokenizador interno y las recetas de entrenamiento no se han divulgado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso del autor sobre la falta de transparencia en el proceso de entrenamiento.
- Los benchmarks declarados no han sido verificados de forma independiente (verified: false en el model-index).
- El soporte de idiomas se limita a ingles y ruso; el rendimiento en castellano u otros idiomas no esta documentado.
- Los resultados de razonamiento y codigo son modestos (40,0% en Python ejecutable en NMAC v1.0), por lo que no debe usarse como unico generador de codigo en produccion.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en conocimiento factual fuera de los dominios evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229
- Cuantizaciones GGUF: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229-GGUF
- Pesos nativos .nnfy: https://huggingface.co/LGTEAMai/Nano-1.4-Fast-1229-NNFY
- Nanonify (repositorio): https://github.com/lgteamai/nanonify
- NanoChat: https://nanochat.lgteamai.xyz
- Sitio del autor: https://lgteamai.xyz
- Benchmark NMAC v1.0: https://lgteamai.xyz/benchmarks/nmac
