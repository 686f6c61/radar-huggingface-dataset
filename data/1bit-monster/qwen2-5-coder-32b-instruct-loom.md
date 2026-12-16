# 1bit-MONSTER/qwen2.5-coder-32b-instruct-loom

## Resumen

`1bit-MONSTER/qwen2.5-coder-32b-instruct-loom` es un paquete de despliegue para el motor AMD Loom (formato `.loom` más una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-32B-Instruct-GGUF`, en su variante de cuantización Q4_K_M. No es un modelo nuevo ni un fine-tuning: los pesos son los del Qwen2.5-Coder-32B-Instruct original de Alibaba Qwen, empaquetados para ejecutarse con `loom-serve` sobre hardware AMD, en concreto una APU Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151).

El interés del paquete es de infraestructura, no de modelado: el autor publica mediciones comparativas frente a llama.cpp ROCm sobre la misma máquina y el mismo GGUF, con mejoras de entre +6 % y +131 % según la métrica (decodificación y prefill), alcanzando entre el 94 % y el 99 % del techo roofline en decodificación. El modelo base es un transformer denso de 32.000 millones de parámetros especializado en código, con 131.072 tokens de contexto por petición y licencia Apache 2.0.

Es relevante para quienes despliegan modelos locales en APUs AMD con memoria unificada y quieren una alternativa a llama.cpp con servidor compatible con la API de OpenAI, tool calling y concurrencia de cuatro peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-Coder-32B-Instruct); empaquetado como programa Loom (`.loom`) con tarjeta `model.json` |
| Parametros totales | 32.000 millones (32B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF `qwen2.5-coder-32b-instruct-q4_k_m.gguf`); el paquete sirve el preset incluido |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como artefactos Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| API | Estilo OpenAI: `/v1/chat/completions` |
| Tool calling | Sí, estilo OpenAI (`tools` y `tool_calls`) |
| Motor de inferencia | `loom-serve` (hrx-loom 0.3.0), dispositivo `amdgpu://` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151) |
| Descargas / likes | 108 descargas, 0 likes |
| Fecha de creación / actualización | 2026-12-02 / 2026-12-15 |

## Arquitectura y entrenamiento

El paquete no introduce cambios en la arquitectura ni en el entrenamiento: reutiliza el checkpoint GGUF Q4_K_M de Qwen2.5-Coder-32B-Instruct, un transformer denso de 32B parámetros entrenado por Alibaba Qwen con un corpus orientado a código y con ajuste de instrucciones posterior. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base y no se incluyen aquí.

La innovación técnica está en el runtime: el autor generó los programas `.loom` con el flujo `loom-skills` sobre una APU Strix Halo y publica un preset de servicio con parámetros concretos. El paquete recomienda `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). Las mediciones publicadas se tomaron con esa configuración. En hosts con el límite por defecto de 8 MiB de memlock, la tarjeta indica lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` para que IREE use su proactor POSIX, o bien elevar `ulimit -l`.

## Capacidades

- Generación de texto y de código sobre el modelo base Qwen2.5-Coder-32B-Instruct, orientado a tareas de programación.
- Servidor HTTP compatible con la API de OpenAI en el endpoint `/v1/chat/completions`, con peticiones `curl` estándar.
- Tool calling / function calling con el esquema de OpenAI (`tools` y `tool_calls`).
- Concurrencia de hasta 4 peticiones simultáneas con un pool de memoria fijo.
- Ventana de contexto de 131.072 tokens por petición, con salida limitada a 4.096 tokens por el preset.
- Modo de razonamiento o thinking: no aplica según la tabla de características del autor.
- Decodificación especulativa: no aplica (el GGUF no tiene cabeza MTP y no hay drafter para este modelo exacto).
- Entrada de imagen o audio: no aplica.
- Muestreo (sampling): no determinado en la información disponible.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en estación de trabajo AMD: ejecutar `loom-serve` en una APU Ryzen AI Max+ 395 y exponer `/v1/chat/completions` para que un IDE o un plugin de autocompletado consuma el modelo sin salida a la nube, aprovechando los 131.072 tokens de contexto para incluir varios ficheros del repositorio en el prompt.
- Revisión de código en documentos largos: el prefill medido a 32k tokens es de 259,1 tok/s frente a 112,1 tok/s de llama.cpp ROCm (+131 %), lo que hace viable analizar ficheros o diffs extensos en una sola petición.
- Agentes de programación con tool calling: el soporte de `tools` y `tool_calls` estilo OpenAI permite integrar el modelo en bucles de agente que invocan herramientas (ejecución de tests, lectura de ficheros, consultas a APIs) y encadenan varios pasos.
- Servicio multiusuario ligero: con 4 peticiones concurrentes y 43,8 tok/s agregados en decodificación (frente a 35,6 tok/s de llama.cpp, +23 %), puede atender a un pequeño equipo de desarrollo en red local.
- Generación de documentación técnica y explicaciones de código: el modelo base está ajustado para instrucciones y código, y el preset limita la salida a 4.096 tokens, suficiente para resúmenes y explicaciones de funciones o módulos.
- Evaluación comparativa de motores de inferencia: el paquete incluye metodología y cifras frente a llama.cpp ROCm, por lo que sirve como referencia reproducible para medir el rendimiento de Loom en gfx1151 con el mismo GGUF y las mismas máquinas.
- Integración en pipelines de CI/CD: el servidor compatible con OpenAI permite sustituir un endpoint remoto por uno local en tareas de análisis estático asistido o generación de parches, siempre que el runner tenga el hardware AMD compatible.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento de Loom frente a llama.cpp ROCm sobre la misma máquina (AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04), el mismo GGUF y las mismas peticiones. Los valores son la mediana de una sesión; Loom se cronometra desde el cliente y llama.cpp desde su servidor. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | llama.cpp (tok/s) | Loom (tok/s) | Margen vs mejor llama.cpp | Roofline (tok/s) | % del roofline |
|---|---|---|---|---|---|
| Decodificacion, prompt corto | 10,9 | 11,6 | +6 % | 11,7 | 99 % |
| Decodificacion, contexto 2k | 8,6 | 11,0 | +28 % | 11,4 | 96 % |
| Decodificacion, contexto 32k | 4,2 | 7,8 | +86 % | 8,2 | 95 % |
| Prefill, documento 1k | 268,4 | 421,0 | +57 % | 694,5 | 61 % |
| Prefill, documento 2k | 237,5 | 437,5 | +84 % | 687,4 | 64 % |
| Prefill, documento 8k | 217,6 | 379,7 | +74 % | 647,4 | 59 % |
| Prefill, documento 16k | 170,3 | 322,5 | +89 % | 600,8 | 54 % |
| Prefill, documento 32k | 112,1 | 259,1 | +131 % | 525,3 | 49 % |
| 4 flujos, decodificacion agregada | 35,6 | 43,8 | +23 % | 46,4 | 94 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodología publicadas por el autor: el roofline se calcula para este GGUF en gfx1151 a 228 GB/s y 44 TFLOP/s sostenidos a 85 W; no se hizo barrido de ajuste en ninguno de los dos motores; los argumentos del servidor llama.cpp ROCm no se registraron; la carga de la máquina era 1,52 de media al inicio y al final de la sesión sobre 32 núcleos; la medición es del 2026-12-03. La decodificación especulativa no aplica porque el GGUF no incluye cabeza MTP ni hay drafter para este modelo.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 32B, lo que sitúa el peso de los pesos en torno a 19-20 GB, aunque la tarjeta no publica una cifra de memoria reservada; el preset usa `--pool_backing=fixed`, es decir, un pool de memoria fijo comprometido al arrancar.
- GPU objetivo: AMD Radeon 8060S integrada en la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. Las mediciones se tomaron en esa máquina concreta.
- Compatibilidad con GPU consumer: el paquete está orientado a AMD Strix Halo y al backend `amdgpu://` de Loom; no se documenta compatibilidad con GPUs NVIDIA ni con otras Radeon.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch huggingface:1bit-MONSTER/qwen2.5-coder-32b-instruct-loom:chat --materialize=copy --output=Qwen2.5-Coder-32B-Instruct` y servicio con `loom-serve --model=Qwen2.5-Coder-32B-Instruct '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- En hosts con memlock de 8 MiB: lanzar `loom-serve` con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` (sin root; IREE recurre a su proactor POSIX) o elevar `ulimit -l`.
- Latencia y throughput: 11,6 tok/s en decodificación con prompt corto, 7,8 tok/s a 32k de contexto, 421,0 tok/s de prefill con documento de 1k y 259,1 tok/s con documento de 32k; 43,8 tok/s agregados con 4 flujos concurrentes.
- Estado de corrección: la tabla de la tarjeta marca `kernel_tests`, `golden` y `compare` como "no evidence" (sin evidencia), por lo que la equivalencia numérica frente a la referencia de llama.cpp no está verificada en la documentación publicada.

## Comparativa con modelos similares

No hay comparativas de calidad publicadas en la información disponible. La única comparación documentada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo modelo y hardware, recogida en la sección de benchmarks. A continuación se compara el paquete con alternativas de despliegue del mismo modelo o de la misma categoría, usando solo datos disponibles:

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen2.5-Coder-32B-Instruct Q4_K_M en Loom) | 32B denso | 131.072 tokens | 11,6 tok/s decodificacion corta; 259,1 tok/s prefill 32k en Strix Halo | Apache 2.0 | Paquete `.loom` en Hugging Face, requiere hrx-loom 0.3.0 y GPU AMD |
| Qwen/Qwen2.5-Coder-32B-Instruct-GGUF (llama.cpp ROCm) | 32B denso | 131.072 tokens | 10,9 tok/s decodificacion corta; 112,1 tok/s prefill 32k en la misma máquina | Apache 2.0 | GGUF estándar, ampliamente soportado por llama.cpp, Ollama y otros |
| Qwen2.5-Coder-32B-Instruct en formato original (safetensors) | 32B denso | 131.072 tokens | No disponible en la información proporcionada | Apache 2.0 | Pesos originales para vLLM, TGI y similares |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de código de tamaño similar (por ejemplo, familias de 30B-34B) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son los del Qwen2.5-Coder-32B-Instruct original; cualquier limitación del modelo base (sesgos, alucinación, cobertura de idiomas) se hereda sin cambios.
- La tabla de corrección de la tarjeta marca `kernel_tests`, `golden` y `compare` como "no evidence": no hay evidencia publicada de que las salidas codiciosas coincidan token a token con la referencia de llama.cpp.
- Las mediciones de rendimiento son la mediana de una única sesión y con los argumentos del servidor llama.cpp ROCm sin registrar, lo que limita la reproducibilidad de la comparación.
- El paquete está orientado a un hardware concreto (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151) y a un runtime concreto (hrx-loom 0.3.0, dispositivo `amdgpu://`); no se documenta soporte para otras GPUs ni backends.
- El preset limita la salida a 4.096 tokens y la concurrencia a 4 peticiones; superar esos límites requiere modificar la configuración del preset, no documentada en detalle.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en máquinas compartidas puede afectar a otras cargas.
- En hosts con memlock de 8 MiB es necesario un lanzamiento especial bajo `systemd-run` o elevar `ulimit -l`; sin ello el servicio puede fallar al arrancar.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base; el paquete de despliegue no documenta términos adicionales.
- Idiomas soportados: no disponible en la información proporcionada, por lo que no se puede garantizar el comportamiento multilingüe más allá de lo que ofrezca el modelo base.
- El muestreo (sampling) figura como "not determined", por lo que no hay garantía documentada sobre los parámetros de muestreo del servidor.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-coder-32b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
