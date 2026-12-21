# loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom

## Resumen

`loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3.8-27B-Uncensored-Cyber-IQ4_XS-imatrix-fromq8.gguf`, publicado originalmente por `cyjin-yl`. El paquete ha sido generado automáticamente con la herramienta `loom-port` (sin intervención de un LLM en el bucle) contra el runtime `ROCm/hrx-system`, y está orientado a la ejecución del modelo sobre GPU AMD Strix Halo mediante el servidor `loom-serve` y el ecosistema Lemonade.

El modelo subyacente es un Qwen3.8 de 27.000 millones de parámetros, afinado para eliminar los filtros de rechazo ("uncensored") y especializado en tareas de ciberseguridad y flujos agénticos. La cuantización IQ4_XS con imatrix procedente de un Q8 reduce el peso en memoria lo suficiente para caber en la memoria unificada de un Strix Halo, manteniendo una ventana de contexto configurada de 40.960 tokens por petición.

Su relevancia práctica es acotada pero concreta: es una de las pocas rutas documentadas para servir un modelo de 27B cuantizado a 4 bits sobre hardware AMD integrado con un runtime alternativo a llama.cpp, con mediciones reproducibles de decode y prefill frente a `llamacpp-rocm/b1412`. No obstante, el paquete se publica como runtime en borrador y no incluye evidencias de validación de correctitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8); detalles de capas y atención no disponibles |
| Parametros totales | 27B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS con imatrix (derivada de Q8); no se listan otras cuantizaciones en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); el GGUF original es `Qwen3.8-27B-Uncensored-Cyber-IQ4_XS-imatrix-fromq8.gguf` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.8 y su tamaño de 27B parámetros. El paquete Loom no modifica los pesos: sirve el GGUF original sin alteraciones, traduciendo el grafo de inferencia a programas `.loom` generados por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (`cffb8e5e85`).

Tampoco se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El nombre del checkpoint indica un afinado "Uncensored" (eliminación de rechazos) y "Cyber-agentic" (orientado a ciberseguridad y uso agéntico), pero no se aportan detalles del procedimiento. La cuantización IQ4_XS emplea una matriz de importancia (imatrix) calculada a partir de una versión Q8 del mismo modelo, técnica habitual para preservar calidad en cuantizaciones de 4 bits.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de salida de 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Concurrencia de 1 petición simultánea en la configuración publicada.
- Tool calling / function calling: no determinado en la información disponible.
- Razonamiento y modo "thinking": no determinado; la model card no confirma soporte de etiquetas think ni de niveles de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la model card.
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de ciberseguridad en laboratorio: el afinado "Cyber" y la ausencia de filtros de rechazo permiten analizar muestras de malware, explicar técnicas de explotación y redactar reglas de detección en un entorno controlado, con 40.960 tokens de contexto para volcar informes o trazas completas.
- Análisis de documentos largos en local: con 40.960 tokens por petición y un IQ4_XS que cabe en memoria unificada, el modelo puede resumir contratos, RFC o informes técnicos sin salir del equipo, algo relevante para datos sensibles.
- Automatización de flujos agénticos de un solo paso: aunque el tool calling no está confirmado, el modelo puede usarse en pipelines donde el orquestador externo construye el prompt y consume la respuesta, con una concurrencia de 1 petición que encaja en tareas secuenciales.
- Evaluación de runtimes alternativos en AMD: el paquete sirve como banco de pruebas reproducible para comparar `loom-serve` frente a llama.cpp ROCm en Strix Halo, con métricas de decode y prefill publicadas.
- Prototipado de chat sobre hardware de consumo AMD: con 14,2 tok/s de decode en Strix Halo a 85 W, es viable una interfaz de chat interactiva para uso individual, no para servicio multiusuario.
- Generación de código y scripting en entornos air-gapped: un modelo de 27B cuantizado a 4 bits que corre íntegramente en local permite asistencia de programación sin conexión, aunque la calidad no está validada por benchmarks en esta ficha.
- Investigación sobre modelos sin censura: útil para estudiar el comportamiento de modelos con filtros de rechazo eliminados y sus riesgos asociados, siempre en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de rendimiento de inferencia medidas el 2026-12-19 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S01-D01) a 85 W, comparando Loom con `llamacpp-rocm/b1412` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 14,2 | +0 % |
| Decode tok/s, contexto 2k | 14,0 | +0 % |
| Decode tok/s, contexto 32k | 11,6 | -5 % |
| Prefill tok/s, documento 1k | 401,5 | +11 % |
| Prefill tok/s, documento 2k | 421,7 | +13 % |
| Prefill tok/s, documento 8k | 400,8 | +7 % |
| Prefill tok/s, documento 16k | 350,1 | -3 % |
| Prefill tok/s, documento 32k | 260,3 | -21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones; cada sesión es la mediana de sus muestras (4 muestras para decode_2k, 1 para el resto). Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó.

## Requisitos de hardware

- VRAM/memoria estimada: el peso IQ4_XS de un modelo de 27B ocupa aproximadamente 14-16 GB, más overhead de contexto KV para 40.960 tokens; la memoria unificada de Strix Halo (hasta 128 GB según configuración) es el escenario objetivo.
- GPU recomendadas: AMD Strix Halo (Ryzen AI Max) es el hardware validado; no hay mediciones publicadas para NVIDIA A100, H100 ni RTX 4090 en esta información.
- GPU de consumo: cabe en Strix Halo; no hay datos de ejecución en RTX 4090 u otras GPU de consumo con este paquete Loom.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom`). La versión publicada hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 14,2 tok/s de decode en prompt corto, 11,6 tok/s con 32k de contexto, y 260-421 tok/s de prefill según longitud del documento, medidos en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B Uncensored Cyber, IQ4_XS, Loom) | 27B | 40.960 tokens (preset) | 14,2 tok/s decode en Strix Halo; sin benchmarks de calidad | MIT | Paquete Loom en HF; requiere runtime en borrador |
| Mismo GGUF servido con llama.cpp ROCm b1412 | 27B | Configurable (65.536 en la medición) | Decode ~0 % a 2k, -5 % a 32k respecto a Loom; prefill hasta -21 % a 32k | MIT (del modelo) | Disponible hoy con llama.cpp ROCm |
| Qwen3.8-27B base (sin afinado Uncensored/Cyber) | 27B | No disponible | No disponible | No disponible en esta información | No verificado en esta información |

No se dispone de datos de benchmarks de calidad que permitan comparar este modelo con alternativas de la misma categoría; la única comparación cuantitativa disponible es la del runtime Loom frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencias de correctitud: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence" o sin resultado, por lo que no hay garantía de que las salidas coincidan token a token con la referencia de llama.cpp.
- Afinado "Uncensored": el modelo ha sido deliberadamente desprovisto de filtros de rechazo, lo que aumenta el riesgo de generar contenido dañino, instrucciones peligrosas o información sobre explotación de sistemas; no debe exponerse a usuarios no supervisados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en un modelo de 27B cuantizado a 4 bits el riesgo es relevante en tareas factuales.
- Contexto efectivo: aunque el preset permite 40.960 tokens, el rendimiento de prefill cae un 21 % a 32k frente a llama.cpp y el decode baja a 11,6 tok/s; la calidad de atención en contextos largos no está validada.
- Idiomas: no se documenta el soporte multilingüe; no asumir cobertura más allá del inglés.
- Concurrencia limitada a 1 petición: no apto para servicio multiusuario sin cambiar el preset.
- Sin soporte de imagen en Loom aunque el modelo upstream lo tenga.
- Tool calling y modo de razonamiento sin confirmar: no diseñar agentes que dependan de function calling sin validarlo antes.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base y del checkpoint original no se detalla en la información disponible; verificar antes de uso comercial.
- Tamaño del repo de 0,0 GB en el momento de la consulta: los artefactos pueden no estar completamente subidos o residir en el repositorio base.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/loom-draft/cyjin-yl-Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-loom
- Modelo base GGUF: https://huggingface.co/cyjin-yl/Qwen3.8-27B-Uncensored-Cyber-agentic-imatrix-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50544285668
