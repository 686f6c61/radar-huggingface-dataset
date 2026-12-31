# ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Unbound en formato GGUF es una reedicion cuantizada del modelo MoE de 15.000 millones de parametros totales (2.500 millones activos) afinado por nokeepai a partir de la familia MiniCPM5 de OpenBMB. La cuantizacion la firma ggufvault mediante K-Quants estaticos generados con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), con plantilla de chat ChatML incrustada en cada archivo y ventana de contexto maxima de 524.288 tokens. El modelo resuelve el despliegue local de un MoE de 15B en equipos de consumo, manteniendo el etiquetado think para razonamiento y un modo de thinking desactivable.

Su relevancia practica esta en la combinacion de tres factores: el afinado "Unbound" del autor base mejora metricas del modelo original (por ejemplo, GPQA Diamond pasa del 62,1% al 70,2% y HumanEval Python del 93,9% al 97,0%), los archivos GGUF se ejecutan directamente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin infraestructura adicional, y la precision durante la cuantizacion se ha medido frente al modelo original (KL divergencia de 0,1403 y 94,02% de acuerdo top-1 sobre 37.000 tokens). El repositorio ocupa 12,5 GB y acumula 379 descargas desde su publicacion el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (transformer MoE) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (segun el nombre del modelo) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | Ingles y chino declarados; multilingue (prueba canaria de 8 idiomas: EN, ES, DE, FR, JA, ZH, RU, PT) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base original en safetensors |
| Plantilla de chat | ChatML embebida en el GGUF (formato Qwen, compatible con thinking) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Ajustes de muestreo recomendados | temperature 1.0, top_p 0.95 |
| Tamano del repositorio | 12,5 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (mixture of experts) dentro de la clase `MiniCPM5MoEForCausalLM`, con 15,00B parametros totales y aproximadamente 2,5B activos por token, lo que reduce el coste de inferencia frente a un denso equivalente. La ventana de contexto alcanza 524.288 tokens y la plantilla de chat utiliza el formato ChatML con soporte de etiquetas think para modo de razonamiento activable y desactivable. El autor del afinado no publica en esta ficha los detalles del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; el material disponible solo documenta los resultados comparativos frente al modelo original `openbmb/MiniCPM5-15B-A2.5B`.

La cuantizacion se ha realizado con llama.cpp sobre un corpus de calibracion hibrido propio de ggufvault v6 (`bartowski_v6`) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion) para estratificar chat multiturno, tool calling, cadenas de pensamiento matematicas y codigo. La precision de la cuantizacion Q6_K frente al modelo original se ha medido con un Kl divergencia de 0,1403 y un 94,02% de acuerdo top-1 sobre 37.000 tokens.

## Capacidades

- Generacion de texto conversacional y creativa (roleplay, escritura) con ventana de contexto de 524.288 tokens.
- Razonamiento con modo de thinking activable (etiquetas think), con una tasa de "empty stalls" del 1,43% y de bucles del 1,98% en 2.022 prompts.
- Generacion de codigo: 97,0% pass@1 en HumanEval Python (n=164 con pruebas unitarias).
- Matematicas: 96,0% con thinking activado y 95,5% con thinking desactivado en GSM8K (n=200).
- Tool calling y function calling: 92,0% en BFCL-100 con thinking activado (96% simple, 88% multiple, cero errores de markup), y 63,0% con thinking desactivado; soporta el formato de herramientas en ChatML.
- Agentes y razonamiento multipaso: utilizable para pipelines de agente con llamadas a funciones; los datos del fabricante muestran una tasa del 92,0% en el benchmark de tool calling, pero no se documentan evaluaciones de agente de varios pasos.
- Capacidad multilingue: prueba canaria completa en 8 idiomas (ingles, espanol, aleman, frances, japones, chino, ruso y portugues) con 100,0% de exito, cero respuestas vacias y cero "slips".
- Recuperacion en contexto largo: 100% en Needle-in-a-Haystack a 32K y 64K con 10 profundidades.
- Modo "Unbound": el afinado elimina las reticencias del modelo original, orientado a escritura creativa y conversacion sin censura.

## Casos de uso

- Atencion al cliente automatizada: con 524.288 tokens de contexto, el modelo puede mantener conversaciones multiturno que incluyan historial extenso y documentos de referencia, y despachar consultas mediante tool calling (92% en BFCL-100 con thinking).
- Generacion de codigo en produccion: HumanEval Python al 97,0% pass@1 permite emplearlo en pipelines de revision de codigo, generacion de pruebas y autocompletado en IDE; la cuantizacion Q6_K cabe en GPUs de consumo y la plantilla ChatML esta embebida en el GGUF para integraciones con Open WebUI y LM Studio.
- Agentes con llamadas a funciones en local: el soporte de `<tools>` en ChatML y el 88% en llamadas multiples lo hacen apto para agentes que consultan APIs internas sin exponer datos a terceros.
- Escritura creativa y roleplay: el afinado Unbound elimina las negativas del modelo original, y las graficas del autor reportan puntuaciones de EQ-Bench Creative Writing v3 y RP-Bench Round 4; util para generacion literaria y personajes.
- Razonamiento matematico en tareas academicas o educativas: GSM8K al 96,0% con thinking activado y GPQA Diamond al 70,2%, con el modo think desactivable cuando se necesita baja latencia.
- Recuperacion en corpus largos: Needle-in-a-Haystack al 100% en 32K y 64K permite que el modelo localice pasajes concretos en manuales, bases de codigo o expedientes extensos; util como etapa de preguntas y respuestas sobre documentos de decenas de miles de tokens.
- Asistente en varios idiomas: la prueba canaria con 100% en 8 idiomas (incluido espanol) lo hace apto para atencion multilingue sin modelo separado por idioma.
- Despliegue privado en estacion de trabajo: al ser un MoE con 2,5B parametros activos, la inferencia en llama.cpp o Ollama ofrece consumo reducido por token apto para entornos sin GPU de datacenter.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base `nokeepai/MiniCPM5-15B-A2.5B-Unbound` (cifras previas a la cuantizacion):

| Benchmark | `openbmb/MiniCPM5` stock | `MiniCPM5-15B-A2.5B-Unbound` | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1% (123/198) | 70,2% (139/198) | +8,1 |
| MMLU-Pro (n=200) | 77,5% | 81,0% | +3,5 |
| HumanEval Python (n=164, pruebas unitarias) | 93,9% | 97,0% (159/164 pass@1) | +3,1 |
| GSM8K (thinking ON / OFF, n=200) | 95,0% / — | 96,0% / 95,5% (0% caps) | +1,0 |
| BFCL-100 tool calling (thinking ON / OFF) | — | 92,0% ON (96% simple, 88% mult, 0 errores de markup) / 63,0% OFF | — |
| IFEval strict (n=541) | 88,0% | 84,7% | −3,3 |
| Needle-in-a-Haystack (32K / 64K, 10 profundidades) | — | 100% / 100% | — |
| Prueba canaria 8 idiomas | — | 100,0% (8/8) | — |
| Empty stalls / bucles (n=2.022) | 20,4% | 1,43% / 1,98% | — |
| KL exacto vs stock / acuerdo top-1 (37k tokens) | 0,000 / 100% | 0,1403 / 94,02% | — |

Fidelidad de la cuantizacion (Q6_K): KL de 0,1403 frente al modelo original y 94,02% de acuerdo top-1 sobre 37.000 tokens, ligeramente mejor que Qwen4-Unbound (KL 0,1523) segun el autor.

## Requisitos de hardware

- VRAM estimada: una cuantizacion Q6_K de 15B parametros totales ronda los 12-13 GB en memoria; Q4_K_M se situa en aproximadamente 9-10 GB; Q5_K_M en torno a 10-11 GB. Las cifras exactas por archivo no estan publicadas en la informacion disponible.
- GPU recomendadas: para Q6_K, una RTX 4090 (24 GB) o una A100 40 GB permiten contexto amplio; para Q4_K_M, una RTX 4070 Ti (12 GB) o una RTX 3080 12 GB son suficientes con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores con Q4_K_M y quizas con contexto reducido; el repositorio total de 12,5 GB contiene varios archivos, no solo uno.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repo incluye `tokenizer.chat_template` embebido y es compatible con los endpoints del Hub.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion disponible; la grafica `06_creative_slop_speed.png` del autor base reporta rendimiento en una unica GPU, pero no se dan numeros en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound GGUF (Q6_K) | 15,00B totales, ~2,5B activos | 524.288 | GPQA-D 70,2%, HumanEval 97,0%, BFCL-100 92,0% | Apache 2.0 | GGUF en Hugging Face |
| `openbmb/MiniCPM5-15B-A2.5B` (stock) | 15,00B totales, ~2,5B activos | no disponible | GPQA-D 62,1%, MMLU-Pro 77,5%, HumanEval 93,9%, GSM8K 95,0% | Apache 2.0 | Hugging Face (safetensors) |
| Qwen4-Unbound (referencia citada en la ficha) | no disponible | no disponible | KL 0,1523 frente a stock | no disponible | no disponible |
| Modelos MoE densos de 15B en GGUF (alternativa generica) | ~15B | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de otros modelos comparables fuera de los mencionados para el modelo original y la referencia cruzada a Qwen4-Unbound.

## Limitaciones y advertencias

- El afinado "Unbound" elimina la censura del modelo original; no es adecuado para productos que requieran filtrado de contenido, y puede producir respuestas sesgadas o problematizadas sin avisos.
- El tool calling cae del 92,0% con thinking activado al 63,0% con thinking desactivado: en agentes, mantener thinking ON si la latencia lo permite.
- IFEval strict retrocede 3,3 puntos (84,7% frente al 88,0% del modelo original), por lo que puede incumplir instrucciones formales (formato, longitud, listas) con mayor frecuencia que la version stock.
- El acuerdo top-1 con el modelo original tras la cuantizacion Q6_K es del 94,02%; no es identico al modelo sin cuantizar y no se han publicado metricas de cuantizaciones Q4/Q5 equivalentes para este repo.
- No se documenta el entrenamiento del afinado ni sus datos, por lo que no se puede evaluar riesgo de contaminacion en benchmarks.
- Riesgo de alucinacion: no se informa de pruebas de factualidad especificas; los benchmarks presentados son de razonamiento, codigo y llamadas a funciones, no de QA factual abierto.
- La licencia Apache 2.0 aplica al repositorio y al modelo base; el uso comercial esta permitido, pero la responsabilidad sobre el contenido generado sin censura recae en el operador.
- El soporte de chino e ingles esta verificado; las capacidades en otros idiomas solo se comprueban con una prueba canaria de generacion, sin evaluacion de calidad extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base afinado: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Linea original MiniCPM5: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de cuantizaciones iQuant: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
