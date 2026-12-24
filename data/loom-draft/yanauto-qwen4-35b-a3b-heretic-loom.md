# loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom

## Resumen

El repositorio `loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` no contiene un modelo entrenado desde cero, sino un paquete de despliegue para AMD Loom del checkpoint GGUF `Qwen4-35B-A3B-Heretic-Q4_K_M.gguf`, publicado por `yanauto` como `yanauto/Qwen4-35B-A3B-Heretic`. Incluye programas `.loom` y un `model.json`, generados con la herramienta `loom-port` (commit `85a695125d`) a partir del GGUF sin modificar el modelo.

El interés es fundamentalmente de infraestructura: permite servir el modelo sobre GPUs AMD mediante `loom-serve` y Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), y presenta una comparativa medida frente a llama.cpp ROCm `llamacpp-rocm/b1413` en hardware Strix Halo. Es, por tanto, útil para quienes despliegan modelos GGUF en GPUs AMD y quieren evaluar una alternativa de runtime, no para quien busque una ficha del modelo base en sí.

El modelo subyacente es un Qwen de la serie 4 con arquitectura aparentemente MoE (la nomenclatura `35B-A3B` sugiere 35B parámetros totales y 3B activos), pero no se han proporcionado datos detallados de arquitectura, entrenamiento ni benchmarks en esta información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura `35B-A3B`); no confirmada en la información |
| Parametros totales | 35B (según nomenclatura del nombre del modelo) |
| Parametros activos | 3B (según nomenclatura del nombre del modelo) |
| Longitud de contexto | 40.960 tokens por petición (segmento de contexto de Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en formato Loom: programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El repositorio distribuye un paquete Loom generado con `loom-port` a partir del checkpoint GGUF `Qwen4-35B-A3B-Heretic-Q4_K_M.gguf`, sin modificar el modelo original. Los `.loom` son programas compilados que ejecutan el modelo sobre el runtime `hrx-system` de ROCm, con soporte para `loom-serve` y Lemonade. No se ha publicado información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas específicas.

En el plano del runtime, la ficha del paquete detalla opciones relevantes para el rendimiento como `completion_spin_ns=4294967295` (espera activa de completaciones GPU, a cambio de consumo de CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificación especulativa no está disponible, ya que el GGUF no incluye cabecera MTP ni se ha publicado un drafter para este modelo exacto.

## Capacidades

- Generación de texto y respuesta a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de tool calling: no determinado según la tabla de la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Procesamiento de imágenes: no soportado en Loom, aunque el modelo upstream sí lo tendría.
- Audio: no aplicable.
- Multilingüe: no disponible.
- Concurrencia: 1 petición simultánea en el perfil desplplegado.
- Salida máxima: 4.096 tokens (valor `max_tokens` del preset).
- Decodificación especulativa: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Despliegue en PCs y mini-PCs con AMD Strix Halo: el paquete cocktails Loom está pensado para servir el GGUF en GPUs AMD mediante `loom-serve`, lo que permite ejecutar localmente un modelo de 35B totales / 3B activos en cuantización Q4_K_M con 40.960 tokens de contexto por petición.
- Evaluación de runtimes AMD: la model card incluye una comparativa medida frente a llama.cpp ROCm que proporciona cifras concretas (decode 52,9 tok/s en prompt corto, 51,5 tok/s a 32k) para decidir entre runtimes en producción.
- Sustitución de API OpenAI en aplicaciones existentes: al exponer `/v1/chat/completions`, se puede apuntar un cliente estándar hacia `loom-serve` sin reescribir código, con `max_tokens` limitado a 4.096.
- Prototipado en notebooks con Lemonade: el flujo `lemonade pull loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` facilita la instalación y el arranque sin compilar los `.loom` a mano.
- Experimentos de contexto largo con límite de memoria: la ventana de 40.960 tokens por petición encaja en tareas de resumen o análisis de documentos repartidos en llamadas sucesivas, respetando el perfil de 1 petición concurrente.
- Integración en pipelines de investigación: al estar bajo licencia MIT y distribuirse como repositorio de Hugging Face con `loom-fetch`, se puede automatizar su descarga y despliegue en flujos de reproducción de experimentos.

## Benchmarks y rendimiento

La model card proporciona una comparativa de runtime (Loom vs llamam.cpp ROCm `b1413`) medida en AMD DevLab Dispatch Strix Halo con límite de 85 W:

| Métrica | Loom | Diferencia vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 52,9 | +13 % |
| Decode tok/s, contexto 2k | 51,9 | +13 % |
| Decode tok/s, contexto 32k | 51,5 | +19 % |
| Prefill tok/s, documento 1k | 171,8 | -83 % |
| Prefill tok/s, documento 2k | 170,6 | -84 % |
| Prefill tok/s, documento 8k | 168,7 | -85 % |
| Prefill tok/s, documento 16k | 167,7 | -84 % |
| Prefill tok/s, documento 32k | 166,9 | -84 % |
| 4 streams, decode agregado | no registrado | — |
| Tokens redactados aceptados (especulativa) | no aplicable | no aplicable |

Metodología: misma machine (runner X2-LA03-S01-D08), mismo GGUF y mismos prompts; la mediana de 3 sesiones; sin ajuste fino de hiperparámetros en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. El margen porcentual se calcula frente al mejor backend de llama.cpp (ROCm o Vulkan). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Puertas de correctitud: las pruebas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia (`❌ no evidence`).

## Requisitos de hardware

- GPU: el paquete está orientado a `amdgpu` y, según los tags y la model card, al hardware AMD Strix Halo (APU con memoria unificada).
- VRAM estimada: no disponible. El GGUF en Q4_K_M de un modelo de 35B totales ronda los 20-25 GB de pesos, pero el dato exacto no se ha publicado.
- GPU recomendadas: AMD Strix Halo (perfil de la benchmark a 85 W); no se indica compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: el formato Loom está limitado actualmente a AMD; no aplica a GPUs NVIDIA en este paquete.
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d`), `hrx-loom[hf]==0.3.0`, `loom-fetch` y Lemonade. llama.cpp ROCm (b1413) se usa como referencia en las comparativas.
- Advertencia de runtime: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no sirven estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: 52,9 tok/s decode en prompt corto, 51,9 tok/s a 2k, 51,5 tok/s a 32k, y 166,9-171,8 tok/s de prefill según el tamaño del documento, todo con `completion_spin_ns=4294967295`.
- Concurrencia: 1 petición simultánea en el perfil desplegado; la fila de 4 streams figura sin registrar.
- Memoria: `--pool_backing=fixed` reserva el pool al arranque en lugar de crecer de forma elástica.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` | Paquete Loom sobre Qwen4-35B-A3B-Heretic Q4_K_M | 35B totales / 3B activos | 40.960 tokens por petición | Decode 52,9 tok/s; prefill 171,8 tok/s (Strix Halo, 85 W) | MIT | Repo Hugging Face para Loom/AMD |
| `yanauto/Qwen4-35B-A3B-Heretic` | Modelo GGUF base | 35B / 3B | No disponible | No disponible | MIT | Repo Hugging Face (base) |
| llama.cpp ROCm `b1413` | Runtime de inferencia (no es un modelo) | — | 65.536 con `-c 65536` | Decode ~13-19 % por debajo de Loom en Strix Halo; prefill ~5-6× superior | MIT (proyecto) | Repositorios de llama.cpp |

Las alternativas de "modelo" comparables (otros Qwen de 35B o MoE de 3B activos) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, por lo que la fidelidad numérica de la ejecución Loom frente a la matemática exacta del GGUF no está verificada.
- El paquete depende de una revisión concreta de `loom-port`/`hrx-system` aún no publicada en `hrx-loom 0.3.0`; las versiones oficiales y Lemonade no pueden servir estos `.loom` sin compilar `loom-serve`.
- Compatibilidad de hardware restringida a `amdgpu` (y orientada a Strix Halo según la model card); no hay soporte documentado para GPU NVIDIA.
- El prefill es sensiblemente más lento que en llama.cpp (margen de -83 % a -85 %), lo que penaliza cargas con documentos largos.
- Sin soporte de procesamiento de imágenes en Loom, aunque el modelo upstream sí lo tendría; la capacidad multimodal no está disponible en este paquete.
- Concurrencia limitada a 1 petición; salida máxima de 4.096 tokens por defecto.
- Decodificación especulativa no disponible (sin cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Tool calling, razonamiento y muestreo no están determinados en la model card.
- Idiomas soportados y contexto nativo del modelo base no disponibles.
- Licencia MIT del paquete, pero las condiciones del modelo base `yanauto/Qwen4-35B-A3B-Heretic` deben verificarse por separado en su repositorio.
- La búsqueda web aportó resultados sobre "Loom" en sentido comercial (herramienta de grabación de vídeo, marca de ropa) que no guardan relación con el proyecto de runtime de ROCm; no se han usado como fuentes técnicas.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta de generación loom-port: https://github.com/loom-fun/loom-port
- Commit de referencia de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Portal del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de benchmark: https://github.com/loom-fun/loom-port/actions/runs/50684767866
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Archivo `info.json` con throughput bruto y techos roofline (referenciado en la model card; no se ha podido consultar su contenido en la información proporcionada).
