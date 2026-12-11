# jamescaden/Kestrel-Algorithms-Q5

## Resumen

Kestrel Algorithms Q5 es un modelo de generación de texto especializado en la escritura de funciones Python para problemas algorítmicos, desarrollado por el usuario jamescaden bajo la marca DudZ. Se distribuye como un merge de checkpoints de la familia Qwen2 de 1,5B, combinando pesos de Archer-Code-1.5B, DeepCoder-1.5B-Preview, ZR1-1.5B, DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview. El modelo almacena 1.777.088.000 parámetros y se empaqueta en un único archivo de 1.237.632.918 bytes en formato propietario Osmium QA01, cuantizado a Q5_K_M y comprimido sin pérdida.

El modelo no se presenta como un modelo de propósito general, sino como un componente dentro de un flujo de trabajo de reparación de código: genera un primer borrador de función, lo valida contra ejemplos públicos en un sandbox WebAssembly local y, si falla, solicita una única reparación. Está pensado para ejecutarse en Windows x64 con Python 3.11 o superior y una GPU NVIDIA compatible con CUDA 13.5, y requiere un launcher propio (`launch.py`) además de un cliente de reparación (`repair.py`).

Su relevancia radica en el enfoque de empaquetado y despliegue: un modelo de 1,5B con decodificación de páginas de pesos en CPU o GPU, un índice de reinicio de 5 MB y un servidor local con API compatible con OpenAI en `http://127.0.0.1:8080/v1`. Sobre 48 problemas de programación reservados, el modo de reparación mejorado resolvió correctamente 33 programas y 599 de 768 entradas ocultas en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), merge de checkpoints |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (cuantización del checkpoint mergeado) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (con avisos upstream MIT y Apache retenidos) |
| Formato de pesos | Osmium QA01 (archivo único de 1.237.632.918 bytes, comprimido sin pérdida) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. DudZ combinó canales feed-forward seleccionados de cuatro checkpoints relacionados (DeepCoder-1.5B-Preview, ZR1-1.5B, DeepSeek-R1-Distill-Qwen-1.5B y DeepScaleR-1.5B-Preview) sobre el backbone de Archer-Code-1.5B. Todos los modelos de origen pertenecen a la familia Qwen2 de 1,5B, lo que hace compatible la fusión de tensores. Posteriormente, el checkpoint mergeado se cuantizó a Q5_K_M y los bytes cuantizados se comprimieron sin pérdida en el formato Osmium QA01.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card describe el resultado como un modelo que "escribe funciones Python para problemas algorítmicos, ejecuta tus ejemplos y puede reparar un borrador fallido una vez". La innovación técnica destacable no está en la arquitectura del modelo en sí, sino en el empaquetado y el runtime: decodificación de páginas de pesos en CPU por defecto o en GPU con un índice de reinicio de 5.093.212 bytes, verificación de firma de release DudZ, extracción del runtime y descarga de un archivo CUDA de unos 426 MB fijado por checksum. El cliente de reparación usa un sandbox WebAssembly (Wasmtime y CPython WASI) para validar el código generado.

## Capacidades

- Generación de funciones Python para problemas algorítmicos y de programación competitiva.
- Razonamiento de código con modo de reparación: valida el primer borrador contra comprobaciones públicas y solicita una única corrección si falla.
- Cambio a escritura de código tras 4.096 tokens generados si la reparación sigue razonando (etiquetas think en la model card).
- Ejecución y validación de ejemplos en sandbox WebAssembly local.
- Servidor local con API en bucle `http://127.0.0.1:8080/v1` para clientes de chat compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: limitado al flujo de borrador, validación y una reparación.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales: decodificación de páginas de pesos en CPU o GPU, índice de reinicio opcional, modo offline con `cuda.zip`.

## Casos de uso

- Generación de funciones algorítmicas en pipelines de evaluación: el modelo produce una función Python a partir de un enunciado y ejemplos, y el cliente `repair.py` la valida en un sandbox Wasm antes de aceptarla. Adecuado para entornos de corrección automática de ejercicios.
- Reparación automática de borradores fallidos: si la primera implementación no pasa las comprobaciones públicas, el cliente solicita una única reparación y solo la acepta si mejora los resultados. Útil en flujos de generación de código con verificación.
- Asistente local de programación competitiva: con un modelo de 1,5B y 1,24 GB en disco, puede ejecutarse en una estación de trabajo con GPU consumer y servir respuestas a través de la API local compatible con OpenAI.
- Evaluación de modelos pequeños en investigación: el paquete incluye resultados por pregunta (`results/per-question.json`) y metodología (`BENCHMARKS.md`), lo que facilita reproducir experimentos sobre 48 problemas fijos.
- Docencia de algoritmos: el flujo de borrador, ejecución de ejemplos y reparación sirve para mostrar a estudiantes cómo se valida código generado automáticamente contra casos de prueba.
- Integración en herramientas de CI/CD para Python: el servidor local y el cliente de reparación permiten incorporar la generación y verificación de funciones en un paso de validación antes de aceptar un parche.
- Despliegue en Windows con GPU NVIDIA: el runtime probado en RTX 5090 (SM120) y la opción de decodificación GPU con índice permiten montar un servicio local de generación de código con latencia de arranque en torno a 1 segundo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 48 problemas de programación reservados, RTX 5090, modo de reparación mejorado:

| Metrica | Decodificacion CPU por defecto | Decodificacion GPU con indice |
|---|---:|---:|
| Programas que pasan todas las pruebas publicas y ocultas | 33/48 | 33/48 |
| Entradas ocultas superadas | 599/768 | 599/768 |
| Segundos por programa correcto | 27,84 | 28,16 |
| Tokens generados/s en peticiones de codigo | 435,49 | 430,48 |

Tiempos de arranque en caliente (siete lanzamientos por configuración):

| Modo de decodificacion | Tiempo de arranque |
|---|---:|
| CPU por defecto | 0,936 s |
| GPU con indice | 1,151 s |
| GPU sin indice | 3,387 s |

Validación privada previa a la publicación: 33/48 programas, 599/768 entradas ocultas, 29,10 segundos por programa correcto y 417,45 tokens/s, reproduciendo 48/48 respuestas anteriores byte a byte. Quince programas siguen fallando al menos una prueba. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 1,24 GB y el runtime requiere espacio adicional para el runtime de Windows, bibliotecas CUDA y el juez de código.
- GPU recomendadas: NVIDIA compatible con CUDA 13.5; el runtime suministrado se probó en RTX 5090 (SM120).
- Cabe en GPU consumer: sí, según la prueba en RTX 5090; no se documentan pruebas en otras GPU consumer.
- Sistema operativo: Windows x64, Python 3.11 o superior de 64 bits.
- Opciones de despliegue: launcher propio `launch.py` con decodificación de páginas en CPU (por defecto) o GPU (`--decoder gpu`), índice de reinicio opcional (`--no-index`), modo offline (`--offline` con `cuda.zip`), servidor local en `http://127.0.0.1:8080/v1` y cliente `repair.py`.
- Latencia y throughput: arranque en caliente de 0,936 s (CPU), 1,151 s (GPU con índice) y 3,387 s (GPU sin índice); 435,49 tokens/s (CPU) y 430,48 tokens/s (GPU con índice); 27,84 y 28,16 segundos por programa correcto respectivamente.
- Primer arranque: verificación de firma del release, extracción del runtime y descarga de un archivo CUDA de unos 426 MB; el cliente de reparación descarga Wasmtime y CPython WASI en su primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel Algorithms Q5 | 1.777.088.000 | no disponible | Generación y reparación de funciones Python con runtime propio | Apache 2.0 | Hugging Face, formato Osmium QA01 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | Razonamiento destilado de R1 sobre Qwen2 | MIT (según el modelo upstream) | Hugging Face, safetensors |
| agentica-org/DeepCoder-1.5B-Preview | 1,5B | no disponible | Generación de código | no disponible en la información | Hugging Face |
| agentica-org/DeepScaleR-1.5B-Preview | 1,5B | no disponible | Razonamiento matemático y de código con RL | no disponible en la información | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible: la model card solo publica resultados del propio modelo sobre su conjunto fijo de 48 problemas.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); no se documenta soporte multilingüe.
- Quince de los 48 programas de evaluación siguen fallando al menos una prueba; el propio autor recomienda probar de forma independiente el código generado con las entradas del usuario.
- Los resultados proceden de un único conjunto fijo de problemas cortos de funciones Python, una única semilla y una única máquina (RTX 5090); no son extrapolables a otros dominios ni hardware.
- El flujo de reparación permite una sola corrección por tarea; si la reparación sigue razonando tras 4.096 tokens, el cliente fuerza el inicio de la escritura de código.
- El formato de pesos Osmium QA01 y el launcher son propietarios y requieren el runtime suministrado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Dependencia de Windows x64, Python 3.11+ y CUDA 13.5; el primer arranque requiere descarga de red (unos 426 MB de bibliotecas CUDA) salvo que se prepare `cuda.zip` para modo offline.
- Riesgo de alucinación y de código incorrecto: el modelo puede generar implementaciones que fallen casos límite no cubiertos por las comprobaciones públicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0 para el modelo, con avisos upstream MIT y Apache retenidos; el runtime y las dependencias del juez tienen sus propios términos, que deben revisarse para uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente y de un autor individual, sin validación independiente más allá de la del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamescaden/Kestrel-Algorithms-Q5
- Resultados y metodología: BENCHMARKS.md (referenciado en la model card)
- Mediciones de GPU: BENCHMARKS.md#startup-and-generation
- Resultados por pregunta: results/per-question.json
- Validación privada: results/private-validation.json
- Procedencia y revisiones upstream: PROVENANCE.md
- Licencia: LICENSE
- Avisos: NOTICE
- Ejemplo de tarea: examples/task.json
- Archivo de bibliotecas CUDA upstream: https://github.com/ggml-org/llama.cpp/releases/download/b13007/cudart-llama-bin-win-cuda-13.5-x64.zip
