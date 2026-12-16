# 1bit-MONSTER/qwen3.6-27b-loom

## Resumen

`qwen3.6-27b-loom` es un paquete de despliegue para el runtime Loom (ecosistema HRX de ROCm) que empaqueta el checkpoint GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` de Unsloth, sin modificar los pesos, junto con un `model.json` y programas `.loom` listos para ejecutar. Lo publica el usuario 1bit-MONSTER y su objetivo no es entrenar un modelo nuevo, sino ofrecer una ruta de inferencia optimizada para GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), donde se generó con el flujo `loom-skills`.

El modelo subyacente es Qwen3.6-27B en cuantización UD-Q4_K_XL, con soporte de razonamiento opcional, tool calling estilo OpenAI y una ventana de contexto de 169.984 tokens por petición. La aportación diferencial del paquete es el rendimiento medido frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina: hasta un +58 % en decodificación y +67 % en prefill, con decodificación especulativa DFlash activada por defecto (profundidad 3) y 4 peticiones concurrentes.

Es relevante ahora porque demuestra que es posible superar el techo de rendimiento de llama.cpp en hardware AMD integrado mediante un runtime especializado con espera activa de completions y decodificación especulativa, un nicho (inferencia local de un modelo de 27B en una APU) que hasta hace poco dependía casi exclusivamente de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.6-27B; arquitectura interna no detallada en la información disponible) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 169.984 tokens por petición |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (única cuantización empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: es un envoltorio de despliegue del GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` publicado por Unsloth. La arquitectura subyacente corresponde a la familia Qwen3.6-27B, un transformer denso de 27.000 millones de parámetros; la información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La innovación técnica está en la capa de inferencia. Loom sirve el checkpoint con un preset propio que activa decodificación especulativa DFlash (profundidad 3, usando el drafter `Anbeeld/Qwen3.6-27B-DFlash-GGUF`), espera activa de completions en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete expone una API compatible con `/v1/chat/completions` de OpenAI y permite desactivar el modo de razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (etiquetas think), desactivable por petición.
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa DFlash integrada y activa por defecto (profundidad 3).
- Contexto largo de hasta 169.984 tokens por petición, con rendimiento medido hasta 32k tokens de contexto.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- API HTTP estilo OpenAI en el puerto 8080.
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream sí la soporta).
- Entrada y salida de audio: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de código en una APU Strix Halo: con 169.984 tokens de contexto y tool calling, el modelo puede mantener sesiones largas sobre un repositorio y ejecutar llamadas a herramientas de edición y búsqueda sin salir de la máquina, a 24,5 tok/s de decodificación.
- Procesamiento de documentos extensos: el prefill sostenido de ~500 tok/s hasta 8k tokens y ~420 tok/s a 32k permite resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens en un único paso.
- Servidor de chat multi-cliente en local: con 4 peticiones concurrentes y 46,1 tok/s agregados, es adecuado para un equipo pequeño que comparta una única máquina con GPU AMD.
- Agentes de varios pasos: el modo de razonamiento opcional y el tool calling permiten cadenas de razonamiento y acción (planificar, llamar a herramientas, verificar) sin coste de API externa.
- Evaluación y benchmarking de runtimes: el paquete incluye metodología y cifras comparativas frente a llama.cpp ROCm, por lo que sirve como referencia reproducible para medir el impacto de la decodificación especulativa y la espera activa.
- Prototipado de pipelines RAG: el contexto de 169.984 tokens permite inyectar muchos fragmentos recuperados en un solo prompt, y la API OpenAI facilita integrarlo con frameworks existentes (LangChain, LlamaIndex) cambiando solo la URL base.
- Despliegue sin root en hosts con memlock limitado: el paquete documenta el arranque con `systemd-run --user` y `SystemCallFilter=~io_uring_setup`, lo que facilita entornos de desarrollo compartidos.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, mismo GGUF y mismas peticiones, Loom frente a llama.cpp ROCm (build no registrado; argumentos del servidor no registrados). Valores medianos de 1 sesión.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 18,2 | 24,5 | +35 % | 13,5 | 181 % ‡ |
| Decode tok/s, contexto 2k | 15,4 | 24,2 | +57 % | 13,4 | 181 % ‡ |
| Decode tok/s, contexto 32k | 13,2 | 20,8 | +58 % | 12,0 | 173 % ‡ |
| Prefill tok/s, documento 1k | 296,9 | 497,2 | +67 % | 895,7 | 56 % |
| Prefill tok/s, documento 2k | 300,9 | 495,5 | +65 % | 892,1 | 56 % |
| Prefill tok/s, documento 8k | 312,3 | 500,0 | +60 % | 871,2 | 57 % |
| Prefill tok/s, documento 16k | 287,9 | 467,3 | +62 % | 844,7 | 55 % |
| Prefill tok/s, documento 32k | 263,3 | 419,8 | +59 % | 796,4 | 53 % |
| 4 streams, decode agregado tok/s | 38,6 | 46,1 | +19 % | 53,8 | 86 % |
| Decodificación especulativa, tokens aceptados | — | — | — | n/a | n/a |

Notas metodológicas: en las filas de un solo stream Loom usa drafting DFlash profundidad 3 y llama.cpp no usa drafting (no es la misma configuración); en las 4 streams ambos van sin drafting. El roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. El símbolo ‡ indica valores medidos por encima del techo modelado. No se publicaron resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un GGUF de 27B en UD-Q4_K_XL, que por tamaño típicamente ronda los 15-17 GB, aunque la información proporcionada no lo confirma.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, "Strix Halo"), donde se generó y midió el paquete.
- GPU recomendadas: el paquete está orientado a AMD; no se documentan resultados en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada fuera de Strix Halo; el runtime Loom usa el backend AMD (amdgpu).
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; opciones relevantes `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run --user` y `SystemCallFilter=~io_uring_setup`, o elevar `ulimit -l`.
- Latencia y throughput: 24,5 tok/s de decodificación en prompt corto, 497,2 tok/s de prefill en documento de 1k y 46,1 tok/s agregados con 4 streams (cifras medidas frente a llama.cpp ROCm en la misma máquina).

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento en la misma máquina | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.6-27b-loom (este) | 27B | 169.984 tokens | 24,5 tok/s decode corto; 497,2 tok/s prefill 1k | Apache 2.0 | Paquete Loom en Hugging Face |
| llama.cpp ROCm con el mismo GGUF | 27B | no disponible en la info | 18,2 tok/s decode corto; 296,9 tok/s prefill 1k | Apache 2.0 (GGUF) | Runtime generalista |
| unsloth/Qwen3.6-27B-GGUF | 27B | no disponible en la info | no disponible | Apache 2.0 | Checkpoint GGUF en Hugging Face |

La comparativa de calidad frente a otros modelos de 27B (por ejemplo de la familia Qwen3 o Llama) no está disponible porque el paquete no publica benchmarks de exactitud. La única comparación medida es de rendimiento de inferencia frente a llama.cpp ROCm sobre el mismo GGUF.

## Limitaciones y advertencias

- Sesgos: no documentados en la información proporcionada; al ser un fine-tune/empaquetado del modelo base, hereda los sesgos de Qwen3.6-27B.
- Alucinación: riesgo no cuantificado; no hay benchmarks de exactitud publicados.
- Idiomas: no se especifican los idiomas soportados.
- Entrada de imagen: Loom no la soporta, aunque el modelo upstream sí; si se necesita visión hay que usar otro runtime.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint base de Unsloth y del drafter DFlash.
- Dependencia de hardware: el paquete y sus mediciones están ligados a AMD Strix Halo (gfx1151); no hay datos de funcionamiento en NVIDIA ni en otras GPU AMD.
- Runtime joven: `hrx-loom` 0.3.0 y el ecosistema Loom tienen pocas descargas (55) y ningún like, por lo que la madurez y el soporte comunitario son limitados.
- Configuración de rendimiento: las cifras de Loom usan espera activa de completions (consume CPU mientras hay trabajo en GPU) y pool de memoria fijo; sin esos ajustes el rendimiento puede variar.
- Metodología de benchmarks: medianas de una sola sesión, build y argumentos de llama.cpp no registrados, y configuraciones de drafting distintas entre motores en las filas de un stream; los márgenes deben interpretarse con cautela.
- Límite de salida: 4.096 tokens por petición en el preset, insuficiente para generaciones muy largas sin ajustar la configuración.
- Memlock: en hosts con límite de 8 MiB hay que usar `systemd-run` o elevar `ulimit -l`, lo que añade fricción operativa.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-loom
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Drafter de decodificación especulativa: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
