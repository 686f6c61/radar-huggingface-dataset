# loom-draft/DavidAU-Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-D-e19e28a7-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen3.6-40B-Deck-Opus-NEO-CODE-HERE-2T-OT-Q4_K_M.gguf`, publicado originalmente por DavidAU. El paquete lo genera `loom-port` (sin intervención de un LLM) y está pensado para ejecutarse en GPUs AMD Strix Halo mediante el runtime `hrx-loom`/`loom-serve`, con integración en el servidor Lemonade.

El modelo subyacente es un fine-tune de 40.000 millones de parámetros de la familia Qwen3.6, orientado a razonamiento con modo thinking, generación de código y uso sin filtros de contenido (etiquetado como "uncensored" y "heretic" por su autor). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es acotada: no aporta mejoras de calidad del modelo, sino una ruta de inferencia alternativa a llama.cpp ROCm sobre hardware AMD integrado, con mejoras medidas en prefill (hasta +49 % en documentos de 1k tokens) y un rendimiento en decodificación prácticamente equivalente (+2 % en prompt corto, -4 % en contexto de 32k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.6; el paquete no detalla la arquitectura interna) |
| Parametros totales | 40B (según el nombre del checkpoint; no se detalla en la documentación) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

Datos adicionales del paquete: concurrencia de 1 petición simultánea, `max_tokens` de 4.096 en el preset, API compatible con OpenAI, entrada de imagen no soportada por Loom (aunque el modelo original sí la admite), tool calling y modo de razonamiento sin determinar en las pruebas del paquete, decodificación especulativa no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Arquitectura y entrenamiento

La documentación disponible no describe la arquitectura del modelo subycentrante ni su proceso de entrenamiento. El nombre del checkpoint indica que es un fine-tune de un modelo Qwen3.6 de 40B, fusionado o ajustado con material asociado a "Claude 4.6 Opus" y "Deckard", con modificaciones orientadas a eliminar rechazos de contenido ("Heretic-Uncensored"), modo de razonamiento explícito ("Thinking") y especialización en código ("NEO-CODE"). No se especifican número de tokens de entrenamiento, composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineamiento. El sufijo "2T-OT" del archivo GGUF sugiere un ajuste sobre 2 billones de tokens, pero no hay confirmación en la documentación.

La innovación técnica del repositorio no está en el modelo, sino en el runtime: `loom-port` genera programas `.loom` que `loom-serve` ejecuta sobre ROCm/hrx-system con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). Se trata de un runtime en estado de borrador (*draft*): las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, y es necesario compilar `loom-serve` desde el commit concreto de `loom-port` (`85a695125d`).

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI.
- Modo de razonamiento (etiquetas think) según el nombre del checkpoint; el paquete lo marca como "not determined" en sus pruebas.
- Generación de código, según la especialización declarada en el nombre del modelo ("NEO-CODE"); no verificada en la documentación del paquete.
- Tool calling / function calling: no determinado en las pruebas del paquete.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo original sí la admite.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter publicado).
- Concurrencia: 1 petición simultánea.
- Límite de salida: 4.096 tokens por petición (preset).

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete está optimizado para GPUs integradas AMD con 85 W de límite de potencia, ofreciendo una alternativa a llama.cpp ROCm con mejor procesamiento de prompts largos.
- Procesamiento de documentos extensos en local: con 40.960 tokens de contexto y un prefill de 335,2 tok/s en documentos de 1k tokens (hasta 195,9 tok/s en 32k), es adecuado para resumir o analizar contratos, informes o expedientes en equipos sin GPU dedicada.
- Asistentes de código en estaciones de trabajo AMD: la especialización "NEO-CODE" del checkpoint y el modo thinking lo orientan a generación y revisión de código, aunque el tool calling no está verificado en este paquete.
- Chat de propósito general sin filtros de contenido: el ajuste "uncensored" lo hace apto para aplicaciones donde se requiere menor rechazo de peticiones, siempre que el operador asuma la responsabilidad del contenido generado.
- Despliegue mediante Lemonade: integración con el servidor Lemonade para exponer el modelo como endpoint compatible con OpenAI en entornos de desarrollo.
- Evaluación de runtimes alternativos: útil para equipos que comparan el rendimiento de Loom frente a llama.cpp ROCm sobre el mismo GGUF y hardware, con metodología reproducible publicada en `info.json`.
- Prototipado de agentes conversacionales con contexto largo: la ventana de 40.960 tokens permite mantener historiales extensos, aunque la concurrencia de 1 petición limita el uso multiusuario.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 9,1 | +2 % |
| Decode tok/s, contexto 2k | 8,9 | +1 % |
| Decode tok/s, contexto 32k | 7,4 | -4 % |
| Prefill tok/s, documento 1k | 335,2 | +49 % |
| Prefill tok/s, documento 2k | 337,6 | +46 % |
| Prefill tok/s, documento 8k | 319,2 | +37 % |
| Prefill tok/s, documento 16k | 280,5 | +25 % |
| Prefill tok/s, documento 32k | 195,9 | -6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %, con un umbral de ±3 % considerado empate. La medición se realizó el 2026-12-19 en un runner X2-LA03-S01-D06 con Linux, hrx-loom `loom-serve` desde loom-port `85a695125d` y hrx-system `cffb8e5`. No se calculó el techo roofline.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (GPU integrada), con un límite de potencia de 85 W en las mediciones publicadas.
- VRAM estimada: no disponible de forma explícita; un checkpoint Q4_K_M de 40B ocupa aproximadamente 22-24 GB, pero la documentación no lo confirma.
- GPU recomendadas: AMD Strix Halo (único hardware validado). No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete está diseñado para Strix Halo, una APU de consumo/prosumer; no se documenta compatibilidad con otras GPU.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`) y Lemonade. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: decode de 9,1 tok/s en prompt corto y 7,4 tok/s en contexto de 32k; prefill de 335,2 tok/s en 1k y 195,9 tok/s en 32k. Concurrencia de 1 petición.
- Estado del runtime: borrador. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M de Qwen3.6-40B fine-tune) | 40B | 40.960 tokens | 9,1 tok/s decode, 335,2 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime en borrador |
| llama.cpp ROCm sobre el mismo GGUF | 40B | 65.536 configurado (`-c 65536`) | Referencia de comparación: ~8,9 tok/s decode corto, ~225 tok/s prefill 1k (inferido del margen +49 %) | MIT | Ampliamente disponible |
| Modelo base Qwen3.6-40B (sin fine-tune) | 40B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de calidad (benchmarks) para comparar este fine-tune con el modelo base ni con otros fine-tunes de la misma familia. La única comparación cuantitativa publicada es de runtime (Loom frente a llama.cpp ROCm) sobre el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Solo validado en AMD Strix Halo; no hay datos de funcionamiento en otras GPU.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición.
- Tool calling y modo de razonamiento marcados como "not determined" en las pruebas del paquete.
- Entrada de imagen no soportada por Loom, aunque el modelo original la admite.
- El ajuste "uncensored"/"heretic" reduce los rechazos de contenido, lo que implica mayor riesgo de generar material inapropiado o incorrecto; el operador debe aplicar sus propias salvaguardas.
- Riesgo de alucinación no evaluado en la documentación disponible.
- Idiomas soportados no documentados.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base de DavidAU no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- El repositorio ocupa 0,0 GB según los metadatos, lo que sugiere que los pesos no están alojados directamente en este repositorio sino referenciados.
- Sin benchmarks de calidad publicados; no se puede evaluar su rendimiento en tareas de razonamiento, código o matemáticas frente a alternativas.
- El nombre del modelo incluye referencias a "Claude 4.6 Opus" que no implican ninguna relación con Anthropic; es una denominación del autor del fine-tune.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-D-e19e28a7-loom
- Checkpoint base GGUF: https://huggingface.co/DavidAU/Qwen3.6-40B-Claude-4.6-Opus-Deckard-Heretic-Uncensored-Thinking-NEO-CODE-Di-IMatrix-MAX-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50546040504
