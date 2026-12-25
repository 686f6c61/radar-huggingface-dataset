# coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF

## Resumen

Swift Qwen4-35B-A3B-Restomod-FTQ-GGUF es una cuantización GGUF en formato FTQ del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario coolthor. Se trata de un modelo de mezcla de expertos (MoE) de 35.896.231.808 parámetros totales, con capacidades de imagen a texto, llamada a herramientas y una ventana de contexto de 262.144 tokens, pensado para ejecutarse en aproximadamente 19 GiB de VRAM.

La característica diferencial es que está optimizado para GPUs Turing (SM 75), en concreto una RTX 2080 Ti de 2018 con memoria ampliada a 22 GB, aunque también funciona en una RTX 5090. No obstante, los archivos requieren un motor específico (Restomod 2080 Ti), un fork de llama.cpp con soporte FTQ, por lo que no se pueden abrir con llama.cpp estándar, Ollama ni LM Studio.

Incluye además un interruptor opcional (`refusal-cap.dat`) que reduce los rechazos del modelo mediante activation capping aplicado a una dirección de rechazo identificada en la literatura, sin modificar los pesos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), basada en Qwen4; incluye capa MTP y tabla n-gram (PLE) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FTQ Q8dense (archivo principal); n-gram table IQ4_NL; image encoder BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere motor Restomod 2080 Ti con soporte FTQ) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4, con 35.896.231.808 parámetros totales. Según la model card, aproximadamente el 92 % de los pesos corresponde a capas de expertos en el formato FTQ de Feiteng Li. El modelo incluye una capa MTP (multi-token prediction) que permite decodificación especulativa con `--spec-type draft-mtp`, y una tabla n-gram (PLE) que se carga en memoria del sistema y actúa como tabla de búsqueda para acelerar la inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización FTQ Q8dense reduce el archivo principal a 11,9 GB, mientras que la tabla n-gram ocupa 11,5 GB en memoria del sistema y el codificador de imagen 0,9 GB. El modelo soporta entrada de imagen a texto mediante el archivo `mmproj` en BF16.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Entrada de imagen a texto (pipeline `image-text-to-text`) mediante codificador de imagen BF16.
- Llamada a herramientas y function calling, con soporte de plantillas Jinja (`--jinja`).
- Razonamiento multi-paso y uso en agentes, gracias a la ventana de contexto de 262.144 tokens.
- Decodificación especulativa mediante capa MTP propia.
- Modo de reducción de rechazos opcional mediante `refusal-cap.dat` (activation capping).
- Soporte de cuatro peticiones concurrentes compartiendo el contexto de 262.144 tokens (`-np 4`).
- Compatibilidad con clientes OpenAI-compatible a través de `llama-server` en `/v1`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentación de referencia en la misma sesión, con cuatro peticiones concurrentes en una sola GPU.
- Procesamiento de documentos largos con imágenes: al combinar entrada de imagen y contexto de 262.144 tokens, es adecuado para extraer información de informes escaneados, contratos o manuales técnicos en una sola pasada.
- Generación de código con tool calling: el soporte de function calling y plantillas Jinja permite integrarlo en pipelines de CI/CD o asistentes de desarrollo que invocan herramientas externas.
- Despliegue en hardware de gama alta antiguo: su optimización para SM 75 y 19 GiB de VRAM lo hace viable en estaciones de trabajo con RTX 2080 Ti de 22 GB, un escenario donde modelos de 35B MoE normalmente no caben.
- Investigación sobre alineación y rechazos: el interruptor `refusal-cap.dat` permite estudiar el comportamiento de rechazo del modelo sin modificar los pesos, útil para experimentos de activation capping.
- Asistentes multilingües inglés-chino: para aplicaciones que requieran alternar entre ambos idiomas en conversaciones técnicas o de soporte.
- Inferencia de alto rendimiento en RTX 5090: con 219 tok/s en una petición y hasta 373 tok/s con cuatro peticiones concurrentes, es adecuado para prototipos de agentes que requieran baja latencia.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento de inferencia (no benchmarks académicos como MMLU o HumanEval):

| Metrica | RTX 2080 Ti 22 GB | RTX 5090 |
|---|---:|---:|
| Generación, una petición | 93–97 tok/s | 219 tok/s |
| Generación, cuatro peticiones simultáneas (total) | 151–160 tok/s | 319–373 tok/s |
| Lectura de prompt de 31.500 tokens | 13,6 s | 3,1 s |
| Lectura de prompt de 126.600 tokens | 62 s | 13 s |
| Lectura de prompt de 254.400 tokens | 145 s | 30 s |
| VRAM con codificador de imagen | 18,4 GiB | 19,0 GiB |

Mediciones realizadas el 25 de diciembre de 2026 con el interruptor de rechazos activado, límite de potencia de 200 W en la 2080 Ti y promedio sobre 12 prompts en inglés, chino y código.

Resultados del interruptor `refusal-cap.dat`:

| Metrica | Sin interruptor | Edición siempre activa | Con interruptor |
|---|---:|---:|---:|
| Rechazos sobre 24 preguntas | 10 | 0 | 0 |
| Respuestas correctas en extracción de datos (25, tres ejecuciones) | 19, 20, 20 | 16, 13, 17 | 18, 20, 20 |
| Respuestas correctas en test completo (144) | 107–113 (seis ejecuciones) | no ejecutado | 107–114 (cinco ejecuciones) |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,4 GiB en RTX 2080 Ti 22 GB y 19,0 GiB en RTX 5090, incluyendo el codificador de imagen.
- Memoria del sistema: aproximadamente 12 GB libres para la tabla n-gram (11,5 GB) y el resto de archivos.
- Disco: 30 GB libres.
- GPUs recomendadas: RTX 2080 Ti con modificación de memoria a 22 GB (SM 75) y RTX 5090 (SM 120).
- No cabe en GPUs consumer con menos de 19 GiB de VRAM.
- Requiere Linux o WSL2, CMake, CUDA toolkit (12.4 con GCC hasta 13, o 12.8 con GCC hasta 14) y compilación manual del motor.
- Opciones de despliegue: exclusivamente el motor Restomod 2080 Ti (fork de llama.cpp con `GGML_FTQ=ON`), ejecutando `llama-server`. No es compatible con llama.cpp estándar, Ollama, LM Studio ni TGI.
- Latencia y throughput: ver tabla de benchmarks (93–97 tok/s en 2080 Ti, 219 tok/s en RTX 5090 para una petición).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift Qwen4-35B-A3B-Restomod-FTQ-GGUF | 35.896.231.808 (MoE) | 262.144 | apache-2.0 | GGUF FTQ, requiere motor Restomod |
| ukisai/Swift-Qwen4-35B-A3B (base) | No disponible | No disponible | apache-2.0 | Modelo base sin cuantizar |
| FIT17/Qwen4-35B-A3B-FTQ-GGUF | No disponible | No disponible | No disponible | GGUF FTQ (provee tabla n-gram y mmproj) |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los archivos requieren el motor Restomod 2080 Ti; no funcionan con llama.cpp estándar, Ollama ni LM Studio, y no hay binario precompilado (compilación manual obligatoria).
- El interruptor `refusal-cap.dat` solo funciona con este archivo de modelo exacto.
- No rechazar una petición no garantiza que la respuesta sea correcta: la model card advierte de errores en historia sensible (funcionario y año incorrectos en un evento).
- La reducción de rechazos puede afectar a la fiabilidad en tareas de extracción de datos; el autor recomienda verificar cualquier información importante.
- Riesgo de alucinación inherente a modelos de lenguaje; la model card recomienda comprobar los resultados.
- Idiomas soportados limitados a inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un motor no estándar y sin binarios precompilados complica el despliegue en producción.
- No se han publicado datos sobre sesgos del modelo.
- El modelo está etiquetado como "uncensored" en los tags, lo que implica que puede generar contenido sensible si se activa el interruptor de rechazos.

## Enlaces

- Hugging Face: https://huggingface.co/coolthor/Swift-Qwen4-35B-A3B-Restomod-FTQ-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio del motor Restomod 2080 Ti: https://github.com/coolthor/restomod-2080ti
- Repositorio FTQ de llama.cpp: https://github.com/lifeiteng/llama.cpp (rama `ftq`)
- Repositorio FIT17 con tabla n-gram y codificador de imagen: https://huggingface.co/FIT17/Qwen4-35B-A3B-FTQ-GGUF
- Paper sobre dirección de rechazo (Arditi et al.): https://arxiv.org/abs/2406.11717
- Paper sobre activation capping (Lu et al.): https://arxiv.org/abs/2601.10387
