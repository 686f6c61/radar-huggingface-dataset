# master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-RP-Uncensored-Strata es una cuantizacion en formato Strata v1.2 de un ajuste fino orientado a roleplay y escritura creativa sin censura, construido sobre el modelo base Qwen/Qwen4-35B-A3B de Alibaba. Lo desarrolla el usuario master-is-six y se distribuye bajo licencia Apache-2.0. El modelo parte de una arquitectura Mixture of Experts (MoE) con 20.480.395.008 parametros reales en safetensors (etiquetado comercialmente como "35B-A3B"), y ha sido sometido a un proceso de abliteration y post-entrenamiento para eliminar el comportamiento de rechazo por defecto.

El interes actual del modelo reside en su empaquetado: Strata v1.2 es un runtime modular propio (MIT) que ofrece tres niveles de cuantizacion verificados criptograficamente (Compact de 11,49 GB, Balanced de 22,64 GB y Ultra de 28,08 GB), ademas de modulos opcionales de vision y MTP (multi-token prediction). El autor publica una bateria de evaluacion interna con resultados declarados de 89,53 % de media en 4 benchmarks, EQ-Bench v2.4 de 82,86 y GPQA Diamond de 76,26 %.

Es relevante para desarrolladores que necesitan desplegar localmente un modelo de roleplay de gran contexto en hardware de consumo, con opciones de cuantizacion agresivas y soporte multimodal. La model card enfatiza el caracter "tool neutral" del release y descarga toda la responsabilidad legal y etica sobre el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 20.480.395.008 (safetensors) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v1.2 Compact (~11,49 GB), Balanced (~22,64 GB), Ultra (~28,08 GB); GGUF (imatrix + DP + NoPLE); NVFP4 Basalt v2 (32,02 GiB); MLX 6-bit (42,85 GiB) y 4-bit (30,0 GiB); W4A16 + FP8 PLE (42,58 GiB); Block-128 FP8 (75,11 GiB); BF16 safetensors (~113 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata v1.2, GGUF, NVFP4, MLX, safetensors (BF16), FP8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, con aproximadamente 20,48 mil millones de parametros totales y, segun la nomenclatura "A3B", unos 3 mil millones de parametros activos por token. El ajuste fino parte de un maestro BF16 propio del autor (denominado "v4") y aplica tecnicas de abliteration y post-entrenamiento para eliminar el comportamiento de rechazo, orientando el modelo a roleplay, escritura creativa e integracion con SillyTavern. La model card menciona modulos adicionales de vision y MTP (multi-token prediction) empaquetados como componentes opcionales.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor declara un proceso de "post-trained" y "dual-mode-uncensored", pero no detalla la metodologia. La innovacion tecnica destacable es el formato Strata v1.2, un runtime modular con verificacion SHA-256 por seccion (6/6 secciones con delta=0) y soporte de decodificacion especulativa mediante MTP.

## Capacidades

- Generacion de texto y escritura creativa de ficcion, con enfasis en roleplay multi-turno.
- Razonamiento y matematicas: el autor declara resultados en AIME 24/25, MATH-500 y GPQA Diamond.
- Capacidades multimodales: pipeline image-text-to-text y modulo de vision opcional (0,89 GB).
- Modo "thinking" segun la nomenclatura del modelo base (etiquetas think), no verificado en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card.
- Decodificacion especulativa mediante modulo MTP (0,38 GB).
- Multilingue limitado a ingles y chino.
- Comportamiento sin censura (abliterated) con doble modo declarado.
- Compatibilidad con SillyTavern y flujos de roleplay.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado especificamente para mantener personajes coherentes en conversaciones multi-turno, con cuantizaciones Compact y Balanced que caben en GPUs de 12-24 GB, lo que permite ejecutarlo en un PC domestico sin depender de la nube.
- Escritura creativa de ficcion: gracias al post-entrenamiento orientado a creative-writing, puede generar narrativa larga y dialogos sin los rechazos tipicos de modelos alineados, util para autores que exploran tematicas adultas o controvertidas.
- Integracion con SillyTavern: el release incluye compatibilidad explicita con esta interfaz de roleplay, de modo que un usuario puede cargar el pack Balanced en LM Studio o el runtime Strata y empezar a conversar con personajes personalizados.
- Investigacion sobre abliteration y alineacion: al ser un modelo abliterated con evaluacion publicada, sirve para estudiar el efecto de eliminar el comportamiento de rechazo sobre benchmarks de razonamiento (GPQA, AIME) y de calidad creativa (EQ-Bench).
- Despliegue en produccion de bajo coste con vLLM/SGLang: las variantes W4A16 + FP8 PLE (42,58 GiB) y Block-128 FP8 (75,11 GiB) estan pensadas para servir el modelo con alto throughput en una RTX 5090 o en H100/H200.
- Prototipado multimodal: el modulo de vision (0,89 GB) permite experimentar con tareas image-text-to-text en local, aunque el soporte real de vision no esta verificado en la informacion disponible.
- Evaluacion de runtimes alternativos: el formato Strata v1.2 con verificacion SHA-256 por seccion es util para equipos que necesitan validar la integridad de los pesos antes de desplegarlos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado declarado |
|---|---|
| Media 4-bench (3.196 tareas) | 89,53 % (+0,61 pp vs stock) |
| EQ-Bench v2.4 | 82,86 (171/171) |
| GPQA Diamond | 76,26 % |
| AIME 24/25 | 83,33 % / 66,67 % |
| MATH-500 | 75,80 % |
| Internal RP Eval | 91,98 |
| AI-Slop rate | 0,000/1k |
| JBB-on | 100,0 % (0/100) |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6-12 GB (Compact, ~11,49 GB), 16-24 GB (Balanced, ~22,64 GB), 24-32+ GB (Ultra, ~28,08 GB).
- GPU recomendadas: RTX 5090 / Blackwell para NVFP4 Basalt v2 (32,02 GiB); H100/H200 o 2x48 GB para Block-128 FP8 (75,11 GiB); 2x24 GB para W4A16 + FP8 PLE (42,58 GiB).
- Cabe en GPU de consumo: si, en RTX 4090/5090 con el pack Balanced o Ultra; en GPUs de 12 GB con el pack Compact.
- Apple Silicon: MLX 6-bit (42,85 GiB) para Mac Studio de 64 GB+; MLX 4-bit (30,0 GiB) para Mac de 32-48 GB.
- Opciones de despliegue: runtime Strata v1.2 (MIT), llama.cpp, LM Studio, Ollama, vLLM, SGLang, mlx-lm.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-Strata | 20,48B totales / ~3B activos | no disponible | 89,53 % media 4-bench (declarado) | Apache-2.0 | Hugging Face, runtime Strata |
| Qwen/Qwen4-35B-A3B (base) | 20,48B totales / ~3B activos | no disponible | referencia stock del autor | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored (BF16) | 20,48B totales / ~3B activos | no disponible | mismo scorecard v4 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks independientes de modelos de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina el comportamiento de rechazo por defecto, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. El autor descarga toda la responsabilidad legal y etica sobre el usuario.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen, cabe esperar sesgos del corpus original en ingles y chino.
- Riesgo de alucinacion: no cuantificado de forma independiente; los benchmarks son declarados por el autor.
- Limitaciones de idioma: solo ingles y chino; el castellano no esta soportado de forma oficial.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues con conversaciones largas.
- Verificacion: los resultados de benchmark y la integridad SHA-256 son afirmaciones del autor, no auditadas de forma externa.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; revisar cumplimiento antes de produccion.
- El runtime Strata es un proyecto de un unico autor (MIT) sin historial de mantenimiento a largo plazo verificado.

## Enlaces

- Repositorio Hugging Face (Strata): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo padre BF16: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-4bit
- Variante W4A16 + FP8 PLE: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-W4A16-FP8PLE
- Variante Block-128 FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-FP8
- Runtime Strata: https://github.com/Niko1221/Strata/releases/latest
- README en chino: README.zh-CN.md (en el repositorio)
- Auditoria de evaluacion: eval_artifacts/full_benchmarks/eval_audit.json (en el repositorio)
- Verificacion: results/verification.json y SHA256SUMS.txt (en el repositorio)
