# loom-draft/Xylolabs-Qwen4-35B-A3B-loom

## Resumen

Xylolabs-Qwen4-35B-A3B-loom es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Xylolabs/Qwen4-35B-A3B-GGUF`, en su variante `Qwen4-35B-A3B-Q4_K_M.gguf`. Lo publica el usuario loom-draft y se genera con la herramienta loom-port (solo el generador, sin LLM en el bucle), orientada al runtime ROCm/hrx-system y a hardware AMD Strix Halo.

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE, segun la nomenclatura A3B), cuantizado a Q4_K_M para inferencia en GPUs de consumo y APUs. El paquete aporta un servidor compatible con la API OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y una unica peticion concurrente.

Su relevancia es acotada: es un runtime en estado de borrador (draft) que todavia no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade, y que presenta un rendimiento mixto frente a llama.cpp ROCm (mejor decodificacion, mucho peor prefill). No dispone de evidencia publicada de correccion (tests de kernel, comparacion golden, KL) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura del checkpoint base; detalles internos no disponibles |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Peticiones concurrentes | 1 |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | No aplicable |
| Tool calling | No determinado |
| Razonamiento / modo thinking | No determinado |
| Decodificacion especulativa | No aplicable (sin cabecera MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, segun la denominacion `Qwen4-35B-A3B`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

El paquete Loom no modifica los pesos: traduce el GGUF Q4_K_M a programas `.loom` mediante loom-port (commit `85a695125d`), compilado contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El runtime expone un servidor HTTP compatible con OpenAI y permite ajustes de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay innovaciones de decodificacion especulativa: el GGUF carece de cabecera MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con decodificacion sostenida hasta 32k de contexto (44,6 tok/s medidos).
- Procesamiento de documentos largos en prefill (hasta 32k tokens), aunque a menor velocidad que llama.cpp.
- Capacidad multimodal de imagen: presente en el modelo upstream, pero no soportada por el runtime Loom.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Sampling y parametros de generacion: no determinado.
- Multilingue: no disponible (idiomas no declarados).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta disenado especificamente para APUs Strix Halo con ROCm, ofreciendo decodificacion de 44-46 tok/s a 85 W, adecuada para asistentes interactivos en local.
- Chat interactivo con contexto medio-largo: con 40.960 tokens de ventana y decodificacion estable (44,8 tok/s a 2k y 44,6 tok/s a 32k), es apto para conversaciones con historial extenso o documentos adjuntos.
- Procesamiento de documentos de hasta 32k tokens: el prefill de ~250 tok/s permite ingerir documentos largos, aunque con latencia mayor que llama.cpp (margen de -75 % a -77 %).
- Despliegue mediante Lemonade o loom-serve: integracion en entornos que ya usan el ecosistema Loom/hrx-loom con API OpenAI, sin necesidad de reescribir clientes.
- Evaluacion de runtimes alternativos: util como banco de pruebas para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y hardware.
- Prototipado de aplicaciones con modelo MoE de 35B en GPU de consumo: la cuantizacion Q4_K_M reduce el peso a un tamano manejable para GPUs consumer y APUs con memoria unificada.
- No recomendado para produccion con multiples usuarios concurrentes: el limite de 1 peticion simultanea impide servir cargas paralelas.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 46,0 | +6 % |
| Decode tok/s, contexto 2k | 44,8 | +5 % |
| Decode tok/s, contexto 32k | 44,6 | +11 % |
| Prefill tok/s, documento 1k | 247,3 | -75 % |
| Prefill tok/s, documento 2k | 248,7 | -76 % |
| Prefill tok/s, documento 8k | 246,0 | -77 % |
| Prefill tok/s, documento 16k | 251,2 | -77 % |
| Prefill tok/s, documento 32k | 250,9 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (mediana de muestras por sesion), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajustes en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en runner X2-LA03-S01-D04. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de 35B ocupa del orden de 20-22 GB de pesos, mas overhead de contexto (40.960 tokens). El runtime usa `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware con mediciones publicadas; el runtime es ROCm/hrx-system, por lo que se orienta a GPUs AMD.
- GPU consumer: cabe en APUs Strix Halo con memoria unificada; no hay datos para RTX 4090, A100 o H100 en la informacion disponible.
- Despliegue: Lemonade (`lemonade pull loom-draft/Xylolabs-Qwen4-35B-A3B-loom`), `loom-fetch` + `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port), API OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.
- Latencia y throughput: 46,0 tok/s en decode corto, 44,8 tok/s a 2k, 44,6 tok/s a 32k; prefill de 246-251 tok/s para documentos de 1k a 32k; 1 peticion concurrente.
- Nota: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs-Qwen4-35B-A3B-loom (este) | 35B MoE / 3B activos | 40.960 tokens | 44-46 tok/s decode, 246-251 tok/s prefill (Strix Halo) | MIT | Paquete `.loom` en HF; runtime en borrador |
| Xylolabs/Qwen4-35B-A3B-GGUF (base) | 35B MoE / 3B activos | no disponible | Referencia llama.cpp ROCm en el mismo hardware | no disponible | GGUF en HF |
| llama.cpp ROCm `b1413` ejecutando el mismo GGUF | 35B MoE / 3B activos | 65.536 (configuracion `-c 65536`) | Decode ~5-11 % inferior a Loom; prefill ~3-4x superior | MIT (llama.cpp) | Disponible y estable |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas generados por loom-port `85a695125d` no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; requiere compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion publicada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; la fidelidad numerica frente a llama.cpp o a la matematica exacta del modelo no esta verificada.
- Prefill mucho mas lento que llama.cpp: margen de -75 % a -77 % en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea; inadecuado para servidores multiusuario.
- Tool calling, razonamiento/thinking y sampling no determinados: no se puede asumir su funcionamiento en produccion.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion.
- Licencia MIT en el paquete Loom; la licencia del checkpoint base no esta declarada en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- Repositorio de 0,0 GB y solo 49 descargas: ecosistema muy incipiente y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Xylolabs-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50683310036
- `info.json` con throughput y fuentes de medicion: https://huggingface.co/loom-draft/Xylolabs-Qwen4-35B-A3B-loom/blob/main/info.json
