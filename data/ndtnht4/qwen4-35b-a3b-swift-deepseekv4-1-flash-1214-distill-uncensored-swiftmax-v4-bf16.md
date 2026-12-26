# NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-BF16

## Resumen

El modelo `NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-BF16` es un checkpoint en BF16 de tipo Safetensors publicado por el usuario NDTNHT4 sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B`, que a su vez deriva de `Qwen/Qwen4-35B-A3B` (Alibaba Cloud). Se trata de una mezcla (merge) con el adaptador LoRA Swift-Max v4 de `jadaspecialist`, pensada para conservar en un único repositorio los pesos combinados con arquitectura MoE multimodal (image-text-to-text).

El modelo resuelve la distribución "en un solo archivo" de un merge que originalmente requería aplicar el adaptador sobre el base: aquí los pesos ya están combinados a fuerza completa, por lo que aplicar de nuevo el adaptador duplicaría su efecto. El repositorio declara 34 ficheros de pesos que suman 113,65 GB, con embeddings por capa (PLE), torre de visión y pesos MTP incluidos.

Es relevante ahora por dos motivos: por un lado, su etiquetado como "Uncensored" y "Swift-Max v4" orientado a tareas de razonamiento y código tras un destilado de DeepSeek-V4.1-Flash; por otro, la propia model card advierte que no se ejecutaron evaluaciones de rechazo (refusal) ni de visión, MTP o contexto largo, por lo que su uso en producción exige validación propia por parte del desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`Qwen4MoeForConditionalGeneration`), con atención, Gated DeltaNet y expertos compartidos en 40 bloques |
| Parametros totales | No disponible de forma verificada; el nombre del repo sugiere 35B A3B (35B totales, 3B activos), pero el autor indica que el recuento no está verificado |
| Parametros activos | No disponible de forma verificada (nombre del repo: A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint nativo); la card menciona BF16-PLE y un adaptador original Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), 34 ficheros, 113,65 GB, con index JSON y SHA-256 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de tipo `Qwen4MoeForConditionalGeneration` con 40 bloques y componentes de atención, Gated DeltaNet y expertos compartidos, más un tower de visión y pesos MTP (multi-token prediction). Incorpora embeddings por capa (PLE) como mecanismo para reducir el coste de memoria de los parámetros por capa. Se distribuye en BF16 con 1.463 tensores BF16 y tres tensores enteros; el index de pesos cubre los 1.466 tensores.

El entrenamiento se basa en el modelo `ukisai/Swift-Qwen4-35B-A3B` (derivado de `Qwen/Qwen4-35B-A3B`) sobre el que se aplica, a fuerza completa, el adaptador LoRA Swift-Max v4 de jadaspecialist. El adaptador fue entrenado sobre 1.695 ejemplos, compuestos por 732 ejemplos de DeepSeek-V4.1-Flash verificados ejecutando código y 963 soluciones Swift. La fusión aplicó rank-stabilized LoRA a 310 matrices de 40 bloques (atención, Gated DeltaNet y expertos compartidos), con fórmula `BF16(FP32(W) + (16/√32)·(B·A))` en FP32. Se modificaron 7 ficheros de pesos y 27 coinciden byte a byte con el base. Se preservaron los expertos enrutados, embeddings y demás tensores no objetivo. El autor verificó con cálculo FP64 independiente 39.680 coordenadas muestreadas.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y destilación de trazas de DeepSeek-V4.1-Flash (según los datos del adaptador).
- Generación de código, con foco específico en Swift (963 soluciones Swift) y código verificado ejecutando tests (732 ejemplos).
- Procesamiento multimodal image-text-to-text (la torre de visión está incluida en los pesos, aunque la card advierte que su comportamiento no está verificado).
- Parámetros MTP (multi-token prediction) incluidos en el checkpoint.
- Embeddings por capa (PLE) para reducir memoria por capa.
- Capacidades multilingües: no disponible (la card reporta solo una prueba de idioma vietnamita: "Hà Nội").

## Casos de uso

- Generación y revisión de código Swift: el adaptador fue entrenado sobre 963 soluciones Swift y 732 ejemplos de DeepSeek verificados por ejecución de código, lo que lo hace adecuado para autocompletado y refactorización en proyectos iOS/macOS.
- Asistente de programación integrado en IDE: al ser un checkpoint BF16 con formato Safetensors, puede cargarse directamente con Transformers en pipelines de generación de código y ser servido con vLLM/TGI.
- Pipelines de CI/CD para validación de parches: el modelo puede usarse como proponente de cambios que una etapa posterior verifica con tests, alineado con la composición del dataset de entrenamiento.
- Prototipado multimodal: el tower de visión está incluido, por lo que puede usarse para tareas image-text-to-text en entornos de investigación, siempre que el equipo valide primero el comportamiento de la visión (la card advierte que no fue verificada).
- Experimentación en razonamiento destilado: el modelo permite estudiar cómo se comporta un MoE (35B/A3B nominal) tras destilar ejemplos de DeepSeek-V4.1-Flash en 1.695 muestras.
- Investigación sobre comportamiento de rechazo (refusal): la card indica que "Uncensored" no certifica comportamiento de rechazo y que no se ejecutó evaluación, lo que lo convierte en un sujeto adecuado para estudios comparativos de seguridad, con las salvaguardas correspondientes.
- Evaluación de PLE y MTP: al incluir el lector de PLE por capa y pesos MTP, es útil para experimentar con técnicas de reducción de memoria en inferencia de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el rendimiento en benchmarks, el comportamiento de visión, MTP y contexto largo no han sido verificados; solo se reportan dos comprobaciones cortas de generación de texto en CPU (17 + 25 = 42 y capital de Vietnam = "Hà Nội").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint BF16 ocupa 113,65 GB en disco; cualquier inferencia en BF16 requiere espacio equivalente en VRAM o mayor si se añade overhead de activaciones.
- GPU recomendadas: no disponibles. Dado el tamaño del repositorio (113,65 GB), no cabe en GPUs consumer estándar (RTX 4090 con 24 GB, RTX 5090 con 32 GB) sin cuantización adicional.
- Opciones de despliegue: Transformers con soporte de `Qwen4MoeForConditionalGeneration` (la card señala Transformers 5.26.0), vLLM/TGI no referenciados específicamente en la card, llama.cpp/Ollama no mencionados para este checkpoint.
- Latencia y throughput estimados: no disponibles.
- Nota: la card menciona un adaptador original en formato Q8_0 y un "on-demand PLE reader", lo que sugiere que existen variantes cuantizadas del linaje, pero no se ofrecen datos de VRAM ni latencia para esta versión BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-BF16 | ~35B/A3B (no verificado) | No disponible | Apache 2.0 | HF (0 descargas, 0 likes en el momento) | Merge BF16 de Swift-Max v4 sobre `ukisai/Swift-Qwen4-35B-A3B` |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | No disponible | No disponible | No disponible en la info | HF | Base sobre la que se fusiona el adaptador |
| `Qwen/Qwen4-35B-A3B` | ~35B/A3B (no verificado) | No disponible | No disponible en la info | HF | Modelo original de Alibaba Cloud (copyright 2026) |
| `jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE` | No disponible | No disponible | No disponible en la info | HF | Release upstream que aloja el adaptador Swift-Max v4; formato Q8_0 + BF16 PLE |

## Limitaciones y advertencias

- La etiqueta "Uncensored" del ID no establece comportamiento de rechazo; la card indica explícitamente que no se realizó ninguna evaluación de rechazo para esta versión.
- No hay resultados de benchmarks publicados; no es posible extrapolar rendimiento frente a Qwen4-35B-A3B ni frente a otros modelos.
- El comportamiento del tower de visión, MTP y contexto largo no está verificado para este checkpoint.
- Sesgos conocidos: no disponibles; al ser un merge de un destilado de DeepSeek-V4.1-Flash sobre Swift, cabe esperar sesgos heredados, pero no se documentan.
- Riesgo de alucinación: no cuantificado; las únicas pruebas publicadas son dos preguntas cortas (17+25 y capital de Vietnam).
- Cuantización: la versión publicada es BF16 (113,65 GB); no hay GGUF ni Q8_0 en este repo, y el adaptador original aplicado a este merge es de una release Q8_0, por lo que mezclar formatos puede introducir diferencias.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de copyright heredado de Alibaba Cloud (2026); no se añade cláusula de rechazo.
- El autor pide revisar los ficheros Python suministrados antes de habilitar `trust_remote_code`, dado que el modelo usa código personalizado.
- Aplicar de nuevo el adaptador Swift-Max v4 sobre este checkpoint duplicaría su efecto (ya está fusionado).
- El estado del repo (0 descargas, 0 likes, creado el 26-12-2026) sugiere un lanzamiento muy reciente y sin adopción comunitaria verificable.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-SwiftMax-v4-BF16
- Base `ukisai/Swift-Qwen4-35B-A3B` (revisión fijada): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f
- Adaptador Swift-Max v4 (release upstream Q8_0-BF16PLE): https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE/tree/51736239ae4cee1c99db5ca02e7927d7e95d1638/adapters/swift_max_v4
- Notas del adaptador (README v4): https://huggingface.co/jadaspecialist/Qwen4-35B-A3B-Swift-DeepSeekV4.1-FLASH-1214-Distill-Uncensored-Q8_0-BF16PLE/blob/51736239ae4cee1c99db5ca02e7927d7e95d1638/adapters/swift_max_v4/README.md
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
