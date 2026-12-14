# jamescaden/Kestrel-Algorithms-Q5

## Resumen

Kestrel Algorithms Q5 es un modelo de generacion de codigo especializado en problemas de algoritmia, publicado por el usuario jamescaden bajo el paraguas tecnico "DudZ". Se trata de un merge de pesos derivado de cinco checkpoints de la familia Qwen2 de 1.5B (Archer-Code, DeepCoder, DeepScaleR, ZR1 y DeepSeek-R1-Distill-Qwen), orientado a escribir funciones Python que superen tests automatizados y a reparar un borrador fallido en un unico intento adicional. El modelo almacena 1.777.088.000 parametros y se distribuye cuantizado en Q5_K_M con compresion sin perdida de los bytes cuantizados.

Su relevancia actual radica en el enfoque de empaquetado: no es solo un fichero de pesos, sino un paquete con runtime propio (libreria "dudz-kestrel"), formato de pesos Osmium QA01, launcher firmado, verificacion por SHA-256 y un cliente de reparacion que evalua el codigo en un sandbox WebAssembly local antes de aceptar una segunda version. Todo el conjunto ocupa 1.238 GB, lo que permite ejecutarlo en una unica GPU consumer.

El modelo esta pensado para flujos de "genera, ejecuta, repara" sobre problemas cortos de programacion competitiva y funciones Python, no como asistente conversacional general. Su ventana de contexto efectiva para el bucle de reparacion se limita a 4.096 tokens generados antes de forzar la escritura de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2 (merge de checkpoints de 1.5B); detalles de capas y dimensiones no disponibles |
| Parametros totales | 1.777.088.000 almacenados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana nominal; el cliente de reparacion fuerza escritura tras 4.096 tokens generados |
| Tipos de cuantizacion | Q5_K_M (unico formato publicado), con compresion sin perdida de los bytes cuantizados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (conserva avisos MIT y Apache de los modelos upstream) |
| Formato de pesos | Osmium QA01 (formato propietario de DudZ), requiere el launcher suministrado; no se publican safetensors ni GGUF |
| Tamano del fichero de pesos | 1.237.632.918 bytes (1.238 GB) |
| Tamano del repositorio | 1.3 GB |
| Libreria | dudz-kestrel |
| Modelos base del merge | Fate-Zero/Archer-Code-1.5B, agentica-org/DeepCoder-1.5B-Preview, Zyphra/ZR1-1.5B, deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, agentica-org/DeepScaleR-1.5B-Preview |
| Plataforma soportada | Windows x64, Python 3.11 o superior, driver NVIDIA compatible con CUDA 13.5 |
| Hardware de referencia | RTX 5090 (SM120) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Segun la model card, DudZ fusiono canales feed-forward seleccionados de cuatro checkpoints relacionados (DeepCoder-1.5B-Preview, DeepScaleR-1.5B-Preview, ZR1-1.5B y DeepSeek-R1-Distill-Qwen-1.5B) sobre el backbone de Archer-Code-1.5B, todos ellos derivados de la arquitectura Qwen2 de 1.5B. Posteriormente cuantizo el checkpoint fusionado a Q5_K_M y comprimio esos bytes cuantizados sin perdida. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al ser un merge, hereda las caracteristicas de sus progenitores sin un pipeline de alineamiento propio documentado.

La innovacion tecnica destacable no esta en la arquitectura del transformer, sino en el empaquetado y el bucle de inferencia. El paquete incluye un decodificador de paginas de pesos con dos modos: decodificacion en CPU durante el arranque (por defecto) o decodificacion en GPU con un indice de reinicio de 5.093.212 bytes. En siete arranques en caliente, el modo CPU estuvo listo en 0.936 s, el modo GPU indexado en 1.151 s y el modo GPU sin indice en 3.387 s, restaurando los mismos tensores cuantizados en memoria. Ademas, el cliente de reparacion ejecuta el primer borrador en un sandbox WebAssembly (Wasmtime + CPython WASI), solicita una unica reparacion si fallan las comprobaciones publicas y solo reemplaza el borrador original si la nueva version mejora esas comprobaciones.

## Capacidades

- Generacion de funciones Python para problemas de algoritmia y programacion competitiva.
- Autocorreccion acotada: un unico intento de reparacion por tarea, validado contra comprobaciones publicas en sandbox antes de aceptarse.
- Razonamiento paso a paso heredado de los checkpoints destilados de DeepSeek-R1 (ZR1, R1-Distill y DeepScaleR), con etiquetas think en la generacion.
- Generacion de codigo orientada a matematicas y algoritmos (herencia de DeepScaleR y DeepCoder).
- Servidor local compatible con API estilo OpenAI en `http://127.0.0.1:8080/v1` para clientes de chat ordinarios.
- Ejecucion de tareas mediante `repair.py` con ficheros JSON de tarea que incluyen problema y salidas esperadas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de funciones Python para problemas de algoritmia: el modelo escribe una funcion a partir de un enunciado y ejemplos, y el cliente la valida contra las comprobaciones publicas en un sandbox WebAssembly antes de devolverla, lo que encaja en entornos de practica de programacion competitiva.
- Autocorreccion de codigo fallido en un solo paso: cuando el primer borrador no pasa los tests publicos, el cliente solicita una reparacion; si la nueva version no mejora las comprobaciones, se descarta y se conserva el original, evitando regresiones silenciosas.
- Evaluacion de modelos de codigo en pipelines de investigacion: al fijar semilla, conjunto de 48 problemas y hardware (RTX 5090), sirve como banco reproducible para comparar estrategias de merge y cuantizacion.
- Prototipado local sin dependencia de la nube: el paquete completo de 1.238 GB se ejecuta en una unica GPU consumer con un servidor en loopback, util para entornos con requisitos de privacidad o sin conectividad.
- Integracion en herramientas de ensenanza de programacion: el bucle generar-ejecutar-reparar con feedback de tests publicos puede alimentar ejercicios autocorregidos donde el estudiante ve el codigo y su validacion.
- Benchmarking de decodificadores de pesos comprimidos: los dos modos de decodificacion de paginas (CPU y GPU indexada) permiten medir el impacto del arranque en pipelines de servicio con reinicios frecuentes.
- Generacion asistida de utilidades matematicas y algoritmicas en scripts internos: para funciones cortas y bien especificadas, el modelo puede producir borradores que un humano revisa y valida con la suite de tests del proyecto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 48 problemas de programacion retenidos, una semilla y una RTX 5090:

| Metrica | Decodificacion CPU (por defecto) | Decodificacion GPU con indice |
|---|---:|---:|
| Programas que pasan todos los tests publicos y ocultos | 33/48 | 33/48 |
| Entradas ocultas superadas | 599/768 | 599/768 |
| Segundos por programa correcto | 27.84 | 28.16 |
| Tokens generados/s en peticiones de codigo | 435.49 | 430.48 |

Datos adicionales de arranque en caliente (siete lanzamientos por configuracion): 0.936 s con decodificacion CPU, 1.151 s con GPU indexada y 3.387 s con GPU sin indice. La validacion de descarga privada reprodujo 33/48 programas y 599/768 entradas ocultas, con 48/48 respuestas identicas byte a byte respecto a una ejecucion anterior, a 29.10 s por programa correcto y 417.45 tokens/s. El modo de reparacion mejorado subio de 32 a 33 programas correctos respecto al modo anterior. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero de pesos es de 1.238 GB en Q5_K_M, por lo que el modelo cabe holgadamente en GPUs consumer de 8 GB o mas, aunque no se documenta el consumo real en inferencia.
- GPU de referencia: RTX 5090 (SM120) con driver compatible con CUDA 13.5.
- Sistema operativo: exclusivamente Windows x64; no se documenta soporte para Linux ni macOS.
- Python 3.11 o superior de 64 bits.
- Despliegue: launcher propio `launch.py` con la libreria dudz-kestrel; servidor local con API estilo OpenAI en `127.0.0.1:8080/v1`. No se soportan vLLM, llama.cpp, Ollama ni TGI, ya que el formato Osmium QA01 es propietario.
- Dependencias adicionales: archivo de librerias CUDA de aproximadamente 426 MB descargado en el primer arranque (o `cuda.zip` para modo offline), Wasmtime y CPython WASI para el juez local.
- Throughput medido: 435.49 tokens/s (CPU decoder) y 430.48 tokens/s (GPU decoder) en peticiones de codigo sobre RTX 5090; 27.84-28.16 s por programa correcto.
- Arranque en caliente: 0.936 s (CPU), 1.151 s (GPU indexada), 3.387 s (GPU sin indice).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Kestrel Algorithms Q5 | 1.777 M almacenados | no disponible (4.096 tokens generados en reparacion) | Merge de codigo y algoritmia con bucle de reparacion | Apache 2.0 | Osmium QA01, runtime propio solo Windows |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 tokens (tipico en la familia Qwen2.5) | Razonamiento destilado de R1 | MIT | safetensors, GGUF, amplio soporte |
| agentica-org/DeepCoder-1.5B-Preview | 1.5B | no disponible | Generacion de codigo | no disponible | safetensors, ecosistema estandar |
| agentica-org/DeepScaleR-1.5B-Preview | 1.5B | no disponible | Razonamiento matematico y algoritmico | no disponible | safetensors, ecosistema estandar |

La ventaja de Kestrel frente a sus progenitores es el empaquetado verificado y el bucle de reparacion integrado; la desventaja es la ausencia de formatos estandar (safetensors, GGUF) y el confinamiento a Windows x64 con runtime propietario, lo que limita su portabilidad frente a los checkpoints originales.

## Limitaciones y advertencias

- Solo funciona en Windows x64 con Python 3.11+ y driver NVIDIA compatible con CUDA 13.5; no hay soporte documentado para Linux, macOS ni CPU pura.
- El formato de pesos Osmium QA01 es propietario y requiere el launcher suministrado; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Ventana de contexto nominal no especificada; el bucle de reparacion fuerza la escritura de codigo tras 4.096 tokens generados, lo que acota el razonamiento en tareas complejas.
- Un unico intento de reparacion por tarea: si la segunda version no mejora las comprobaciones publicas, se descarta y persiste el fallo original.
- Los benchmarks se basan en 48 problemas cortos de Python, una semilla y una maquina (RTX 5090); la generalizacion a otros dominios, lenguajes o hardware no esta validada.
- Riesgo de alucinacion inherente a los modelos de 1.5B y a la destilacion de cadenas de razonamiento; el codigo generado debe probarse siempre con los tests del usuario, como advierte la propia model card.
- Sesgos no evaluados ni documentados por el autor.
- La licencia Apache 2.0 cubre los pesos del release, pero el runtime y las dependencias del juez (Wasmtime, CPython WASI, librerias CUDA) tienen sus propios terminos.
- El primer arranque requiere descargar aproximadamente 426 MB de librerias CUDA y verificar la firma del release; en entornos sin red hay que preparar `cuda.zip` y usar `--offline`.
- Trazabilidad limitada: el autor no publica detalles de composicion del dataset, numero de tokens ni proceso de alineamiento del merge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5
- Discusion de feedback: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/discussions/1
- Resultados y metodologia (BENCHMARKS.md): https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/BENCHMARKS.md
- Mediciones de GPU (seccion startup-and-generation): https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/BENCHMARKS.md#startup-and-generation
- Resultados por pregunta (results/per-question.json): https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/results/per-question.json
- Procedencia y revisiones upstream (PROVENANCE.md): https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/PROVENANCE.md
- Licencia: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/LICENSE
- Avisos: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/NOTICE
- Configuracion del modelo: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/config.json
- Tarea de ejemplo: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5/blob/main/examples/task.json
- Archivo de librerias CUDA upstream: https://github.com/ggml-org/llama.cpp/releases/download/b13007/cudart-llama-bin-win-cuda-13.5-x64.zip
- Modelo base Archer-Code-1.5B: https://huggingface.co/Fate-Zero/Archer-Code-1.5B
- Modelo base DeepCoder-1.5B-Preview: https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview
- Modelo base DeepScaleR-1.5B-Preview: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Modelo base ZR1-1.5B: https://huggingface.co/Zyphra/ZR1-1.5B
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
