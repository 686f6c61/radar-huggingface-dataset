# i64systems/qwen4-det-gt1

## Resumen

Datum GT1 es una cuantización determinista del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, publicado por i64systems bajo licencia Apache 2.0. El modelo no se distribuye en safetensors ni GGUF, sino en dos ficheros propietarios DPF (pesos y tabla de engramas) que requieren el runtime Datum, con builds para Linux x86-64 (CUDA o CPU con AVX2/FMA), Windows x86-64 (CUDA) y macOS Apple Silicon (Metal).

Su propuesta diferencial es la reproducibilidad de la inferencia: el runtime permite grabar una conversación y que un tercero la reproduzca token a token, con verificación criptográfica de la descarga (SHA-256 y firma con clave pública). El repositorio ocupa 27,3 GB y la model card indica que otras dos cuantizaciones predijeron el siguiente token con mayor precisión en su muestra multilingüe, por lo que GT1 prioriza auditabilidad frente a calidad máxima.

Es relevante para equipos que necesitan trazabilidad y verificación de inferencias en local, en un contexto donde la mayoría de cuantizaciones (GGUF, AWQ, GPTQ) no ofrecen determinismo garantizado ni recibos reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Configurable por runtime; los ejemplos de la model card usan 2.048 posiciones (`--ctx 2048`) |
| Tipos de cuantizacion | Cuantización propia en formato DPF (no se detalla el esquema numérico); caché KV opcional INT8 experimental (`--kv 8`) o binario32 por defecto |
| Idiomas soportados | No disponible (la model card menciona una muestra multilingüe sin enumerar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | DPF (dos ficheros: pesos y tabla de engramas). No compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B de Qwen, una arquitectura MoE con 35B parámetros totales y 3B activos por token. i64systems no ha entrenado el modelo desde cero: redistribuye los pesos del base model en su formato DPF y añade una tabla de engramas (lookup table) que el runtime Datum usa junto con los pesos principales. La configuración (`config.json`) identifica ambos ficheros por nombre, tamaño y SHA-256.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO; esa información corresponde a la model card de Qwen/Qwen4-35B-A3B, no incluida en la información proporcionada. La innovación técnica destacable de esta distribución es el determinismo de la inferencia y el sistema de recibos (receipts) que permiten reproducir una conversación token a token, junto con la verificación criptográfica de todos los artefactos (instalador, archivos de pesos y firma con `allowed_signers`).

## Capacidades

- Generación de texto en modo conversacional mediante `datum chat` y servidor compatible con la API de OpenAI (`datum serve`).
- Razonamiento y matemáticas básicas: la model card propone como prueba la pregunta "What is 6 times 7?".
- Inferencia determinista y reproducible: grabación de conversaciones y reproducción token a token por terceros.
- Verificación criptográfica de integridad de pesos, instalador y runtime (SHA-256 más firma).
- Ejecución local en GPU NVIDIA (CUDA), CPU x86-64 (AVX2 y FMA) y Apple Silicon (Metal).
- Integración con clientes tipo OpenCode mediante perfil incluido (probado en Windows CUDA; otros clientes no cualificados).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de inferencias en entornos regulados: el runtime permite grabar una conversación y entregar los recibos a un auditor que reproduce cada token con el mismo binario y los mismos pesos verificados por SHA-256. Es adecuado porque el determinismo es el objetivo de diseño del formato DPF.
- Despliegue local con requisitos de soberanía del dato: al ejecutarse con `HF_HUB_OFFLINE=1` y pesos descargados previamente, el modelo opera sin conexión a servicios externos, lo que encaja en entornos con restricciones de salida de red.
- Servidor interno compatible con OpenAI: `datum serve` expone una API OpenAI en loopback (`--host 127.0.0.1`), lo que permite conectar herramientas existentes sin adaptadores propietarios, manteniendo el tráfico en la máquina.
- Integración en flujos de desarrollo con OpenCode: el perfil incluido permite usar el modelo como asistente de código en local; la model card lo cualifica solo para Windows CUDA, por lo que en otros sistemas requiere validación propia.
- Reproducción de incidencias en producción: ante una respuesta problemática, el recibo permite reconstruir la generación exacta y distinguir entre fallo del modelo, del prompt o del entorno, algo que las cuantizaciones no deterministas no garantizan.
- Evaluación comparativa de cuantizaciones: el propio autor publica una comparación de calidad de modelado de lenguaje frente a otras dos cuantizaciones, lo que convierte a GT1 en una referencia útil para medir el coste de calidad que implica el determinismo.
- Ejecución en estaciones de trabajo Apple Silicon: la build macOS arm64 con Metal permite usar el modelo en portátiles y equipos de sobremesa de Apple, aunque la model card recomienda empezar con 2.048 posiciones de contexto por la memoria compartida con Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "Language modeling" donde se comparan cuantizaciones, pero no se incluyen cifras (perplejidad, MMLU, HumanEval, GSM8K u otras) en el material proporcionado. Como dato cualitativo, el autor afirma que otras dos cuantizaciones predijeron el siguiente token con mayor precisión en su muestra multilingüe.

## Requisitos de hardware

- Espacio en disco: 27,25 GB para el modelo en modo chat, más espacio para el instalador, el runtime desempaquetado y la caché.
- Memoria: se requiere RAM de sistema además de memoria gráfica; la model card no publica cifras mínimas de VRAM.
- GPU: la build Linux/Windows usa NVIDIA CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- CPU: inferencia en CPU x86-64 con AVX2 y FMA (Linux); el ejemplo de CPU usa la caché binario32 por defecto.
- Apple Silicon: soporte mediante Metal; se recomienda empezar con 2.048 posiciones de contexto porque las aplicaciones comparten memoria con Metal.
- Despliegue: exclusivamente mediante el runtime Datum (`datum chat`, `datum serve`, `datum verify`). No es compatible con llama.cpp, vLLM, Ollama ni TGI: los ficheros DPF no se cargan en llama.cpp ni renombrando la extensión.
- Latencia y throughput: no disponibles en la información proporcionada.
- Caché KV: opcional INT8 experimental con `--kv 8`, que reduce memoria pero puede cambiar las respuestas; es distinta de Q8_0 de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Datum GT1 (Qwen4-35B-A3B) | 35B totales / 3B activos | Configurable (ejemplos con 2.048) | DPF (dos ficheros) | Apache 2.0 | Datum (propietario) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la información | No disponible en la información | Apache 2.0 | Ecosistema estándar (no detallado) |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 (heredada) | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y runtime. La diferencia verificable frente a la distribución base y frente a otras cuantizaciones es el determinismo y la verificación criptográfica, a cambio de un runtime específico y de una calidad de predicción inferior según el propio autor.

## Limitaciones y advertencias

- Calidad inferior a otras cuantizaciones: el autor declara explícitamente que otras dos cuantizaciones predijeron el siguiente token con mayor precisión en su muestra multilingüe.
- Dependencia total del runtime Datum: los pesos DPF no son portables; no funcionan en llama.cpp, vLLM, Ollama ni TGI, lo que limita la integración con el ecosistema estándar.
- Contexto reducido en la práctica: los ejemplos usan 2.048 posiciones y la model card advierte de que hay que consultar la sección de capacidad de contexto antes de aumentarlo, especialmente en macOS.
- Caché KV INT8 experimental: puede alterar las respuestas; el determinismo solo está garantizado con la configuración por defecto (binario32).
- Cualificación limitada del perfil OpenCode: solo probado en Windows CUDA; otros clientes y plataformas no están cualificados.
- Superficie de ataque en la instalación: la model card exige verificar la clave de firma contra un repositorio de GitHub tecleando la dirección manualmente y detenerse ante cualquier fallo; ignorar este paso compromete la integridad del modelo.
- Recibos con datos sensibles: los recibos contienen entradas en bruto, código y posibles resultados de herramientas; deben guardarse en un sistema de ficheros local privado.
- Sesgos y alucinaciones: no hay información específica en la documentación proporcionada; al heredar los pesos de Qwen4-35B-A3B, los sesgos del modelo base aplican, pero no se detallan.
- Idiomas soportados: no disponibles; la única referencia es una muestra multilingüe sin enumeración.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del runtime Datum no se detalla en la información proporcionada y debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i64systems/qwen4-det-gt1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Datum: https://github.com/pennyleans/datum-qwen4-35b-a3b
- Documento de firma: https://github.com/pennyleans/datum-qwen4-35b-a3b/blob/main/SIGNING.md
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Huella de la clave de firma: `SHA256:iWgyG6eHx9HQNDqgawExBaGpFGBcNDu2NGkZNgDngqs`
