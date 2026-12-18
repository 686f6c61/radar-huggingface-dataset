# loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF`, en su variante `Q4_K_M`. No se trata de un modelo nuevo ni de un fine-tune: el modelo base es un Qwen3.8 de 35B parametros totales con arquitectura MoE de 3B parametros activos (A3B), destilado por `empero-ai`, y este repositorio solo aporta los artefactos compilados para ejecutarlo sobre la pila Loom de ROCm/hrx-system en GPU AMD Strix Halo.

Su relevancia es de infraestructura, no de modelado: demuestra una ruta de despliegue alternativa a llama.cpp para hardware AMD con memoria unificada, con mediciones publicadas de throughput frente a llama.cpp ROCm `b1410` en runners AMD DevLab Dispatch a 85 W. El repositorio ocupa 0,1 GB, declara licencia MIT y esta marcado explicitamente como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.8-35B-A3B); el paquete Loom contiene kernels compilados, no pesos nuevos |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (MoE, heredados del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.8-35B-A3B-Q4_K_M.gguf`) envuelto en paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.8-35B-A3B, es decir, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, en la linea de la familia Qwen3. El checkpoint empaquetado es una destilacion de `empero-ai` en cuantizacion Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento: esos datos no aparecen en la informacion proporcionada.

El valor tecnico anadido de este repositorio es el propio runtime. `loom-port` (commit `c78994a957`) genera los programas `.loom` sin intervencion de un LLM en el bucle, compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime. El preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica, y `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo; las mediciones de rendimiento se hicieron con este ajuste). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda fuera de juego en ambas comparativas.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos de 32k tokens, que es el maximo medido en los benchmarks de prefill.
- Salida limitada a 4.096 tokens por defecto segun el preset.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Esfuerzo de razonamiento (reasoning effort): no aplicable en este runtime.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado" en la model card.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Despliegue local en estaciones de trabajo con AMD Strix Halo: el paquete esta pensado para ejecutarse en GPU AMD de memoria unificada con el stack ROCm/hrx-system, ofreciendo una alternativa a llama.cpp con prefill hasta un 20 % superior en documentos de 2k tokens.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y 1.429 tok/s de prefill a 16k y 1.154 tok/s a 32k, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no deben salir de la maquina.
- Asistentes conversacionales de un solo usuario: el limite de 1 peticion concurrente y el decode de 69-71 tok/s lo hacen apto para uso interactivo individual, no para servir a varios usuarios a la vez.
- Evaluacion de la pila Loom: el repositorio sirve como banco de pruebas reproducible para comparar kernels generados automaticamente frente a llama.cpp ROCm en el mismo GGUF, mismo runner y mismos prompts.
- Integracion en pipelines de desarrollo con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes que ya hablan el protocolo de OpenAI para tareas de generacion de texto y revision de codigo, siempre que no se requiera tool calling ni vision.
- Prototipado de agentes con contexto largo: aunque el tool calling no esta determinado, el contexto de 40k permite mantener historiales extensos y documentos de referencia en una misma ventana para experimentacion.
- Benchmarking de hardware AMD: los datos de throughput a 85 W en runners DevLab Dispatch permiten estimar el rendimiento esperado en despliegues con limites de potencia similares.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-17 en AMD Strix Halo (runner DevLab Dispatch X2-LA03-S01-D07), Linux, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con los mismos prompts y el mismo GGUF. Valores: mediana de 3 sesiones (mediana de muestras por sesion: 4 muestras para decode_2k, 1 muestra para el resto).

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +1 % | no calculado |
| Decode tok/s, contexto 2k | 69,0 | +0 % | no calculado |
| Decode tok/s, contexto 32k | 50,5 | -12 % | no calculado |
| Prefill tok/s, documento 1k | 1348,8 | +7 % | no calculado |
| Prefill tok/s, documento 2k | 1618,1 | +20 % | no calculado |
| Prefill tok/s, documento 8k | 1646,9 | +18 % | no calculado |
| Prefill tok/s, documento 16k | 1429,2 | +11 % | no calculado |
| Prefill tok/s, documento 32k | 1154,7 | +3 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Notas de metodologia relevantes: los margenes dentro de +-3 % se consideran empate por el ruido del mismo runner; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom se cronometro en el cliente y llama.cpp en su servidor; no hubo barrido de ajuste en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B parametros, y el preset reserva el pool de memoria por adelantado con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo con ROCm, unica plataforma validada en los benchmarks (runners AMD DevLab Dispatch a 85 W).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y no hay evidencia de ejecucion en otras plataformas.
- Opciones de despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch huggingface:loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom:chat`, o Lemonade con `lemonade pull loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom`.
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a9570a94d0da032681a66503a79bf138f7` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 71,7 tok/s en prompt corto y 50,5 tok/s a 32k de contexto; prefill de 1.348,8 a 1.646,9 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no tiene valor medido.

## Comparativa con modelos similares

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1410 | Lemonade / hrx-loom 0.3.0 publicado |
|---|---|---|---|
| Modelo servido | Qwen3.8-35B-A3B-Distill Q4_K_M | Mismo GGUF | No puede servir estos programas |
| Decode, prompt corto | 71,7 tok/s | ~71 tok/s (margen +1 %) | no disponible |
| Decode, 32k contexto | 50,5 tok/s | ~57 tok/s (margen -12 %) | no disponible |
| Prefill, documento 2k | 1618,1 tok/s | ~1348 tok/s (margen +20 %) | no disponible |
| Prefill, documento 32k | 1154,7 tok/s | ~1121 tok/s (margen +3 %) | no disponible |
| Contexto por peticion | 40.960 tokens | 65.536 tokens configurados (`-c 65536`) | no disponible |
| Concurrencia | 1 peticion | 1 slot (`-np 1`) | no disponible |
| Licencia | MIT | MIT (llama.cpp) | MIT |
| Estado | Runtime en borrador, requiere compilacion | Estable | No compatible con el paquete |

No se dispone de comparativas de calidad frente a otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B con ~3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven; hay que compilar `loom-serve` manualmente.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay verificacion publicada de que los kernels generados coincidan con la implementacion de referencia de llama.cpp.
- Sin decodificacion especulativa: no hay MTP head en el GGUF ni drafter publicado para este modelo exacto; la fila de 4 streams no se midio.
- Rendimiento inferior a llama.cpp en contexto largo: -12 % en decode a 32k tokens, aunque superior en prefill (hasta +20 % en documentos de 2k).
- Capacidades sin determinar: tool calling, modo de razonamiento y muestreo aparecen como "not determined"; no deben asumirse en produccion sin verificacion previa.
- Sin vision: Loom no soporta entrada de imagen aunque el modelo upstream si lo haga.
- Concurrencia limitada a 1 peticion, con maximo de 4.096 tokens de salida por defecto.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos del modelo base ni evaluaciones de fidelidad; al ser un modelo destilado en Q4_K_M, la cuantizacion puede degradar la precision respecto al checkpoint original.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue concreta.
- Licencia MIT declarada en el repositorio, pero las condiciones del modelo base y del runtime deben verificarse por separado antes de uso comercial.
- Hardware: solo validado en AMD Strix Halo con ROCm; no hay evidencia de funcionamiento en GPU NVIDIA ni en CPU.
- Repositorio con 67 descargas y 0 likes, creado el 2026-12-15 y actualizado el 2026-12-17: adopcion minima y soporte comunitario inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom
- Modelo base GGUF: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50072178072): https://github.com/loom-fun/loom-port/actions/runs/50072178072
- `info.json` con throughput bruto y fuentes de medicion: incluido en el repositorio de Hugging Face
