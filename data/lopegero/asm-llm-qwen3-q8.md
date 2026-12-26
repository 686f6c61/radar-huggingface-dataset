# lopegero/asm-llm-qwen3-q8

## Resumen

`asm-llm-qwen3-q8` es un paquete de inferencia que combina un ejecutor de modelos de lenguaje escrito en ensamblador x86-64 puro (`asm-llm`, ELF estático de 18.144 bytes) con dos modelos Qwen3 de la familia de Alibaba cuantizados a Q8_0 en un formato propio llamado `.asmbin`: Qwen3 0.6B (643.469.504 bytes) y Qwen3 1.7B (1.838.448.832 bytes). Lo publica el usuario de Hugging Face `lopegero` bajo licencia Apache 2.0.

El objetivo del proyecto es ejecutar LLM en CPU x86-64 sin GPU, sin CUDA y sin dependencias de bibliotecas compartidas, algo relevante para entornos aislados, hardware antiguo o despliegues embebidos donde no se quiere arrastrar un stack de Python o CUDA. Incluye además dos utilidades en Python de biblioteca estándar: un puente con API compatible con OpenAI (`webcil_asm_qwen_bridge.py`, puerto 8783) y una interfaz de chat de un solo archivo (`webcil_lite_app.py`, puerto 8098).

El repositorio se publicó el 23 de diciembre de 2026 y no registra descargas ni likes, por lo que debe tratarse como un proyecto experimental y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3); ejecutor en ensamblador x86-64 con extensiones AVX2, FMA y F16C |
| Parametros totales | 0,6B y 1,7B (dos variantes incluidas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2048 tokens (valor configurado en el ejemplo del puente; el modelo base Qwen3 soporta más, pero no se documenta el límite en este bundle) |
| Tipos de cuantizacion | Q8_0 (enteros de 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.asmbin` (formato propio del proyecto); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo es la de Qwen3 en su variante densa (decoder-only transformer), tomada de la familia publicada por Alibaba. El elemento diferencial del bundle no es el modelo sino el motor: `asm-llm` es un binario ELF estático escrito íntegramente en ensamblador x86-64 que implementa la carga de pesos `.asmbin` y la decodificación autoregresiva, aprovechando las instrucciones AVX2, FMA y F16C del procesador. No hay enlaces a bibliotecas compartidas, no requiere CUDA y no depende de runtime de Python para la inferencia.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo ajuste con RLHF o DPO; estos datos corresponden al modelo base Qwen3 y no aparecen documentados en el bundle. Tampoco se describe ningún mecanismo de decodificación especulativa ni optimizaciones de atención más allá del soporte SIMD estándar.

## Capacidades

- Generación de texto autoregresiva en CPU x86-64, con control de longitud mediante el parámetro `-n` y paralelismo por hilos con `-t`.
- Ejecución sin GPU, sin CUDA y sin bibliotecas compartidas (binario estático de 18 KB).
- Dos tamaños intercambiables: 0.6B (menor huella, menor calidad) y 1.7B (mayor calidad, ~2,8 GB en disco).
- Interfaz OpenAI-compatible a través del puente Python: `GET /health`, `GET /v1/models` y `POST /v1/chat/completions`, con un proceso hijo `asm-llm` por petición.
- Interfaz de chat web de un solo archivo (`webcil_lite_app.py`) con autenticación por token y soporte para upstreams tanto de tipo `llama-server` (streaming) como del puente `asm-llm` (JSON plano).
- Capacidades de razonamiento, código o matemáticas del modelo base Qwen3: no documentadas específicamente en esta ficha; se heredan del checkpoint original.
- Tool calling, modo agente, visión o audio: no documentados en la información disponible.

## Casos de uso

- Inferencia en servidores sin GPU: el binario estático permite ejecutar el modelo directamente sobre una CPU x86-64 con AVX2 en máquinas virtuales o contenedores minimalistas, evitando dependencias de CUDA y de bibliotecas dinámicas.
- Entornos aislados o regulados: al ser un único ELF estático sin enlaces compartidos, encaja en sistemas con restricciones de instalación de paquetes (por ejemplo, infraestructura OT o laboratorios con software congelado).
- Sustitución de un endpoint OpenAI en herramientas existentes: el puente expone `/v1/chat/completions` en `127.0.0.1:8783`, de modo que cualquier cliente compatible con OpenAI puede apuntar a él sin cambios en el código de aplicación.
- Chat interactivo ligero: `webcil_lite_app.py` levanta una página de chat de archivo único con autenticación por token, útil para demos internas o para prototipos en máquinas de desarrollo con poca RAM.
- Prototipos en Google Colab: la model card ofrece ejemplos de descarga con `huggingface_hub` o `wget` orientados a `/content`, lo que permite probar el flujo completo (binario + modelo + puente + chat) en un notebook antes de llevarlo a producción.
- Experimentación con motores alternativos: útil para benchmarkear el rendimiento de un runner en ensamblador frente a `llama.cpp` u `ollama` con los mismos pesos cuantizados a Q8_0.
- Evaluación del formato `.asmbin`: como referencia para quien quiera entender cómo se serializan pesos Qwen3 en un formato propio y cómo un motor mínimo puede consumirlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- CPU: Linux x86-64 con AVX2, FMA y F16C obligatorios (requisito explícito de la model card). No hay soporte para ARM ni para CPUs sin esas extensiones.
- VRAM: no aplica; toda la inferencia ocurre en memoria del sistema.
- Memoria RAM estimada: ~0,65 GB para el modelo 0.6B Q8_0 y ~1,84 GB para el 1.7B Q8_0, más el overhead del proceso (no documentado).
- GPU: no se requiere ni se soporta CUDA. Funciona en cualquier máquina Linux x86-64 con los flags de CPU indicados, tanto en servidores como en equipos de escritorio.
- Hilos: parametrizable con `-t` (el ejemplo usa `-t 4`).
- Ventana de contexto: el ejemplo del puente configura `--ctx 2048`.
- Opciones de despliegue:
  - `asm-llm` directamente desde la línea de comandos: `./asm-llm -m qwen3-1.7b-q8_0.asmbin -p "..." -n 128 -t 4`.
  - Puente OpenAI-compatible: `webcil_asm_qwen_bridge.py --port 8783 --binary ... --model ... --threads 4 --ctx 2048`. Ejecuta un `asm-llm` hijo por petición, lo que implica coste de arranque por llamada.
  - Interfaz web: `webcil_lite_app.py --host 127.0.0.1 --port 8098 --token SECRET --upstream http://127.0.0.1:8783`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de rendimiento del bundle ni comparativas publicadas en la información disponible. Lo que puede compararse son las características de distribución:

| Aspecto | asm-llm-qwen3-q8 (este bundle) | Qwen3 0.6B / 1.7B originales (formato safetensors) | `llama.cpp` + GGUF Qwen3 |
|---|---|---|---|
| Tipo de artefacto | Binario estático x86-64 + `.asmbin` | Pesos en safetensors para PyTorch/vLLM | Binario C++ + GGUF |
| Dependencias | Ninguna compartida (ELF estático) | Python, PyTorch, bibliotecas CUDA/CPU | Bibliotecas del sistema y runtime C++ |
| Cuantización | Solo Q8_0 | No cuantizado | Múltiples (Q4, Q5, Q6, Q8, etc.) |
| Aceleración | CPU x86-64 (AVX2/FMA/F16C), sin GPU | GPU NVIDIA/AMD, CPU | CPU, CUDA, Metal, Vulkan |
| Licencia | Apache 2.0 | Apache 2.0 | MIT (código) |
| Madurez/uso | 0 descargas, 0 likes | Muy alta | Muy alta |

## Limitaciones y advertencias

- Proyecto recién publicado (23 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria ni informes independientes de calidad o estabilidad.
- No se publican datos de benchmarks ni de rendimiento (tokens por segundo, latencia), por lo que no puede confirmarse la eficiencia del runner en ensamblador frente a alternativas como `llama.cpp`.
- La cuantización disponible es únicamente Q8_0, lo que impide ahorrar memoria con formatos de 4 o 5 bits; el 1.7B requiere al menos ~1,84 GB en disco y esa cifra de RAM.
- El puente OpenAI ejecuta un proceso `asm-llm` hijo por petición: es un patrón con alto coste de arranque y poco adecuado para concurrencia alta o producción.
- El ejemplo del puente fija `--ctx 2048`, muy por debajo del contexto completo que soporta el modelo base Qwen3; el contexto real estará limitado por lo que acepte el runner y por la RAM disponible.
- Los idiomas soportados no están documentados en el bundle; no se garantiza el comportamiento multilingüe sin verificación directa.
- Requisito de CPU estricto: sin AVX2, FMA y F16C el binario no funcionará (el README indica los flags obligatorios).
- Restricciones de licencia: los modelos base Qwen3 y el bundle se distribuyen bajo Apache 2.0, compatible con uso comercial, pero las utilidades Python (`webcil_asm_qwen_bridge.py`, `webcil_lite_app.py`) no tienen licencia explícita documentada en la model card; conviene verificar dicha cesión con el autor antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en esta ficha; se asumen los del modelo base Qwen3 en tamaño 0.6B/1.7B, que es limitado en tareas de razonamiento complejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lopegero/asm-llm-qwen3-q8
- Descarga del binario: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/asm-llm
- Descarga del modelo Qwen3 1.7B Q8_0: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/qwen3-1.7b-q8_0.asmbin
- Descarga del modelo Qwen3 0.6B Q8_0: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/qwen3-0.6b-q8_0.asmbin
- Puente OpenAI-compatible: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/webcil_asm_qwen_bridge.py
- Interfaz web WebCIL-Lite: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/webcil_lite_app.py
- Hash SHA-256 del binario `asm-llm`: `7f46f5bbd620f322ff6d38679270266b889bce055f6215a380702ff3cfe0228b`
- Papers, blogs o repos adicionales: no disponibles en la información proporcionada.
