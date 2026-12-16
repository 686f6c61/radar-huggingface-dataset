# loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom

## Resumen
Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF `rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF`, que a su vez es una cuantizacion Q4_K_M del modelo HyperCLOVAX-SEED-Text-Instruct-1.5B de Naver. El modelo subyacente es un transformer de 1.500 millones de parametros afinado para instrucciones, orientado a generacion de texto en coreano e ingles.

La relevancia de este paquete es operativa: permite servir el GGUF sin modificaciones sobre GPUs AMD mediante el runtime hrx-loom (ROCm), con una API compatible con OpenAI en `/v1/chat/completions`. El autor publica mediciones comparativas frente a llama.cpp ROCm en un AMD Strix Halo a 85 W, lo que lo convierte en una referencia util para quienes despliegan modelos pequenos en hardware AMD integrado.

Se trata de un borrador de runtime: los programas se generaron con un commit concreto de loom-port y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia HyperCLOVAX-SEED-Text, modelo base de Naver) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base HyperCLOVAX-SEED es coreano-ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer decoder-only de 1.5B parametros de la familia HyperCLOVAX-SEED-Text de Naver, en su variante Instruct. El checkpoint distribuido aqui es una cuantizacion Q4_K_M en formato GGUF, sin modificaciones respecto al GGUF original de `rippertnt`. El paquete Loom no altera los pesos: genera kernels y programas ejecutables para el runtime hrx-loom sobre ROCm.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base (atencion, decodificacion especulativa, etc.); de hecho, la tarjeta indica explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades
- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Afinado para instrucciones (variante Instruct del modelo base).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento / modo thinking: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no detalladas en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en equipos con GPU AMD: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone una API compatible con OpenAI, lo que permite integrarlo en clientes existentes sin adaptar el codigo.
- Despliegue en hardware Strix Halo de bajo consumo: con 1.5B parametros en Q4_K_M y un limite de 85 W, el modelo cabe holgadamente en la memoria unificada de un APU Strix Halo y ofrece decodificacion de ~113-127 tok/s en contextos cortos y medios.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite resumir o extraer informacion de documentos de decenas de miles de tokens; el prefill medido alcanza 6.966 tok/s con documentos de 2k y 4.478 tok/s con 16k.
- Chat de atencion al cliente en coreano e ingles: al proceder de la familia HyperCLOVAX-SEED, orientada al coreano, es adecuado para conversaciones multi-turno en ese idioma, aunque la informacion disponible no detalla la calidad multilingue.
- Prototipado e investigacion en runtime Loom: sirve como caso de prueba para evaluar el rendimiento de hrx-loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts.
- Generacion de texto en entornos con restricciones de licencia: la licencia MIT del paquete facilita su integracion en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Inferencia en un solo flujo con latencia baja: la configuracion por defecto (1 peticion concurrente, `max_tokens` 4.096) encaja en aplicaciones interactivas de un solo usuario.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1409`) con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 113,3 | -32 % |
| Decode tok/s, contexto 2k | 127,5 | -8 % |
| Decode tok/s, contexto 32k | 49,6 | -2 % |
| Prefill tok/s, documento 1k | 6.072,6 | +6 % |
| Prefill tok/s, documento 2k | 6.966,4 | +34 % |
| Prefill tok/s, documento 8k | 3.961,8 | -4 % |
| Prefill tok/s, documento 16k | 4.478,5 | +33 % |
| Prefill tok/s, documento 32k | 1.858,5 | -23 % |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: medianas de 6 sesiones; Loom servido con espera activa (`completion_spin_ns=4294967295`), llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen dentro de +-3 % considerado empate. Medicion del 2026-12-16 en runner X2-LA03-S03-D05. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 1.5B parametros en Q4_K_M el peso ronda los ~1 GB, mas overhead de contexto (hasta 40.960 tokens) y del pool de memoria fijo (`--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada) mediante ROCm y hrx-loom; las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: cabe en cualquier GPU consumer moderna con ROCm, dado el tamano del modelo; no se documentan pruebas en NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `bbb57cca9b` de loom-port), Lemonade (`lemonade pull loom-draft/...`), y llama.cpp ROCm como alternativa de referencia para el mismo GGUF.
- Latencia y throughput: decode de 113,3 tok/s en prompt corto, 127,5 tok/s a 2k de contexto y 49,6 tok/s a 32k; prefill entre 1.858,5 y 6.966,4 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea en la configuracion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| HyperCLOVAX-SEED-Text-Instruct-1.5B (paquete Loom) | 1,5B | 40.960 tokens | GGUF empaquetado para Loom | MIT | Mediciones frente a llama.cpp ROCm en Strix Halo |
| HyperCLOVAX-SEED-Text-Instruct-1.5B (GGUF original de rippertnt) | 1,5B | no disponible | GGUF | no disponible | Mismo checkpoint sin empaquetar |
| llama.cpp ROCm con el mismo GGUF | 1,5B | 65.536 tokens configurados (`-c 65536`) | GGUF + llama.cpp | MIT (llama.cpp) | Referencia de rendimiento: hasta +32 % en decode corto, -34 % en prefill 2k |

No se dispone de comparativas de calidad con otros modelos de 1.5B en la informacion proporcionada.

## Limitaciones y advertencias
- Paquete en estado de borrador: los programas se generaron con loom-port `bbb57cca9b` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Correctividad no verificada: la tarjeta marca como "no evidence" los tests de kernels (`kernel_tests`), la comparacion golden frente a llama.cpp y la comparacion de salida greedy; el bloque de correctividad queda truncado en la informacion disponible.
- Concurrencia limitada a 1 peticion simultanea en la configuracion publicada, lo que restringe su uso en cargas de trabajo con multiples usuarios.
- Sin soporte de tool calling, modo thinking, vision ni audio.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Rendimiento inferior a llama.cpp ROCm en decode con prompt corto (-32 %) y en prefill de documentos de 32k (-23 %).
- Al ser un modelo de 1.5B, el riesgo de alucinacion es alto en tareas que requieren conocimiento factual extenso; no se documentan sesgos conocidos.
- Idiomas soportados no detallados en la informacion proporcionada.
- Uso comercial: el paquete es MIT, pero deben verificarse las condiciones del modelo base HyperCLOVAX-SEED y del GGUF original, cuya licencia no se indica aqui.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/loom-draft/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-loom
- GGUF base: https://huggingface.co/rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/49699447442
