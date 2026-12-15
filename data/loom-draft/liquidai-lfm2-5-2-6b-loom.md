# loom-draft/LiquidAI-LFM2.5-2.6B-loom

## Resumen

`LiquidAI-LFM2.5-2.6B-loom` es un paquete de despliegue para el runtime AMD Loom (`.loom` programs más una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-2.6B-GGUF`, en concreto del fichero `LFM2.5-2.6B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo nuevo: no hay reentrenamiento ni fine-tuning, sino una conversión del GGUF original a un formato ejecutable por `loom-serve` sobre GPUs AMD (orientado a Strix Halo, gfx1151).

El interés es de infraestructura más que de modelado: permite servir el modelo LFM2.5-2.6B de LiquidAI con una API compatible con OpenAI (`/v1/chat/completions`) usando el stack `hrx-loom` en lugar de llama.cpp. La generación se hizo con `loom-port` en el commit `40c6eb6cf9`, sin LLM en el bucle, y el paquete se publica como borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde ese mismo commit.

El modelo subyacente es LFM2.5-2.6B en cuantización Q4_K_M, con 40.960 tokens de contexto por petición, 4.096 tokens máximos de salida y una sola petición concurrente según la configuración predefinida. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base LiquidAI/LFM2.5-2.6B; el paquete Loom no la describe) |
| Parametros totales | 2,6B (según el nombre del checkpoint base; no se detalla en la tarjeta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`LFM2.5-2.6B-Q4_K_M.gguf`) convertido a programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | LiquidAI/LFM2.5-2.6B-GGUF @ `e7caca5` |
| Generador | loom-port commit `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |
| Hardware objetivo | AMD Strix Halo (gfx1151) |

## Arquitectura y entrenamiento

La tarjeta no documenta la arquitectura interna del modelo: al ser un paquete de portabilidad, no incluye información sobre capas, mecanismo de atención ni datos de entrenamiento. Lo único verificable es que se parte del GGUF `LFM2.5-2.6B-Q4_K_M.gguf` de LiquidAI, fijado al commit `e7caca5`, y que los programas `.loom` se generaron automáticamente con `loom-port` (commit `40c6eb6cf9`) sin intervención de un LLM en el proceso de generación.

El paquete incluye `program/*.loom` y `weights.loom` (los kernels y pesos generados), `tokenizer.json`, `llm_config.json` (configuración usada para generar los programas), `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `info.json` (mediciones y evidencias de gates) y `REPORT.md` (metodología de medición). No se reporta ningún proceso de RLHF, DPO ni ajuste adicional sobre el checkpoint base.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, con hasta 4.096 tokens de salida.
- Tool calling: marcado como "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: marcado como "not determined"; el campo "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined".
- Multilingüismo: no disponible; la tarjeta no declara idiomas.
- Concurrencia: limitada a 1 petición simultánea en la configuración predefinida.

## Casos de uso

- Servicio local de chat en GPUs AMD Strix Halo: el paquete expone `/v1/chat/completions` con `loom-serve`, de modo que un cliente compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` y consumir el modelo Q4_K_M sin depender de llama.cpp.
- Evaluación del runtime Loom frente a llama.cpp: la tarjeta define gates de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) pensados para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; útil para equipos que validan portabilidad de kernels.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, el modelo puede recibir documentos extensos (informes, contratos, transcripciones) en una sola llamada siempre que el caso tolere 4.096 tokens de respuesta.
- Integración vía Lemonade: `lemonade pull loom-draft/LiquidAI-LFM2.5-2.6B-loom` permite incorporar el modelo a un flujo de servidor local gestionado, una vez que la versión de `hrx-loom` incluya el commit necesario.
- Prototipado de asistentes conversacionales de un solo usuario: la concurrencia de 1 petición encaja en escenarios de escritorio o estación de trabajo individual, no en servicios multiusuario.
- Banco de pruebas de cuantización Q4_K_M: al fijar el checkpoint y la cuantización exactos, sirve para medir latencia y calidad de Q4_K_M en hardware AMD concreto (aunque las mediciones de rendimiento de esta tarjeta aún no se han repetido).
- Verificación de reproducibilidad de paquetes: `model.json.lock` con sha256 y `REPORT.md` permiten auditar qué ficheros fuente y qué versiones de herramientas produjeron el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados en Strix Halo (gfx1151) "not yet re-measured", y todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidos todavía. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta; el checkpoint es de 2,6B parámetros en Q4_K_M, pero no se publica una cifra de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el backend `amdgpu://`.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se genera contra ROCm/hrx-system y el dispositivo `amdgpu://`.
- Cabe en GPU de consumo: no disponible; el único hardware mencionado es el SoC Strix Halo.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade mediante `lemonade pull`. La versión publicada de `hrx-loom` 0.3.0 no sirve estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecución recomendadas en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han repetido.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-2.6B-loom (este) | 2,6B | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Borrador para AMD Loom / Strix Halo; gates sin medir |
| LiquidAI/LFM2.5-2.6B-GGUF | 2,6B | no disponible en esta ficha | GGUF | MIT (según el paquete derivado) | Checkpoint de origen, commit `e7caca5`; ejecutable con llama.cpp |
| Alternativas de 2-3B en GGUF | no disponible | no disponible | GGUF | no disponible | No se han identificado comparables en la información proporcionada |

La comparación relevante es frente al propio GGUF de LiquidAI: mismo modelo y misma cuantización Q4_K_M, pero distinto runtime (Loom frente a llama.cpp). No hay datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `40c6eb6cf9` con backports de runtime; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todos los gates de la tarjeta aparecen como "not yet re-measured"; no hay prueba registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no se ha comparado la velocidad frente a llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Concurrencia de 1 petición: no apto para servir a varios usuarios simultáneos sin cambios en el runtime.
- Salida limitada a 4.096 tokens por petición, aunque el contexto de entrada sea de 40.960.
- Idiomas no declarados: no se puede asumir calidad multilingüe sin evaluarla.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni gates de calidad de respuesta.
- Licencia MIT en el paquete, pero conviene verificar los términos del checkpoint base de LiquidAI antes de uso comercial.
- Dependencia de hardware AMD: el paquete está generado para `amdgpu://` y gfx1151; no hay soporte declarado para CUDA.
- El nombre "Loom" puede confundirse con la herramienta de grabación de vídeo homónima; los enlaces de la búsqueda web corresponden a esa otra Loom y no son relevantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-2.6B-loom
- Checkpoint base: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
