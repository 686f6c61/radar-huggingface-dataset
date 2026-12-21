# loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom

## Resumen

`loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` es un paquete de ejecución para AMD Loom (formato `.loom` más una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` (concretamente el fichero `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Q8_0.gguf`). No es un modelo nuevo ni un ajuste fino: es una portabilidad del modelo base de NVIDIA (familia Nemotron 3.5 Lightning, 30B de parámetros totales con 3B activos, según el nombre) a un runtime alternativo para GPUs AMD.

El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (commit `85a695125d`), compilada contra ROCm/hrx-system `cffb8e5e85` con backports del propio runtime. Está pensado para hardware AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) y expone una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada: es un artefacto de borrador (draft runtime) orientado a validar la ejecución de un GGUF grande en GPUs AMD mediante Loom, no un checkpoint para uso general en producción.

La información disponible es escasa: el repositorio ocupa 0.0 GB, no declara pipeline, no declara idiomas y la model card no documenta arquitectura, datos de entrenamiento ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia NVIDIA Nemotron 3.5 Lightning; no se detalla en la información proporcionada) |
| Parametros totales | 30B (según el nombre del checkpoint: `30B-A3B`) |
| Parametros activos | 3B (según el nombre del checkpoint: `30B-A3B`, indicativo de arquitectura MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el paquete Loom) |
| Tipos de cuantizacion | Q8_0 en el GGUF de origen; el paquete Loom se publica como pesos `weights.loom` derivados de ese Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y formato Loom (`.loom` / `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | `ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 50 / 0 |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura del modelo base más allá de lo que sugiere su nombre (`30B-A3B`, esto es, 30.000 millones de parámetros totales y 3.000 millones activos, patrón típico de un transformer con mezcla de expertos). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineamiento. Todo ello corresponde al modelo original de NVIDIA, cuya model card no está incluida en la información disponible.

Lo que sí se detalla es la capa de portabilidad: el paquete contiene programas `.loom` generados automáticamente por `loom-port` a partir del GGUF Q8_0, junto con `tokenizer.json`, `llm_config.json`, `model.json` (tarjeta con ficheros fuente fijados por sha256) e `info.json` (mediciones y evidencia de gates). El runtime empleado es una revisión en borrador de hrx-loom: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. La model card menciona además opciones de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; el paquete incluye un gate `agent_think_off` para probar el bucle de tool calling con thinking desactivado, pero sin medición registrada.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Multilingüismo: no disponible (no se declaran idiomas).
- Concurrencia: 1 petición simultánea.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; existe un gate `sampling` sin medición registrada.

## Casos de uso

- Evaluación de la pila Loom sobre AMD Strix Halo: el paquete sirve para medir si los programas `.loom` generados reproducen la salida de llama.cpp sobre el mismo GGUF Q8_0, usando los gates `golden`, `compare` y `kl`. Es el caso de uso principal del artefacto.
- Pruebas de integración de API compatible con OpenAI: permite levantar un endpoint local en `127.0.0.1:8080` y validar clientes que esperan el esquema `/v1/chat/completions` antes de migrar a un backend definitivo.
- Experimentos de portabilidad de checkpoints GGUF a GPUs AMD: con `loom-port` y `loom-fetch` se puede reproducir el flujo completo (descarga con verificación sha256, generación de programas, servicio) para otros GGUF de la misma familia.
- Prototipado de asistentes conversacionales con contexto largo en local: el límite de 40.960 tokens por petición permite probar conversaciones multi-turno y documentos extensos en un equipo con GPU AMD, aunque con una sola petición concurrente.
- Validación de cuantización Q8_0 en hardware consumer: al partir del GGUF Q8_0 de ggml-org, el paquete permite comparar fidelidad numérica frente a la ejecución de referencia en llama.cpp mediante el gate `kl` (distancia de las probabilidades next-word frente a una ejecución f32 del mismo GGUF).
- Banco de pruebas de corrección de kernels: los gates `kernel_tests`, `consistency`, `logits` y `decision` están diseñados para verificar kernels generados frente a implementaciones de referencia; el paquete actúa como caso de prueba con un modelo de 30B.
- Reproducción de entornos de desarrollo con Lemonade: la model card documenta `lemonade pull loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom`, útil para preparar entornos de demostración una vez que la versión publicada de hrx-loom incluya la revisión necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, un checkpoint de 30B en Q8_0 ronda los 30 GB de pesos; el paquete Loom deriva de ese Q8_0 y reserva el pool de memoria de forma fija con `--pool_backing=fixed`.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está generado para el runtime Loom sobre AMD (`--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Flujo de descarga: `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom:chat --output=NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.
- Latencia y throughput: no disponibles; no hay mediciones registradas en la información proporcionada.
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` | 30B totales / 3B activos (según nombre) | 40.960 tokens por petición | MIT | Loom (`.loom`, `weights.loom`) | Paquete de borrador para AMD Loom; gates sin medir |
| `ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` | 30B totales / 3B activos (según nombre) | no disponible | no disponible | GGUF (incluye Q8_0) | Checkpoint de origen sin modificar; ejecutable con llama.cpp |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (modelo original) | 30B totales / 3B activos (según nombre) | no disponible | no disponible | no disponible | Modelo base de NVIDIA; datos de arquitectura y entrenamiento no incluidos en la información disponible |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto en estado de borrador: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ningún gate de corrección tiene medición registrada para Strix Halo: no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, modo thinking y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens, lo que restringe su uso como servicio multiusuario.
- No hay datos de sesgos, tasas de alucinación ni cobertura lingüística en la información disponible.
- La licencia declarada del paquete es MIT, pero la licencia del modelo base de NVIDIA no aparece en la información proporcionada; conviene verificarla antes de cualquier uso comercial.
- El tamaño del repositorio figura como 0.0 GB en los metadatos de Hugging Face, lo que no refleja el volumen real de los pesos; no se debe interpretar como un modelo pequeño.
- El paquete está orientado exclusivamente a AMD (`amdgpu://`) y no se documenta soporte para otras plataformas.
- La fecha de creación del repositorio (2026-12-17) y el número de descargas (50) indican un artefacto reciente y con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
