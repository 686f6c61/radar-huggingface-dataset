# loom-draft/google-gemma-4-31B-it-qat-q4_0-loom

## Resumen

`loom-draft/google-gemma-4-31B-it-qat-q4_0-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `google/gemma-4-31B-it-qat-q4_0-gguf` (`gemma-4-31B_q4_0-it.gguf`) sin modificar. Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al ecosistema Loom sobre ROCm/hrx-system.

El objetivo del paquete no es un modelo nuevo, sino un artefacto de ejecución específico para GPUs AMD, en particular los aceleradores Strix Halo (APUs con memoria unificada), de modo que el modelo base Gemma 4 de 31B en cuantización QAT q4_0 pueda servirse con `loom-serve` o con Lemonade a través de una API compatible con OpenAI (`/v1/chat/completions`). El paquete ocupa 0,1 GB en el repositorio, lo que indica que contiene los programas compilados y la tarjeta del modelo, no los pesos completos, que se obtienen con `loom-fetch`.

Es relevante ahora porque documenta un runtime alternativo a llama.cpp para hardware AMD Strix Halo, con medidas de rendimiento publicadas frente a llama.cpp ROCm b1412, aunque el propio autor advierte de que se trata de un runtime en estado de borrador (*draft runtime*) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Gemma 4 31B; la model card no detalla la arquitectura) |
| Parametros totales | 31B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tabla de features del paquete Loom) |
| Tipos de cuantizacion | q4_0 con QAT (quantization-aware training) en el GGUF base; el paquete Loom sirve ese mismo GGUF sin recuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas `.loom` + `model.json` (paquete Loom) |
| Modelo base | google/gemma-4-31B-it-qat-q4_0-gguf |
| Tamaño del repositorio | 0,1 GB |
| Descargas | 180 |
| Likes | 0 |
| Fecha de creación | 2026-12-15 |
| Última actualización | 2026-12-20 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento; solo indica que el paquete Loom se genera a partir del GGUF `google/gemma-4-31B-it-qat-q4_0-gguf` sin modificarlo. Por el nombre se deduce que el checkpoint base emplea cuantización consciente del entrenamiento (QAT) a 4 bits en formato q4_0, lo que habitualmente reduce la pérdida de calidad respecto a una cuantización post-entrenamiento equivalente.

El componente técnico destacable de este repositorio es el propio runtime Loom: `loom-port` (commit `85a695125d`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports propios. El servidor `loom-serve` expone una API compatible con OpenAI y permite ajustes de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (idiomas exactos no disponibles), con formato de chat (`it` en el nombre del checkpoint).
- Servicio mediante API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens configurada en el preset (`max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling / function calling: no determinado según la tabla de features del paquete.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream sí la tiene).
- Entrada o salida de audio: no soportada por Loom (aunque el modelo upstream sí la tiene).
- Muestreo: no determinado.

## Casos de uso

- Servicio local en Strix Halo: desplegar el modelo en una APU AMD con memoria unificada mediante `loom-serve` o Lemonade para tener un asistente de chat privado con contexto de hasta 40.960 tokens, sin depender de GPUs NVIDIA ni de servicios en la nube.
- Procesamiento de documentos largos: los benchmarks publicados muestran prefill de 194,8 tok/s con documentos de 32k tokens, lo que permite resumir o analizar informes extensos en una sola pasada de contexto.
- Evaluación comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner, tal como documenta la model card.
- Integración en pipelines con API OpenAI: cualquier cliente existente que hable `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` para prototipar aplicaciones de chat sin reescribir el código de integración.
- Experimentación con cuantización QAT en 4 bits: validar en producción temprana la calidad de un Gemma 4 de 31B cuantizado con QAT q4_0, comparando salidas frente al modelo en precisión completa.
- Desarrollo de herramientas del ecosistema Loom: el paquete sirve como referencia para quienes generan o depuran paquetes `.loom` con `loom-port`, ya que incluye instrucciones de compilación desde el commit exacto del runtime.
- Investigación sobre inferencia en hardware AMD: medir throughput de decodificación (8,3–10,0 tok/s) y prefill (194,8–332,4 tok/s) en runners DevLab Dispatch para caracterizar APUs Strix Halo a 85 W.

## Benchmarks y rendimiento

La model card publica comparativas de rendimiento del runtime Loom frente a llama.cpp ROCm `b1412` sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W. No incluye benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 10,0 | -14 % |
| Decode tok/s, contexto 2k | 9,6 | -9 % |
| Decode tok/s, contexto 32k | 8,3 | -8 % |
| Prefill tok/s, documento 1k | 328,4 | +7 % |
| Prefill tok/s, documento 2k | 332,4 | +5 % |
| Prefill tok/s, documento 8k | 299,1 | -1 % |
| Prefill tok/s, documento 16k | 253,6 | -5 % |
| Prefill tok/s, documento 32k | 194,8 | -9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología resumida: comparación contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner, job y prompts; Loom servido con espera activa; valores medidos el 2026-12-20 en un runner X2-LA03-S03-D02 con Linux y hrx-loom `loom-serve` del commit `85a695125d` (hrx-system `cffb8e5`); mediana de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. Los datos brutos están en `info.json` del repositorio y la ejecución fuente en DevLab Dispatch run 50561252718.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el nombre del checkpoint (31B en q4_0), el peso ronda los 16–18 GB, aunque la model card no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W de límite de potencia.
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a AMD con ROCm/hrx-system y no se documenta soporte para NVIDIA ni para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/google-gemma-4-31B-it-qat-q4_0-loom`), con la advertencia de que las versiones publicadas aún no pueden servir este paquete.
- Descarga de pesos: `loom-fetch huggingface:loom-draft/google-gemma-4-31B-it-qat-q4_0-loom:chat --output=gemma-4-31B-it-qat-q4_0-unquantized`.
- Latencia y throughput medidos: decode de 8,3 a 10,0 tok/s según longitud de contexto; prefill de 194,8 a 332,4 tok/s según tamaño del documento; 1 petición concurrente.
- Ajustes de ejecución recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/google-gemma-4-31B-it-qat-q4_0-loom | 31B (base) | 40.960 tokens | Loom sobre ROCm/hrx-system | MIT | Paquete Loom en Hugging Face; 180 descargas |
| google/gemma-4-31B-it-qat-q4_0-gguf | 31B | no disponible en esta ficha | llama.cpp, Ollama y otros motores GGUF | no disponible en esta ficha | Checkpoint GGUF en Hugging Face |
| llama.cpp ROCm b1412 con el mismo GGUF | 31B | 65.536 tokens configurados en el benchmark (`-c 65536`) | llama.cpp | no disponible en esta ficha | Servidor ROCm de llama.cpp |

La comparativa relevante es de motor de inferencia, no de modelo: Loom ofrece entre un 5 % y un 7 % más de prefill en documentos de 1k–2k tokens, empata en 8k y pierde entre un 8 % y un 14 % en decodificación y en prefill de contextos largos frente a llama.cpp ROCm. No se dispone de comparativas con otros modelos de 31B en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` contra ROCm/hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía y es necesario compilar `loom-serve` desde ese commit.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servidores con múltiples usuarios.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- La tabla de correctitud del paquete no aporta evidencias: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" (el texto de la model card se corta en la fila `kl`), por lo que la fidelidad numérica de los kernels generados no está verificada públicamente.
- Capacidades del modelo upstream no disponibles en Loom: entrada de imagen y entrada/salida de audio están marcadas como no soportadas por el runtime, aunque el modelo base sí las tiene.
- Tool calling, razonamiento y muestreo figuran como "not determined"; no deben asumirse en producción sin verificación previa.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; son los habituales de un modelo de lenguaje de 31B y deben evaluarse con datos propios.
- Idiomas soportados: no disponibles; el sufijo `it` sugiere ajuste para chat, pero no se documenta la cobertura lingüística.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base Gemma 4 no se detallan en esta ficha; conviene revisar los términos de Google antes de un uso comercial.
- Hardware restringido: las medidas son sobre Strix Halo a 85 W; no hay datos para otras GPUs AMD ni NVIDIA.
- Repositorio de 0,1 GB: no contiene los pesos completos, solo los programas y la tarjeta; el despliegue requiere descargar el GGUF con `loom-fetch`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/google-gemma-4-31B-it-qat-q4_0-loom
- Modelo base GGUF: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-gguf
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50561252718
