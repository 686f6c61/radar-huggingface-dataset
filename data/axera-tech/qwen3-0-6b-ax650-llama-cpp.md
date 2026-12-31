# AXERA-TECH/Qwen3-0.6B-AX650-llama.cpp

## Resumen

Qwen3-0.6B-AX650-llama.cpp es una distribución del modelo Qwen3-0.6B de Alibaba Qwen preparada por AXERA-TECH para ejecutarse íntegramente en la NPU de los SoC Axera AX650 y AX650N mediante llama.cpp con el backend ggml-axera. El paquete incluye los pesos en formato GGUF cuantizados a Q8_0 (768 MiB), binarios ARM64 compilados para la placa (build 4601bf179) y scripts de arranque y benchmark.

Se trata de un transformer causal denso de 751.632.384 parámetros (aproximadamente 0,6 B) con 8-bit de cuantización y ventana de contexto configurable hasta 8192 tokens, orientado a generación de texto conversacional en chino e inglés. Su relevancia reside en que demuestra una ejecución 100 % NPU sin retorno a CPU en un SoC de borde con solo 4 GiB de memoria CMM, alcanzando 1414,6 tok/s en prefill (pp512) y 29,34 tok/s en decodificación (tg128) sobre AX650N.

Es una opción práctica para desarrolladores que necesitan desplegar un LLM pequeño en dispositivos empotrados con presupuesto de memoria muy ajustado (206,8 MiB de RSS en el host) y compatibilidad OpenAI mediante llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3, derivado de Qwen/Qwen3-0.6B) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens (configuración por defecto de los scripts; `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (8-bit, GGUF); otros tipos no disponibles en este repo |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-0.6B-Q8_0.gguf`, 768 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer causal denso de la familia Qwen3 con 751.632.384 parámetros. Esta distribución no aporta información sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la model card upstream de Qwen/Qwen3-0.6B y no están incluidos en la información disponible.

La innovación relevante de este paquete es de despliegue, no de arquitectura: los binarios emplean el backend ggml-axera de llama.cpp, que mapea las operaciones del grafo de cómputo a la NPU del AX650/AX650N. Según la model card, la ejecución es 100 % NPU sin fallback a CPU y estable sin errores, con soporte de atención flash (`-fa 1`) y offload completo de capas (`-ngl 99`). Los binarios incluidos son `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3-0.6B.
- Servidor compatible con la API de OpenAI (`llama-server` en el puerto 8080), lo que permite integración con clientes que hablan el protocolo OpenAI.
- Ejecución concurrente: los scripts permiten configurar `NP=2` para dos peticiones simultáneas sobre el mismo contexto de 8192 tokens.
- Modo de línea de comandos para diálogo interactivo, completado de un solo turno y benchmark reproducible.
- Soporte de cuantización GGUF estándar de la comunidad (el repo entrega Q8_0; el backend es compatible con el formato GGUF).
- Capacidades de visión o audio: no disponibles en esta distribución (los binarios incluyen `llama-mtmd-cli`, pero la model card no declara multimodalidad para este paquete).
- Tool calling, function calling y razonamiento agéntico multi-paso: no disponibles como capacidades documentadas en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: desplegar `run.sh -s 8080` en una placa AX650N para exponer un endpoint OpenAI-compatible local con 8K de contexto y 206,8 MiB de RSS en el host, adecuado para asistentes de voz o texto sin conexión a la nube.
- Atención al cliente embebida en hardware: el modelo gestiona diálogos multi-turno en chino e inglés con 8K tokens de ventana y decodificación de 29,34 tok/s, suficiente para respuestas perceptualmente interactivas en terminales, kioscos o equipos industriales.
- Procesamiento de documentos cortos en el borde: resumen y extracción de información sobre textos de hasta 8192 tokens ejecutando todo el pipeline en la NPU del SoC, sin exponer datos sensibles a servicios externos.
- Evaluación y prototipado de despliegue NPU: usar `bench.sh` para reproducir las métricas de prefill (1414,6 tok/s en pp512) y decodificación, y medir la degradación con profundidad de contexto antes de fijar la configuración de producción.
- Generación de texto en dispositivos con 2 GiB de RAM de sistema: el modelo y los binarios ocupan unos 880 MiB en disco y el proceso requiere 1,6 GiB de CMM en contextos de 8K, encajando en placas con 4 GiB de CMM.
- Servicio local multi-cliente ligero: con `NP=2` y `CTX=8192` se atienden dos peticiones concurrentes desde aplicaciones auxiliares (etiquetado, clasificación de tickets, respuestas plantilladas) sin salir del dispositivo.
- Integración en pipelines de CI o pruebas de regresión de modelos: un servidor OpenAI-compatible en local permite lanzar suites de evaluación contra el endpoint sin depender de APIs externas.

## Benchmarks y rendimiento

Datos medidos por el autor sobre AX650N (4 GiB CMM, build 4601bf179, Qwen3-0.6B-Q8_0.gguf, `-ngl 99 -fa 1 -b 512 -ub 512`):

| Prueba | Resultado |
|---|---|
| pp512 | 1414,6 tok/s |
| pp2048 | 937,5 tok/s |
| pp4096 | 607,7 tok/s |
| tg128 | 29,34 tok/s |

Degradación de decodificación según profundidad de contexto (`tg64`, `-c 8192`):

| Contexto | Decode (tok/s) | Caída relativa |
|---|---|---|
| d0 (corto) | 30,01 | línea base (100 %) |
| d4096 | 17,71 | −41,0 % |
| d7680 | 13,30 | −55,7 % |

Consumo de memoria con `-c 8192` y `-np 1`:

| Métrica | Valor |
|---|---|
| ΔCMM en NPU | 1607,0 MiB |
| VmRSS en host (estable) | 206,8 MiB |
| VmHWM en host (pico) | 207,4 MiB |

No se han publicado en la información disponible resultados de benchmarks estándar de calidad (MMLU, HumanEval, GSM8K u otros) para este paquete.

## Requisitos de hardware

- Plataforma objetivo: SoC Axera AX650 o AX650N (ARM64); no se documenta ejecución en GPU de escritorio ni en CPU x86.
- Memoria CMM recomendada: 4 GiB; con 1607,0 MiB en contexto de 8192 tokens queda margen amplio, pero se descarta 2 GiB de CMM para esa configuración.
- Memoria de sistema del host: 206,8 MiB de RSS estable en el proceso, por lo que 2 GiB de RAM de sistema son suficientes según el autor.
- Almacenamiento: pesos (768 MiB) más binarios, aproximadamente 880 MiB; se recomienda reservar al menos 1,5 GiB libres.
- Dependencias: únicamente bibliotecas estándar del sistema en la placa (`/soc/lib`), con `LD_LIBRARY_PATH` configurado por los propios scripts; invocar con `sh`.
- Despliegue: llama.cpp mediante `llama-server`, `llama-cli`, `llama-completion`, `llama-bench` y `llama-perplexity` incluidos en `bin/`. No se documentan vLLM, TGI ni Ollama para esta distribución, y no se indica compatibilidad con ellos.
- Latencia y throughput: 29,34 tok/s en tg128 y 1414,6 tok/s en pp512 a contexto corto; en 8K de contexto la decodificación cae a 13,30 tok/s cerca del máximo de ventana.
- Parada: usar `Ctrl+C` (SIGINT) para liberar recursos NPU y CMM antes de reiniciar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma de ejecución | Rendimiento documentado |
|---|---|---|---|---|---|
| Qwen3-0.6B-AX650-llama.cpp | 751.632.384 (Q8_0, 768 MiB) | Hasta 8192 tokens en los scripts | Apache-2.0 | NPU AX650 / AX650N con llama.cpp | pp512 1414,6 tok/s; tg128 29,34 tok/s |
| Qwen/Qwen3-0.6B (upstream) | 0,6 B | No disponible en la información proporcionada | Apache-2.0 | GPU o CPU con frameworks estándar | No disponible en la información proporcionada |
| Qwen2.5-0.5B (familia) | ~0,5 B | No disponible en la información proporcionada | Apache-2.0 con restricciones según versión | GPU, CPU y NPUs con backend GGUF | No disponible en la información proporcionada |
| Llama-3.2-1B | 1,24 B | No disponible en la información proporcionada | Licencia comunitaria Llama | GPU y CPU vía GGUF | No disponible en la información proporcionada |

La comparación es limitada porque la información disponible solo cubre en detalle esta distribución; no se dispone de cifras de los modelos alternativos para contrastar throughput, calidad ni latencia.

## Limitaciones y advertencias

- Volumen del repositorio: 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente (creada el 2026-12-31) sin validación comunitaria extendida.
- Restricción de plataforma: los binarios son ARM64 específicos para AX650/AX650N; no se puede asumir su funcionamiento en otras NPUs ni en GPUs NVIDIA o AMD.
- Idiomas: solo chino e inglés declarados; el rendimiento en castellano no está verificado ni documentado.
- Riesgo de alucinación: inherente a un modelo de 0,6 B; no se han publicado evaluaciones de fidelidad, por lo que conviene validar salidas en aplicaciones sensibles.
- Calidad frente a modelos mayores: el tamaño de 0,6 B limita razonamiento complejo, matemáticas y generación de código; la model card no reporta benchmarks de calidad que respalden un uso en tareas exigentes.
- Degradación de contexto: la decodificación cae un 55,7 % a d7680 respecto a d0 (de 30,01 a 13,30 tok/s), lo que afecta a la experiencia en ventanas largas.
- Gestión de recursos NPU: es necesario detener el proceso con SIGINT para liberar CMM y NPU; un cierre forzado puede dejar recursos retenidos.
- Capacidad de concurrencia documentada limitada a `NP=2`; el rendimiento en regímenes multiusuario mayores no está medido.
- Licencia Apache-2.0: permite uso comercial, pero los términos aplicables son los del modelo base Qwen/Qwen3-0.6B y deben consultarse en el fichero LICENSE del repositorio.
- Telemetría y soporte: no hay información sobre mantenimiento continuado del paquete ni sobre versiones futuras del backend ggml-axera.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-0.6B-AX650-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
