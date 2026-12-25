# jcartu/WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202

## Resumen

WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202 es una compilación cuantizada y optimizada de GLM-5.4 (un modelo MoE de 754.000 millones de parámetros de zai-org) publicada por el usuario jcartu bajo la librería Flare. Su objetivo es hacer que un modelo de ese tamaño quepa y funcione con rapidez en una estación de trabajo de cuatro GPU NVIDIA RTX PRO 6000 Blackwell (SM120/gb202) de 96 GB, mediante cuantización EidoCal a 3,25 bits por peso y núcleos CUDA personalizados.

La variante Rocket está orientada a velocidad con pocos usuarios concurrentes (hasta 2), con 139.264 tokens de contexto activo y un control de dirección ("DUO steering") ajustable por petición entre 0,0 y 2,5 sin reiniciar el servidor. El autor reporta 143,6 tok/s con concurrencia 1, 203,6 tok/s en Python en modo solo y más de 220 tok/s en matemáticas.

Es relevante porque demuestra una vía práctica de servir un MoE de tres cuartos de billón de parámetros en hardware de estación de trabajo Blackwell, con verificación de integridad SHA-256 de los 300 fragmentos y firma criptográfica del editor. Es un lanzamiento experimental de la colección "Black Armory", con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); el modelo base GLM-5.4 tiene 754B de parámetros |
| Parámetros totales | 754.000 millones (modelo base); recuento de parámetros del checkpoint sin verificar |
| Parámetros activos | No disponible |
| Longitud de contexto | 139.264 tokens (máximo reportado en esta variante Rocket) |
| Tipos de cuantización | 3,249998 bits por peso objetivo (3,25 bpw), calibración EidoCal; el tag de Hugging Face indica 8-bit como precisión nativa del modelo base |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (332 archivos complementarios, 312,24 GiB en disco); librería flare |

## Arquitectura y entrenamiento

El modelo base es GLM-5.4, un transformer de mezcla de expertos con 754.000 millones de parámetros organizado como "equipo de especialistas". WARMIND-GLM-5.4-DUO es una reconstrucción cuantizada de ese base, no un reentrenamiento: el autor aplica la calibración EidoCal de D-Rock (Eidonix) para comprimir cada peso de 8 bits nativos a unos 3,25 bits manteniendo el modelo cerca del original, e integra optimizaciones de Flare, Selene, IsoIndex y MLA-IsoCast con núcleos CUDA específicos de NVIDIA Blackwell SM120.

En la variante Rocket, el motor se configura para velocidad en VRAM pura con hasta 2 sesiones concurrentes, KV de sesión activa replicada a 4 bits y grafos capturados (41 grafos por rango). El control DUO añade un parámetro de dirección (`steering_scale`) que se puede fijar por petición o como valor por defecto del servidor; con 0,0 la dirección queda completamente desactivada (diferencia de repetición 0,000000) y entre 1,0 y 2,5 aplica el ajuste sin reinicio. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredado de GLM-5.4.
- Generación de código: la card muestra ejemplos de Python (caché LRU con anotaciones de tipo); el autor reporta 203,6 tok/s en Python en modo solo.
- Matemáticas: el autor reporta más de 220 tok/s en tareas matemáticas.
- API compatible con OpenAI (`/v1/chat/completions`) para integración directa.
- Control de dirección por petición mediante `core_parameters.steering_scale`.
- Verificación de integridad y firma del editor (`publisher.json`, SHA-256 de fragmentos).
- Visión y decodificación de vídeo (NVDEC) solo en la variante Flagship, no en Rocket.
- Capacidades multilingües, de tool calling y de agentes: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de generación de código para un equipo pequeño: con 139.264 tokens de contexto activo y hasta 2 usuarios concurrentes, el modelo puede mantener sesiones largas de asistencia de programación con el archivo completo de un proyecto en contexto, sobre una sola estación de trabajo.
- Razonamiento matemático interactivo: los más de 220 tok/s reportados en matemáticas permiten iterar rápido sobre demostraciones y cálculos sin colas de espera.
- Asistente técnico interno con un solo operador: el modo solo minimiza latencia y evita los costes de planificación de concurrencia cuando solo hay una persona usando el sistema.
- Ajuste de estilo por petición: el dial DUO permite generar una respuesta "estándar" (0,0) y una "dirigida" (1,0-2,5) en la misma sesión sin levantar otro modelo, útil para comparar comportamientos o para adaptar el tono a cada usuario.
- Despliegue air-gapped en investigación: la firma del editor, la huella de clave y el SHA-256 de los fragmentos permiten verificar de forma criptográfica los pesos antes de cargarlos en un entorno aislado de red.
- Prototipado de aplicaciones sobre API compatible con OpenAI: los endpoints `/v1/chat/completions` permiten conectar SDKs existentes sin adaptar código de cliente.
- Evaluación comparativa de cuantización en estaciones Blackwell: los 300 fragmentos verificados y el informe de huella en disco (`flare inspect`) sirven para reproducir el punto de referencia a 3,25 bpw.

## Benchmarks y rendimiento

| Métrica | Rocket (medida por el autor) |
|---|---|
| Throughput, concurrencia 1 | 143,6 tok/s |
| Throughput, modo solo, Python | 203,6 tok/s |
| Throughput, modo solo, matemáticas | más de 220 tok/s |
| Contexto activo máximo | 139.264 tokens |
| Concurrencia máxima | 2 usuarios |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores son mediciones de velocidad realizadas por el autor en 4x RTX PRO 6000 Blackwell con TP=4.

## Requisitos de hardware

- Requisito mínimo: 4 GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120/gb202) en paralelo de tensores (TP=4). El modelo no está diseñado para otra configuración.
- VRAM: `flare inspect` reporta 88,50 GiB de asignaciones fijas de dispositivo más 1,01 GiB de vistas entre pares por rango en la variante Rocket, con 312,24 GiB en disco (332 archivos complementarios).
- No cabe en GPU de consumo (RTX 4090 o similares); el tamaño en disco lo descarta.
- Despliegue: exclusivamente mediante la librería Flare (v0.7.10 o superior) con el comando `flare run` y las claves del editor; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores, medidos en el equipo de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202 | 754B (base MoE) | 139.264 tokens | 3,25 bpw EidoCal | other | HF, librería Flare, 0 descargas |
| WARMIND-GLM-5.4-DUO-FLARE-gb202 (Flagship) | 754B (base MoE) | 1M de capacidad KV | 3,25 bpw EidoCal | other | HF, 317,14 GiB en disco, visión y NVDEC |
| zai-org/GLM-5.4 (base) | 754B (MoE) | No disponible | 8-bit nativo | No disponible | HF, modelo base citado por el autor |

No se dispone de datos de benchmarks comparativos publicados que permitan contrastar el rendimiento frente a las otras variantes o al modelo base.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos de uso comercial; es necesario revisar el texto de licencia en el repositorio antes de cualquier uso productivo.
- Requiere hardware muy específico (4 GPU Blackwell SM120 de 96 GB) y la librería Flare; no hay portabilidad documentada a otros motores de inferencia.
- Modelo experimental de la colección "Black Armory", con 0 descargas al consultar; el autor pide pruebas y retroalimentación.
- La cuantización a 3,25 bpw introduce deriva respecto al original, aunque el autor declara que la calibración EidoCal reduce esa desviación.
- El recuento de parámetros del checkpoint no está verificado por Hugging Face.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni evaluación de calidad en benchmarks estándar.
- La variante Rocket no incluye visión ni NVDEC; quien necesite esas capacidades debe usar Flagship.
- El control DUO altera el comportamiento del modelo según el valor de `steering_scale`; valores distintos de 0,0 producen respuestas que no coinciden con el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-Rocket-FLARE-gb202
- Variante Flagship: https://huggingface.co/jcartu/WARMIND-GLM-5.4-DUO-FLARE-gb202
- Repositorio WARMIND en GitHub: https://github.com/jcartu/WARMIND
- Colección de núcleos SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Ejecución de benchmark de Rocket: https://docker.local-inference-lab.ai/bench/runs/XMcqvO8DnCTo
- Ejecución de benchmark de Flagship: https://docker.local-inference-lab.ai/bench/runs/PGsBaNlA9iWR
- Modelo base citado: zai-org/GLM-5.4 (no se proporciona URL directa)
