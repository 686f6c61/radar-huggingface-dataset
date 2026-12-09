# MABA-Studios-AI/Qwen4-Speed-Runner

## Resumen

Qwen4 Speed Runner es un paquete de inferencia local para Windows que distribuye el modelo Qwen4-35B-A3B en cuantización UD-IQ1_S (GGUF), empaquetado junto a un motor de inferencia propio escrito en C++/CUDA. Lo publica el usuario MABA-Studios-AI en Hugging Face bajo licencia Apache 2.0. El objetivo declarado es ejecutar un modelo MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos en GPUs de consumo con 8 GB de VRAM, sin Python, sin Docker y sin CUDA Toolkit instalado.

La propuesta técnica se apoya en tres pilares: decodificación especulativa con una cabeza MTP (multi-token prediction) residente que verifica el tronco principal, un esquema de offloading por capas que mantiene los pesos densos y los expertos calientes en VRAM y RAM fijada (pinned RAM) mientras los expertos fríos se transmiten desde el SSD NVMe, y una precarga por lotes de la tabla de embeddings por capa (PLE) que permanece en disco. El autor reporta unos 45 tok/s en decodificación especulativa frente a 7-9 tok/s de llama.cpp CUDA en el mismo equipo de prueba.

Es relevante ahora porque combina un modelo MoE grande con una cuantización extrema (IQ1_S, en torno a 1,5-2 bits por peso) y un motor cerrado a la plataforma Windows/NVIDIA, lo que reduce el umbral de hardware para probar modelos de esta escala en local. La contrapartida es que la cuantización tan agresiva degrada la calidad y que el ecosistema queda limitado a una única familia de GPU y sistema operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del repo |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | 128K (mencionado en benchmarks de decodificacion a 128K) |
| Tipos de cuantizacion | UD-IQ1_S (GGUF); no se detallan otras variantes |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion UD-IQ1_S); bundle con ejecutable estatico y `kernels.fatbin` |
| Tamano del repo | 22,2 GB |
| Plataforma | Windows 10/11 64-bit, NVIDIA RTX 20/30/40/50 y GTX 16 (sm_75, sm_80, sm_86, sm_89, sm_120 + PTX) |
| Motor de inferencia | C++/CUDA propietario, API compatible con OpenAI en puerto 8080 |
| Decodificacion especulativa | Cabeza MTP residente, sin perdida a temperatura 0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla el entrenamiento del modelo base Qwen4-35B-A3B: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se describe es la arquitectura de despliegue. El modelo es un transformer con mezcla de expertos (MoE) de 35B parametros totales y unos 3B activos por token, lo que explica que un motor pueda mantener los pesos densos en VRAM y delegar los expertos a un esquema de streaming por capas.

La innovacion tecnica destacable esta en el motor: una cabeza MTP residente actua como draft model y el tronco principal verifica cada token propuesto. A temperatura 0 la salida es identica bit a bit al decodificado plano; con muestreo, la regla de aceptacion y remuestreo preserva la distribucion objetivo. Ademas, la tabla de embeddings por capa (11 GB por capa segun la model card) permanece en disco y se precargan las 16 filas aleatorias necesarias por token en una sola operacion por lotes, en lugar de 16 fallos de pagina en serie. El offloading combina VRAM, espejo en RAM fijada y streaming desde NVMe.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento configurable (`off`, `low`, `high`, `max`).
- Generacion de codigo y uso como agente de programacion local integrado en la interfaz (pestana Agent con herramientas de ficheros).
- Tool calling y function calling a traves de la API compatible con OpenAI, con streaming.
- Integracion con herramientas de terceros: Cline, Continue, OpenCode y Aider mediante proveedor "OpenAI Compatible".
- Razonamiento multi-paso y agentes: el modo Agent permite operar sobre ficheros locales.
- Capacidades multilingues: limitadas al ingles segun la model card; no se declaran otros idiomas.
- API servida en red local (accesible desde movil u otro PC) con clave opcional.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Agente de programacion local: el modo Agent y la API compatible con OpenAI permiten conectar Cline, Continue o Aider y operar sobre el repositorio con tool calling y streaming, sin enviar codigo a la nube.
- Asistente de chat en equipo de gama media: con 8 GB de VRAM y 16 GB de RAM se puede mantener una conversacion multi-turno con contexto largo (hasta 128K) gracias al offloading de expertos y a la precarga PLE.
- Servidor de inferencia en red local: la API en el puerto 8080 permite servir el modelo a varios clientes de la misma Wi-Fi, util en laboratorios o pequenos equipos sin infraestructura cloud.
- Prototipado de aplicaciones con API OpenAI: al ser compatible, se puede apuntar cualquier SDK de OpenAI a `http://127.0.0.1:8080/v1` y cambiar despues a un proveedor cloud sin reescribir codigo.
- Evaluacion de modelos MoE de gran escala en hardware de consumo: sirve para medir comportamiento y latencia de un 35B-A3B antes de invertir en GPUs de datacenter.
- Generacion de codigo en pipelines internos: la API y el tool calling permiten integrarlo en scripts de CI/CD o tareas de refactorizacion por lotes, siempre que el entorno sea Windows con GPU NVIDIA.
- Demostraciones y formacion: el bundle portable (un ejecutable y `kernels.fatbin`) facilita desplegar el modelo en aulas o portatiles con RTX sin instalar dependencias.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en un equipo RTX 5050 8 GB, Ryzen 5 2600, 16 GB DDR4-2400, NVMe SSD y PCIe 3.0 x8. No son comparables con benchmarks academicos (MMLU, HumanEval, GSM8K); son metricas de velocidad del motor.

| Carga de trabajo | Resultado | Notas |
|---|---|---|
| Decodificacion con MTP especulativo | ~45 tok/s | 1,15-1,25x aceptados, sin perdida |
| Decodificacion plana | ~39,9 tok/s | Bit-exacta |
| Procesamiento de prompt | ~500 tok/s | - |
| Tiempo hasta el primer token | ~0,4 s | Chat corto |
| Decodificacion a contexto 128K | ~25 tok/s | El KV cache deja ~10% de expertos residentes |
| llama.cpp CUDA (mismo PC y fichero) | ~7-9 tok/s | Referencia comparativa |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8 GB recomendados, 6 GB minimo (con caches de expertos mas pequenas).
- RAM: 16 GB o mas; la RAM libre se usa automaticamente como espejo fijado de expertos.
- Almacenamiento: ~25 GB libres en SSD NVMe (SATA funciona, pero el streaming es mas lento).
- GPU compatibles: NVIDIA RTX 20/30/40/50 y GTX 16 (sm_75, sm_80, sm_86, sm_89, sm_120 + PTX). No soporta AMD, Intel, macOS ni Linux, ni GTX 10 o anteriores.
- Controlador NVIDIA reciente (580+ recomendado); no requiere instalar CUDA Toolkit.
- Despliegue: ejecutable propio `Qwen4-Speed-Runner.exe` con interfaz web, chat de terminal (`Chat-in-Terminal.bat`) y servidor headless (`serve --no-window`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI con este bundle; llama.cpp solo aparece como referencia de rendimiento.
- Latencia y throughput: ~0,4 s hasta el primer token y ~45 tok/s en decodificacion especulativa en el equipo de prueba descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (UD-IQ1_S) via Speed Runner | 35B totales, ~3B activos | 128K | Apache 2.0 | Windows + NVIDIA unicamente | Cuantizacion extrema IQ1_S; motor propio con MTP |
| Qwen4-35B-A3B en llama.cpp CUDA | 35B totales, ~3B activos | 128K | Apache 2.0 | Multiplataforma | ~7-9 tok/s en el mismo equipo de prueba; referencia del autor |
| Otros MoE de ~30-40B con ~3B activos | ~30-40B | Variable | Variable | Multiplataforma | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion UD-IQ1_S es extremadamente agresiva (entorno a 1,5-2 bits por peso) y degrada la calidad respecto al modelo original; no se publican evaluaciones de calidad.
- Modelo declarado solo en ingles; el rendimiento en castellano no esta documentado.
- Plataforma cerrada: solo Windows 10/11 de 64 bits y GPUs NVIDIA de las generaciones indicadas; sin soporte para AMD, Intel, macOS ni Linux.
- El motor es un binario propietario distribuido en un zip; no se detalla el codigo fuente ni el proceso de compilacion, lo que dificulta auditoria y reproducibilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion extrema.
- El streaming de expertos desde SSD introduce dependencia del almacenamiento: un disco lento degrada fuertemente el throughput.
- Los benchmarks de velocidad son del autor en un unico equipo; no hay verificacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero el bundle incluye un ejecutable sin codigo fuente, lo que puede afectar a requisitos de auditoria en produccion.
- El autor recomienda cerrar aplicaciones que consuman GPU para liberar VRAM; el rendimiento depende del estado del sistema.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que limita la validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MABA-Studios-AI/Qwen4-Speed-Runner
- Descarga del bundle: https://huggingface.co/MABA-Studios-AI/Qwen4-Speed-Runner/resolve/main/Qwen-4-Speed-Runner.zip
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
