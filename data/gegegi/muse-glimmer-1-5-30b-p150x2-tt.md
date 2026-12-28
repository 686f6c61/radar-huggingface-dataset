# gegegi/Muse-Glimmer-1.5-30B-P150x2-TT

## Resumen

Muse-Glimmer-1.5-30B-P150x2-TT es un port comunitario del decodificador de texto Muse Glimmer 1.5 30B, desarrollado por el usuario gegegi, que adapta el modelo base de Meta (meta-models/Muse-Glimmer-1.5-30B) para ejecutarse en dos aceleradores Tenstorrent P150a (arquitectura Blackhole). No es un modelo nuevo: es un contenedor y conjunto de kernels C++/Tensix que permiten servir el modelo en BF16 con paralelismo tensorial (TP2) y decodificación especulativa mediante el asistente oficial DFlash-2.

El modelo mantiene una ventana de contexto de 131.072 tokens con decodificación voraz (greedy) y batch 1. El repositorio distribuye el contenedor y el código fuente, pero no los pesos: el gestor descarga los checkpoints originales por separado (65,13 GB en total). Se trata de un port independiente no respaldado por Meta ni por Tenstorrent.

Su relevancia radica en que demuestra la viabilidad de servir un modelo de 30B con contexto largo en hardware no convencional (Tenstorrent Blackhole), ofreciendo una alternativa a GPUs NVIDIA para despliegues de inferencia en producción con requisitos específicos de soberanía o coste energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con 52 capas (13 capas globales con atención completa y 39 capas con ventana deslizante de 2.048 tokens), atención con KV heads compartidas entre tarjetas (TP2) |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (pesos, KV cache y transferencias entre tarjetas); acumulación de proyecciones en FP32 |
| Idiomas soportados | no disponible (el ejemplo de la model card incluye coreano, lo que sugiere soporte multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints originales en formato Hugging Face (safetensors); el repo distribuye contenedor Docker y kernels, no pesos |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder de 52 capas. La innovación del port reside en la distribución de capas entre dos tarjetas P150a: cada tarjeta almacena una KV head, las 13 capas globales retienen 131.072 posiciones cada una y las 39 capas restantes usan un ring buffer de 4.096 slots para una ventana deslizante de 2.048 tokens. Las proyecciones se acumulan en FP32 mientras que pesos, KV cache y transferencias inter-tarjeta permanecen en BF16.

La decodificación especulativa se implementa con DFlash-2: el modelo completo verifica las propuestas de tokens generadas por el asistente oficial (meta-models/Muse-Glimmer-1.5-30B-assistant) o por el propio prompt. El port incluye kernels C++ y Tensix personalizados, dos perfiles de ejecución (`p150x2` para chat/código/edición y `p150x2-long` con prefill especializado de 2.048 filas para documentos largos) y un servidor HTTP con subconjunto de Chat Completions. No se dispone de información sobre el dataset de entrenamiento, tokens vistos ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con contexto de hasta 131.072 tokens.
- Razonamiento de bajo esfuerzo (low reasoning effort) según la model card.
- Edición de tablas y documentos largos (perfil `p150x2-long`).
- Generación de código y edición de código (perfil por defecto `p150x2`).
- Decodificación especulativa con DFlash-2 para acelerar la generación.
- Servidor HTTP compatible con un subconjunto de la API Chat Completions de OpenAI.
- Capacidad multilingüe parcial (el ejemplo de la model card usa coreano; no se detallan idiomas).
- No se menciona soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- **Atención al cliente automatizada**: el modelo gestiona conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historiales extensos de cliente sin truncamiento. El servidor HTTP expone una API compatible con Chat Completions, facilitando la integración con frameworks existentes.
- **Edición de documentos largos y tablas**: el perfil `p150x2-long` incorpora un prefill especializado de 2.048 filas optimizado para documentos extensos y edición de tablas. Los benchmarks del autor muestran 516,92 tok/s públicos en ediciones de tabla, lo que lo hace adecuado para pipelines de procesamiento documental.
- **Generación de código en producción**: el perfil por defecto (`p150x2`) está orientado a chat, código y edición. Con decodificación voraz y batch 1, es adecuado para asistentes de código de un solo usuario o servicios internos de baja concurrencia.
- **Despliegue en hardware no-NVIDIA**: organizaciones con requisitos de soberanía tecnológica o que ya dispongan de tarjetas Tenstorrent Blackhole pueden servir un modelo de 30B sin depender de GPUs NVIDIA, usando el contenedor Docker y los kernels incluidos.
- **Investigación en decodificación especulativa**: el port implementa DFlash-2 con verificación por el modelo completo, sirviendo como plataforma de experimentación para técnicas de speculative decoding en hardware Tenstorrent.
- **Procesamiento de documentos con contexto largo**: la ventana de 131.072 tokens permite analizar contratos, informes o expedientes completos en una sola pasada, con las 13 capas globales reteniendo todas las posiciones.
- **Servicio local con aislamiento de red**: el lanzador `serve_local.py` permite bindear solo a `127.0.0.1` con montajes de modelo en solo lectura, adecuado para entornos con requisitos de seguridad estrictos.

## Benchmarks y rendimiento

Datos medidos por el autor en dos tarjetas P150a, batch 1:

| Perfil | Peticiones | Generados | Públicos | Tiempo HTTP (s) | tok/s generados | tok/s públicos HTTP |
|---|---:|---:|---:|---:|---:|---:|
| Default, primera ronda mixta | 7 | 5.001 | 4.704 | 14,53 | 501,85 | 323,66 |
| Default, siguientes tres rondas mixtas | 21 | 15.003 | 14.112 | 40,19 | 549,45 | 351,13 |
| ↳ Solo respuestas cortas | 12 | 453 | 18 | 12,92 | 74,13 | 1,39 |
| ↳ Solo ediciones de tabla | 9 | 14.550 | 14.094 | 27,27 | 686,51 | 516,92 |
| Long, primera ronda mixta | 7 | 5.001 | 4.704 | 14,58 | 507,53 | 322,56 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Hardware específico**: dos tarjetas Tenstorrent P150a (arquitectura Blackhole) en los IDs de dispositivo 0 y 1, con conexión Ethernet de dos canales.
- **Host**: Linux x86-64-v3 con Docker 25 o superior, 1 GiB de HugePages montado en `/dev/hugepages-1G` (probado con ocho HugePages), KMD 2.12.0 y firmware 19.15.0.0.0.
- **Disco**: al menos 80 GB libres; los dos snapshots fijados suman 65,13 GB, más espacio para la imagen y la caché JIT persistente.
- **VRAM**: no aplica (no es GPU); la memoria reside en las tarjetas P150a. No se detalla la capacidad de memoria por tarjeta en la información disponible.
- **Opciones de despliegue**: contenedor Docker con `tt-model-manager` (revisión fijada `f4cbcb99...`), lanzador `http-server`, y lanzador local `serve_local.py` para bindeo a loopback. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: según la tabla de benchmarks, entre 74 y 686 tok/s generados según el tipo de tarea; el throughput público HTTP oscila entre 1,39 y 516,92 tok/s. El arranque tarda varios minutos (verificación de hashes, compilación de programas, comprobaciones numéricas y warm-up).
- **No cabe en GPU de consumo**: requiere hardware Tenstorrent específico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-P150x2-TT | 30B | 131.072 | Apache 2.0 | 2× Tenstorrent P150a | Contenedor comunitario |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | GPU convencional | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | GPU convencional | Hugging Face (meta-models) |

La comparativa con alternativas de otros fabricantes (Llama, Qwen, Mistral de ~30B) no está disponible en la información proporcionada. El port se distingue por su orientación exclusiva a hardware Tenstorrent y por la decodificación especulativa integrada con DFlash-2.

## Limitaciones y advertencias

- **Port comunitario no oficial**: Meta y Tenstorrent no han respaldado este port. El repositorio solo distribuye contenedor y código; los pesos se descargan de los repositorios originales.
- **Batch 1 exclusivamente**: solo admite una petición activa a la vez, lo que limita su uso en servicios con concurrencia.
- **Decodificación voraz**: no se menciona soporte de sampling (temperature, top-p) más allá de la decodificación greedy; el ejemplo usa `temperature: 0`.
- **API sin autenticación**: el servidor HTTP no tiene autenticación de usuario; la model card advierte de restringir el acceso a máquinas de confianza y que Docker puede publicar el puerto en todas las interfaces.
- **Subconjunto de Chat Completions**: el servidor implementa solo un subconjunto de texto de la API, sin tool calling ni function calling documentados.
- **Requisitos de hardware muy específicos**: dos P150a, HugePages, versión concreta de KMD y firmware, y conexión Ethernet de dos canales; no es portable a otros entornos sin adaptación.
- **Riesgo de alucinación**: no se documenta ninguna mitigación específica; el modelo base es un decodificador de texto sin datos de evaluación publicados en esta ficha.
- **Idiomas no documentados**: la lista de idiomas soportados no está disponible; el ejemplo en coreano sugiere multilingüismo, pero no se garantiza cobertura.
- **Espacio en disco y arranque**: requiere al menos 80 GB libres y varios minutos de arranque con verificaciones numéricas.
- **Recuperación de fabric**: tras un apagado, hay que seguir el procedimiento de recuperación de fabric del operador de la placa; el código del modelo no reinicia los dispositivos.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y el asistente tienen licencias propias no detalladas en esta información; conviene verificarlas antes de producción.

## Enlaces

- Hugging Face del port: https://huggingface.co/gegegi/Muse-Glimmer-1.5-30B-P150x2-TT
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager/tree/f4cbcb9935de6baa14cfa7f88af8134011de3d55
- Guía en coreano: ./GUIDE.ko.md (relativa al repo del port)
- Arquitectura: ./ARCHITECTURE.md (relativa al repo del port)
- Mediciones: ./BENCHMARKS.md (relativa al repo del port)
- Instrucciones de reconstrucción: ./recipe/README.md (relativa al repo del port)
