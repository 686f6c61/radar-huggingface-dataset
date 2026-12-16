# loom-draft/ggml-org-Qwen3.6-35B-A3B-loom

## Resumen

Lo que se publica en este repositorio no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `ggml-org/Qwen3.6-35B-A3B-GGUF`, en su variante `Qwen3.6-35B-A3B-Q4_K_M.gguf`. El autor del paquete es `loom-draft`, y el modelo subyacente es Qwen3.6-35B-A3B, un modelo de la familia Qwen con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador.

El proposito del paquete es ejecutar ese GGUF sobre GPUs AMD mediante el runtime Loom (`hrx-loom`), en particular en hardware Strix Halo, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Es relevante porque demuestra una alternativa de inferencia a llama.cpp en aceleradores AMD, con mediciones comparativas publicadas por el propio autor.

El repositorio tiene un tamano de 0,0 GB, 52 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia MIT. El paquete esta marcado como runtime en borrador: segun la model card, las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base Qwen3.6-35B-A3B; el paquete es un runtime Loom sobre GGUF |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp se ejecuto con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `model.json` |
| Pipeline declarado | image-text-to-text (heredado del modelo base; Loom no soporta entrada de imagen) |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Estilo OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (runtime Loom / ROCm) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos. El paquete no modifica los pesos: toma el GGUF `Q4_K_M` de `ggml-org/Qwen3.6-35B-A3B-GGUF` y lo traduce a programas `.loom` mediante `loom-port` (commit `bbb57cca9b`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime. Segun la model card, la generacion se hizo con la herramienta sola, sin LLM en el bucle.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base en la informacion proporcionada. Lo relevante a nivel de runtime es la ejecucion sobre AMD con espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida de hasta 4.096 tokens por peticion.
- Soporte de tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades multilingues: no disponible.
- Entrada de imagen: no soportada por Loom (el modelo base si la tiene, segun la model card).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo: estado "no determinado".

## Casos de uso

- Servicio de chat local sobre GPU AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para asistentes conversacionales en equipos Strix Halo sin depender de CUDA.
- Procesamiento de documentos largos: con 40.960 tokens por peticion y un prefill medido de hasta 1.709 tok/s en documentos de 8k, es viable resumir o extraer informacion de contratos, informes o articulos extensos.
- Evaluacion de runtimes alternativos: util para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, tal como hace la model card.
- Prototipado de aplicaciones compatibles con OpenAI: al respetar el esquema `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local cambiando solo la URL base.
- Inferencia en un unico flujo con cuantizacion Q4_K_M: para escenarios de un solo usuario donde el throughput de decodificacion (57,1 tok/s en prompt corto, 43,7 tok/s a 32k de contexto) es suficiente.
- Despliegue en entornos con restricciones de licencia permisivas: la licencia MIT del paquete facilita su integracion en productos propios, siempre que se respete la licencia del modelo base.
- Banco de pruebas de kernels y correctitud: el paquete define puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) utiles para verificar la fidelidad del runtime frente a llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D04, limite de 85 W), comparado con llama.cpp ROCm `llamacpp-rocm/b1409` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 57,1 | -1 % |
| Decode tok/s, contexto 2k | 55,7 | -2 % |
| Decode tok/s, contexto 32k | 43,7 | -11 % |
| Prefill tok/s, documento 1k | 1.452,7 | +6 % |
| Prefill tok/s, documento 2k | 1.679,3 | +19 % |
| Prefill tok/s, documento 8k | 1.709,2 | +17 % |
| Prefill tok/s, documento 16k | 1.464,4 | +10 % |
| Prefill tok/s, documento 32k | 1.181,4 | +2 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no disponible |

Metodologia: valores medianos de 3 sesiones (mediana de 4 muestras para decode_2k y una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-15. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso ronda los 20 GB, mas cache KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo, con runtime Loom sobre ROCm.
- Compatibilidad con GPU de consumo: el paquete esta dirigido a APUs Strix Halo; no se documenta soporte en RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `bbb57cca9b` de loom-port) y Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3.6-35B-A3B-loom`). No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput estimado: 57,1 tok/s de decodificacion en prompt corto, 43,7 tok/s a 32k de contexto; prefill entre 1.181 y 1.709 tok/s segun el tamano del documento.
- Latencia: no disponible; solo se publican tasas de tokens por segundo.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (Loom, este paquete) | 35B totales / 3B activos | 40.960 tokens | 57,1 tok/s decode corto; 1.709 tok/s prefill 8k en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| Qwen3.6-35B-A3B (llama.cpp ROCm) | 35B totales / 3B activos | 65.536 tokens configurados | Referencia de la comparativa: +1 % a +11 % en decode, -2 % a -19 % en prefill | MIT | GGUF en `ggml-org/Qwen3.6-35B-A3B-GGUF` |
| Otros modelos de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente a llama.cpp ROCm con el mismo checkpoint; no se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `bbb57cca9b` de loom-port.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no hay validacion publicada frente a la referencia de llama.cpp.
- Sin soporte de imagen en Loom, aunque el modelo base si la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Contexto efectivo de 40.960 tokens en Loom, inferior a los 65.536 configurados en la comparativa con llama.cpp.
- Rendimiento de decodificacion inferior a llama.cpp en contextos largos (-11 % a 32k).
- Tool calling, razonamiento y muestreo sin determinar; no se recomienda asumir estas capacidades en produccion sin verificarlas.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; son inherentes al modelo base.
- Licencia MIT del paquete, pero conviene verificar la licencia del modelo base Qwen3.6-35B-A3B antes de uso comercial.
- Hardware restringido a AMD Strix Halo con ROCm; no hay soporte documentado para CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49629561075
