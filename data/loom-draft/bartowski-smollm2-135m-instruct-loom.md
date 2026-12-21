# loom-draft/bartowski-SmolLM2-135M-Instruct-loom

## Resumen

`loom-draft/bartowski-SmolLM2-135M-Instruct-loom` es un paquete de despliegue para la plataforma Loom de AMD, generado a partir del checkpoint GGUF cuantizado `SmolLM2-135M-Instruct-Q4_K_M.gguf` de bartowski, que a su vez deriva del modelo SmolLM2-135M-Instruct de HuggingFaceTB. No es un modelo nuevo ni un fine-tuning: es una conversión de formato que traduce el grafo de inferencia del GGUF a programas `.loom` ejecutables sobre el runtime `hrx-system` de ROCm, orientado a GPUs AMD como la Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (sin intervención de un LLM en el proceso de generación) y expone un servidor compatible con la API OpenAI `/v1/chat/completions` a través de `loom-serve` o del gestor Lemonade. Su relevancia es acotada pero específica: permite ejecutar un modelo de 135 millones de parámetros en hardware AMD con un runtime nativo distinto de llama.cpp, y sirve como banco de pruebas para validar la corrección numérica de Loom frente a la referencia de llama.cpp.

El modelo subyacente, SmolLM2-135M-Instruct, es un transformer decoder-only de 135 millones de parámetros con 8.192 tokens de contexto, pensado para entornos con recursos muy limitados, prototipado rápido y tareas de generación de texto sencillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct, segun el modelo base) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` generados desde GGUF; incluye `tokenizer.json` y `llm_config.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | `bartowski/SmolLM2-135M-Instruct-GGUF` (commit `09816ac`) |
| Runtime | hrx-loom / loom-serve (ROCm/hrx-system), version draft |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |

## Arquitectura y entrenamiento

El paquete no define una arquitectura nueva: hereda íntegramente la del checkpoint `SmolLM2-135M-Instruct-Q4_K_M.gguf` de bartowski, un transformer decoder-only de 135 millones de parámetros cuantizado en Q4_K_M. La aportación técnica de este repositorio es la traducción del grafo de inferencia a programas `.loom` (`program/*.loom` y `weights.loom`), generados por `loom-port` en el commit `85a695125d` contra `ROCm/hrx-system` en el commit `cffb8e5e85`, con backports de runtime propios.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa, atención lineal o modos de razonamiento: la tabla de características del paquete marca explícitamente como "not applicable" la decodificación especulativa, el razonamiento, el tool calling, la entrada de imagen y la entrada/salida de audio. El único parámetro de rendimiento documentado es `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 8.192 tokens por petición y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a una única petición simultánea.
- Tool calling / function calling: no aplicable según la model card del paquete.
- Razonamiento / modo thinking: no aplicable.
- Razonamiento multi-paso y agentes: no aplicable.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y decodificación especulativa: no aplicables.
- Muestreo (temperature, top_k, seed): estado "not determined" en la model card.

## Casos de uso

- Pruebas de integración del runtime Loom en hardware AMD: el paquete sirve para validar que `loom-serve` y `loom-fetch` funcionan de extremo a extremo sobre una GPU gfx1151 antes de portar modelos mayores, dado que el modelo cabe holgadamente en memoria.
- Banco de pruebas de corrección numérica frente a llama.cpp: las puertas de `loom-benchmark` (`golden`, `compare`, `kl`, `logits`) comparan tokens greedy y log-probabilities top-5 contra la referencia de llama.cpp sobre el mismo GGUF, por lo que este paquete es un caso de estudio ideal para medir la fidelidad del runtime.
- Prototipado de asistentes conversacionales mínimos: con 8.192 tokens de contexto y salida de hasta 4.096 tokens, permite montar un endpoint local compatible con OpenAI para demos de chat sin depender de servicios en la nube.
- Evaluación de cuantización Q4_K_M en cargas ligeras: al ser un modelo de 135 millones de parámetros, se puede comparar la calidad de Q4_K_M frente a otras cuantizaciones del mismo checkpoint base en tareas de generación corta.
- Generación de texto auxiliar en pipelines locales: completado de plantillas, resúmenes breves o clasificación simple en entornos de desarrollo donde no se quiere levantar un servidor de inferencia pesado.
- Docencia y experimentación con runtimes alternativos: permite a investigadores comparar el comportamiento de Loom frente a llama.cpp en un modelo lo bastante pequeño como para inspeccionar el grafo generado (`program/*.loom`) y el `REPORT.md` de mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del checkpoint (135 millones de parámetros en Q4_K_M), el modelo es del orden de decenas de megabytes en pesos, aunque la model card no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según los tags `strix-halo` y `amdgpu://` en los comandos de ejemplo.
- Compatibilidad con GPU consumer: no disponible; el paquete está orientado a `amdgpu://` y no se documenta soporte para GPUs NVIDIA ni para CPU.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/bartowski-SmolLM2-135M-Instruct-loom`).
- Nota de versión: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parámetros de ejecución recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la model card) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-SmolLM2-135M-Instruct-loom` | 135 M | 8.192 tokens | `.loom` sobre hrx-loom (ROCm) | MIT | Paquete draft; gates sin re-medir |
| `bartowski/SmolLM2-135M-Instruct-GGUF` | 135 M | 8.192 tokens (heredado) | GGUF sobre llama.cpp | MIT | Checkpoint de origen, mismo Q4_K_M |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135 M | 8.192 tokens (heredado) | safetensors (transformers) | MIT | Modelo base original |

Los tres comparten pesos y licencia; la diferencia está en el formato de pesos y el runtime de ejecución. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Paquete en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de corrección registrada: todas las puertas de `loom-benchmark` figuran como "not yet re-measured", por lo que no hay garantía documentada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento no medido en Strix Halo: la model card indica explícitamente que los resultados para gfx1151 no se han vuelto a medir.
- Concurrencia de una sola petición: no apto para cargas con múltiples usuarios simultáneos.
- Sin tool calling, razonamiento, visión ni audio: la model card los marca como no aplicables.
- Muestreo no determinado: temperature, top_k y seed no tienen comportamiento documentado.
- Tamaño del modelo: con 135 millones de parámetros, la calidad de generación y el conocimiento factual son limitados; no es adecuado para tareas que requieran razonamiento complejo o conocimiento extenso.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las obligaciones de atribución del modelo base y del checkpoint de bartowski.
- Dependencia de hardware AMD: el paquete está orientado a `amdgpu://` y no documenta rutas de ejecución en otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-SmolLM2-135M-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
