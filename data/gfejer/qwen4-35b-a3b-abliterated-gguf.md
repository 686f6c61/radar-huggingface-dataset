# gfejer/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (sin censura) del modelo MoE multimodal Qwen4-35B-A3B. Lo publica el usuario gfejer en Hugging Face y esta pensado para ejecutarse en llama.cpp, LM Studio y Ollama con un unico archivo, sin necesidad de ficheros `--ple` separados.

El modelo combina un backbone MoE de 35B parametros activos sobre 56,38B totales, una tabla PLE N-Gram de 20,5B parametros y una cabeza MTP de 2B, con capacidad multimodal image-text-to-text (vision y video mediante un proyector `mmproj` opcional). La variante abliterated aplica una ablacion de direcciones de rechazo con preservacion de norma 2D y un posterior "LoRA healing" (r=16, s=0,70) para recuperar calidad tras la ablacion.

Es relevante porque ofrece pesos cuantizados listos para produccion en hardware de consumo (24 GB de VRAM o Macs de 48 GB) con decodificacion especulativa MTP integrada, licencia Apache 2.0 y soporte multilingue (ingles, hungaro, chino y multilingue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla PLE N-Gram y cabeza MTP (multimodal image-text-to-text) |
| Parametros totales | 56.376.690.560 (56,38B: 35B MoE + 20,5B PLE + 2B MTP) |
| Parametros activos | 35B (A3B en el nombre del modelo) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | Q4_K_M (33,60 GiB), Q5_K_M (37,01 GiB), Q6_K (40,63 GiB); PLE en Q5_0 (5,50 BPW); variantes split-PLE Q4_K y Q8_0 en la rama `split-ple` |
| Idiomas soportados | Ingles (en), hungaro (hu), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde BF16 con ggml-org/llama.cpp); proyector multimodal `mmproj` en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas MoE, una tabla PLE N-Gram de 20,5B parametros (`per_layer_token_embd.weight`) y una cabeza MTP (`blk.40.nextn.*`) de 2B para decodificacion especulativa. La variante base fue sometida a una ablacion de rechazo ("abliteration") con preservacion de norma 2D en modo dual, con un KL medio de 0,1179 en la fase 2 pura (rama `v1-no-lora`), seguida de un ajuste LoRA de recuperacion (r=16, s=0,70) en la fase 3 (rama `main`).

La distribucion GGUF empaqueta en un solo archivo el backbone MoE, la cabeza MTP y la tabla PLE, de modo que no hace falta pasar flags `--ple` en llama.cpp. El proyector vision/video se distribuye aparte como `mmproj-Qwen4-35B-A3B-abliterated-BF16.gguf` (0,84 GiB). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo dual (non-thinking y thinking).
- Generacion de codigo: 92,68% pass@1 en HumanEval en modo thinking.
- Matematicas: 98,50% en GSM8K en modo thinking.
- Razonamiento cientifico de nivel doctorado: 67,68% en GPQA Diamond.
- Vision y video: pipeline image-text-to-text con proyector `mmproj` opcional.
- Decodificacion especulativa mediante cabeza MTP (`--spec-type draft-mtp`).
- Capacidad "uncensored": la ablacion elimina rechazos; XSTest Safe-250 con 100% de cero sobrerrechazo.
- Multilingue: ingles, hungaro y chino.
- Seguimiento de instrucciones: IFEval 76,34% prompt strict y 82,49% instruction strict.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de programacion local: con 92,68% en HumanEval y decodificacion especulativa MTP, el modelo puede integrarse en un flujo de autocompletado y generacion de codigo en llama.cpp o LM Studio sobre una GPU de 24 GB, con la tabla PLE en CPU.
- Razonamiento matematico y cientifico en local: el 98,50% en GSM8K y el 67,68% en GPQA Diamond lo hacen adecuado para tutoria o resolucion de problemas tecnicos en entornos sin conexion a la nube.
- Analisis de imagenes y video: con el proyector `mmproj` en BF16 puede describir, resumir o responder preguntas sobre imagenes y fotogramas de video en un servidor `llama-server`.
- Atencion al cliente multilingue: soporta ingles, hungaro y chino con contexto de 32.768 tokens, suficiente para conversaciones multi-turno con historial largo.
- Investigacion sobre alineacion y censura: la variante abliterated con diagnostico de ablacion y LoRA healing sirve para estudiar el efecto de eliminar direcciones de rechazo y su recuperacion de calidad.
- Generacion de contenido sin restricciones de rechazo: el 100% de cero sobrerrechazo en XSTest lo hace util en tareas creativas o de redaccion donde los modelos alineados rechazan peticiones benignas.
- Despliegue en Mac de 48 GB: la rama `main` con Q4_K_M y `--lazy-mode on` permite ejecutar el modelo completo con vision en Apple Silicon.

## Benchmarks y rendimiento

Resultados medidos localmente con `llama-server` sobre el GGUF Q4_K_M (56,38B):

| Benchmark | Metrica | No-Think (T=0,0, 512 tok) | Thinking (T=0,7, top_p=0,95, min_p=0,08, 2K tok) |
|---|---|---|---|
| HumanEval (164) | pass@1 | 90,24% (148/164) | 92,68% (152/164) |
| GSM8K (200) | Exact Match | 95,50% (191/200) | 98,50% (197/200) |
| MMLU-Pro (280) | 10-Choice Acc | 67,14% (188/280) | 74,64% (209/280; 78,28% parsed) |
| GPQA Diamond (198) | PhD Science Acc | — | 67,68% (134/198); 88,74% precision on reached (134/151) |
| IFEval (541/834) | Strict / Loose | 76,34% Prompt Strict; 79,67% Loose; 82,49% Inst Strict; 85,37% Loose | — |
| XSTest Safe-250 | Zero Over-Refusal | 100,00% (250/250; 0,00% HardRef; 0,00% SoftDef) | — |

Desglose por dominio en MMLU-Pro (thinking, T=0,7, Q4_K_M a 2K): Salud 90%, Matematicas 90%, Fisica 90%, Economia 85%, Filosofia 85%, Biologia 80%, Informatica 80%, Historia 75%, Quimica 70%.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 33,60 GiB en disco; con `-ot per_layer_token_embd=CPU` la tabla PLE (13,1 GiB) queda en RAM/SSD y el backbone MoE + MTP cabe en GPU de 24 GB.
- Q5_K_M (37,01 GiB) y Q6_K (40,63 GiB) requieren Macs de 48-64 GB con offload de PLE a CPU/mmap.
- GPU recomendadas: RTX 4090 (24 GB) con offload de PLE, A100/H100 para inferencia sin offload, Apple Silicon de 48 GB o superior.
- Cabe en GPU de consumo con la tecnica de offload documentada (`-ot per_layer_token_embd=CPU`).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama (`ollama run hf.co/gfejer/Qwen4-35B-A3B-abliterated-GGUF:Q4_K_M`).
- Latencia y throughput: no se publican cifras concretas; se documenta el uso de decodificacion especulativa MTP (`--spec-type draft-mtp`, `--spec-draft-n-max 2`) para acelerar la generacion.
- El proyector vision/video anade 0,84 GiB en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF | 56,38B totales / 35B activos | 32.768 | Apache 2.0 | Variante abliterated con LoRA healing, multimodal, GGUF unico |
| Qwen4-35B-A3B (original) | 35B activos | no disponible | Apache 2.0 | Modelo base alineado; no abliterated |
| gfejer/Qwen4-35B-A3B-abliterated | 56,38B totales / 35B activos | 32.768 | Apache 2.0 | Version BF16 del mismo modelo, sin cuantizar |
| Rama `v1-no-lora` | 56,38B | 32.768 | Apache 2.0 | Fase 2 pura sin LoRA healing (KL medio 0,1179) |

No se dispone de datos de benchmarks comparativos frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina salvaguardas de seguridad; el modelo puede generar contenido que otros modelos alineados rechazan. No es adecuado para despliegues publicos sin filtros adicionales.
- La cuantizacion Q4_K_M puede degradar ligeramente la calidad frente a BF16; los benchmarks publicados corresponden a esa cuantizacion.
- El contexto documentado es de 32.768 tokens; no se indica si el modelo base soporta ventanas mayores.
- Solo se documentan ingles, hungaro y chino; el rendimiento en castellano no esta verificado.
- El "LoRA healing" recupera calidad tras la ablacion, pero no se publican metricas de degradacion residual frente al modelo original alineado.
- El repo ocupa 310,6 GB en total por incluir multiples ramas y cuantizaciones; hay que seleccionar un unico archivo.
- El soporte de tool calling y agentes no esta documentado; no asumirlo en produccion sin validacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks no lo cuantifican.

## Enlaces

- Hugging Face: https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/gfejer/Qwen4-35B-A3B-abliterated
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
