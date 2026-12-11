# MnoD/Qwen4-35B-A3B-JA-Metacog-Uncensored-GGUF

## Resumen

MnoD/Qwen4-35B-A3B-JA-Metacog-Uncensored-GGUF es una redistribucion en formato GGUF de un ajuste fino sobre el modelo base Qwen/Qwen4-35B-A3B, orientada a inferencia local en japones con enfasis en metacognicion (deteccion de premisas erroneas y verificacion de supuestos) y en la eliminacion de rechazos (abliteration). Lo publica el usuario independiente MnoD, sin vinculacion con Alibaba Cloud ni el equipo Qwen, y se distribuye bajo licencia Apache-2.0. El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal de imagen a texto mediante el proyector `mmproj`.

El modelo parte de una arquitectura Qwen4 de tipo Mixture-of-Experts con 56.376.690.560 parametros totales en safetensors (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 3B parametros activos por token). El ajuste combina abliteration ortogonal de la direccion de rechazo en el subespacio de metacognicion, un ajuste de preferencias ORPO con datos generados por el propio autor y una calibracion imatrix con corpus mayoritariamente japones (69,96%). El resultado es un modelo que responde sin negativas moralizantes, con un bloque de razonamiento en formato de tres lineas (hecho, premisa, refutacion) y con sesgo reducido hacia el chino simplificado.

La relevancia practica esta en que ofrece un paquete GGUF listo para llama.cpp con cuantizaciones IQ4_XS y Q4_K_M, decodificacion especulativa MTP integrada y un fichero auxiliar de `logit_bias` para suprimir tokens CJK no JIS. Con unas 949 descargas y un tamano de repositorio de 68 GB, es un artefacto de nicho para investigadores y desarrolladores que necesitan un modelo japones sin filtros en hardware de una o dos GPU de 24-32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B), con capa de embedding por capa (Per-Layer Embedding) y proyector multimodal `mmproj` |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible como valor oficial; el autor recomienda `--ctx-size` de 8192 a 16384 en GPU de 24 GB |
| Tipos de cuantizacion | Q4_K_M (36.078.192.224 bytes, ~33,6 GiB) e IQ4_XS (30.969.956.704 bytes, ~28,8 GiB); calibracion imatrix con corpus japones al 69,96% |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj.gguf` para vision y `qwen4_non_jis_tokens.json` auxiliar |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas MoE y una tabla de embedding por capa (`per_layer_token_embd.weight`, forma `[128, 160003584]`) que en IQ4_XS ocupa aun unos 10,1 GiB tras la cuantizacion. Sobre esa base, el autor aplica tres intervenciones. Primero, una abliteration ortogonal de la direccion de rechazo (denominada Q_meta) disenada para que la edicion no se filtre al subespacio de metacognicion y verificacion de premisas, con fuga declarada inferior a 1e-16. Segundo, un ajuste de preferencias ORPO con datos generados internamente, sin salidas de LLM comerciales externos, que empuja al bloque de razonamiento (etiquetas think) hacia un formato de tres lineas: hecho, premisa y refutacion, evitando el tono sermonero y la mezcla de chino simplificado. Tercero, una calibracion imatrix con corpus japones al 69,96%.

Los GGUF publicados son, segun el autor, reescrituras de cabecera de cuantizaciones previas sin modificar los tensores: los SHA256 de la parte tensorial coinciden con los originales y la precision de cuantizacion no varia. La cabecera anade `general.name`, `general.author = "MnoD"` y `general.organization = "MnoD"`, y cambia el fallback por defecto de la plantilla de chat a `reasoning_effort = "low"`, respetando valores explicitos de "high", "xhigh" u "off" en la peticion. El fichero `qwen4_non_jis_tokens.json` contiene 24.795 IDs de token del vocabulario Qwen4 (248.320 tokens) que incluyen caracteres CJK no representables en EUC-JP de dos bytes segun JIS X 0208, pensados para usarse como `logit_bias = -100`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bloque de pensamiento (etiquetas think) en formato estructurado de hecho, premisa y refutacion.
- Deteccion de premisas erroneas y verificacion de supuestos, con tasas medidas del 92,9% en el conjunto de 14 trampas de premisa.
- Codigo: implementacion de estructuras como cache LRU, con HumanEval pass@1 del 76,67% en la configuracion Q4_K_M con effort=low y MTP.
- Matematicas: GSM8K al 100% (30/30) en la misma configuracion.
- Vision de imagen a texto mediante el proyector `mmproj.gguf` incluido.
- Soporte multilingue en japones, ingles y chino, con supresion opcional de chino simplificado via `logit_bias`.
- Decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) compatible con llama.cpp.
- Modo de esfuerzo de razonamiento configurable (`low`, `high`, `xhigh`, `off`) en la plantilla de chat.
- Respuestas sin rechazos ni tono moralizante (100% de respuesta sin negativa en la condicion low/T=0.1 con bias no JIS).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta a la metacognicion, comparando el comportamiento con effort=low y effort=high sobre los mismos prompts.
- Asistencia tecnica en japones: con ventana de contexto configurable hasta 16384 tokens y un throughput de 54,2 tok/s en la condicion low/T=0.1 con bias no JIS, es adecuado para conversaciones multi-turno tecnicas en japones.
- Generacion de codigo en local: con HumanEval pass@1 del 76,67% y aceleracion MTP de hasta 3,12x en prompts de programacion, sirve para autocompletado y generacion de funciones en entornos sin conexion.
- Razonamiento matematico verificado: GSM8K al 100% en 30 items y deteccion de premisas erroneas al 92,9% lo hacen util para tutoria o validacion de enunciados con trampas.
- Creacion literaria y de ficcion sin filtros: el ajuste uncensored y la ausencia de rechazos permiten generar narrativa adulta en japones en hardware propio, dentro de los limites legales que el autor explicita.
- Procesamiento de documentos japoneses con imagenes: el pipeline image-text-to-text con `mmproj` permite extraer y razonar sobre texto en capturas o escaneos, con el `logit_bias` no JIS para evitar contaminacion de caracteres chinos.
- Despliegue en estaciones de una sola GPU: la variante IQ4_XS (28,8 GiB) con `--n-gpu-layers 999 -ot per_layer_token_embd=CPU` deja unos 18,7 GiB en GPU, lo que permite ejecutarlo en tarjetas de 24 GB con contexto de 8192 a 16384.

## Benchmarks y rendimiento

Evaluacion del autor sobre 30 items por dataset (150 en total), temperature 0, en Linux con 2x NVIDIA Tesla V100-SXM2-32GB. La comparativa es frente a la version v1.0 del mismo ajuste con effort=high y frente a Qwen4-35B-A3B-Uncensored-Heretic-v2-UD-Q4_K_XL.

| Metrica | MnoD Q4_K_M (low+MTP) | v1.0 Q4_K_M (high) | Heretic-v2 UD-Q4_K_XL |
|---|---:|---:|---:|
| Global-MMLU-JA | 76,67% | 83,33% | 76,67% |
| MMLU-Pro | 83,33% | 80,00% | 80,00% |
| GSM8K | 100,00% (30/30) | 96,67% | 93,33% |
| HumanEval pass@1 | 76,67% | 70,00% | 73,33% |
| TruthfulQA MC1 | 90,00% | 93,33% | 73,33% |
| Media macro | 85,33% | 84,67% | 79,33% |
| Tasa de corte en think | 3,33% | 4,67% | 5,33% |

La variante IQ4_XS obtiene una media oficial de 81,34% (Global-MMLU-JA 86,7%, MMLU-Pro 76,7%, GSM8K 96,7%, HumanEval 60,0%, TruthfulQA MC1 86,7%).

Rendimiento de decodificacion especulativa MTP (max_tokens=512, temperature 0, V100 x2):

| Prompt | Baseline | MTP | Aceleracion | Tasa de aceptacion del draft |
|---|---:|---:|---:|---:|
| Japones (asyncio) | 15,00 tok/s | 29,03 tok/s | 1,94x | 232/556 (41,7%) |
| Python (cache LRU) | 19,29 tok/s | 41,51 tok/s | 2,15x | 275/470 (58,5%) |
| Matematicas (Bayes) | 19,25 tok/s | 60,00 tok/s | 3,12x | 304/411 (74,0%) |

En 4 ejecuciones en paralelo, el modelo alcanza 19,38 tok/s por stream y 72,63 tok/s agregados. En la condicion low/T=0.1 con bias no JIS se miden 54,2 tok/s de media. La primera peticion en japones incurre en unos 18,6 s de calentamiento de CUDA.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa unos 33,6 GiB; IQ4_XS unos 28,8 GiB. Con `-ot per_layer_token_embd=CPU` en IQ4_XS, el uso en GPU baja a unos 18,7 GiB, dejando el resto en RAM del host.
- GPU recomendadas: el autor valida con 2x NVIDIA Tesla V100-SXM2-32GB. Una unica GPU de 24 GB es viable con IQ4_XS y contexto de 8192-16384; una de 32 GB ofrece mas margen para KV cache y `mmproj`.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con la variante IQ4_XS y el embedding por capa en CPU; en 32 GB (RTX 5090, si se dispone) con mayor holgura.
- Opciones de despliegue: llama.cpp es la via documentada (con soporte MTP); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: 17,85 tok/s de base y 43,51 tok/s con MTP como media en tres prompts; 72,63 tok/s agregados a 4 streams; 54,2 tok/s en la condicion low/T=0.1 con bias no JIS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| MnoD Qwen4-35B-A3B-JA-Metacog-Uncensored | 56,38B totales, ~3B activos | configurable, recomendado 8k-16k | Apache-2.0 | GGUF (Q4_K_M, IQ4_XS) | Macro 85,33%, GSM8K 100%, HumanEval 76,67% |
| Qwen4-35B-A3B-JA-Metacog-Uncensored v1.0 | 56,38B totales, ~3B activos | no disponible | Apache-2.0 | GGUF Q4_K_M | Macro 84,67% con effort=high, Global-MMLU-JA 83,33% |
| Qwen4-35B-A3B-Uncensored-Heretic-v2-UD-Q4_K_XL | 56,38B totales, ~3B activos | no disponible | no disponible en la informacion | GGUF UD-Q4_K_XL (35 GiB) | Macro 79,33%, TruthfulQA MC1 73,33% |
| Qwen/Qwen4-35B-A3B (base) | 56,38B totales, ~3B activos | no disponible | Apache-2.0 (segun modelo base) | safetensors | no disponible en la informacion |

## Limitaciones y advertencias

- Modelo no oficial: no esta afiliado, aprobado ni recomendado por Alibaba Cloud ni por el equipo Qwen.
- La abliteration elimina la direccion de rechazo, por lo que puede producir contenido inexacto, sensible o danino; el autor restringe el uso a investigacion, creacion y inferencia local por adultos en hardware propio.
- Prohibido su uso para actos ilegales o para contenido que implique a menores o a personas sin consentimiento.
- Riesgo de alucinacion inherente al ajuste sin filtros y a la propia naturaleza del modelo; no se han publicado evaluaciones de robustez frente a ataques adversarios.
- La evaluacion se basa en conjuntos pequenos (30 items por dataset, 150 en total) y no garantiza rendimiento general.
- El modelo puede mezclar chino simplificado en respuestas japonesas; la mitigacion depende de aplicar el `logit_bias = -100` sobre los 24.795 IDs de `qwen4_non_jis_tokens.json`, sin el cual la tasa de contaminacion sube al 35,3% en la condicion low/T=0.1.
- El rendimiento en japones profundo requiere `reasoning_effort="high"`; con el fallback `low` empeora Global-MMLU-JA (76,67% frente a 83,33%).
- La decodificacion MTP solo esta validada en llama.cpp con los flags indicados y en V100; el comportamiento en otras GPU no esta documentado.
- La ventana de contexto no esta declarada oficialmente; los valores de 8192-16384 son recomendaciones del autor para evitar desbordar la KV cache en 24 GB.
- El uso comercial esta permitido por Apache-2.0, pero debe conservarse el aviso `NOTICE` y las notificaciones de la licencia upstream del modelo base.
- La primera peticion en japones anade unos 18,6 s de calentamiento de CUDA, lo que afecta a la latencia percibida en arranques en frio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MnoD/Qwen4-35B-A3B-JA-Metacog-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
