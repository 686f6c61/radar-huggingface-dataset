# loom-draft/Qwen-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-7B-Instruct-GGUF` de Alibaba Qwen, en concreto la variante `qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf`. Lo publica el usuario `loom-draft` y se ha creado con la herramienta `loom-port` (sin LLM en el bucle), orientada al ecosistema Loom sobre ROCm/hrx-system y, segun las etiquetas, a hardware AMD Strix Halo.

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de 7.610 millones de parametros con 131.072 tokens de contexto nativo en la version original, aqui servido con un preset de 40.960 tokens por peticion. El interes de este paquete no reside en el modelo en si, sino en el runtime: ofrece una alternativa a llama.cpp en GPUs AMD integradas Strix Halo, con mejoras de decodificacion en contextos largos (hasta +34 % a 32k) a costa de un prefill notablemente mas lento.

Es un paquete en estado de borrador ("Draft runtime"): las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia y requiere compilar `loom-serve` desde un commit concreto de `loom-port`. Su relevancia actual es, por tanto, experimental y de evaluacion de runtimes, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5, modelo base) |
| Parametros totales | 7.610 millones (7,61 B, segun el modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom; 131.072 tokens nativos en el modelo base |
| Tipos de cuantizacion | Q4_K_M (GGUF, `qwen2.5-7b-instruct-q4_k_m-00001-of-00002.gguf`) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta 29+ idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El paquete no modifica los pesos: reutiliza el GGUF Q4_K_M de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,61 B de parametros con atencion por ventana deslizante y RoPE, entrenado por Alibaba Qwen con un corpus de 18 billones de tokens segun la documentacion del modelo base (no detallada en la informacion proporcionada). El proceso de alineacion del modelo base incluye instruccion supervisada y optimizacion por preferencias; el paquete Loom no anade entrenamiento ni ajuste alguno.

La innovacion tecnica esta en el runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF para ROCm/hrx-system, con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). No hay decodificacion especulativa (el GGUF no tiene cabeza MTP ni existe drafter publicado para este modelo exacto) ni modo de razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de chat (API OpenAI-style `/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion en el preset servido, con 1 peticion concurrente.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling / function calling: estado "not determined" en la model card; no verificado.
- Muestreo (sampling): estado "not determined" en la model card; no verificado.
- Razonamiento o modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable.
- Capacidades multilingues del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de runtimes en AMD Strix Halo: el paquete sirve para medir Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts; es su proposito declarado y el escenario donde aporta datos (decodificacion +3 % a +34 % en contextos de 0 a 32k).
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y 4.096 de salida, permite resumir o extraer informacion de documentos de decenas de miles de tokens en una GPU integrada, aunque el prefill a 16k-32k cae entre un 70 % y un 80 % respecto a llama.cpp (346,3 y 185,7 tok/s).
- Chat interactivo de baja concurrencia: con 1 peticion concurrente y 47,9 tok/s de decodificacion en prompt corto, es adecuado para un asistente personal monousuario sobre una Strix Halo a 85 W.
- Banco de pruebas de kernels y portabilidad: util para desarrolladores de `loom-port` que quieran validar la generacion de programas `.loom` sobre el checkpoint Qwen2.5-7B-Instruct Q4_K_M antes de que exista una release estable de hrx-loom.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen2.5-7B-Instruct-loom` esta documentado, aunque la model card advierte de que Lemonade no puede servirlo todavia; sirve para probar el flujo de distribucion de paquetes Loom.
- Experimentacion con APIs compatibles con OpenAI: el endpoint `/v1/chat/completions` permite conectar clientes existentes (por ejemplo, scripts con `curl` o SDK de OpenAI) sin adaptadores propios, siempre que se asuma la limitacion de concurrencia 1.

## Benchmarks y rendimiento

Datos publicados en la model card (AMD DevLab Dispatch Strix Halo, limite de 85 W, `llamacpp-rocm/b1411` como referencia, mediana de 3 sesiones, medido el 2026-12-18):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +3 % | no medido |
| Decode tok/s, contexto 2k | 45,8 | +4 % | no medido |
| Decode tok/s, contexto 32k | 28,6 | +34 % | no medido |
| Prefill tok/s, documento 1k | 1425,7 | +0 % | no medido |
| Prefill tok/s, documento 2k | 1199,5 | -15 % | no medido |
| Prefill tok/s, documento 8k | 602,2 | -54 % | no medido |
| Prefill tok/s, documento 16k | 346,3 | -70 % | no medido |
| Prefill tok/s, documento 32k | 185,7 | -80 % | no medido |
| 4 streams, decode agregado tok/s | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no aplicable |

Notas de metodologia: mismo GGUF, mismo runner y mismos prompts en ambos motores; Loom con espera activa y preset propio, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos. El roofline no se calculo. Las metricas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" o sin resultado publicado en la model card. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos Q4_K_M de 7,61 B el peso ronda los 4,7 GB y el pool de memoria se reserva por adelantado con `--pool_backing=fixed`, por lo que el consumo real depende del preset y del contexto.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: no se documentan otras; el runtime es ROCm/hrx-system y usa `--device=amdgpu://`.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo; no hay datos para GPUs NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom, compilado desde el commit `c78994a957` de `loom-port` con Bazel), `loom-fetch` para descarga y Lemonade (el flujo esta documentado pero la version publicada no puede servirlo).
- Latencia y throughput: 47,9 tok/s de decodificacion en prompt corto, 45,8 tok/s a 2k y 28,6 tok/s a 32k; prefill de 1425,7 tok/s a 1k y 185,7 tok/s a 32k; concurrencia maxima de 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-7B-Instruct-loom (este) | 7,61 B | 40.960 tok (preset); 131.072 nativos | GGUF Q4_K_M en paquete `.loom`, runtime Loom sobre ROCm | MIT | Borrador; requiere build de `loom-serve` desde commit |
| Qwen/Qwen2.5-7B-Instruct-GGUF (base) | 7,61 B | 131.072 tok | GGUF, llama.cpp / Ollama / vLLM | MIT (modelo base) | Publico y estable |
| Qwen2.5-7B-Instruct en llama.cpp ROCm | 7,61 B | 65.536 tok configurado (`-c 65536`) | GGUF, llama.cpp | MIT | Estable; usado como referencia en los benchmarks |

La comparativa relevante es de runtime, no de modelo: el paquete Loom gana en decodificacion con contexto largo (+34 % a 32k) y pierde en prefill a partir de 2k (-15 % a -80 %). Frente a otras familias de 7-8 B (Llama 3.1 8B, Mistral 7B) no hay datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: la model card indica que hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con los backports de runtime.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen evidencia publicada; no hay garantia de equivalencia numerica con llama.cpp.
- Prefill degradado en contextos largos: hasta un -80 % frente a llama.cpp a 32k, lo que penaliza cargas de trabajo con documentos extensos.
- Concurrencia limitada a 1 peticion; sin decodificacion especulativa ni cabeza MTP en el GGUF.
- Tool calling y muestreo sin determinar; no asumir soporte de function calling en produccion.
- Hardware restringido: solo hay mediciones en AMD Strix Halo con ROCm; sin datos para otras GPUs.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; son los del modelo base Qwen2.5-7B-Instruct.
- Licencia MIT declarada en el paquete; el uso comercial del modelo base se rige por la licencia de Qwen2.5-7B-Instruct (MIT segun la model card, pero conviene verificar la licencia del checkpoint original).
- Idiomas soportados no documentados en esta ficha; consultar la model card de Qwen2.5-7B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Sistema ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50227714222): https://github.com/loom-fun/loom-port/actions/runs/50227714222
