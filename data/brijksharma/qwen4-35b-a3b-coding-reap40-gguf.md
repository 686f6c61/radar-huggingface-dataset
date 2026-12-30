# brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP40-GGUF es una version cuantizada en GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), podada en un 40 % mediante la tecnica REAP (saliency de Cerebras) y especializada en generacion de codigo. La poda reduce los expertos enrutados por capa de 256 a 154, pasando de 35,0B a 22,14B de parametros en el backbone GPU, mientras los parametros activos se mantienen en 8 expertos enrutados mas 1 compartido, aproximadamente 3B por token. La capa de vision (333 tensores) y el modulo MTP (31 tensores) se han eliminado, dejando un modelo solo de texto.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamano con calidad de codigo cercana al modelo original en GPU de 16-24 GB apuntando la tabla PLE/Engram (20,48B parametros n-gram) a CPU mediante `-ot per_layer_token_embd=CPU`. El autor reporta 91,5 % en HumanEval, 86,0 % en HumanEval+ y 73,0 % en MBPP+ con la cuantizacion Q6_K en 17,42 GiB de VRAM efectiva, con un 31 % menos de tokens generados que el modelo sin podar.

El modelo se publica bajo licencia Apache 2.0, esta cuantizado directamente desde el BF16 original (sin doble cuantizacion) y se distribuye en cuatro niveles de cuantizacion: Q4_K_M, Q5_K_M, Q6_K y Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de Qwen4-35B-A3B) con poda REAP de 40 % de expertos enrutados (256 a 154 por capa) |
| Parametros totales | 42.675.139.712 (metadatos del Hub, incluye PLE/Engram); 22,14B en backbone GPU tras REAP40 |
| Parametros activos | 8 expertos enrutados + 1 compartido, aproximadamente 3B por token |
| Longitud de contexto | Hasta 131.072 tokens (configuracion recomendada en llama-server); benchmark realizado a 128K; soporte de hasta 1M con REAP50 segun el autor |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF, cuantizado desde BF16 original) |
| Idiomas soportados | no disponible (la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un Mixture-of-Experts con 256 expertos enrutados por capa, y aplica una poda de saliencia REAP (metodo de Cerebras, saliency `gate_weight * ||expert_output||_2`) calculada sobre 24.576 trayectorias deduplicadas de codigo y agentes SWE. La poda elimina el 40 % de expertos (256 a 154) sin fine-tuning posterior; el autor reporta una correlacion de Spearman rho = 0,99986 en la seleccion de expertos y ausencia de contaminacion de benchmarks. Los tensores de vision y MTP se eliminan por completo, resultando en un modelo `modalities: text`.

Una particularidad de Qwen4 es su tabla PLE/Engram de 20,48B parametros n-gram: se almacena en el fichero GGUF pero puede mantenerse fuera de la VRAM con `-ot per_layer_token_embd=CPU`. El autor indica que las cuantizaciones se generan directamente del BF16 original, sin doble cuantizacion. No se detalla el numero total de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO en la especializacion de codigo (la poda no incluye fine-tuning).

## Capacidades

- Generacion de codigo en multiples lenguajes, con calidad medida en HumanEval+, MBPP+ y en un benchmark autonomo multi-fichero de 23 comprobaciones (BIM).
- Modo razonamiento (thinking) activable con `--reasoning-format deepseek` en llama-server.
- Soporte de tool calling y function calling mediante plantillas `--jinja`.
- Ejecucion de agentes autonomos y razonamiento multi-paso: el autor reporta 21/23 en BIM con REAP25 y evaluaciones especificas de REAP40.
- Contexto largo: configuracion documentada con `-c 65536` en 16 GB y `-c 131072` en 24 GB.
- Especializacion en trayectorias SWE agenticas (depuracion, escritura de tests, ficheros multiples).
- Capacidades de chat conversacional (`conversational` en tags).
- No soporta vision ni audio: los tensores multimodales fueron eliminados.

## Casos de uso

- Asistente de autocompletado y generacion de codigo en IDE: el modelo responde con calidad HumanEval 91,5 % en Q6_K y encaja en GPU de 24 GB con PLE en CPU, lo que permite desplegarlo en estaciones de trabajo sin cluster.
- Agentes autonomos de resolucion de problemas SWE: las 23 comprobaciones del benchmark BIM a 128K contexto y en modo thinking demuestran viabilidad para pipelines que escriben tests, depuran y documentan.
- Generacion de tests unitarios en CI/CD: con tool calling via `--jinja` y contexto de 64K-128K, el modelo puede leer un repositorio y proponer pruebas ejecutables.
- Revision de codigo automatizada en PRs: la ventana larga permite cargar diffs extensos y ficheros relacionados; la especializacion en codigo reduce falsos positivos frente a modelos generalistas.
- Despliegue en servidores con GPU L4 o RTX 4090 (24 GB): el autor verifico el modelo en NVIDIA L4 24GB con 48,6 tok/s a 16K, adecuado para uso interactivo.
- Prototipado de copilotos internos con cuantizacion Q4_K_M en 16 GB: 13,6 GiB de VRAM efectiva y 27,72 GB en disco permiten ejecutar en GPUs de consumo alto.
- Evaluacion comparativa de tecnicas de poda: la familia REAP25/40/50 y PQEP50 permite estudiar el trade-off calidad/VRAM/tokens con harness reproducible (repositorio publico del autor).

## Benchmarks y rendimiento

Evaluacion Iso-VRAM del autor en NVIDIA L4 24GB, EvalPlus a 16K de contexto, modo non-thinking greedy (`temp=0.0`):

| Modelo | Nivel | Expertos | Disco (GB) | VRAM (16K) | tok/s | Smoke Tok | HumanEval | HumanEval+ | MBPP | MBPP+ | Tokens MBPP (media) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-PQEP50 (Q5_K_M, 2-step) | 16 GB | 128 (-50%) | 27,64 | 13,09 GiB | 53,6 | 1.890 | 90,2 % | 85,4 % | 84,9 % | 72,0 % | 120.218 (318,0) |
| Qwen4-REAP50 (Q5_K_M) | 16 GB | 128 (-50%) | 28,92 | 13,09 GiB | 67,0 | 1.114 | 87,8 % | 84,8 % | 83,9 % | 70,6 % | 130.851 (346,2) |
| Qwen4-Unpruned (UD-IQ2_XS) | 16 GB | 256 (0%) | 24,47 | 12,13 GiB | 52,9 | 1.576 | 92,7 % | 88,4 % | 85,2 % | 67,7 % | 170.577 (451,3) |
| Qwen4-REAP25 (Q5_K_M) | 24 GB | 192 (-25%) | 34,65 | 18,43 GiB | 51,7 | 1.671 | 92,1 % | 87,2 % | 87,3 % | 73,5 % | 135.741 (359,1) |
| **Qwen4-REAP40 (Q6_K)** | **24 GB** | **154 (-40%)** | **40,04** | **17,42 GiB** | **48,6** | **1.112** | **91,5 %** | **86,0 %** | **87,0 %** | **73,0 %** | **94.479 (249,9)** |
| Qwen4-REAP50 (Q8_0) | 24 GB | 128 (-50%) | 41,92 | 19,06 GiB | 44,1 | 1.163 | 91,5 % | 87,8 % | 84,7 % | 70,6 % | 150.312 (397,7) |
| Qwen4-Unpruned (UD-Q3_K_XL) | 24 GB | 256 (0%) | 30,88 | 18,10 GiB | 49,6 | 1.678 | 91,5 % | 89,0 % | 88,1 % | 73,3 % | 137.130 (362,8) |

El autor destaca que REAP40 en Q6_K reduce un 31 % los tokens generados en MBPP frente al modelo sin podar y es el mejor en eficiencia entre los niveles de 24 GB. El benchmark de agentes autonomos (BIM, 128K, thinking) solo cita el 21/23 de REAP25; los resultados completos de REAP40 en BIM no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM efectiva estimada (PLE/Engram en CPU, recomendado): ~13,6 GiB (Q4_K_M), ~15,8 GiB (Q5_K_M), ~18,3 GiB (Q6_K), ~23,7 GiB (Q8_0). Las cifras exactas del benchmark en L4 24GB son 13,09 GiB para REAP50 Q5_K_M y 17,42 GiB para REAP40 Q6_K a 16K.
- Disco: 27,72 GB (Q4_K_M), 31,25 GB (Q5_K_M), 40,04 GB (Q6_K), 45,41 GB (Q8_0).
- GPU recomendadas: NVIDIA L4 24GB (verificado por el autor), GPUs de 24 GB como RTX 4090 o A10, GPUs de 16 GB para Q4_K_M, Mac 48 GB para Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090/4080 de 16-24 GB con PLE en CPU.
- Despliegue: llama.cpp (`llama-server`) con `-ngl 99`, `-ctk q8_0 -ctv q8_0`, `--jinja`, `--reasoning-format deepseek`, `--load-mode mmap --lazy-mode on` y `-ot per_layer_token_embd=CPU`. Tambien compatible con Ollama al ser GGUF; vLLM y TGI no estan documentados para este formato en la model card.
- Throughput medido: 48,6 tok/s a 16K en L4 24GB (Q6_K, REAP40); 67,0 tok/s para REAP50 Q5_K_M.
- Latencia no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Expertos | Backbone | Disco Q6/Q5 (GB) | VRAM (16K) | HumanEval | HumanEval+ | MBPP+ | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Qwen4-REAP40 (Q6_K) | 154 (-40%) | 22,14B | 40,04 | 17,42 GiB | 91,5 % | 86,0 % | 73,0 % | Apache 2.0 |
| Qwen4-REAP25 (Q5_K_M) | 192 (-25%) | 26,98B | 34,65 | 18,43 GiB | 92,1 % | 87,2 % | 73,5 % | Apache 2.0 |
| Qwen4-REAP50 (Q5_K_M) | 128 (-50%) | 18,92B | 28,92 | 13,09 GiB | 87,8 % | 84,8 % | 70,6 % | Apache 2.0 |
| Qwen4-PQEP50 (Q5_K_M, 2-step) | 128 (-50%) | 18,92B | 27,64 | 13,09 GiB | 90,2 % | 85,4 % | 72,0 % | Apache 2.0 |
| Qwen4-Unpruned (UD-Q3_K_XL) | 256 (0%) | 35,0B | 30,88 | 18,10 GiB | 91,5 % | 89,0 % | 73,3 % | Apache 2.0 |

Todas las variantes comparadas proceden de la misma familia publicada por el autor y derivan de Qwen/Qwen4-35B-A3B. No se dispone de comparativas frente a modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del 40 % de expertos puede degradar tareas fuera del dominio de codigo y trayectorias SWE usadas para calcular la saliencia; no se reportan evaluaciones en dominios generales.
- Solo texto: los tensores de vision y MTP fueron eliminados, por lo que no soporta imagenes ni multi-token prediction.
- Riesgo de alucinacion inherente a modelos generativos de codigo; la evaluacion del autor es greedy sin penalizacion, sin tests de robustez frente a prompts adversarios.
- La tabla PLE/Engram de 20,48B parametros debe quedar fuera de GPU (`-ot per_layer_token_embd=CPU`); si se carga en GPU el consumo real sube a ~14-23 GB adicionales y puede no caber en tarjetas de 24 GB.
- Sin cuantizacion de imatrix segun el autor; algunas cuantizaciones pueden ser suboptimas frente a versiones con imatrix.
- Los resultados de benchmark son del autor en un unico entorno (NVIDIA L4 24GB, llama.cpp) y no han sido replicados de forma independiente.
- El benchmark de agentes autonomos BIM no publica resultados completos de REAP40 en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, siempre que se mantengan los avisos de atribucion.
- Los metadatos del Hub reportan 42,68B parametros totales, lo que puede confundir a herramientas de estimacion de VRAM; el backbone GPU real es 22,14B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante PQEP50: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Variante REAP50 (model card de referencia con benchmarks completos): https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Variante REAP25: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Dataset de saliencia REAP: https://huggingface.co/datasets/brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency
- Codigo y notebooks del laboratorio: https://github.com/kishorsharma/qwen-coding-model
