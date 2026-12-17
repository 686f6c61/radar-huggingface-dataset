# jancirnodziewiaty/Artemis-31B-v1.2-exl3-mtp

## Resumen

Artemis-31B-v1.2-exl3-mtp es una cuantización en formato EXL3 del modelo base TheDrummer/Artemis-31B-v1.2, publicada por el usuario jancirnodziewiaty. El repositorio incluye dos variantes de pesos cuantizados (4,0 y 2,5 bits por peso) junto con un drafter MTP (multi-token prediction) de 4 capas convertido desde TheDrummer/Artemis-31B-v1.2-MTP, pensado para acelerar la decodificación especulativa con exllamav3.

El paquete está orientado al motor de inferencia exllamav3 (turboderp-org) y no es un modelo entrenado desde cero: es un "quant shelf" que redistribuye los pesos del finetune Artemis en un formato comprimido y añade el cabezal MTP necesario para el drafting. Su relevancia práctica es que permite ejecutar un modelo de 31B con contexto de ~131k tokens en GPUs de consumo (16-24 GB de VRAM), algo inviable con pesos en bf16.

La información pública disponible es escasa: no hay model card del autor original incluida, ni licencia explícita, ni datos de entrenamiento o benchmarks. Esta ficha se limita a describir lo que el repositorio declara y marca como "no disponible" todo lo demás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del base TheDrummer/Artemis-31B-v1.2; detalles no disponibles) |
| Parametros totales | 31B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~131k tokens (según model card, con MTP drafting) |
| Tipos de cuantizacion | EXL3: 4,0 bpw (scale mul 1) y 2,5 bpw (scale mul 1,25) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la del modelo base, no especificada) |
| Formato de pesos | safetensors en formato EXL3 (exl3-4bpw/, exl3-2.5bpw/, mtp-b4/) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de que se trata de un transformer de 31B parámetros. El repositorio no documenta el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se especifica si el base es un finetune sobre otro modelo (el nombre "Artemis" y el prefijo "TheDrummer" sugieren un finetune de la comunidad, pero no se confirma).

La innovación técnica destacable del repositorio es la inclusión del drafter MTP (`mtp-b4/`, 4 capas, 0,31 GiB), que permite decodificación especulativa con exllamav3. El drafter está específicamente dedicado a Artemis y no debe emparejarse con otro modelo. Los pesos EXL3 se generan con el formato de exllamav3 y requieren ese motor para cargarse; no son compatibles con llama.cpp, vLLM ni GGUF.

## Capacidades

- Generación de texto autoregresiva (capacidad inferida del modelo base; no documentada en el repo).
- Decodificación especulativa mediante el drafter MTP incluido, con ganancia de throughput en exllamav3.
- Contexto largo de ~131k tokens con MTP drafting activo.
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: cargar `exl3-2.5bpw/` en una GPU de 16 GB (p. ej. RTX 4080 o 4060 Ti 16GB) para ejecutar un modelo de 31B con contexto largo, algo imposible en bf16.
- Despliegue en estación de trabajo con 24 GB: usar `exl3-4bpw/` en una RTX 3090/4090 con el drafter MTP para obtener mayor calidad de pesos y decodificación especulativa a ~131k de contexto.
- Servicio de generación de texto de baja latencia: integrar exllamav3 con el drafter MTP para reducir el tiempo por token en cargas interactivas.
- Procesamiento de documentos largos: aprovechar la ventana de ~131k tokens para resumir, extraer información o responder preguntas sobre contratos, informes o código extenso.
- Experimentación con decodificación especulativa: usar el par modelo+drafter como banco de pruebas para medir speedups de MTP frente a decodificación estándar.
- Evaluación comparativa de cuantizaciones: comparar 4,0 bpw frente a 2,5 bpw en la misma tarea para calibrar el compromiso calidad/VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,7 GiB para `exl3-4bpw/` (19,0 GB decimales) y 12,6 GiB para `exl3-2.5bpw/` (13,5 GB decimales); el drafter MTP añade 0,31 GiB.
- GPU recomendadas: 24 GB (RTX 3090, RTX 4090, A5000) para 4 bpw con MTP a ~131k de contexto; 16 GB (RTX 4080, 4060 Ti 16GB) para 2,5 bpw con MTP a ~131k.
- Cabe en GPU de consumo: sí, en las citadas; no en GPUs de 8-12 GB con contexto largo.
- Opciones de despliegue: exclusivamente exllamav3 (no compatible con llama.cpp, Ollama, vLLM ni TGI).
- Latencia y throughput: no disponibles; el MTP drafting está pensado para mejorar el throughput frente a decodificación no especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| Artemis-31B-v1.2-exl3-mtp (este) | 31B | ~131k | EXL3 4,0 / 2,5 bpw | no disponible | exllamav3 |
| TheDrummer/Artemis-31B-v1.2 (base) | 31B | no disponible | bf16/fp16 (original) | no disponible | transformers, vLLM |
| TheDrummer/Artemis-31B-v1.2-MTP (drafter upstream) | 4 capas | n/a | no disponible | no disponible | exllamav3 |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada en el repo; se hereda del modelo base, por lo que el uso comercial debe verificarse en la ficha de TheDrummer/Artemis-31B-v1.2 antes de desplegar.
- Dependencia estricta de exllamav3: no hay pesos GGUF, safetensors estándar ni compatibilidad con otros motores.
- El drafter MTP está dedicado a Artemis; emparejarlo con otro modelo produce resultados inválidos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad de alineamiento.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validación comunitaria ni evidencia de estabilidad en producción.
- La cuantización a 2,5 bpw implica pérdida de calidad frente a 4,0 bpw; no hay evaluación publicada del impacto.
- El contexto de ~131k se declara con MTP drafting; sin drafter el comportamiento de la ventana no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Artemis-31B-v1.2-exl3-mtp
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Drafter upstream: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Motor exllamav3: https://github.com/turboderp-org/exllamav3
