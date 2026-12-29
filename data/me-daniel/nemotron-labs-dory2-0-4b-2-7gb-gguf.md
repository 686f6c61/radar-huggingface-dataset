# Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF

## Resumen

Dory2.0 4B es un modelo de razonamiento de NVIDIA, de 4.116 millones de parámetros, orientado a matemáticas, código y uso de herramientas. Su particularidad arquitectónica es que se trata de un modelo "looped": el usuario decide cuántas veces se ejecutan sus capas intermedias en cada paso, de modo que dos bucles son el punto de partida recomendado y cuatro aportan más cómputo para tareas exigentes.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario Me-Daniel, disponible en dos variantes: 2.7 GB (Q4_K_M) y 3.0 GB (Q5_K_M), generadas con llama.cpp. El archivo de 2.7 GB está diseñado para tarjetas gráficas de 4 GB y Macs de 8 GB, y según el autor queda un 71 % más cerca del original que un Q4_K_M estándar del mismo tamaño.

Su relevancia actual es doble: por un lado, permite ejecutar un modelo de razonamiento con soporte de tool calling en hardware de consumo; por otro, el soporte de Dory en llama.cpp todavía depende de una rama concreta (PR #32766), lo que convierte a esta ficha en un caso de interés para quien evalúe modelos cuantizados en entornos de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas intermedias repetibles (modelo looped); número de bucles configurable (1 a 4) |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens recomendados en configuración ajustada; hasta 32.768 tokens con ~0,9 GB adicionales a dos bucles |
| Tipos de cuantización | Q4_K_M (2,7 GB), Q5_K_M (3,0 GB); generadas con imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Dory2.0 4B emplea una arquitectura transformer modificada en la que las capas intermedias pueden ejecutarse varias veces por cada paso de inferencia. El número de bucles se controla en tiempo de ejecución mediante la clave `dory2.num_loops` (valores 1, 2, 3 o 4); sin especificarla, el modelo ejecuta cuatro. NVIDIA recomienda dos bucles como ajuste inicial, uno cuando prima la velocidad y cuatro para trabajo duro, especialmente en agentes.

El modelo incluye un modo de razonamiento que emite etiquetas think antes de responder, desactivable mediante `enable_thinking: false` en los kwargs de la plantilla de chat para obtener respuestas rápidas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activable o desactivable.
- Razonamiento matemático, con resultados destacados en problemas de competición (AIME25).
- Generación y edición de código, con evaluación en SWE-bench Verified.
- Tool calling y function calling, con evaluación específica de llamadas a herramientas (299 de 400 tareas resueltas en la cuantización de 2,7 GB frente a 298 del original).
- Uso como agente en entornos multi-paso, incluido agente en terminal (Terminal-Bench 2.1).
- Seguimiento de instrucciones exactas (134 de 200 prompts en la cuantización, idéntico al original).
- Capacidad de ajustar el cómputo por token aumentando el número de bucles, a costa de latencia.
- Conversacional, con plantilla de chat compatible con `--jinja`.

## Casos de uso

- Asistente matemático local en un portátil con 8 GB: el modelo resuelve problemas con hasta 8K tokens de razonamiento manteniendo el 94,5 % de acierto de la versión original, gracias a la cuantización Q4_K_M de 2,7 GB.
- Agente de terminal en una máquina de desarrollo: con tres o cuatro bucles alcanza 30,8 y 30,1 puntos en Terminal-Bench 2.1, suficiente para tareas acotadas de shell y edición de archivos.
- Generación de código en pipelines de integración continua: el soporte de tool calling y el formato GGUF permiten servirlo con `llama-server` en un contenedor con GPU de 4 GB.
- Automatización de llamadas a herramientas en asistentes internos: el modelo ejecuta con fiabilidad instrucciones exactas (67,0 % de prompts resueltos, igual que el original), adecuado para flujos con esquemas estrictos.
- Razonamiento de bajo coste en Mac con Apple Silicon: con el archivo de 2,7 GB y dos bucles alcanza unos 55 tokens/s de escritura en un M5 Pro, viable para uso interactivo.
- Evaluación de modelos cuantizados como banco de pruebas: dada la métrica de deriva publicada (0,0036 frente a 0,0124), sirve para estudiar el efecto de la cuantización en modelos con capas repetibles.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, no requiere conexión externa ni servicio en la nube.

## Benchmarks y rendimiento

Tareas resueltas con dos bucles y sin muestreo aleatorio:

| Prueba | Original | Q4_K_M (2,7 GB) |
|---|---|---|
| Llamadas a herramientas (de 400) | 298 | 299 (74,5 % frente a 74,8 %) |
| Instrucciones exactas (de 200) | 134 | 134 (67,0 % en ambos) |
| Matemáticas hasta 8K tokens (de 200) | 189 | 189 (94,5 % en ambos) |
| Matemáticas hasta 4K tokens (de 200) | 177 | 171 (88,5 % frente a 85,5 %) |

Resultados del modelo original de NVIDIA según número de bucles:

| Prueba | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---:|---:|---:|---:|
| Matemáticas (AIME25) | 74,8 | 91,4 | 93,2 | 94,6 |
| Agente de código (SWE-bench Verified) | 47,1 | 61,5 | 64,1 | 65,5 |
| Agente en terminal (Terminal-Bench 2.1) | 14,5 | 25,8 | 30,8 | 30,1 |

Métrica de deriva de cuantización: 0,0036 para el Q4_K_M de 2,7 GB frente a 0,0124 para un Q4_K_M estándar del mismo tamaño (71 % menor).

## Requisitos de hardware

- VRAM estimada (Q4_K_M, un hilo de conversación): 3,0 GB con contexto de 8K y 1 bucle; 3,1 GB a 2 bucles; 3,3 GB a 4 bucles. Con contexto de 32K: de 3,6 GB (1 bucle) a 4,9 GB (4 bucles).
- VRAM estimada (Q5_K_M): 3,3 GB (1 bucle, 8K) hasta 5,1 GB (4 bucles, 32K).
- Se suma aproximadamente 0,2 GB en RAM convencional.
- Tarjetas recomendadas: GPU de 4 GB para Q4_K_M en configuración ajustada (`-c 8192`); 6 GB o más para Q5_K_M. En Apple Silicon, Mac de 8 GB para Q4_K_M y de 16 GB o más para Q5_K_M. No hay medidas publicadas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB con contexto recortado y en Mac de 8 GB.
- Opciones de despliegue: `llama-server` de llama.cpp con la rama `nemotron-academia` (commit c7a2009584dce855eb7dece379010e89f1ceb521) mientras no se integre el PR #32766; compilación con `-DGGML_CUDA=ON` para NVIDIA. Otras herramientas (vLLM, Ollama, TGI) no están documentadas para este formato y arquitectura.
- Throughput medido en Apple M5 Pro (48 GB, prompt de 1.176 tokens, Q4_K_M): lectura y escritura de 1.294/80 tokens/s con 1 bucle, 874/55 con 2, 659/42 con 3 y 529/34 con 4. En Q5_K_M: 1.283/70, 871/49, 649/36 y 533/30 respectivamente.
- En tarjetas gráficas no hay mediciones publicadas; el autor solicita a los usuarios que reporten velocidades.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento configurable | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Dory2.0 4B (esta cuantización) | 4.116 M | 8K–32K | Sí (1–4 bucles) | OpenMDW 1.1 | Sí |
| Modelo original NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4.116 M | No disponible | Sí | OpenMDW 1.1 | No (BF16) |
| Q4_K_M estándar del mismo tamaño | 4.116 M | Igual al original | No | Depende del original | Sí |

No se dispone de datos de otros modelos comparables de 4B en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicios de capacidades multilingües.
- El soporte de Dory en llama.cpp no está en una versión estable: es necesario compilar la rama `nemotron-academia`, lo que dificulta el despliegue en producción.
- El formato GGUF puede cambiar cuando la arquitectura se integre oficialmente, provocando futuras actualizaciones de los archivos.
- En peticiones que requieren varias llamadas a herramientas simultáneas, el modelo suele emitir solo una; el original presenta el mismo comportamiento.
- En matemáticas con ventana de razonamiento limitada (4K tokens) el rendimiento baja respecto al original (171 frente a 177 de 200), por lo que conviene usar `-c 16384` en problemas difíciles.
- Con cuatro bucles la velocidad cae aproximadamente un 58 % respecto a un bucle en Mac (34 frente a 80 tokens/s).
- Los datos de memoria y velocidad proceden de mediciones en Mac; en GPU el consumo puede ser mayor por el driver y la pantalla.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo de razonamiento puede generar cadenas largas de pensamiento (etiquetas think) antes de responder.
- Licencia OpenMDW 1.1: etiquetada como `other` en el Hub, por lo que conviene revisar sus términos antes de uso comercial.
- Riesgo de sesgos no documentado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp con soporte para Dory: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
