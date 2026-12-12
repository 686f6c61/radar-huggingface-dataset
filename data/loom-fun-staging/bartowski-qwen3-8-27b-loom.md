# loom-fun-staging/bartowski-Qwen3.8-27B-loom

## Resumen

El paquete `loom-fun-staging/bartowski-Qwen3.8-27B-loom` es una distribución para el runtime Loom del checkpoint GGUF `bartowski/Qwen3.8-27B-GGUF`, concretamente el fichero `Qwen3.8-27B-Q4_K_M.gguf`. No se trata de un modelo nuevo ni de un fine-tune: es un empaquetado (programas `.loom` y una tarjeta `model.json`) generado con el flujo de trabajo loom-skills para ejecutar el GGUF sin modificar sobre dos aceleradores AMD concretos, la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Qwen3.8-27B, un transformer de 27.000 millones de parámetros con capacidades multimodales de imagen a texto (pipeline `image-text-to-text`) y soporte de modo de razonamiento opcional mediante etiquetas think, según se deduce de la plantilla de chat empleada en los ejemplos. La cuantización Q4_K_M reduce el peso a un rango manejable para memorias unificadas y GPUs de 32 GB, lo que permite servir el modelo en hardware de consumo profesional.

La relevancia de este paquete es de ingeniería de inferencia: el autor publica mediciones comparativas frente a llama.cpp (ROCm y Vulkan) en Strix Halo, con mejoras de entre el 20 % y el 73 % en decodificación y prefill, además de decodificación especulativa con MTP y una tasa de aceptación de tokens borrador del 78 %. Es, por tanto, un artefacto de despliegue y optimización, no una contribución de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27 000 millones (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65 536 tokens en la configuración de llama.cpp ROCm; 36 864 en Vulkan; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero servido); el paquete compara además con UD-Q4_K_XL de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado en programas `.loom` con tarjeta `model.json` |
| Modalidad | Imagen-texto a texto (vision) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0 con `loom-serve` |
| Decodificacion especulativa | MTP con profundidad de borrador 3 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.8-27B en la documentación proporcionada: ni número de capas, ni tipo de atención, ni composición del dataset de entrenamiento, ni si hubo RLHF, DPO o fases de razonamiento reforzado. La model card del paquete Loom se limita a describir el empaquetado y el rendimiento del runtime, y no reproduce la ficha técnica del modelo original. Lo único verificable es que se trata de un transformer de 27 000 millones de parámetros con entrada multimodal de imagen y texto, y que la plantilla de chat admite un interruptor `enable_thinking` para activar o desactivar el modo de razonamiento con etiquetas think.

La innovación técnica destacable de este artefacto no está en los pesos sino en el motor de ejecución. Loom sirve el GGUF con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que elimina latencia de sondeo a costa de consumo de CPU. Incorpora decodificación especulativa basada en MTP con profundidad de borrador 3, que en las pruebas acepta el 78 % de los tokens propuestos. El paquete incluye dos presets diferenciados, `chat` para Strix Halo y `chat-r9700` para la R9700, lo que sugiere ajustes de memoria y reparto distintos según el ancho de banda y la capacidad de cada plataforma.

## Capacidades

- Generación de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`), apto para preguntas sobre capturas, documentos escaneados o fotografías.
- Modo de razonamiento opcional controlado por `chat_template_kwargs.enable_thinking`, con etiquetas think cuando se activa.
- Decodificación especulativa integrada en el runtime mediante MTP, sin cambios en los pesos.
- Servicio concurrente: el paquete documenta pruebas con 4 flujos paralelos y agregación de tokens por segundo.
- Contexto largo de hasta 65 536 tokens en la configuración ROCm de referencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente conversacional autoalojado en estación de trabajo AMD: con `loom-serve` y el preset `chat`, un equipo con Ryzen AI Max+ 395 puede exponer un endpoint compatible con OpenAI en `127.0.0.1:8080` y sostener diálogos multi-turno con hasta 65 536 tokens de contexto, suficiente para sesiones largas sin truncar el historial.
- Análisis de documentación técnica con imágenes: al ser un modelo de imagen-texto, permite enviar diagramas de arquitectura, capturas de paneles de monitorización o esquemas de circuitos junto a una pregunta en texto, y obtener una descripción o diagnóstico en una sola llamada.
- Procesamiento por lotes de documentos largos en la R9700: el preset `chat-r9700` está pensado para una GPU de 32 GB con mayor ancho de banda que la APU; con 533 tok/s de prefill a 32k tokens medidos en Strix Halo, un servidor con R9700 puede digerir informes extensos y generar resúmenes estructurados en pipelines nocturnos.
- Razonamiento asistido con modo think para tareas de análisis: activando `enable_thinking`, el modelo puede emplearse en revisión de código, explicación de trazas de error o descomposición de problemas, aceptando el coste adicional de tokens de razonamiento.
- Servicio multiusuario ligero: las pruebas con 4 flujos concurrentes y 46,7 tok/s agregados en Strix Halo indican que el paquete puede atender a un equipo pequeño de desarrollo con peticiones simultáneas sin colas largas.
- Evaluación comparativa de runtimes de inferencia: al publicar metodología, comandos y resultados frente a llama.cpp ROCm y Vulkan, el paquete sirve como referencia reproducible para medir el impacto de Loom en hardware AMD antes de adoptarlo en producción.
- Prototipado de aplicaciones multimodales en local sin dependencia de la nube: al ser MIT y ejecutarse íntegramente en hardware del puesto de trabajo, encaja en entornos con requisitos de confidencialidad donde no se pueden enviar imágenes a APIs externas.

## Benchmarks y rendimiento

Los datos publicados corresponden al rendimiento del runtime en Strix Halo (gfx1151), no a benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Métrica (Strix Halo) | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline | llama.cpp Vulkan | Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 22,7 | 28,2 | +24 % | 34,1 | 83 % | 22,2 | 26,6 |
| Decode tok/s, contexto 2k | 21,6 | 27,0 | +25 % | 33,8 | 80 % | 21,4 | 24,0 |
| Decode tok/s, contexto 32k | 19,6 | 23,4 | +20 % | 31,0 | 76 % | 19,1 | 18,1 |
| Prefill tok/s, documento 1k | 352,7 | 593,3 | +68 % | 880,4 | 67 % | 337,0 | 483,5 |
| Prefill tok/s, documento 2k | 361,9 | 604,6 | +67 % | 876,9 | 69 % | 343,5 | 506,0 |
| Prefill tok/s, documento 8k | 362,5 | 617,2 | +70 % | 856,7 | 72 % | 335,8 | 537,4 |
| Prefill tok/s, documento 16k | 344,3 | 587,5 | +71 % | 831,1 | 71 % | 316,9 | 537,6 |
| Prefill tok/s, documento 32k | 308,9 | 533,4 | +73 % | 784,3 | 68 % | 282,8 | 505,6 |
| 4 flujos, decode agregado tok/s | 40,1 | 46,7 | +16 % | 54,4 | 86 % | 39,9 | 43,4 |
| Decodificación especulativa, tokens aceptados | — | 78 % | — | n/a | n/a | n/a | n/a |

Metodología resumida: mismas prompts y mismo GGUF, mediana de 3 sesiones (2 en el caso de 4 flujos), Loom cronometrado por el cliente y llama.cpp por su servidor. llama.cpp se midió el 20 de noviembre de 2026 (ejecución local `local-q38-123w-20261120`) y Loom el 1 de diciembre de 2026 (DevLab Dispatch run 46570281783), en runners distintos del mismo tipo. En las filas de un flujo se activó MTP en ambos motores; en las de 4 flujos, sin decodificación especulativa. Los márgenes dentro de ±3 % se consideran empate.

## Requisitos de hardware

- VRAM estimada: el fichero servido es Q4_K_M de un modelo de 27 000 millones de parámetros; el paquete está validado en una GPU de 32 GB (R9700) y en la memoria unificada de Strix Halo, por lo que se requiere del orden de 16-20 GB solo para pesos, más KV cache para el contexto configurado. El tamaño exacto del fichero no se detalla en la información disponible.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para A100, H100 ni RTX 4090 en este paquete.
- GPU de consumo: no se indica compatibilidad con GPUs consumer NVIDIA; el empaquetado es específico para AMD vía ROCm y el runtime hrx-loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el preset (`chat` o `chat-r9700`) y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`. No se mencionan vLLM, TGI, Ollama ni llama.cpp como opciones de este paquete, aunque el GGUF subyacente es compatible con llama.cpp según las comparativas.
- Latencia y throughput: en Strix Halo, 28,2 tok/s de decodificación en prompt corto y 593,3 tok/s de prefill a 1k; 23,4 tok/s de decodificación a 32k de contexto y 533,4 tok/s de prefill a 32k. Con 4 flujos concurrentes, 46,7 tok/s agregados. No hay mediciones publicadas para la R9700 en la información disponible.
- Memoria: `--pool_backing=fixed` reserva el pool completo al arrancar, lo que exige que la memoria esté disponible antes de servir y evita crecimiento elástico posterior.

## Comparativa con modelos similares

| Modelo / artefacto | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bartowski-Qwen3.8-27B-loom (este) | 27B | 65 536 (ROCm) | MIT | GGUF Q4_K_M en paquete Loom | Optimizado para Strix Halo y R9700; 28,2 tok/s decode y 593 tok/s prefill en Strix Halo |
| bartowski/Qwen3.8-27B-GGUF | 27B | no disponible | MIT (heredada) | GGUF | Mismo checkpoint sin empaquetar; requiere motor propio (llama.cpp, etc.) |
| Qwen3.8-27B servido con llama.cpp ROCm b1374 | 27B | 65 536 | MIT | GGUF Q4_K_M | 22,7 tok/s decode y 352,7 tok/s prefill en Strix Halo |
| Qwen3.8-27B servido con llama.cpp Vulkan b12211 | 27B | 36 864 | MIT | GGUF Q4_K_M | 22,2 tok/s decode y 337,0 tok/s prefill en Strix Halo |
| Gufo 0.35.0 con UD-Q4_K_XL de Unsloth | 27B | no disponible | no disponible | GGUF UD-Q4_K_XL | 26,6 tok/s decode y 483,5 tok/s prefill en Strix Halo |

La comparativa relevante es de motores sobre el mismo modelo, no de modelos distintos: los cuatro primeros artefactos ejecutan los mismos pesos Qwen3.8-27B y solo cambian el runtime o la cuantización. No se dispone de datos para comparar con modelos de parámetros y contexto equivalentes de otros fabricantes.

## Limitaciones y advertencias

- El paquete no aporta pesos nuevos: cualquier limitación del modelo Qwen3.8-27B original (sesgos, alucinaciones, calidad en dominios concretos) se hereda sin cambios, y la ficha no documenta ninguna mitigación.
- No hay información sobre sesgos conocidos, tasas de alucinación ni evaluación de seguridad del modelo base en la documentación proporcionada.
- Cobertura de idiomas no declarada: no se puede afirmar calidad multilingüe ni garantizar un rendimiento uniforme en castellano.
- El contexto máximo operativo depende del motor: 65 536 tokens en la configuración ROCm y 36 864 en Vulkan; superar el límite configurado provoca truncamiento o error.
- Compatibilidad restringida a dos plataformas AMD concretas (gfx1151 y gfx1201) con hrx-loom 0.3.0; no se documenta funcionamiento en NVIDIA, Apple Silicon ni GPUs AMD distintas.
- Las cifras de rendimiento se midieron en runners de DevLab distintos y en fechas diferentes para cada motor; el propio autor advierte que los runners varían entre sesiones y que llama.cpp no se volvió a medir para este paquete.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta y está alojado en un espacio de staging (`loom-fun-staging`), lo que sugiere que no es una distribución estable ni auditada.
- `completion_spin_ns=4294967295` mantiene la CPU en espera activa durante el trabajo de GPU: en servidores compartidos o con límites de energía puede ser contraproducente.
- `--pool_backing=fixed` reserva toda la memoria al arrancar; si el pool no cabe, el servicio no arranca en lugar de degradar.
- La licencia MIT se declara a nivel de paquete; conviene verificar las condiciones del checkpoint base antes de un uso comercial, ya que la ficha no las reproduce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun-staging/bartowski-Qwen3.8-27B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Cuantización UD-Q4_K_XL de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio del runtime: https://github.com/ROCm/hrx-system
- Flujo de empaquetado: https://github.com/loom-fun/loom-skills
- Ejecución de referencia de rendimiento: https://github.com/loom-fun/loom-skills/actions/runs/46570281783
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Paper del modelo: no disponible
- Blog del autor: no disponible
- Demo: no disponible
