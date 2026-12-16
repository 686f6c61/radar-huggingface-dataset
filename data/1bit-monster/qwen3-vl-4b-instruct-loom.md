# 1bit-MONSTER/qwen3-vl-4b-instruct-loom

## Resumen

`1bit-MONSTER/qwen3-vl-4b-instruct-loom` es un paquete de despliegue para AMD Loom del checkpoint GGUF `Qwen/Qwen3-VL-4B-Instruct-GGUF` de Alibaba (variante Q4_K_M), empaquetado en formato `.loom` junto con una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: los pesos son los del Qwen3-VL-4B-Instruct original, sin modificar, y lo que aporta el repositorio es una integración lista para ejecutar sobre GPUs AMD, en concreto sobre el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Qwen3-VL-4B-Instruct es un modelo multimodal de visión y lenguaje de 4.000 millones de parámetros, con soporte de entrada de imagen, tool calling y ventanas de contexto muy largas (228.352 tokens por petición en este preset). El paquete de Loom añade un servidor compatible con la API OpenAI (`/v1/chat/completions`), gestión de concurrencia (4 peticiones simultáneas) y mediciones de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina.

Su relevancia ahora es práctica: ofrece una alternativa de inferencia para hardware AMD con aceleración de GPU donde llama.cpp no exprime el ancho de banda, con mejoras medidas de entre el 4 % y el 121 % según la métrica, y un flujo de instalación reproducible con `pipx` y `loom-fetch`. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones de copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 228.352 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de visión en F16 (`mmproj-Qwen3VL-4B-Instruct-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en `.loom` (programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL que acepta texto e imágenes como entrada y produce texto. El paquete incluye un proyector de visión separado (`mmproj-Qwen3VL-4B-Instruct-F16.gguf`) que se usa para codificar las imágenes antes de pasarlas al modelo de lenguaje. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no aparece en la model card del repositorio.

La innovación técnica de este repositorio no está en los pesos sino en el runtime: Loom ejecuta el GGUF mediante kernels generados y un planificador con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), además de un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elástica. El paquete se generó con el flujo `loom-skills` sobre un Ryzen AI Max+ 395 y se validó con puertas de corrección (`golden` y `compare`) contra la referencia de llama.cpp sobre el mismo GGUF, con divergencias calificadas como empates cercanos.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas (idiomas exactos no disponibles).
- Comprensión de imágenes: entrada multimodal con partes `image_url` al estilo OpenAI, procesadas por el proyector F16.
- Tool calling / function calling con `tools` y `tool_calls` en formato OpenAI.
- Servidor HTTP compatible con `/v1/chat/completions`, con parámetros de muestreo `temperature`, `top_p`, `top_k` y `seed`.
- Concurrencia de hasta 4 peticiones simultáneas.
- Contexto de hasta 228.352 tokens por petición, con salida máxima de 4.096 tokens (límite del preset `max_tokens`).
- Modo de razonamiento o thinking: no aplica en este paquete (marcado como "not applicable" en la tabla de features).
- Decodificación especulativa: no aplica (no hay cabeza MTP en el GGUF ni drafter para este modelo exacto).
- Entrada y salida de audio: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de producto junto con el texto del usuario y responder en conversaciones multi-turno, gracias a la ventana de 228.352 tokens que permite arrastrar historial largo sin truncar.
- Automatización de extracción de datos de documentos: con 228k tokens de contexto y soporte de imagen, se pueden pasar facturas, albaranes o formularios escaneados y pedir la extracción estructurada en JSON mediante tool calling.
- Asistente de código con contexto de repositorio: el modelo admite tool calling y ventanas de 32k tokens o más; en un servidor Loom con 4 hilos concurrentes se puede integrar en un IDE o en un bot de revisión de PR que consulte herramientas externas.
- Análisis de imágenes en pipelines de control de calidad: el proyector de visión F16 permite clasificar o describir imágenes industriales; el despliegue en Strix Halo con 4 peticiones concurrentes cubre un flujo de inspección con varias cámaras.
- Chatbot local sobre hardware AMD: el paquete está pensado para ejecutarse en un Ryzen AI Max+ 395 sin GPU dedicada; sirve para prototipos de asistentes privados que no pueden salir a la nube.
- Evaluación comparativa de runtimes: el repositorio incluye metodología y cifras frente a llama.cpp ROCm sobre el mismo GGUF; es útil como banco de pruebas para decidir entre motores de inferencia en AMD.
- Generación de descripciones accesibles: dado que acepta imagen y texto, puede generar texto alternativo o descripciones para catálogos y repositorios de imágenes.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,2 | 78,5 | +7 % | 91,5 | 86 % |
| Decode tok/s, contexto 2k | 50,0 | 67,0 | +34 % | 81,8 | 82 % |
| Decode tok/s, contexto 32k | 28,4 | 29,5 | +4 % | 31,6 | 93 % |
| Prefill tok/s, documento 1k | 1686,6 | 3060,0 | +81 % | 5792,5 | 53 % |
| Prefill tok/s, documento 2k | 1373,1 | 3030,4 | +121 % | 5575,0 | 54 % |
| Prefill tok/s, documento 8k | 1202,4 | 2159,2 | +80 % | 4550,2 | 47 % |
| Prefill tok/s, documento 16k | 823,4 | 1702,3 | +107 % | 3654,5 | 47 % |
| Prefill tok/s, documento 32k | 614,8 | 1084,3 | +76 % | 2622,2 | 41 % |
| 4 streams, decode agregado tok/s | 203,5 | 276,7 | +36 % | 347,2 | 80 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Notas de metodología: valores medianos de una sesión; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; los argumentos del servidor llama.cpp ROCm no se registraron; la máquina tenía carga (load average 4,23 al inicio y 6,77 al final sobre 32 núcleos), por lo que las cifras son un suelo y no una medición en máquina quieta. Medido el 2026-12-03.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF es Q4_K_M de un modelo de 4B, más el proyector F16, y el preset reserva un pool de memoria fijo al arrancar.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"); es la única configuración con mediciones publicadas.
- Dispositivo de ejecución: `amdgpu://` con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- GPU consumer: no hay datos de ejecución en GPUs NVIDIA ni en otras AMD; el paquete está orientado a Strix Halo.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` como servidor compatible con OpenAI. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` bajo `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS` o subir `ulimit -l`.
- Latencia y throughput: los de la tabla de benchmarks (78,5 tok/s de decode en prompt corto; 3060 tok/s de prefill en documento de 1k; 276,7 tok/s agregados con 4 streams).
- Límites del preset: 4 peticiones concurrentes y 4.096 tokens de salida máxima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3-vl-4b-instruct-loom` | 4B | 228.352 tokens (preset Loom) | Si | Apache 2.0 | Paquete `.loom` en Hugging Face; requiere runtime Loom |
| `Qwen/Qwen3-VL-4B-Instruct-GGUF` | 4B | No disponible en esta ficha | Si | Apache 2.0 | GGUF oficial; se ejecuta con llama.cpp y otros motores GGUF |
| Qwen3-VL-4B-Instruct (formato original) | 4B | No disponible en esta ficha | Si | Apache 2.0 | Pesos originales en Hugging Face; requiere transformers u otro runtime |

La diferencia entre las tres entradas no es de pesos sino de empaquetado y runtime: el paquete de Loom añade servidor OpenAI, concurrencia y kernels generados para gfx1151, mientras que el GGUF oficial es el mismo archivo base y funciona con llama.cpp. No hay datos de benchmarks de calidad para comparar el rendimiento intrínseco del modelo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un paquete de despliegue, no un modelo nuevo: cualquier limitación de Qwen3-VL-4B-Instruct (sesgos, alucinaciones, cobertura de idiomas) se hereda sin cambios.
- La model card no documenta sesgos, tasas de alucinación ni idiomas soportados; hay que consultar la documentación del modelo base antes de usarlo en producción.
- Las mediciones de rendimiento son de una sola sesión y en una máquina con carga (load average 4,23-6,77), por lo que son un suelo, no un valor de referencia en máquina quieta.
- La puerta `kernel_tests` figura como "no evidence": los kernels generados no tienen tests unitarios publicados contra implementaciones de referencia.
- La puerta `vision` aparece truncada en la información disponible; no se puede confirmar el resultado de la validación de la entrada de imagen.
- La decodificación especulativa no está soportada (no hay cabeza MTP en el GGUF ni drafter para este modelo).
- El modo de razonamiento o thinking no aplica en este paquete.
- Requiere el runtime Loom (`hrx-loom==0.3.0`), no es un GGUF estándar que se pueda cargar directamente en llama.cpp u Ollama.
- En hosts con memlock de 8 MiB hay que aplicar el workaround con `systemd-run` o subir `ulimit -l`.
- Límite de 4 peticiones concurrentes y 4.096 tokens de salida máxima impuesto por el preset.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del proyecto Loom y de las dependencias del runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3-vl-4b-instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
