# loom-draft/unsloth-Qwen3.5-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-27B-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-27B-UD-Q4_K_XL.gguf` de Unsloth, derivado a su vez del modelo Qwen3.5-27B. No es un modelo nuevo ni un fine-tune: es una conversión de formato generada con la herramienta `loom-port` (sin LLM en el bucle) que produce programas `.loom` y una tarjeta `model.json` para ejecutar el modelo en GPUs AMD, en concreto en Strix Halo.

El interes del paquete es de infraestructura, no de capacidades: permite servir Qwen3.5-27B en cuantización UD-Q4_K_XL sobre hardware AMD con una API compatible con OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm en el mismo equipo. El autor lo etiqueta explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

El repo tiene un tamano de 0.0 GB, 51 descargas y 0 likes, creado el 15 de diciembre de 2026 y actualizado el 18 de diciembre de 2026. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-27B; el paquete solo distribuye artefactos de runtime) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: toma el GGUF `Qwen3.5-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-27B-GGUF` y lo traduce a programas `.loom` mediante `loom-port` en el commit `c78994a957`, construido contra ROCm/hrx-system `4804a0259e` con backports de runtime propios. La arquitectura subyacente es la del modelo Qwen3.5-27B original, pero la model card no documenta detalles de arquitectura, datos de entrenamiento, tokens vistos ni si hubo RLHF o DPO; toda esa informacion queda en la ficha del modelo base.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom ejecuta kernels generados para AMD y expone dos opciones de despliegue documentadas, `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto por chat completions con API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion en el preset servido.
- Salida limitada a 4.096 tokens por defecto.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable: no aplicable en Loom.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene (el pipeline declarado en Hugging Face es `image-text-to-text`).
- Entrada y salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Servir Qwen3.5-27B en GPUs AMD Strix Halo: el paquete existe precisamente para ejecutar el GGUF UD-Q4_K_XL en este hardware con `loom-serve` o Lemonade, sin pasar por llama.cpp.
- Evaluacion comparativa de runtimes: las mediciones publicadas (decode y prefill frente a llama.cpp ROCm b1411 en el mismo runner) sirven para decidir que motor usar en un equipo concreto; Loom gana en prefill (+17 % en documento de 1k, +6 % en 16k) y pierde en decode (-19 % a -22 %).
- Documentos largos con procesamiento previo intensivo: con 40.960 tokens de contexto y un prefill de 311,7 tok/s a 32k, el paquete es adecuado para tareas donde se ingiere un documento grande y se genera una respuesta corta.
- Prototipado de endpoints compatibles con OpenAI en entornos AMD: el servidor expone `/v1/chat/completions`, de modo que clientes existentes pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.5-27B-loom` descarga el paquete, aunque la model card advierte de que la version publicada de Lemonade todavia no puede servirlo.
- Reproduccion de benchmarks de inferencia: el paquete incluye `info.json` con throughput bruto y fuentes de medicion, util para replicar las cifras en otro runner DevLab Dispatch.
- Despliegue de un solo flujo con memoria fija: `--pool_backing=fixed` reserva el pool por adelantado, lo que resulta practico en equipos donde se quiere evitar crecimiento elastico de memoria durante la ejecucion.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D05, limite de 85 W), frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Loom servido con espera activa; mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 10,1 | -19 % |
| Decode tok/s, contexto 2k | 9,9 | -20 % |
| Decode tok/s, contexto 32k | 8,5 | -22 % |
| Prefill tok/s, documento 1k | 391,9 | +17 % |
| Prefill tok/s, documento 2k | 399,6 | +16 % |
| Prefill tok/s, documento 8k | 383,4 | +10 % |
| Prefill tok/s, documento 16k | 358,2 | +6 % |
| Prefill tok/s, documento 32k | 311,7 | +0 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Argumentos de llama.cpp ROCm usados: `-ngl 99 -cram 0 -c 65536 -np 1`. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. Roofline no calculado. Medicion del 18 de diciembre de 2026, hrx-loom `loom-serve` desde loom-port `c78994a957` (hrx-system `4804a02`), fuente: DevLab Dispatch run 50335052468.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un 27B en UD-Q4_K_XL, cuantizacion de 4 bits, y la medicion se hizo en un AMD Strix Halo con limite de 85 W.
- GPU recomendadas: AMD Strix Halo (unica plataforma medida y soportada por el runtime Loom documentado).
- Compatibilidad con GPU consumer: no disponible; Loom apunta a AMD via ROCm/hrx-system, no hay datos de NVIDIA ni de GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, pero requiere compilar desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-27B-loom`, no operativo con la version publicada) y descarga de artefactos con `loom-fetch`.
- Latencia y throughput: decode de 10,1 tok/s en prompt corto y 8,5 tok/s a 32k de contexto; prefill de 391,9 tok/s en documento de 1k y 311,7 tok/s en 32k.
- Concurrencia: 1 peticion concurrente en el preset; la fila de 4 streams no se midio.
- Estado de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; la descripcion de `kl` queda cortada en el texto disponible.

## Comparativa con modelos similares

| Aspecto | loom-draft/unsloth-Qwen3.5-27B-loom | unsloth/Qwen3.5-27B-GGUF | llama.cpp ROCm b1411 (motor) |
|---|---|---|---|
| Tipo | Paquete de runtime `.loom` | Checkpoint GGUF | Motor de inferencia |
| Parametros | 27B | 27B | no aplica |
| Cuantizacion | UD-Q4_K_XL | UD-Q4_K_XL y otras | depende del GGUF |
| Contexto servido | 40.960 tokens | no disponible | 65.536 con `-c 65536` |
| Decode (prompt corto) | 10,1 tok/s | no disponible | ~12,5 tok/s (inferido del margen -19 %) |
| Prefill (1k) | 391,9 tok/s | no disponible | ~335 tok/s (inferido del margen +17 %) |
| Licencia | MIT | no disponible en la informacion | no disponible en la informacion |
| Plataforma | AMD Strix Halo via Loom | generico | ROCm y Vulkan |

No hay datos publicados de calidad (benchmarks de tarea) para ninguno de los tres en la informacion disponible, por lo que la comparativa se limita a formato, contexto y rendimiento medido.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `c78994a957`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Es obligatorio compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento inferior en decode: entre un 19 % y un 22 % por debajo del mejor llama.cpp en las tres filas medidas; solo el prefill es competitivo.
- Sin decodificacion especulativa: el GGUF no trae cabeza MTP y no existe drafter para este modelo exacto.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la tiene y el pipeline declarado en Hugging Face es `image-text-to-text`.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Tool calling, modo thinking y muestreo figuran como "not determined": no se puede asumir su funcionamiento en produccion.
- Hardware restringido: solo hay mediciones y soporte documentado en AMD Strix Halo; no hay datos de otras GPUs.
- Repo de 0.0 GB y 51 descargas: el paquete es muy reciente (creado el 15 de diciembre de 2026) y no tiene validacion de la comunidad.
- Sesgos y alucinaciones del modelo subyacente: no documentados en la informacion disponible; deben consultarse en la ficha de Qwen3.5-27B.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no aparece en la informacion disponible; conviene verificarla antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-27B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50335052468): https://github.com/loom-fun/loom-port/actions/runs/50335052468
- Fichero `info.json` del paquete: https://huggingface.co/loom-draft/unsloth-Qwen3.5-27B-loom/blob/main/info.json

Nota: los resultados de busqueda web devueltos corresponden a Loom (loom.com), la herramienta de grabacion de video, y a la marca de ropa Loom (loom.fr); no guardan relacion con este paquete de runtime y no se han incluido como fuentes.
