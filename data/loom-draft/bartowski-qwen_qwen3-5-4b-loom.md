# loom-draft/bartowski-Qwen_Qwen3.5-4B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-4B-loom` es un paquete de despliegue para la plataforma Loom (runtime de inferencia sobre ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen_Qwen3.5-4B-Q4_K_M.gguf` de bartowski, derivado del modelo Qwen3.5-4B de Qwen. No es un modelo nuevo ni un fine-tuning: los pesos son los del GGUF original sin modificar, y lo que aporta el repositorio son programas `.loom` generados automáticamente con `loom-port` (sin LLM en el bucle) junto con una tarjeta `model.json` que describe el despliegue.

El objetivo es ejecutar el modelo cuantizado en Q4_K_M sobre hardware AMD, específicamente en la APU Strix Halo (gfx1151, Ryzen AI Max+ 395), exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante ahora porque permite servir un modelo de 4B en un entorno ROCm sin depender de llama.cpp, aunque el propio autor advierte que se trata de un runtime en borrador (draft runtime) y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas.

El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB en la información de Hugging Face, lo que sugiere un paquete en fase muy temprana de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.5-4B; el paquete Loom no la describe) |
| Parametros totales | no disponible (el nombre del checkpoint indica 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Modelo base | bartowski/Qwen_Qwen3.5-4B-GGUF (commit `4168f45`) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), ROCm/hrx-system |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo Qwen3.5-4B ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). El paquete Loom tampoco aporta detalles de arquitectura: se limita a indicar que los programas `.loom` se generaron con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`, con backports de runtime de loom-port.

La innovación técnica del repositorio no está en el modelo sino en el formato de despliegue: compilación de kernels y programas Loom específicos para el GGUF, con opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, que consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El autor indica que las mediciones de rendimiento de la tarjeta usan esa configuración.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida de hasta 4.096 tokens por petición.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / thinking: estado "no determinado"; el campo "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición concurrente.
- Idiomas: no disponibles en la información del repositorio.

## Casos de uso

- **Chat local en APU Strix Halo**: ejecutar un modelo de 4B cuantizado en Q4_K_M sobre Ryzen AI Max+ 395 usando `loom-serve` o Lemonade, con API compatible con OpenAI para integrarlo en aplicaciones de chat locales sin GPU dedicada.
- **Prototipado de inferencia sobre ROCm**: validar el stack Loom (hrx-system, loom-port, loom-serve) como alternativa a llama.cpp en hardware AMD, comparando salidas greedy y probabilidades top-5 frente a la referencia de llama.cpp.
- **Procesamiento de documentos largos**: aprovechar la ventana de 40.960 tokens para tareas de resumen, extracción o preguntas sobre documentos de hasta ~32k tokens, que es el rango que mencionan las puertas de corrección (`golden` con documentos de 1k-32k).
- **Asistente de código en local**: el modelo base Qwen3.5-4B está orientado a tareas generales de texto y código; con 4.096 tokens de salida permite generar funciones y parches en un entorno local sin conexión.
- **Evaluación de cuantización Q4_K_M**: medir la degradación de calidad de Q4_K_M frente al modelo en f32 usando la puerta `kl` del benchmark de Loom, que compara las probabilidades del siguiente token con la matemática exacta del modelo.
- **Integración en pipelines de CI con Lemonade**: usar `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-4B-loom` para desplegar el modelo en entornos de prueba, siempre que se compile `loom-serve` desde el commit de loom-port indicado.
- **Investigación de formatos de despliegue**: estudiar el formato `.loom` (programas generados, `model.json` con hashes sha256, `REPORT.md` con metodología de medición) como caso de estudio de empaquetado de modelos para runtimes específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" (not yet re-measured), y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran sin ejecución registrada. El autor señala que una puerta sin ejecución registrada no constituye evidencia.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 4B, pero la tarjeta no publica cifras de memoria.
- **GPU recomendadas**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el único hardware mencionado; el paquete está generado para `amdgpu://` vía ROCm/hrx-system.
- **Consumer GPU**: no hay datos sobre compatibilidad con GPUs de consumo NVIDIA o AMD discretas; el paquete está orientado a Strix Halo.
- **Opciones de despliegue**:
  - Lemonade: `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-4B-loom` (el autor advierte que las versiones publicadas de Lemonade y hrx-loom 0.3.0 todavía no pueden servir estos programas).
  - `loom-serve` compilado desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - `loom-fetch huggingface:loom-draft/bartowski-Qwen_Qwen3.5-4B-loom:chat --output=Qwen3.5-4B` para descargar el paquete.
  - llama.cpp: no es una opción de despliegue de este paquete, pero se usa como referencia de corrección para las puertas del benchmark.
- **Latencia y throughput**: no disponibles; las mediciones para Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3.5-4B-loom | 4B (según nombre) | 40.960 tokens | MIT | `.loom` + GGUF Q4_K_M, runtime Loom sobre ROCm | Runtime en borrador; sin benchmarks publicados; 1 petición concurrente |
| bartowski/Qwen_Qwen3.5-4B-GGUF | 4B (según nombre) | no disponible | MIT (heredada) | GGUF Q4_K_M, ejecutable con llama.cpp | Checkpoint de origen sin modificar; referencia de corrección del paquete Loom |
| Qwen3.5-4B (upstream) | 4B (según nombre) | no disponible | no disponible | safetensors (formato habitual de Qwen) | Modelo original; soporta entrada de imagen según la tarjeta Loom |

La comparativa se limita a estos tres elementos porque la información disponible no incluye datos de rendimiento ni especificaciones detalladas de alternativas de la misma categoría.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas provienen de loom-port `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía; es necesario compilar `loom-serve` desde ese commit.
- **Sin evidencia de corrección**: ninguna de las doce puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecución registrada para Strix Halo.
- **Sin benchmarks de rendimiento**: no hay mediciones de latencia ni throughput publicadas.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking y muestreo figuran como "no determinado".
- **Sin visión**: Loom no soporta entrada de imagen aunque el modelo upstream sí la tiene.
- **Concurrencia limitada a 1 petición**: no apto para cargas con múltiples usuarios simultáneos.
- **Hardware restringido**: el paquete está generado para AMD Strix Halo (gfx1151) con ROCm/hrx-system; no hay información sobre otros dispositivos.
- **Riesgo de alucinación y sesgos**: no disponibles en la información proporcionada; son los propios de un modelo de 4B cuantizado en Q4_K_M.
- **Licencia MIT**: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, que no figura en la información disponible.
- **Repositorio sin uso**: 0 descargas y 0 likes; tamaño de repo 0.0 GB en Hugging Face, lo que puede indicar que los artefactos no están completamente subidos o que la información está incompleta.
- **Idiomas**: no disponibles; no se puede confirmar el soporte multilingüe del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-4B-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
