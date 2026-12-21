# loom-draft/byteshape-Qwen3.8-27B-loom

## Resumen

`loom-draft/byteshape-Qwen3.8-27B-loom` es un paquete de ejecución para AMD Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `byteshape/Qwen3.8-27B-GGUF`, en su variante `Qwen3.8-27B-IQ4_XS-3.84bpw.gguf`. No es un modelo nuevo: es un artefacto de portabilidad que traduce los pesos y el grafo de cómputo de un modelo Qwen de 27.000 millones de parámetros al runtime Loom sobre ROCm/hrx-system, orientado a hardware AMD Strix Halo (APU con memoria unificada).

Su relevancia es de infraestructura más que de modelado: permite servir un 27B cuantizado a ~3,84 bits por peso con una API compatible con OpenAI (`/v1/chat/completions`) en GPUs AMD de consumo, algo que hasta ahora dependía de llama.cpp con backend ROCm o Vulkan. El paquete se publica como borrador (draft runtime), generado automáticamente con la herramienta `loom-port` sin intervención de un LLM en el bucle, y sus programas requieren una revisión concreta de `hrx-loom` que aún no está en la versión publicada 0.3.0.

El modelo base es un transformer denso de la familia Qwen3.8 de 27B, con soporte de entrada de imagen en el modelo original (no en Loom) y una ventana de contexto configurada en 40.960 tokens por petición. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8); el paquete Loom contiene programas `.loom` generados para el grafo del GGUF |
| Parametros totales | 27B (según el nombre del checkpoint; no se detalla el desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom); llama.cpp comparado con `-c 65536` |
| Tipos de cuantizacion | IQ4_XS a 3,84 bits por peso (única variante empaquetada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen3.8-27B-IQ4_XS-3.84bpw.gguf`); empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición simultánea |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada en Loom (el modelo original sí la tiene) |
| Decodificación especulativa | No aplica (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base: no se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO. Lo que sí se describe es la capa de ejecución: `loom-port` (commit `85a695125d`) analiza el GGUF y emite programas `.loom` que se compilan y ejecutan sobre `hrx-system` (commit `cffb8e5e85`), con backports de runtime propios de `loom-port`. La generación es puramente mecánica, sin un LLM en el bucle, lo que implica que no hay optimizaciones semánticas específicas del modelo más allá de las que emita el generador.

El runtime expone dos parámetros de ajuste relevantes para el rendimiento: `completion_spin_ns=4294967295`, que activa espera activa (busy-wait) de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de usar un respaldo elástico creciente. Las mediciones publicadas usan ambos ajustes. No se documenta ninguna innovación algorítmica (atención lineal, decodificación especulativa ni cabeza MTP); de hecho, la decodificación especulativa se marca como no aplicable.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Concurrencia de 1 petición simultánea (sin batching paralelo en el preset publicado).
- Límite de 4.096 tokens de salida por respuesta.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; no se confirma ni descarta el uso de etiquetas think.
- Esfuerzo de razonamiento configurable: no determinado.
- Muestreo: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplica.
- Multilingüismo: no disponible en la información proporcionada.
- Decodificación especulativa: no aplica.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, de modo que cualquier cliente existente (bibliotecas OpenAI, interfaces de chat) puede conectarse sin adaptadores. Es adecuado porque evita depender de CUDA y aprovecha la memoria unificada del chip.
- Procesamiento de documentos de hasta 40.000 tokens en local: resúmenes, extracción de campos y preguntas sobre contratos o informes técnicos caben en la ventana configurada, con un coste de prefill medido de 209,0 tok/s para prompts de 32k tokens.
- Sustitución de llama.cpp en pipelines ROCm ya existentes: el paquete se compara directamente contra `llamacpp-rocm/b1412` con el mismo GGUF y las mismas entradas, por lo que sirve como alternativa de runtime cuando se quiere una API OpenAI nativa sin reescribir el cliente.
- Prototipado de agentes y flujos de tool calling: aunque el soporte de tool calling no está determinado, la API compatible con OpenAI permite probar esquemas de function calling y validar su comportamiento antes de llevarlos a un despliegue mayor.
- Evaluación comparativa de runtimes en hardware AMD: el paquete incluye datos de rendimiento y metodología reproducibles (medianas de 3 sesiones, mismo runner DevLab, mismos prompts), útil para equipos que comparan motores de inferencia sobre Strix Halo.
- Inferencia de un 27B cuantizado a 3,84 bpw en un equipo de escritorio: el checkpoint IQ4_XS reduce la huella de memoria lo suficiente para cargar el modelo en APUs con memoria unificada, manteniendo decodificación de 12,2 tok/s a 32k de contexto.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` documentado sirve como plantilla reproducible para empaquetar checkpoints propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones de rendimiento del runtime frente a llama.cpp ROCm, sobre AMD DevLab Dispatch Strix Halo con límite de 85 W, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 15,6 | -4 % | no calculado |
| Decode tok/s, contexto 2k | 15,3 | -5 % | no calculado |
| Decode tok/s, contexto 32k | 12,2 | -12 % | no calculado |
| Prefill tok/s, documento 1k | 296,5 | -13 % | no calculado |
| Prefill tok/s, documento 2k | 301,6 | -15 % | no calculado |
| Prefill tok/s, documento 8k | 290,7 | -18 % | no calculado |
| Prefill tok/s, documento 16k | 264,5 | -22 % | no calculado |
| Prefill tok/s, documento 32k | 209,0 | -33 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Notas de metodología: comparación contra llama.cpp ROCm `llamacpp-rocm/b1412` con argumentos `-ngl 99 -cram 0 -c 65536 -np 1`; Loom servido con espera activa; medianas de 3 sesiones; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; mediciones del 19 de diciembre de 2026 en el runner X2-LA03-S03-D07; sin barrido de ajustes en ninguno de los dos motores. Un margen dentro de ±3 % se considera empate. No hay datos de calidad ni de corrección numérica: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia".

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita. Con 27B parámetros a 3,84 bits por peso, el peso del modelo ronda los 13 GB, a lo que se suman las cachés KV para 40.960 tokens; el paquete está orientado a memoria unificada de APU, no a VRAM discreta.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch con límite de potencia de 85 W.
- Compatibilidad con GPU de consumo: el diseño apunta a APU AMD de gama alta con memoria unificada; no se documenta soporte en GPUs NVIDIA ni en GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque los programas requieren compilar `loom-serve` desde el commit `85a695125d` de `loom-port`) y Lemonade (`lemonade pull loom-draft/byteshape-Qwen3.8-27B-loom`).
- Latencia y throughput: decodificación de 15,6 tok/s con prompt corto y 12,2 tok/s a 32k de contexto; prefill de 296,5 tok/s en 1k y 209,0 tok/s en 32k, según las mediciones del autor.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/byteshape-Qwen3.8-27B-loom` (este) | 27B denso, IQ4_XS 3,84 bpw | 40.960 tokens (preset Loom) | 15,6 tok/s decode corto, 12,2 tok/s a 32k, 209 tok/s prefill 32k | MIT | Paquete `.loom` en Hugging Face, runtime en borrador |
| `byteshape/Qwen3.8-27B-GGUF` (modelo base) | 27B denso, GGUF | No disponible | Referencia de comparación (llama.cpp ROCm) | MIT (según el paquete derivado) | GGUF en Hugging Face |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 27B denso, IQ4_XS | 65.536 tokens configurados | Mejor que Loom entre un 4 % y un 33 % según la fila | MIT | Runtime abierto ampliamente disponible |

La comparativa se limita al mismo checkpoint y a los dos motores medidos: no hay datos de otros modelos de 27B en la información proporcionada, por lo que no se puede establecer comparación de calidad frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revisión de `hrx-system` que no está incluida en `hrx-loom` 0.3.0, y Lemonade no puede servirlos todavía; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida con la de llama.cpp o con la matemática exacta del modelo.
- Rendimiento inferior a llama.cpp en todas las filas medidas, con una brecha que crece con la longitud del contexto (hasta -33 % en prefill de 32k tokens).
- Concurrencia limitada a una sola petición simultánea, lo que descarta escenarios de servicio con varios usuarios.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen no soportada en Loom pese a que el modelo upstream sí la tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir su funcionamiento en producción.
- Idiomas soportados no disponibles: no hay confirmación de cobertura multilingüe.
- La licencia MIT se declara en el paquete derivado; conviene verificar las condiciones del checkpoint base antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un GGUF cuantizado a 3,84 bits, la cuantización puede degradar la precisión respecto al modelo en punto flotante.
- El paquete tiene 54 descargas y 0 likes, y el repositorio ocupa 0,0 GB según la plataforma, lo que sugiere que los pesos no están incluidos y se descargan del modelo base.
- Las mediciones provienen de un único runner y de una fecha concreta; el propio autor advierte de que los runners varían entre sesiones.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/byteshape-Qwen3.8-27B-loom
- Modelo base (GGUF): https://huggingface.co/byteshape/Qwen3.8-27B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run): https://github.com/loom-fun/loom-port/actions/runs/50515339113
