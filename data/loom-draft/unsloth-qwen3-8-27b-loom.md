# loom-draft/unsloth-Qwen3.8-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.8-27B-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.8-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.8-27B-GGUF`. El paquete lo genera `loom-port`, una herramienta de traducción de grafos de ejecución a código Loom, y se sirve mediante `loom-serve` (proyecto HRX / ROCm) o Lemonade.

Su relevancia es de infraestructura, no de modelado: ofrece un runtime alternativo a llama.cpp sobre hardware AMD Strix Halo (APU con memoria unificada), con resultados de rendimiento medidos en runners de AMD DevLab Dispatch a 85 W. El paquete se publica como borrador de runtime y requiere una compilación específica de `loom-serve` desde el commit `85a695125d` de loom-port.

El modelo subyacente es un Qwen3.8 de 27 000 millones de parámetros en cuantización GGUF Q4_K_XL (formato `UD-Q4_K_XL` de Unsloth), con una ventana de contexto configurada de 40 960 tokens por petición en el preset de Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8); detalles de capas y atención no disponibles |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40 960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | GGUF Q4_K_XL (Unsloth Dynamic `UD-Q4_K_XL`) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4 096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no altera los pesos: `loom-port` genera, a partir del GGUF original, un conjunto de programas `.loom` y una tarjeta `model.json` que describen el grafo de ejecución. La arquitectura subyacente es la del Qwen3.8-27B de Qwen, un transformer denso de 27 000 millones de parámetros; el paquete no documenta número de capas, dimensión oculta, tipo de atención ni detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card del checkpoint base `unsloth/Qwen3.8-27B-GGUF`.

La innovación técnica del paquete es de runtime: kernels generados para el backend `amdgpu://` de Loom, con opciones de ajuste como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El paquete se publica como borrador: la versión hrx-loom 0.3.0 y Lemonade no pueden servirlo, y hay que compilar `loom-serve` desde el commit indicado con Bazel.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4 096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado" en la model card del paquete.
- Ajuste de esfuerzo de razonamiento: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Audio: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación de runtimes alternativos a llama.cpp en AMD Strix Halo: el paquete sirve para medir rendimiento real de Loom frente a `llamacpp-rocm/b1413` con el mismo GGUF y las mismas peticiones, útil para equipos que deciden su stack de inferencia local en APUs AMD.
- Prototipado de asistentes conversacionales locales en un equipo Strix Halo: con 40 960 tokens de contexto y una API OpenAI, se puede levantar un endpoint local y conectar clientes existentes sin cambiar el código de integración.
- Procesamiento de documentos largos de hasta 32k tokens: el prefill medido de 252,9 tok/s a 32k y 385,4 tok/s a 8k permite resumir o extraer información de documentos extensos en hardware de consumo, aunque con una sola petición concurrente.
- Desarrollo y depuración de kernels Loom: al ser un paquete generado por `loom-port`, sirve como caso de prueba reproducible para validar kernels generados contra el GGUF de referencia y comparar log-probabilidades con llama.cpp.
- Integración en pipelines de CI para validación de runtimes: el paquete referencia un run concreto de DevLab Dispatch y un commit de loom-port, lo que permite reproducir la comparación de rendimiento y detectar regresiones entre versiones.
- Chat interactivo de baja concurrencia en entornos de desarrollo: con 12,8 tok/s en decodificación de prompt corto y 12,6 tok/s a 2k de contexto, es viable para uso individual (un desarrollador) pero no para servir a varios usuarios simultáneos.
- Benchmarking de cuantización Q4_K_XL en Strix Halo: el paquete fija una cuantización concreta y un preset de memoria, lo que facilita comparar el impacto de la cuantización en latencia y calidad sin variar otras condiciones.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D08), límite de potencia de 85 W, Linux, hrx-loom `loom-serve` del commit `85a695125d` de loom-port, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF. Valores: mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,8 | +2 % |
| Decode tok/s, contexto 2k | 12,6 | +2 % |
| Decode tok/s, contexto 32k | 10,5 | -5 % |
| Prefill tok/s, documento 1k | 378,9 | +13 % |
| Prefill tok/s, documento 2k | 396,7 | +14 % |
| Prefill tok/s, documento 8k | 385,4 | +10 % |
| Prefill tok/s, documento 16k | 338,8 | +1 % |
| Prefill tok/s, documento 32k | 252,9 | -19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas metodológicas: márgenes dentro de ±3 % se consideran empate (ruido del mismo runner). Sin decodificación especulativa en ninguno de los dos motores. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Roofline no calculado.

Puertas de corrección declaradas en la model card: `kernel_tests`, `golden`, `compare` y `kl` figuran todas como "sin evidencia" (no se aportan resultados). No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria: el checkpoint es un GGUF Q4_K_XL de un modelo de 27B; el paquete no publica el tamaño exacto del archivo ni el consumo de memoria del preset. En Strix Halo la memoria es unificada (CPU y GPU comparten el mismo espacio), por lo que el modelo reside en la memoria del sistema.
- GPU objetivo: AMD Strix Halo (APU con GPU integrada), backend `amdgpu://` de Loom. Los benchmarks se hicieron en runners DevLab Dispatch a 85 W.
- GPU de consumo dedicadas: no disponible; el paquete está orientado a Strix Halo y no documenta soporte para NVIDIA ni para otras GPU AMD.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilación desde el commit `85a695125d` de loom-port) o Lemonade mediante `lemonade pull loom-draft/unsloth-Qwen3.8-27B-loom`. llama.cpp no puede servir el paquete Loom, solo el GGUF original.
- Latencia y throughput: 12,8 tok/s de decodificación en prompt corto, 10,5 tok/s a 32k de contexto, 252,9-396,7 tok/s de prefill según longitud del documento, con una sola petición concurrente.
- Concurrencia: 1 petición simultánea; no hay medición válida de 4 streams.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-loom (este paquete) | Qwen3.8-27B-GGUF (Unsloth) | Qwen3.8-27B servido con llama.cpp ROCm |
|---|---|---|---|
| Formato | Paquete Loom (`.loom` + `model.json`) | GGUF (`UD-Q4_K_XL`) | GGUF (`UD-Q4_K_XL`) |
| Runtime | `loom-serve` / Lemonade | llama.cpp, Ollama, LM Studio, vLLM (según soporte) | llama.cpp ROCm b1413 |
| Contexto | 40 960 tokens (preset) | según configuración del runtime | 65 536 configurado en el benchmark |
| Licencia | MIT | MIT (según el paquete) | MIT |
| Decode (prompt corto) | 12,8 tok/s | no disponible | ~12,5 tok/s (inferido del margen +2 %) |
| Prefill 2k | 396,7 tok/s | no disponible | ~348 tok/s (inferido del margen +14 %) |
| Madurez | Borrador de runtime; requiere compilación específica | Publicado y ampliamente soportado | Estable |
| Entrada de imagen | No soportada por Loom | Soportada por el modelo upstream | Soportada por el modelo upstream |

No se dispone de datos para comparar con otros modelos de 27B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` y no los sirven hrx-loom 0.3.0 publicado ni Lemonade; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de corrección: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia", por lo que no hay garantía publicada de que las salidas coincidan con llama.cpp o con la matemática exacta del modelo.
- Concurrencia limitada a 1 petición: no apto para servir a múltiples usuarios sin encolar.
- Salida máxima de 4 096 tokens por respuesta según el preset.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, lo que limita el throughput de decodificación.
- Entrada de imagen no soportada por Loom aunque el modelo upstream sí la soporta.
- Tool calling, modo thinking y parámetros de muestreo sin determinar en la model card del paquete.
- Rendimiento inferior a llama.cpp en contextos largos: -5 % en decode a 32k y -19 % en prefill de 32k.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; deben evaluarse en la model card del checkpoint base.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base `unsloth/Qwen3.8-27B-GGUF` antes de uso comercial.
- El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, lo que sugiere que los pesos no están incluidos en el repo y se resuelven en tiempo de `loom-fetch`; verificar la disponibilidad de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio HRX / ROCm: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50680481405
