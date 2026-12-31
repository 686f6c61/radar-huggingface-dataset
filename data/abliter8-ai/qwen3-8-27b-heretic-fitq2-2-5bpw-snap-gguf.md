# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF es un empaquetado en formato GGUF de los pesos FITQ 2.0 (2,5 bits por peso) del modelo Qwen 3.8 27B, con la edición Heretic de eliminación de rechazos aplicada por Umranz sobre el modelo base de Qwen (27.360 millones de parámetros, entrada de texto e imagen, ventana de contexto de 262.144 tokens). El paquete lo publica abliter8-ai y está específicamente construido para el motor snapFIT, una bifurcación de llama.cpp con kernels nativos para cuantización FITQ 2.0 orientada a máquinas con procesador Snapdragon X de Qualcomm.

El problema que resuelve es el despliegue de un modelo de 27B en hardware ARM con memoria unificada limitada: mediante una asignación de 2,5 bpw, el archivo de pesos ocupa 10,90 GB (10,15 GiB) y cabe en un equipo Snapdragon X con 32 GB de memoria compartida, con una línea base medida de 12,08 tokens por segundo con modelo borrador y 5,35 tokens por segundo sin él. Es relevante ahora porque demuestra inferencia local de un modelo de clase 27B con contexto largo en portátiles ARM sin GPU dedicada.

La contrapartida clave es que no funciona en llama.cpp estándar: requiere los kernels FITQ 2.0 de snapFIT. Además, aunque el modelo base es multimodal (texto e imagen), este GGUF concreto es solo de texto. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + atención (identificador `qwen35` en el GGUF) con cuantización FITQ 2.0 |
| Parametros totales | 27.360.697.856 (27,36B) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 24.576 tokens usados en la ejecución grabada |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bits por peso (409 tensores FITQ 2.0, 360 tensores F32, 49 tensores Q8_0); embeddings y tensores auxiliares en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo, 10,90 GB / 10,15 GiB), con LFS |

Datos adicionales del paquete: 11 archivos en el repositorio, tamaño total del repo 39,9 GB (incluye revisiones y artefactos), 1.042 descargas y 0 me gusta en el momento de la consulta. Revisión de referencia: `8d28bce87012`.

## Arquitectura y entrenamiento

El modelo base Qwen 3.8 27B emplea una arquitectura híbrida que combina capas Gated DeltaNet (un mecanismo de atención lineal recurrente) con capas de atención convencional, según la model card del paquete. La edición Heretic de Umranz consiste en una abliteración direccional aplicada sobre el modelo original de Qwen para reducir los comportamientos de rechazo; se realizó aguas arriba de esta publicación y no forma parte del proceso de cuantización.

Sobre esa edición se aplica una cuantización FITQ 2.0 a 2,5 bpw en 400 matrices, con los pesos nativos preservados en el GGUF y el resto de tensores (embeddings y auxiliares) en 8 bits. Las métricas publicadas de la cuantización son: perplejidad 5,5481 frente a 5,3747 de la referencia BF16, KLD media de 0,1057, KLD mediana de 0,0538 y percentil 90 de 0,2564. El empaquetador comparó las capas del archivo con una copia de 8 bits de los mismos pesos (similitud coseno superior a 0,999) y cuatro respuestas cortas en Snapdragon coincidieron con la decodificación normal. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multiturno, con la etiqueta `conversational` del repositorio.
- Razonamiento y generación de código heredados de Qwen 3.8 27B, aunque sin benchmarks publicados en esta ficha.
- Ventana de contexto nativa de 262.144 tokens en el modelo base, lo que habilita tareas de documentos largos.
- Descodificación especulativa: el rendimiento medido pasa de 5,35 a 12,08 tokens por segundo cuando se usa un modelo borrador.
- Capacidad multimodal (texto e imagen) en el modelo base, pero desactivada en este GGUF concreto, que es solo de texto.
- No se documenta soporte de tool calling, function calling ni razonamiento agente en esta información.
- No se documenta modo de pensamiento, entrada de audio ni etiquetas think.

## Casos de uso

- Asistentes locales en portátiles ARM: el archivo de 10,90 GB cabe en equipos Snapdragon X con 16–32 GB de memoria unificada, permitiendo un asistente de 27B sin GPU dedicada y con 5–12 tokens por segundo según se use o no borrador.
- Procesamiento de documentos largos en local: la ventana nativa de 262.144 tokens del modelo base permite resumir o consultar contratos y manuales extensos sin trocear el contexto, aunque en la ejecución grabada se limitó a 24.576 tokens por memoria.
- Experimentación en seguridad y evaluación de modelos abliterados: la edición Heretic elimina los mecanismos de rechazo, y este paquete permite comparar respuestas con la versión original en el mismo hardware.
- Desarrollo de pipelines offline y confidenciales: con una licencia Apache 2.0 y ejecución íntegramente local, encaja en entornos con requisitos de soberanía del dato, por ejemplo generación de borradores internos con 24.576 tokens de memoria.
- Investigación sobre cuantización extrema: el paquete documenta métricas KLD y perplejidad de la cuantización FITQ 2.0 frente a BF16, lo que permite reproducir el análisis de degradación de un 27B a 2,5 bpw.
- Prototipado de decodificación especulativa en ARM: los datos de 12,08 frente a 5,35 tokens por segundo sirven como referencia para validar configuraciones de borrador en el motor snapFIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de razonamiento o código en la información disponible. Los únicos datos cuantitativos son de fidelidad de la cuantización y de rendimiento medido:

| Metrica | Valor | Referencia |
|---|---|---|
| Perplejidad | 5,5481 | 5,3747 (BF16) |
| KLD media | 0,1057 | — |
| KLD mediana | 0,0538 | — |
| KLD percentil 90 | 0,2564 | — |
| Matrices evaluadas | 400 | — |
| Similitud coseno frente a copia de 8 bits | > 0,999 | — |
| Velocidad con modelo borrador | 12,08 tok/s | Snapdragon X X1-26-100, 32 GB |
| Velocidad sin modelo borrador | 5,35 tok/s | Snapdragon X X1-26-100, 32 GB |
| Memoria pico | 21,92 GB | Snapdragon X X1-26-100 |

## Requisitos de hardware

- Espacio en disco: 10,15 GiB para descargar el archivo de pesos; la memoria necesaria es mayor porque se suman la caché de contexto y los buffers del motor.
- Memoria pico medida: 21,92 GB en Qualcomm Snapdragon X X1-26-100 Oryon con 32 GB de memoria unificada y contexto de 24.576 tokens.
- GPU orientada: el diseño busca caber en una GPU de 16 GB y en máquinas Snapdragon X; en la información disponible no hay ejecuciones grabadas en NVIDIA, AMD ni Apple, y el fabricante indica que el hardware no listado está sin probar, no necesariamente sin soporte.
- Motor obligatorio: snapFIT (bifurcación de llama.cpp con kernels FITQ 2.0). llama.cpp estándar no puede ejecutar este archivo.
- Versión de motor de la ejecución grabada: `snapfit-build12-vk`, llama.cpp 1.2.0-dev, ARMv8.6-A+oryon-1+i8mm+dotprod+nosve+nosme, con reparcheo de CPU filtrado por prioridad y comprobación de KV en Vulkan.
- Sistema de la ejecución grabada: Ubuntu 26.04.1 LTS, kernel 7.3.6-omarchy-usb4 con CDSP NPU remoteproc activo.
- Latencia y throughput: 12,08 tok/s con borrador y 5,35 tok/s sin él, un único registro, un solo dispositivo.
- No hay datos de despliegue en vLLM, TGI ni Ollama para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF | 27,36B | 262.144 (base); 24.576 medido | FITQ 2.0 2,5 bpw | Apache 2.0 | Solo snapFIT | 10,90 GB; 12,08 tok/s con borrador en Snapdragon X |
| Umranz/Qwen3.8-27B-heretic | 27,36B | 262.144 | No disponible | No disponible | llama.cpp estándar | Modelo de partida con edición Heretic, multimodal |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw | 27,36B | 262.144 | FITQ 2.0 2,5 bpw | Apache 2.0 | Depende del formato | Modelo padre de este GGUF, sin empaquetar para snapFIT |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento frente a modelos de 27B convencionales como Gemma o Llama; no disponible.

## Limitaciones y advertencias

- No es compatible con llama.cpp estándar: sin los kernels FITQ 2.0 de snapFIT el archivo no arranca.
- Solo un experimento grabado, en un solo dispositivo; los 12,08 y 5,35 tokens por segundo no son extrapolables a otra hardware.
- Aunque el modelo base es multimodal (texto e imagen), este GGUF es solo de texto; las capacidades de visión no están disponibles.
- La cuantización a 2,5 bpw introduce degradación medible: perplejidad 5,5481 frente a 5,3747 BF16 y KLD p90 de 0,2564.
- Al estar abliterado (edición Heretic), se han removido los comportamientos de rechazo, lo que puede producir respuestas a peticiones que otros modelos declinarían; conviene evaluar en producción con filtros propios.
- Riesgo de alucinación no cuantificado en la documentación; no hay benchmarks de fiabilidad.
- Idiomas soportados no declarados; no hay evidencia sobre el rendimiento en castellano.
- La memoria pico (21,92 GB) con contexto de 24.576 tokens deja margen estrecho en equipos de 24 GB y puede requerir reducing el contexto.
- Licencia Apache 2.0 declarada en el Hub, pero el estado de licencia del modelo de partida Umranz/Qwen3.8-27B-heretic no figura en la información disponible; conviene verificarlo antes de un uso comercial.
- El tamaño del repositorio (39,9 GB) incluye artefactos y revisiones; solo el GGUF son 10,15 GiB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF
- Archivo GGUF: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/blob/8d28bce8701251a40cd50d43890c4d8213c31456/qwen3.8-27b-heretic-fitq2-2.5bpw-snap.gguf
- Revision concreta: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/tree/8d28bce87012
- Modelo de partida (Heretic): https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Motor snapFIT: https://github.com/abliter8-ai/snapFIT
- Colección FITQ2, Qwen 3.8 e Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Instrucciones de configuración: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/blob/main/AGENTS.md
- Metadatos de la tarjeta: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/blob/main/card.json
- Modelo padre FITQ2 2,5 bpw: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Miniaturas de la tarjeta: https://artifacts.abliter8.ai/a8-github/fitq2-card-qwen38.png
