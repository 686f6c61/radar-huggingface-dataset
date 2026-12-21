# loom-draft/ggml-org-GLM-OCR-loom

## Resumen

`loom-draft/ggml-org-GLM-OCR-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/GLM-OCR-GGUF`, en su variante cuantizada `GLM-OCR-Q8_0.gguf`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un modelo OCR existente (GLM-OCR, de zai-org) al runtime Loom de AMD, orientado a GPUs ROCm como Strix Halo.

El paquete se genero con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) y esta marcado explicitamente como "draft runtime": requiere una revision concreta de `hrx-loom`/`loom-serve` construida desde el mismo commit de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. Su relevancia es acotada pero tecnica: demuestra la viabilidad de servir modelos OCR en GPUs AMD de consumo con un runtime alternativo a llama.cpp, con mediciones de rendimiento publicadas frente a llama.cpp ROCm.

El modelo subyacente es un modelo OCR (reconocimiento optico de caracteres) de la familia GLM, distribuido en GGUF con cuantizacion Q8_0. La informacion disponible no detalla arquitectura, numero de parametros ni datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente GLM-OCR; el paquete es un port a runtime Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q8_0 (checkpoint `GLM-OCR-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo GLM-OCR original (tipo de transformer, numero de capas, dimensiones, mecanismos de atencion) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el envoltorio de despliegue: `loom-port` traduce el GGUF a programas `.loom` ejecutables por `loom-serve` sobre ROCm, con un preset de memoria (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`).

El paquete no incluye cabeza MTP ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable. El autor advierte que el runtime es un borrador y que la correctitud del port no esta verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en la model card.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos, segun el modelo subyacente GLM-OCR.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos.
- Salida maxima de 4.096 tokens (limite del preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable en este paquete.
- Modo razonamiento / thinking: no aplicable.
- Entrada de imagen: no soportada por Loom en este port, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.

## Casos de uso

- Digitalizacion de documentos en GPU AMD: servir GLM-OCR con `loom-serve` sobre Strix Halo permite procesar documentos de hasta 40k tokens de contexto sin depender de CUDA, con prefill medido de 9.622 tok/s en documentos de 1k tokens.
- Procesamiento por lotes de facturas y formularios: el prefill de 6.608 tok/s en documentos de 8k tokens y 4.141 tok/s en 32k hace viable el analisis secuencial de documentos extensos en un unico equipo.
- Evaluacion de runtimes alternativos: util para equipos que comparan Loom frente a llama.cpp ROCm en la misma GPU y el mismo GGUF, con datos reproducibles del run de DevLab Dispatch.
- Prototipado en Lemonade: el paquete se puede descargar con `lemonade pull loom-draft/ggml-org-GLM-OCR-loom`, aunque requiere el `loom-serve` del commit indicado para ejecutarse.
- Investigacion sobre portabilidad de modelos: sirve como ejemplo de pipeline `loom-port` sin LLM en el bucle para llevar checkpoints GGUF a un runtime ROCm propietario.
- Integracion via API HTTP: el endpoint compatible con OpenAI permite conectar el OCR a pipelines existentes con una simple peticion `curl` o un cliente OpenAI estandar.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo (limite de 85 W), comparadas con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts (mediana de 6 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 249,5 | +1 % |
| Decode tok/s, contexto 2k | 213,1 | +3 % |
| Decode tok/s, contexto 32k | 62,9 | no disponible |
| Prefill tok/s, documento 1k | 9.622,0 | -28 % |
| Prefill tok/s, documento 2k | 8.514,5 | -34 % |
| Prefill tok/s, documento 8k | 6.608,5 | -29 % |
| Prefill tok/s, documento 16k | 6.022,2 | -1 % |
| Prefill tok/s, documento 32k | 4.141,1 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Un margen dentro de +-3 % se considera empate segun la metodologia del autor. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque el modelo es de OCR y la model card no los incluye.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (ROCm), medido en runners DevLab Dispatch con limite de 85 W.
- VRAM estimada: no disponible (no se indica el tamano del checkpoint Q8_0).
- GPU recomendadas: no disponible; el paquete esta orientado a AMD con ROCm, no a NVIDIA.
- Compatibilidad con GPU de consumo: si, en Strix Halo (APU con memoria unificada); no hay datos para otras GPU.
- Despliegue: `loom-serve` (requiere build desde el commit `85a695125d` de `loom-port`), `loom-fetch` para descarga, y Lemonade para `pull`. No compatible con vLLM, llama.cpp ni Ollama para este paquete concreto.
- Latencia y throughput: ver tabla de benchmarks; decode de 249,5 tok/s en prompt corto y prefill de 9.622 tok/s en documentos de 1k tokens.
- Opciones de memoria: `--pool_backing=fixed` reserva el pool de memoria del preset por adelantado; `completion_spin_ns=4294967295` activa espera activa en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-OCR via Loom (este paquete) | no disponible | 40.960 tokens | Ver tabla de benchmarks (Strix Halo) | MIT | Hugging Face, runtime draft |
| GLM-OCR via llama.cpp ROCm | no disponible | 65.536 tokens (`-c 65536`) | Referencia de comparacion; mejor prefill en 1k-8k, peor en 32k | MIT | llama.cpp `b1412` |
| GLM-OCR original (zai-org/GLM-OCR) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente a llama.cpp ROCm sobre el mismo GGUF: Loom empata o gana en decode (+1 % a +3 %) y en prefill de 32k (+6 %), pero pierde entre un 28 % y un 34 % en prefill de documentos de 1k a 8k tokens.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en la model card; no hay garantia de que la salida coincida token a token con llama.cpp.
- Sin soporte de imagen en Loom: aunque el modelo original GLM-OCR acepta imagenes, este port no las soporta, lo que limita su uso real como OCR a traves de este paquete.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Sin tool calling, sin modo thinking y sin decodificacion especulativa.
- Licencia MIT del paquete, pero no se detallan restricciones del modelo base mas alla de la licencia MIT declarada; conviene verificar la licencia del checkpoint `ggml-org/GLM-OCR-GGUF`.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue del OCR.
- Rendimiento medido solo en Strix Halo a 85 W; no hay datos para otras GPU ni para NVIDIA.
- El paquete tiene 53 descargas y 0 likes: adopcion minima, sin comunidad que valide su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-GLM-OCR-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/GLM-OCR-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50556089476
- `info.json` con datos brutos de throughput: incluido en el repositorio del paquete
