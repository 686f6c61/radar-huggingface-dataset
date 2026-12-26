# loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom

## Resumen
Paquete de ejecución Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen3-VL-2B-Instruct-Q8_0.gguf`, publicado por el autor `loom-draft` bajo licencia MIT. No es un modelo entrenado desde cero: es una conversión del checkpoint base `ggml-org/Qwen3-VL-2B-Instruct-GGUF` a un formato compilado para el runtime Loom de ROCm (`hrx-system`), orientado a GPUs AMD y, según los benchmarks incluidos, optimizado para Strix Halo.

El modelo subyacente es Qwen3-VL-2B-Instruct, un modelo multimodal de 2B parámetros con cuantización Q8_0. La relevancia de esta publicación radica en que ofrece una ruta de despliegue alternativa a llama.cpp con cifras de rendimiento comparadas: 100,7 tok/s de decodificación en contexto corto (+2 % frente al mejor llama.cpp ROCm/Vulkan) y 2477,8 tok/s de prefill con 32k tokens (+13 %). Advertencia importante: es un runtime en borrador que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | 2B (segun el nombre del checkpoint base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete Loom) |
| Tipos de cuantizacion | Q8_0 (unico proporcionado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0) convertido a programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base Qwen3-VL-2B-Instruct ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El paquete Loom tampoco documenta detalles del grafo computacional ni de los kernels generados; solo indica que los programas `.loom` se generaron con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), sin LLM en el bucle de generacion.

La innovacion tecnica destacable de este artefacto es el propio runtime: servidor Loom con espera activa de completados GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete declara no soportar decodificacion especulativa (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto) y no aplica modo razonamiento ni imagen de entrada (aunque el modelo upstream si la soporta, Loom no).

## Capacidades
- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por defecto.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: no determinado en la informacion proporcionada.
- Modo razonamiento / thinking: no aplicable segun la tabla de features.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Inferencia local en GPUs AMD Strix Halo: el paquete esta compilado y medido para estas APUs; permite servir el modelo a traves de `loom-serve` sin depender de llama.cpp.
- Sustitucion de llama.cpp en pipelines existentes compatibles con API OpenAI: el endpoint `/v1/chat/completions` acepta el mismo esquema de mensajes, lo que facilita migrar clientes sin reescritura.
- Procesamiento de documentos largos de hasta 40k tokens: el prefill sostenido (3183,7 tok/s a 16k y 2477,8 tok/s a 32k) hace viable resumir o consultar documentos extensos en local.
- Despliegue experimental via Lemonade: `lemonade pull` simplifica la descarga, aunque con la advertencia de que Lemonade 0.3.0 no puede servirlo todavia.
- Investigacion de compiladores de modelos: util para evaluar el generador `loom-port` y los kernels autogenerados frente a referencias GGUF.
- Pruebas de rendimiento en hardware AMD DevLab: el paquete incluye benchmarks reproducibles (job 51264108299) para validar resultados en runners propios.
- Prototipos de chat con un modelo de 2B en cuantizacion Q8_0 para entornos con memoria limitada.

## Benchmarks y rendimiento

Comparativa Loom frente a llama.cpp ROCm (build `llamacpp-rocm/b1415`, mismo GGUF, mismo runner AMD Strix Halo a 85 W):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 100,7 | +2 % |
| Decode tok/s, contexto 2k | 92,0 | +4 % |
| Decode tok/s, contexto 32k | 34,4 | -10 % |
| Prefill tok/s, documento 1k | 5165,7 | -4 % |
| Prefill tok/s, documento 2k | 5334,6 | -2 % |
| Prefill tok/s, documento 8k | 3903,2 | -6 % |
| Prefill tok/s, documento 16k | 3183,7 | +3 % |
| Prefill tok/s, documento 32k | 2477,8 | +13 % |
| 4 flujos, decode agregado | no medido | no disponible |
| Decodificacion especulativa | n/a | n/a |

Notas metodologicas: medianas de 6 sesiones; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen dentro de +-3 % considerado empate. El paquete declara correctitud no verificada: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la informacion disponible.

## Requisitos de hardware
- No se publica VRAM estimada en el paquete. Por tamano (2B en Q8_0) es plausible que quepa en GPU de consumo, pero el dato no esta disponible en la informacion proporcionada.
- Hardware medido: AMD Strix Halo (runners AMD DevLab Dispatch, 85 W). No hay datos de comparacion en A100, H100 ni RTX 4090.
- Despliegue: `loom-serve` (requiere build desde el commit `85a695125d` de loom-port) o Lemonade (v0.3.0 no lo sirve todavia).
- No se indican opciones de despliegue via vLLM, llama.cpp, Ollama ni TGI para este paquete (el paquete es específico de Loom).
- Latencia y throughput: solo las cifras de la tabla anterior en Strix Halo.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom + Qwen3-VL-2B Q8_0) | ggml-org/Qwen3-VL-2B-Instruct-GGUF | Qwen3-VL-2B-Instruct (formato original) |
|---|---|---|---|
| Parameters | 2B | 2B | 2B |
| Contexto | 40.960 tokens en Loom | no disponible | no disponible |
| Entrada imagen | no soportada en Loom | no disponible | si (segun model card) |
| Licencia | MIT | MIT (heredada) | MIT |
| Runtime | Loom / hrx-loom (AMD) | llama.cpp/ggml | no disponible |

No hay otros paquetes Loom comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias
- Runtime en borrador: hrx-loom 0.3.0 publicado y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde loom-port `85a695125d`.
- Correctitud sin verificar: los tests de kernels, la comparacion golden frente a llama.cpp y la divergencia KL no tienen evidencia publicada.
- Sin soporte de imagen en Loom pese a que el modelo subyacente es multimodal.
- Tool calling y muestreo no determinados.
- Solo 1 petición concurrente; sin decodificacion especulativa.
- Rendimiento inferior a llama.cpp en decode con 32k de contexto (-10 %).
- No hay datos sobre sesgos, alucinacion, idiomas o restricciones comerciales mas alla de la licencia MIT.
- El tag `strix-halo` sugiere soporte especifico; el funcionamiento en otras GPUs AMD no esta documentado.

## Enlaces
- [Hugging Face: loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom](https://huggingface.co/loom-draft/ggml-org-Qwen3-VL-2B-Instruct-loom)
- [Checkpoint base GGUF](https://huggingface.co/ggml-org/Qwen3-VL-2B-Instruct-GGUF)
- [Repositorio ROCm/hrx-system](https://github.com/ROCm/hrx-system)
- [Repositorio loom-port](https://github.com/loom-fun/loom-port)
- [Commit de loom-port usado](https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f)
- [Web del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
- [Documentacion de Lemonade](https://lemonade-server.ai/docs/guide/install/)
- [Run de DevLab Dispatch con los benchmarks](https://github.com/loom-fun/loom-port/actions/runs/51264108299)
