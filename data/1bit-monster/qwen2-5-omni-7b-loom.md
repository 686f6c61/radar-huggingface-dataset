# 1bit-MONSTER/qwen2.5-omni-7b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-7b-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) construido sobre el checkpoint GGUF sin modificar `Qwen2.5-Omni-7B-Q8_0.gguf` de `ggml-org/Qwen2.5-Omni-7B-GGUF`. Lo publica el usuario 1bit-MONSTER y su proposito no es entrenar un modelo nuevo, sino empaquetar el modelo base de Qwen (arquitectura Qwen2.5-Omni, 7.615.616.512 parametros) para ejecutarlo mediante `loom-serve` sobre GPUs AMD, en concreto en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/HIP.

La aportacion concreta del paquete es la seleccion de cuantizacion: el autor mide un "ladder" de cuantizaciones frente a la referencia F16 usando `llama-perplexity --kl-divergence` y fija como criterio que la cuantizacion mas pequena que supere el 95 % de coincidencia en el top-1 sea la elegida. Q8_0 lo supera con 98,33 ± 0,20 %, mientras que Q4_K_M (92,28 ± 0,42 %) y Q3_K_M local (84,95 ± 0,56 %) quedan por debajo; de ahi que el paquete exponga 8,10 GB de pesos.

Es relevante ahora porque documenta una alternativa reproducible de inferencia local en hardware AMD no datacenter: servidor compatible con la API OpenAI de chat completions en `127.0.0.1:8080`, contexto de 32.768 tokens por peticion, 4 peticiones concurrentes y validacion de correctitud contra el binario de llama.cpp con coincidencia completa en 14 de 23 prompts y una brecha maxima de 0,025 nats.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-Omni (transformer, modelo base del checkpoint `ggml-org/Qwen2.5-Omni-7B-GGUF`); empaquetado como programa Loom para `loom-serve` |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no consta que el checkpoint sea MoE) |
| Longitud de contexto | 32.768 tokens por peticion (limite del preset Loom); el modelo base admite mas segun su configuracion original, no detallado en la informacion disponible |
| Tipos de cuantizacion | Q8_0 (paquete publicado, 8,10 GB); el autor referencia ademas F16 (15,24 GB), Q4_K_M (4,68 GB) y Q3_K_M local (3,80 GB) |
| Idiomas soportados | no disponibles (los metadatos de la ficha no los enumeran) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen2.5-Omni-7B-Q8_0.gguf`, sin modificar) empaquetado en `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Omni-7B de la familia Qwen, en su variante multimodal (entrada de imagen y audio en el modelo original). El paquete no reentrena nada: el parametro del paquete `parameter/Qwen2.5-Omni-7B-Q8_0.gguf` es el GGUF upstream de `ggml-org/Qwen2.5-Omni-7B-GGUF` en el commit `89b785438c8901d4635e42f50480ba5985a1bbf1`, con sha256 `2cb12eb661bc8db5536463dd2dadd4a25c8bd42a2346bc1cefddd2e2245f641a`, identico al archivo publicado. No se ejecuto cuantizador ni conversor sobre ese archivo.

El trabajo tecnico del autor consiste en la validacion de cuantizacion: instrumento `llama-perplexity --kl-divergence` de un fork de llama.cpp en el commit `345dbad3c`, ejecutado solo en CPU (`-ngl 0 -t 4`), 16 ventanas de 512 tokens de wikitext-2-raw (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`). Resultados frente a la referencia F16 (PPL 10,1032 ± 0,43017): Q8_0 con KLD media 0,0008 y 98,33 ± 0,20 % de mismo top-1; Q4_K_M con KLD 0,0227 y 92,28 ± 0,42 %; Q3_K_M local con KLD 0,0767 y 84,95 ± 0,56 %. Ademas, el autor declara pruebas de correctitud de los kernels generados por Loom contra la referencia de llama.cpp: `golden` (23 prompts, documentos de 1k-32k, PASS), `compare` (coincidencia exacta en 14 de 23 prompts, mediana 27 y brecha maxima de 0,025 nats, `bad 0`, PASS), y `vision` como prueba de igualdad de tokens de prompt frente a llama.cpp con el mismo proyector. La gate `kernel_tests` no tiene evidencia.

## Capacidades

- Generacion de texto conversacional multi-turno mediante un endpoint compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- Ventana de 32.768 tokens por peticion, con documentos de prueba de hasta 32k validados contra llama.cpp.
- Concurrencia de hasta 4 peticiones simultaneas y limite de 4.096 tokens de salida por preset.
- Control de muestreo amplio: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty y repeat_penalty.
- Sin tool calling: la plantilla de chat no incluye formato de herramientas y la gate de agentes se omite.
- Sin modo de razonamiento: la configuracion fija el ambito de thinking a "never" y no hay ajuste de esfuerzo de razonamiento.
- Sin decodificacion especulativa: no hay bloque de borrador en `llm_config.json`.
- Entrada de imagen y de audio no soportadas en Loom, aunque el modelo upstream si las tiene.
- Capacidades multilingues: no disponibles en la informacion proporcionada (los metadatos no enumeran idiomas).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD: el modelo se sirve con `loom-serve` y responden por la API OpenAI, de modo que clientes existentes (SDK de OpenAI, LibreChat, Open WebUI) solo necesitan cambiar la URL base a `http://127.0.0.1:8080`.
- Resumen y analisis de documentos largos en local: con 32.768 tokens de contexto por peticion se pueden procesar informes o actas de varias decenas de miles de palabras, con la validacion `golden`/`compare` cubriendo explicitamente documentos de 1k a 32k tokens.
- Prototipado de aplicaciones de chat sin coste de API: el formato `.loom` con pool de memoria fijo (`--pool_backing=fixed`) permite reservar memoria de antemano y evitar crecimiento elastico durante demos y pruebas de carga con 4 peticiones concurrentes.
- Evaluacion de cuantizaciones para despliegue: el paquete documenta el criterio de seleccion (95 % de mismo top-1 frente a F16) y los valores KLD, por lo que sirve como referencia metodologica para decidir entre Q8_0 y Q4_K_M en una misma maquina.
- Generacion de texto en entornos con requisitos de licencia permisiva: al ser Apache 2.0 y no requerir servicios en la nube, encaja en despliegues on-premise con datos que no deben salir de la organizacion.
- Integracion en pipelines de pruebas de inferencia: la combinacion de `--completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU) y `loom-benchmark perf.py` permite medir throughput de decodificacion y prefill de forma repetible sobre el mismo hardware.
- No es adecuado para flujos con herramientas o agentes, ni para tareas que requieran entrada de imagen o audio en este empaquetado: esas capacidades del modelo Omni no estan expuestas por Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos publicados son de fidelidad de cuantizacion y de rendimiento de inferencia.

Fidelidad de cuantizacion frente a F16 (llama-perplexity --kl-divergence, CPU, 16 ventanas x 512 tokens de wikitext-2-raw):

| Archivo | Tamano | KLD media vs F16 | Mismo top-1 |
|---|---|---|---|
| `Qwen2.5-Omni-7B-f16.gguf` (referencia) | 15,24 GB | 0,0000 | 100,00 % |
| `Qwen2.5-Omni-7B-Q8_0.gguf` (paquete de esta ficha) | 8,10 GB | 0,0008 | 98,33 ± 0,20 % |
| `Qwen2.5-Omni-7B-Q4_K_M.gguf` (paquete anterior) | 4,68 GB | 0,0227 | 92,28 ± 0,42 % |
| `Qwen2.5-Omni-7B-local-Q3_K_M.gguf` | 3,80 GB | 0,0767 | 84,95 ± 0,56 % |

Perfil `perf.py` en Ryzen AI Max+ 395 (gfx1151), 2026-12-22, sobre el paquete Q8_0:

| Metrica | Valor |
|---|---|
| Decodificacion greedy (300 tokens) | 28,18 tok/s |
| Decodificacion tras prompt de ~2k (256 tokens) | 27,20 tok/s |
| Prefill (~1,1k) | 1938,7 tok/s |
| Prefill (~2,2k) | 1975,0 tok/s |

No hay filas de comparacion con llama.cpp para este paquete Q8_0: la tabla anterior correspondia al paquete Q4_K_M y no se traslada. Las cifras se midieron en una maquina compartida, con trabajo de otras tareas en GPU y CPU, por lo que el autor las califica de suelo y no de rendimiento en maquina en reposo.

## Requisitos de hardware

- VRAM/almacenamiento para pesos: 8,10 GB en Q8_0 como materializado por el paquete; 15,24 GB para la referencia F16; 4,68 GB si se opta por Q4_K_M y 3,80 GB para Q3_K_M, ambos por debajo del umbral de calidad fijado por el autor.
- Hardware de referencia validado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con GPU AMD accesible como `amdgpu://`.
- GPU recomendadas: no disponibles en la informacion proporcionada; el paquete esta orientado a AMD (Loom sobre ROCm) y no documenta soporte para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el empaquetado apunta a memoria unificada de APU Strix Halo.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el servidor expone `/v1/chat/completions`. No se documentan vLLM, TGI ni Ollama para este paquete; llama.cpp aparece solo como referencia de logits y como comparacion historica sobre el paquete Q4_K_M.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput medidos: 28,18 tok/s de decodificacion y ~1.938-1.975 tok/s de prefill en el hardware citado, con 4 peticiones concurrentes y 4.096 tokens maximos de salida.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Fidelidad o rendimiento | Licencia | Formato y despliegue |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen2.5-omni-7b-loom` (esta ficha) | 7,62 B | 32.768 tokens (preset Loom) | 98,33 ± 0,20 % mismo top-1 vs F16; 28,18 tok/s decodificacion en Strix Halo | Apache 2.0 | `.loom` + GGUF Q8_0, `loom-serve` |
| `1bit-MONSTER` Q4_K_M (paquete anterior citado) | 7,62 B | no disponible para ese paquete | 92,28 ± 0,42 % mismo top-1; 4,68 GB | Apache 2.0 | GGUF Q4_K_M, Loom |
| `ggml-org/Qwen2.5-Omni-7B-GGUF` (upstream) | 7,62 B | el del modelo Qwen2.5-Omni | referencia F16: PPL 10,1032 ± 0,43017, 100 % frente a sus propios logits | Apache 2.0 | GGUF servido con llama.cpp |
| Otras alternativas de 7B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La limitacion principal es de capacidades: aunque el modelo base Qwen2.5-Omni admite imagen y audio, este paquete Loom no soporta ni entrada de imagen ni entrada/salida de audio.
- No hay tool calling ni function calling: la plantilla de chat carece de formato de herramientas y la gate de agentes se omite, lo que descarta flujos de agentes con varias llamadas.
- No hay modo de razonamiento ni ajuste de esfuerzo: la configuracion marca "thinking: never"; no debe esperarse un modo de pensamiento extenso.
- Sin decodificacion especulativa: no hay bloque de borrador, por lo que la latencia de decodificacion no se beneficia de esa tecnica.
- Evidencia incompleta de correctitud: la gate `kernel_tests` no tiene evidencia y la verificacion de `vision` se describe con igualdad de tokens de prompt y respuestas iguales salvo empates cercanos, no con coincidencia exacta.
- Los numeros de rendimiento se midieron en una maquina compartida: son un suelo; en condiciones de carga reales o en otra GPU AMD los valores pueden variar significativamente.
- Dependencia de un stack propietario/incipiente: `hrx-loom` 0.3.0 y el flujo `loom-skills` fijan versiones concretas y un preset `chat`; cambios de version pueden alterar el comportamiento.
- No se enumeran idiomas soportados ni sesgos conocidos en la informacion disponible; el riesgo de alucinacion de Qwen2.5-Omni-7B no se cuantifica en el paquete.
- Licencia Apache 2.0 permisiva para uso comercial, pero el paquete hereda las condiciones del checkpoint base; no se detallan restricciones adicionales del modelo upstream en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-7b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
