# chenyumo/MoziAier-27B-TQ

## Resumen

MoziAier 27B-TQ es un modelo de lenguaje denso de 27.000 millones de parámetros publicado por el usuario chenyumo en Hugging Face, distribuido como cuantización ternaria (pesos restringidos a los valores -1, 0 y +1) en formato GGUF para el motor llama.cpp. Su modelo base declarado es Qwen/Qwen3.8-27B, y los pesos ternarios proceden, según la model card, de PrismML Ternary-Bonsai-2.5-27B. La propuesta central es comprimir un modelo de 27B hasta unos 5,80 GiB de pesos, de modo que una única GPU de 16 GB pueda ejecutar una ventana de contexto de hasta 256K tokens con caché KV cuantizada en q4_0.

El modelo se presenta como una solución para despliegue local privado con contexto largo y alto rendimiento de decodificación, con soporte de visión mediante un proyector multimodal separado (mmproj en Q8_0, unos 600 MB) y decodificación especulativa MTP (multi-token prediction) que, según el autor, aporta una mejora de rendimiento de en torno al 29,4 % en su protocolo antiguo y alcanza 80,5 tok/s en una Radeon AI PRO R9700 con Vulkan. Está orientado a chino e inglés, con preferencia por el chino, y se distribuye bajo licencia Apache-2.0.

La relevancia actual del modelo radica en la combinación de tres factores poco habituales: cuantización ternaria real (no 4-bit), contexto de 256K en hardware de consumo y un esquema de razonamiento estructurado propio del autor (denominado "siete dimensiones" y "Agent LOOP") que el modelo emite como salida textual. Conviene señalar que el recuento de parámetros reportado en los metadatos de safetensors (460.730.096) no concuerda con el tamaño declarado de 27B, lo que constituye una discrepancia relevante para cualquier evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B), con capa MTP; atención GQA de 24 cabezas y 4 cabezas KV |
| Parametros totales | 27B (según model card); los metadatos de safetensors indican 460.730.096, dato inconsistente |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K (262.144 tokens) máximo |
| Tipos de cuantizacion | Ternaria (-1 / 0 / +1) en contenedor PTQ1.0 (GGUF type 143); proyector visual en Q8_0; caché KV en q4_0 |
| Idiomas soportados | Chino (zh) e inglés (en), con preferencia por el chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos principales de 6.232.822.592 bytes (5,80 GiB) y mmproj de 600 MB |
| Capas | 65 (incluida la capa MTP) |
| Dimension oculta / FFN | 5.120 / 17.408 |
| Tamano del repositorio | 23,0 GB |
| Motor de inferencia | Build específico de llama.cpp con soporte ternario (linaje Prism, MIT); la versión oficial no lo soporta |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso derivado de Qwen3.8-27B, con 65 capas (una de ellas correspondiente a la cabeza MTP), atención con grouped-query attention de 24 cabezas de consulta y 4 cabezas de clave-valor, dimensión oculta de 5.120 y FFN de 17.408. La cuantización ternaria se aplica mediante post-training quantization en un contenedor propietario PTQ1.0 (tipo GGUF 143), que restringe los pesos principales a tres valores posibles y reduce el peso del modelo a 5,80 GiB. Los pesos ternarios proceden, según la model card, de PrismML Ternary-Bonsai-2.5-27B, también Apache-2.0.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card describe un comportamiento de razonamiento estructurado aprendido (denominado "siete dimensiones") que el modelo emite como texto: primero una línea de clasificación de tarea y después un desarrollo de 2, 5 o 7 dimensiones según la complejidad, con un bucle iterativo de agente (ejecución, evaluación, ajuste y verificación) para tareas complejas. También incorpora decodificación especulativa MTP con una capa conservada en Q5_0 (278 MB), configurada con `--spec-type draft-mtp --spec-draft-n-max 1`.

## Capacidades

- Generación de texto y razonamiento estructurado con salida en formato de "siete dimensiones" y bucle de agente para tareas complejas.
- Generación de código y resolución de tareas de desarrollo en varios pasos, con soporte declarado de tool calling y formato de llamada a herramientas parseable por frameworks de agentes.
- Capacidad multimodal de visión mediante proyector mmproj Q8_0: lectura de capturas de pantalla, gráficos y documentos escaneados.
- Contexto largo de hasta 256K tokens, adecuado para libros completos, contratos extensos o bases de código medianas.
- Multilingüe limitado a chino e inglés, con preferencia por el chino.
- Decodificación especulativa MTP con ganancia declarada de rendimiento (hasta 80,5 tok/s en R9700 con Vulkan).
- Comportamiento declarado de rechazo a la fabricación cuando no dispone de información, respondiendo que no puede verificarla.
- Soporte de razonamiento multi-paso y planificación por fases con criterios de aceptación por etapa.

## Casos de uso

- Análisis de documentos largos en local: con 256K tokens de contexto y pesos de 5,80 GiB, el modelo puede procesar un libro completo, un contrato o un expediente extenso en una sola GPU de 16 GB, sin enviar datos a servicios externos.
- Asistente de atención al cliente multi-turno: la ventana de 256K permite mantener historiales largos y contexto de producto sin truncar, y el formato de tool calling facilita la integración con sistemas de ticketing o CRM.
- Agente de código en pipelines de CI/CD: el soporte de tool calling y de razonamiento por fases permite encadenar lectura de repositorio, propuesta de parche y verificación, con salida estructurada que un orquestador externo puede interpretar.
- Análisis de documentación técnica con imágenes: el proyector mmproj Q8_0 permite extraer datos de diagramas, capturas y PDF escaneados junto con el texto, útil en auditoría técnica o soporte de ingeniería.
- Despliegue privado en estaciones de trabajo con GPU de consumo: al caber en 16 GB con caché KV cuantizada, es viable en equipos con RTX 4090, Radeon AI PRO R9700 o similares, sin depender de la nube.
- Procesamiento por lotes de corpus bilingües chino-inglés: la preferencia por el chino y el soporte de inglés lo hacen adecuado para traducción, resumen y extracción de información en corpus mixtos.
- Prototipado de agentes con razonamiento explícito: la salida en "siete dimensiones" y el bucle de agente permiten depurar la traza de razonamiento y ajustar la orquestación sin modificar el modelo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí incluye métricas de rendimiento de inferencia:

| Metrica | Valor declarado |
|---|---|
| Decodificacion en R9700 (Vulkan, 250K, script puro) | 79,6 tok/s |
| Decodificacion en R9700 (Vulkan, 250K, Studio con proyector visual) | 80,5 tok/s |
| Decodificacion en 8060S (misma configuracion) | 41,8 tok/s |
| Ganancia de MTP (protocolo antiguo) | 47,3 → 61,2 tok/s (+29,4 %), tasa de aceptacion 57,19 % |
| Uso de memoria a 250K (total) | 12,89 GB (pesos 6,23 GB, cache KV 5,87 GB, proyector 0,63 GB, overhead 0,16 GB) |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,89 GB para contexto de 250K con caché KV q4_0 y proyector visual; el peso principal solo ocupa 5,80 GiB, por lo que contextos menores reducen sustancialmente el requisito.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) para la configuración medida a máxima velocidad; Radeon 8060S para 41,8 tok/s; tarjetas de 16 GB en general para contexto completo.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 4090, RTX 4080, Radeon de 16 GB), siempre con caché KV cuantizada y flash-attn activado.
- Opciones de despliegue: llama.cpp con build específico para pesos ternarios (la versión oficial no los soporta); llama-server con `--jinja`, `--flash-attn on`, `--cache-type-k q4_0 --cache-type-v q4_0`, `--parallel 1` y `--spec-type draft-mtp --spec-draft-n-max 1`. No se mencionan vLLM, TGI ni Ollama como compatibles.
- Latencia y throughput: 79,6-80,5 tok/s en R9700 con Vulkan y 41,8 tok/s en 8060S; el autor advierte que las cifras de velocidad y las de evaluación de capacidades usan backends distintos (Vulkan frente a ROCm 7.13) y no deben intercambiarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| MoziAier 27B-TQ | 27B denso | 256K | GGUF ternario (5,80 GiB) | Apache-2.0 | Requiere build específico de llama.cpp; visión vía mmproj |
| MoziAier 9B-TQ (misma serie) | 9B denso | 256K | GGUF ternario | Apache-2.0 | MTP con rendimiento negativo (-13,7 %); menor tamaño |
| MoziAier 35B (misma serie) | 35B denso | no disponible | GGUF | Apache-2.0 | Mayor capacidad pero mayor umbral de hardware |
| Versión Q4_K_M del mismo modelo | 27B denso | 256K | GGUF Q4_K_M (13,7 GB) | Apache-2.0 | El doble de tamaño y decodificación más lenta según el autor |

No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros de los metadatos de safetensors (460.730.096) no concuerda con el tamaño declarado de 27B; conviene verificar la integridad del modelo antes de usarlo en producción.
- Requiere un build no oficial de llama.cpp con soporte ternario; la versión estándar no puede cargar los pesos, lo que limita la portabilidad y el soporte de la comunidad.
- Idiomas limitados a chino e inglés, con preferencia por el chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card afirma un comportamiento de rechazo a la fabricación, pero no aporta métricas que lo respalden.
- Las ganancias de MTP y las velocidades publicadas se midieron en hardware AMD concretos con Vulkan; no son extrapolables a otras GPU ni a otros backends.
- El formato de razonamiento en "siete dimensiones" y el bucle de agente son convenciones de salida textual, no mecanismos verificados de forma independiente.
- La licencia Apache-2.0 permite uso comercial, pero la cadena de atribución incluye el modelo base Qwen3.8-27B y los pesos ternarios de PrismML; deben respetarse los avisos de atribución correspondientes (NOTICE).
- No se han publicado evaluaciones de sesgo, seguridad ni robustez en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chenyumo/MoziAier-27B-TQ
- Repositorio del autor en Hugging Face: https://huggingface.co/MoziAier/MoziAier-27B-TQ
- ModelScope: https://modelscope.cn/models/MoziAier/MoziAier-27B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos ternarios de origen (PrismML Ternary-Bonsai-2.5-27B): no disponible como enlace verificado en la información proporcionada
- llama.cpp (motor de inferencia): no disponible como enlace verificado en la información proporcionada
