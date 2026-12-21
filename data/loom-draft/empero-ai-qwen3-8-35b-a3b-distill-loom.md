# loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente por la herramienta `loom-port` a partir del checkpoint GGUF `Qwen3.8-35B-A3B-Q4_K_M.gguf` del repositorio `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF`. No es un modelo entrenado de nuevo: los pesos son los del GGUF original, sin modificar, y lo que aporta este repositorio es la compilación de kernels y el runtime necesarios para ejecutarlo sobre GPUs AMD mediante el stack `hrx-system` / `hrx-loom`.

El interés del paquete es de infraestructura más que de modelado: permite servir un modelo de la familia Qwen3.8 de 35.000 millones de parámetros totales con 3.000 millones activos (arquitectura MoE, según la nomenclatura A3B) en hardware AMD Strix Halo, con un rendimiento declarado entre un 6 % y un 21 % superior a llama.cpp ROCm en las métricas medidas. El repositorio ocupa 0,1 GB, lo que confirma que contiene el artefacto de despliegue y no los pesos completos.

Es relevante ahora porque Loom es un formato emergente para ejecución local en GPUs AMD y este paquete documenta un caso real de portado con benchmarks reproducibles, aunque con la advertencia explícita de que el runtime es un borrador y no funciona con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` |
| Modelo base | `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF` |
| Tamaño del repositorio | 0,1 GB |
| Descargas / likes | 127 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base `Qwen3.8-35B-A3B-Distill`, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B. La información disponible no detalla el número de expertos, el ratio de activación, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO. Tampoco se documenta qué destilación concreta se aplicó en el sufijo "Distill" del nombre.

Lo específico de este repositorio es el proceso de portado: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin ningún LLM en el bucle, compilando kernels contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports propios del runtime. El paquete incluye un preset de ejecución con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto y razonamiento conversacional a través de una API OpenAI-compatible (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida limitada a 4.096 tokens por defecto.
- Ejecución en GPU AMD mediante el stack `hrx-loom` / `hrx-system` (Strix Halo).
- Soporte de tool calling: no determinado en la model card.
- Modo de razonamiento / thinking: no determinado en la model card.
- Esfuerzo de razonamiento configurable: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete está pensado para servir el modelo en un equipo con esa APU mediante `loom-serve`, con un endpoint OpenAI-compatible al que apuntar clientes existentes sin cambios de código.
- Sustitución de llama.cpp ROCm en pipelines existentes: al exponer la misma API, se puede cambiar el backend manteniendo el GGUF Q4_K_M y obtener las mejoras de throughput declaradas (hasta +21 % en prefill de 2k tokens).
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 1.231 tok/s a 32k, es adecuado para resumir o analizar contratos, informes o expedientes que no caben en modelos de contexto corto.
- Evaluación comparativa de runtimes: el repositorio incluye metodología detallada (mediana de 3 sesiones, mismo runner y prompts) y enlaces a la ejecución de CI, lo que lo convierte en un caso de referencia para reproducir benchmarks de inferencia en AMD.
- Prototipado de agentes de un solo hilo: con 1 petición concurrente y 4.096 tokens de salida, encaja en flujos secuenciales de tipo pregunta-respuesta con contexto acumulado, no en cargas multi-usuario.
- Investigación sobre formatos de despliegue alternativos: sirve para estudiar cómo `loom-port` traduce un GGUF a kernels compilados y qué garantías de correctitud ofrece frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D01, Linux, límite de potencia de 85 W), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,6 | +7 % |
| Decode tok/s, contexto 2k | 75,2 | +6 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.549,4 | +13 % |
| Prefill tok/s, documento 2k | 1.690,0 | +21 % |
| Prefill tok/s, documento 8k | 1.727,7 | +19 % |
| Prefill tok/s, documento 16k | 1.499,4 | +13 % |
| Prefill tok/s, documento 32k | 1.231,2 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 35B parámetros en Q4_K_M se puede estimar del orden de 20 GB de pesos, más overhead de contexto y pool de memoria fijo (`--pool_backing=fixed` reserva el pool completo por adelantado).
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), a 85 W de límite de potencia en los benchmarks.
- Compatibilidad con GPU de consumo: no disponible; el paquete está compilado para `amdgpu://` vía ROCm/hrx-system, no para CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade (`lemonade pull loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom`), aunque ambas rutas requieren el runtime de borrador descrito en la model card.
- Latencia y throughput: decode de 77,6 tok/s en prompt corto y 75,2 tok/s tras 2k de contexto; prefill entre 1.231 y 1.728 tok/s según longitud del documento.
- Nota de compilación: hasta que una release de `hrx-loom` incluya el commit `85a695125d`, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom` | 35B totales / 3B activos | 40.960 | MIT | Paquete Loom para AMD | Runtime en borrador, 1 petición concurrente |
| `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF` | 35B / 3B | no disponible | MIT | GGUF estándar | Mismo modelo sin empaquetar; ejecutable con llama.cpp |
| llama.cpp ROCm `b1412` (runtime, no modelo) | n/a | configurable (`-c 65536`) | MIT | Ampliamente disponible | Referencia de comparación en los benchmarks; Loom le supera entre 6 % y 21 % |

No se dispone de datos para comparar con otros modelos MoE de tamaño similar (por ejemplo, alternativas de la familia Qwen3 o Mixtral) porque la información proporcionada no incluye resultados de calidad ni especificaciones de esos modelos.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port 85a695125d` contra `ROCm/hrx-system cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de correctitud: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia", por lo que no hay garantía publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición: no apto para cargas multi-usuario sin desplegar varias instancias.
- Salida máxima de 4.096 tokens por defecto: puede requerir ajuste del preset para tareas de generación larga.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tiene.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir su funcionamiento en producción.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, lo que limita el techo de latencia en decode.
- Licencia MIT en el paquete, pero conviene verificar las condiciones del modelo base `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF` antes de uso comercial.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo destilado de 3B parámetros activos, la fiabilidad en tareas de razonamiento complejo no está verificada.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano.
- Benchmarks medidos en un único tipo de hardware (Strix Halo a 85 W) y con runners que varían entre sesiones; los márgenes dentro de ±3 % se consideran empate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom
- Modelo base (GGUF): https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF
- Loom, sistema de runtime: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de CI con los benchmarks: https://github.com/loom-fun/loom-port/actions/runs/50551903039
