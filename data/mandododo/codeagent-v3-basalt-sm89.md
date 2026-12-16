# mandododo/CodeAgent-v3-Basalt-sm89

## Resumen

CodeAgent-v3-Basalt-sm89 es un paquete listo para ejecutar que combina el modelo Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF con una compilación para Windows del motor de inferencia Basalt, orientada a tarjetas NVIDIA RTX 40-series (arquitectura Ada, sm_89). El modelo subyacente es un Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos, afinado para tareas de agente de código y sometido a un proceso de abliteration que elimina los mecanismos de rechazo.

El repositorio no publica pesos nuevos ni un entrenamiento propio: empaqueta el modelo en formato propietario `.basalt` versión 2 (60 GB, dividido en partes de 8 GiB), junto con el motor Basalt 0.7.3 compilado para sm_89, las DLL de cuBLAS 13.4.3, un script de instalación en PowerShell y documentación para integrarlo con OpenCode y T3 Code. La relevancia práctica está en que reduce la puesta en marcha a un solo comando en equipos Windows con GPU consumer de 16 GB o más, exponiendo un servidor compatible con la API de OpenAI en `http://127.0.0.1:8080/v1` con el nombre de modelo `codeagent-v3`.

El pack incluye los expertos cuantizados en IQ3_XXS (GSQ-RCO), la tabla n-gram en BF16, un drafter MTP (multi-token prediction) copiado de un pack base de Qwen4-35B-A3B y el codificador de imágenes, lo que sugiere capacidades multimodales de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con drafter MTP y codificador de imágenes |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos IQ3_XXS (GSQ-RCO); tabla n-gram en BF16; pack completo en BF16-MTP según el nombre del fichero |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` versión 2 (propietario del motor Basalt); el modelo base se distribuye en GGUF |
| Tamano del repositorio | 60,5 GB |
| Motor de inferencia | Basalt 0.7.3 (rama `ada-home`, sm_89) |
| Plataforma objetivo | Windows x64, NVIDIA RTX 40-series, driver R580 o superior |
| Interfaz | Servidor compatible con OpenAI en `http://127.0.0.1:8080/v1`, modelo `codeagent-v3` |
| Fecha de creacion | 2026-12-16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un rendimiento de decodificación propio de un modelo de 3B a coste de memoria de 35B. Sobre esa base, Private-AI-US publicó Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF, un ajuste fino orientado a tareas de agente de código con cuantización GSQ-RCO (expertos en IQ3_XXS) y un proceso de abliteration que suprime los comportamientos de rechazo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

El pack de mandododo añade tres componentes técnicos: un drafter MTP (multi-token prediction) tomado de un pack base de Qwen4-35B-A3B mediante `--sections-from`, que habilita decodificación especulativa para aumentar el throughput; un codificador de imágenes, lo que indica soporte de entrada visual; y una tabla n-gram en BF16 procedente del GGUF original. El motor Basalt 0.7.3 se compila específicamente para sm_89 (Ada Lovelace) y se distribuye junto con `cublas64_13.dll` y `cublasLt64_13.dll` de CUDA 13.4.3.

## Capacidades

- Generación de texto y razonamiento general, con especialización en tareas de agente de código (CodeAgent-v3).
- Generación y edición de código en el contexto de flujos de trabajo agénticos.
- Soporte de entrada de imágenes mediante el codificador de imágenes incluido en el pack.
- Decodificación especulativa mediante drafter MTP, que acelera la generación.
- Servidor compatible con la API de OpenAI (`/v1`), lo que facilita la integración con clientes existentes.
- Integración documentada con OpenCode como proveedor y con T3 Code a través de OpenCode.
- Comportamiento sin rechazos gracias a la abliteration del modelo base (esto es una característica declarada, no una garantía de seguridad).
- Soporte de tool calling y agentes multi-paso: no confirmado explícitamente en la información disponible, aunque la denominación CodeAgent-v3 y la integración con OpenCode apuntan a ese uso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código local en Windows: el script `setup-basalt.ps1` instala el motor, el modelo y OpenCode en un solo paso, de modo que un desarrollador con una RTX 4080 o 4090 obtiene un servidor OpenAI-compatible en localhost sin depender de la nube.
- Automatización de tareas de agente en IDE: al integrarse como proveedor de OpenCode, el modelo puede ejecutar flujos de edición de código multi-paso (leer ficheros, proponer parches, ejecutar comandos) desde T3 Code.
- Procesamiento de capturas y diagramas: el codificador de imágenes incluido permite pasar capturas de pantalla de errores o diagramas de arquitectura como entrada para generar código o explicaciones.
- Prototipado rápido de aplicaciones con API OpenAI: cualquier cliente que hable con la API de OpenAI puede apuntar a `http://127.0.0.1:8080/v1` con el modelo `codeagent-v3`, lo que permite sustituir llamadas a la nube por inferencia local en pruebas.
- Evaluación de modelos abliterated: investigadores interesados en estudiar el efecto de la abliteration sobre el comportamiento de rechazo y la calidad en tareas de código pueden reproducir el entorno exacto con checksums SHA-256 verificados.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, el modelo es adecuado para procesar código propietario sin enviar datos a servicios externos.
- Benchmarking de motores de inferencia: el pack permite comparar el rendimiento de Basalt frente a llama.cpp o vLLM sobre el mismo modelo cuantizado en IQ3_XXS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es de inferencia: en una RTX 4090 con 64 GB de RAM se midieron aproximadamente 288 tok/s para una sola petición, y aproximadamente 273 tok/s reteniendo 8 GB de VRAM para simular una tarjeta de 16 GB. No se probó en una RTX 4080 real ni con 16 GB de RAM de sistema.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 60 GB en disco; el script genera una configuración para una tarjeta de 16 GB, lo que indica que el modelo puede ejecutarse con 16 GB de VRAM mediante descarga parcial de expertos a RAM del sistema.
- GPU recomendadas: RTX 4090 (probada, sm_89); RTX 4080 (objetivo declarado, no probada); cualquier GPU RTX 40-series con sm_89.
- Cabe en GPU consumer: sí, en RTX 40-series de 16 GB o más, según la configuración incluida.
- RAM del sistema: se probó con 64 GB; no se probó con 16 GB. El script comprueba el fichero de paginación, lo que sugiere que se requiere memoria virtual adicional.
- Almacenamiento: NVMe SSD con aproximadamente 70 GB libres.
- Driver: NVIDIA R580 o superior.
- Opciones de despliegue: Basalt 0.7.3 (servidor OpenAI-compatible incluido); el modelo base está disponible en GGUF, por lo que también podría desplegarse con llama.cpp u otros motores compatibles, aunque no se documenta en este repositorio.
- Throughput estimado: ~288 tok/s en RTX 4090 con 64 GB de RAM; ~273 tok/s con 8 GB de VRAM retenidos.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CodeAgent-v3-Basalt-sm89 (este) | 35B totales / 3B activos | No disponible | Apache-2.0 | `.basalt` v2 | Repo HF, 60,5 GB |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF | 35B / 3B | No disponible | Apache-2.0 | GGUF | Repo HF (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | Apache-2.0 (según el autor) | No disponible | Repo HF (modelo original) |

La diferencia principal de este repositorio frente a sus dos antecesores no es el modelo sino el empaquetado: añade el motor Basalt compilado para sm_89, el drafter MTP, el codificador de imágenes y un instalador automatizado para Windows. El modelo base GGUF es la alternativa directa para usuarios de llama.cpp u otros motores; Qwen4-35B-A3B es la referencia sin abliteration ni ajuste para agentes de código.

## Limitaciones y advertencias

- El modelo está abliterated: no rechaza peticiones, lo que implica que no aplica salvaguardas de contenido y no es adecuado para aplicaciones expuestas a usuarios finales sin una capa de moderación propia.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de la calidad del ajuste CodeAgent-v3 ni del impacto de la abliteration en tareas de código.
- La cuantización IQ3_XXS de los expertos es agresiva y puede degradar la calidad frente a BF16 o Q8.
- La longitud de contexto no está documentada; no se puede asumir la ventana nativa de Qwen4-35B-A3B sin verificación.
- Los idiomas soportados no están documentados.
- El formato `.basalt` v2 es propietario del motor Basalt; no es portable a llama.cpp, vLLM ni Ollama sin reconvertir desde el GGUF original.
- El motor Basalt 0.7.3 está compilado solo para sm_89 (RTX 40-series); no funciona en GPUs anteriores ni en arquitecturas Blackwell sin recompilar.
- Solo se ha probado en una RTX 4090 con 64 GB de RAM; el comportamiento en una RTX 4080 real o con 16 GB de RAM de sistema no está verificado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-16: no hay historial de uso ni validación comunitaria.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el motor Basalt se distribuye bajo MIT según el autor; conviene verificar los términos de las DLL de cuBLAS (redistribuible de NVIDIA) antes de redistribuir el paquete.
- El script de instalación descarga y ejecuta componentes de terceros desde el repositorio; se recomienda verificar los checksums SHA-256 incluidos antes de ejecutarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mandododo/CodeAgent-v3-Basalt-sm89
- Modelo base GGUF: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-CodeAgent-v3-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt (rama ada): https://github.com/armandodollia/basalt_ada
- Motor Basalt (origen): https://github.com/KurrynDev13/Basalt-Ada
