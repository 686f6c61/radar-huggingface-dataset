# FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF

## Resumen

Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B publicada por FreedomAISVR para su uso con llama.cpp. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer disperso de tipo mixture-of-experts (MoE) con 35B parametros y 3B activos, mas 20B adicionales de embedding n-gram por capa (PLE) y 2B de cabecera MTP (multi-token prediction), lo que eleva el total residente a unos 57B parametros. Esta cuantizacion reduce el peso original en bf16 (113,6 GB) a 42,44 GB.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de gran tamano puede ejecutarse en GPUs de consumo con 16 GB de VRAM mediante offload selectivo de expertos a RAM del sistema, a costa de una latencia ligada al ancho de banda PCIe. El autor documenta mediciones reales en una RTX 5060 Ti con 16 GB, incluyendo barridos de `-ncmoe` y comparativas entre builds de llama.cpp, lo que la convierte en una referencia practica para despliegues en hardware modesto.

La arquitectura subyacente, identificada como `qwen4exp`, combina 30 capas Gated DeltaNet con 10 capas QSA (atención con seleccion), con 256 expertos por capa de los que 8 estan activos, e incluye vision mediante un proyector separado. La licencia Apache-2.0 facilita su uso comercial, aunque el modelo solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`: 30 capas Gated DeltaNet + 10 capas QSA, `full_attention_interval = 4`, 256 expertos / 8 activos |
| Parametros totales | 56.376.690.560 (~56,4B; ~57B residentes segun model card: 35B + 20B PLE + 2B MTP) |
| Parametros activos | 3B (mas PLE y MTP segun capa) |
| Longitud de contexto | Hasta 128K documentado en las mediciones (131.072 tokens) |
| Tipos de cuantizacion | MXFP4_MOE (expertos en MXFP4, resto Q8_0, normas/biases F32); 6,0207 BPW |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo de texto 42,44 GB + proyector vision F16 0,90 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida denominada `qwen4exp` en llama.cpp: 40 capas en total, de las cuales 30 son Gated DeltaNet (un tipo de atencion lineal con estado recurrente) y 10 son capas QSA con atencion completa cada cuatro capas (`full_attention_interval = 4`). La capa MoE contiene 256 expertos por capa con 8 activos por token, lo que explica la relacion 35B/3B. Ademas, incorpora una tabla de embedding por capa (PLE, `per_layer_token_embd.weight`) de 20,48B parametros almacenada a Q8_0, que constituye el 51% del tamano del archivo cuantizado, y una cabecera MTP (multi-token prediction) de 2B con 6 tensores `blk.40.nextn.*` para decodificacion especulativa.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La cuantizacion se genero en un solo paso a partir de un intermedio Q8_0, con 912 tensores en total: 123 en MXFP4 (los tres tensores de expertos `ffn_{up,gate,down}_exps` en cada una de las 41 capas), 453 en Q8_0, 335 en F32 y 1 en F16, mas un tensor de fallback requerido por el cuantizador. La innovacion destacable es la inclusion de la cabecera MTP para decodificacion especulativa, aunque el autor advierte que los pesos MTP incluidos son anteriores al 7 de diciembre y pueden no coincidir con la version mas reciente del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones en formato chat.
- Procesamiento de imagenes mediante el proyector de vision separado (`mmproj-qwen4-35b-a3b-f16.gguf`, arquitectura `clip`, proyector `qwen3vl_merger`, 27 bloques de vision); pipeline `image-text-to-text`.
- Decodificacion especulativa mediante la cabecera MTP incluida (6 tensores `nextn`), que permite generar varios tokens por paso.
- Capacidad MoE con 256 expertos y 8 activos, orientada a eficiencia computacional en inferencia.
- Soporte de contexto largo de hasta 128K tokens documentado en las pruebas.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Despliegue local en GPU de consumo: con 16 GB de VRAM (RTX 5060 Ti) y `-ncmoe 20` se obtienen 42,71 t/s de decodificacion a 128K de contexto en builds recientes de llama.cpp, lo que permite servir un asistente conversacional local sin depender de la nube.
- Procesamiento de documentos con imagenes: el proyector de vision permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos de image-text-to-text.
- Analisis de contexto largo: la ventana de 128K tokens posibilita resumir o consultar repositorios de documentacion, actas o historiales de conversacion extensos en una sola pasada.
- Generacion de contenido bilingue: el soporte nativo de ingles y chino lo hace adecuado para traduccion, redaccion y atencion al cliente en entornos con esos dos idiomas.
- Prototipado e investigacion en MoE: la cuantizacion MXFP4_MOE con mezcla de precisiones (expertos a 4 bits, resto a 8 bits) sirve para estudiar el equilibrio entre calidad y huella de memoria en modelos dispersos.
- Inferencia por lotes en estaciones de trabajo: con 48 GB o memoria unificada el modelo cabe completamente en GPU, lo que reduce la latencia ligada a PCIe y permite procesar lotes mayores con `-np` ajustado.

## Benchmarks y rendimiento

El autor publica mediciones de throughput (no de calidad) en una RTX 5060 Ti 16 GB, Ryzen 7 5700X y 64 GB DDR4-3800, con `-fa on`, KV cache q8_0 y `-np 1`:

| Configuracion (128K, `-ncmoe 20`) | Build antiguo `c3e91d61` (4 dic) | Build nuevo `279ba5e9` (9 dic) |
|---|---|---|
| Prefill pp512 | 697,83 t/s | 603,21 ± 7,1 t/s |
| Decodificacion tg128 | 30,50 t/s | 42,71 ± 0,08 t/s (+40%) |
| Hermano NVFP4, decodificacion | 29,10 t/s | 42,31 ± 0,03 t/s |

Barrido de `-ncmoe` a 128K (build antiguo, `-p 512 -n 128 -d 131072`):

| `-ncmoe` | Prefill pp512 | Decodificacion tg128 | VRAM usada | Libre |
|---|---|---|---|---|
| 36 | 392,71 t/s | 18,40 t/s | no disponible | no disponible |
| 30 | 533,30 t/s | 24,55 t/s | no disponible | no disponible |
| 26 | 623,04 t/s | 28,16 t/s | no disponible | no disponible |
| 24 | 647,83 t/s | 28,96 t/s | no disponible | no disponible |
| 20 | 697,83 t/s | 30,50 t/s | 15.225 MiB | 1.086 MiB |
| 16 | 750,86 t/s | 32,38 t/s | 16.013 MiB | 298 MiB (insuficiente) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo de texto ocupa 42,44 GB, por lo que una residencia completa requiere 48 GB o memoria unificada. Con 16 GB funciona mediante offload de expertos (`-ncmoe`), y con 24 GB o mas se obtiene un mejor equilibrio entre expertos en GPU y ancho de banda de RAM.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor), RTX 4090 24 GB, A100 40/80 GB, H100 80 GB para residencia completa.
- Cabe en GPU de consumo: si, en 16 GB con `-ncmoe 20` (sin MTP) o `-ncmoe 24` con la cabecera MTP a 128K; con `-ncmoe 16` la VRAM queda demasiado justa (298 MiB libres).
- Opciones de despliegue: llama.cpp (libreria declarada), con soporte de `llama-bench` y `llama-server`; no se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 42,71 t/s de decodificacion y 603,21 t/s de prefill a 128K en build `279ba5e9` con `-ncmoe 20` en RTX 5060 Ti. El rendimiento es muy sensible a la presion de RAM del host; el autor advierte ejecutar un solo benchmark a la vez y usar builds de llama.cpp del 11 de diciembre de 2026 o posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF (esta ficha) | ~56,4B totales / 3B activos | 128K | MXFP4_MOE, 6,02 BPW | Apache-2.0 | 42,44 GB; vision + MTP incluidos |
| Hermano NVFP4 (mismo base) | ~56,4B / 3B activos | 128K | NVFP4 | Apache-2.0 | 42,31 t/s de decodificacion en build nuevo, similar a esta cuantizacion |
| Qwen/Qwen4-35B-A3B (base bf16) | ~56,4B / 3B activos | no disponible | bf16 | Apache-2.0 | 113,6 GB, requiere hardware de gama alta |

No se dispone de datos de benchmarks de calidad para comparar con modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta verificado.
- La cuantizacion MXFP4 de los expertos puede degradar la calidad respecto al modelo en bf16; no se aportan evaluaciones de calidad que lo cuantifiquen.
- Los pesos MTP incluidos son anteriores al 7 de diciembre de 2026 y pueden no coincidir con la version mas reciente del modelo base, lo que afecta a la decodificacion especulativa.
- El archivo no es nativo para 16 GB: solo los 123 tensores de expertos estan a 4 bits; los 453 tensores Q8_0 y la tabla PLE de 21,8 GB dominan el tamano.
- El rendimiento depende criticamente de la presion de RAM del host y de la version de llama.cpp; builds antiguos miden hasta un 40% menos de decodificacion. Se requiere build del 11 de diciembre de 2026 o posterior.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo cuantizado.
- Con `-ncmoe 12` el autor reporta un crash; con `-ncmoe 16` la VRAM libre es insuficiente para servir de forma estable.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/FreedomAISVR
