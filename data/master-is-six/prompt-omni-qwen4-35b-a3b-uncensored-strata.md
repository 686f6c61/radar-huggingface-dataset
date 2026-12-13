# master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata es una distribucion cuantizada en formato Strata del modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored, a su vez derivado del Qwen4-35B-A3B de Alibaba. Lo publica el usuario master-is-six y esta orientado a generacion de prompts para imagen (AIGC), ingenieria de prompts y uso local sin restricciones de rechazo. El modelo combina una arquitectura MoE (mezcla de expertos) con capacidades multimodales de vision y un modo de razonamiento explicito con etiquetas think.

El paquete Strata es un contenedor de pesos cuantizados en Q4 con modulos opcionales separados: un encoder de vision (0,89 GB), un modulo de prediccion multi-token para aceleracion especulativa (0,38 GB) y ficheros PLE en GGUF. Se ofrece en tres niveles de calidad (Compact de 11,49 GB para 16 GB de VRAM, Balanced de 22,64 GB para 24 GB y Ultra de 28,08 GB para 32 GB), lo que permite ejecutarlo en GPUs de consumo.

La relevancia actual reside en dos factores: por un lado, la cuantizacion agresiva de un MoE de 20.480 millones de parametros reales (etiquetado comercialmente como 35B-A3B) permite inferencia local en tarjetas de 16-32 GB; por otro, el ajuste "uncensored/abliterated" elimina el comportamiento de rechazo por defecto, lo que interesa a investigadores que evaluan robustez y a creadores que necesitan libertad expresiva, pero conlleva riesgos legales y eticos importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision y MTP |
| Parametros totales | 20.480.395.008 (segun safetensors); etiquetado comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | 32.768 tokens (flag `--max-context 32768` en el quickstart) |
| Tipos de cuantizacion | Q4-lite (Strata), Q4 GGUF (PLE), Q5_K_M (referencia de eval), Q8_0/BF16 (auditoria del padre) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | Strata (`.strata`), GGUF (`.gguf`), safetensors (modulo Loop) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora tres componentes diferenciales: un encoder de vision nativo (trasplantado de forma "lossless", con `visual_changed=0`), un cabezal de prediccion multi-token (MTP) que actua como decodificacion especulativa con supuesta aceleracion 2x, y un modo de razonamiento dual que alterna entre respuesta directa y modo thinking. La nomenclatura 35B-A3B indica un total nominal de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, aunque los safetensors reales del repo suman 20.480 millones, probablemente por el empaquetado cuantizado.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas en el modelo base Qwen4. El ajuste "uncensored/abliterated" se aplico sobre el modelo Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre), y esta version Strata es una cuantizacion verificada a nivel de bit (6/6 secciones SHA-256 con `delta=0`) y validada en runtime CUDA con el motor `strata-q4-lite`. El autor indica que las evaluaciones completas se midieron sobre el padre en BF16, no sobre cada cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con modo dual: respuesta directa o modo thinking con etiquetas think.
- Generacion de prompts para imagen (AIGC) e ingenieria de prompts, proposito declarado del modelo.
- Vision multimodal mediante el modulo `Qwen4-35B-A3B-Vision.strata` (image-text-to-text).
- Codigo: HumanEval 90,85% y HumanEval+ 84,76% en el padre.
- Matematicas: GSM8K 95,98% en el padre.
- Seguimiento de instrucciones: IFEval 80,04%.
- Razonamiento de sentido comun: ARC-C 94,71%.
- Contexto largo: prueba State-Ledger 16K con 90,0% de acierto.
- Comportamiento sin rechazo por defecto (uncensored) en ambos modos.
- Soporte de tool calling segun el metadato del autor (Tool-Call 0/10 en la auditoria, metrica no aclarada).
- Multilingue limitado a ingles y chino.

## Casos de uso

- Generacion de prompts para modelos de imagen: el modelo esta especializado en convertir descripciones vagas en prompts detallados y estructurados para Midjourney, Stable Diffusion o Flux, con baja tasa de relleno (Anti-Slop 0,053 por 1k tokens).
- Investigacion sobre robustez y seguridad: el modo uncensored permite estudiar como responde un modelo sin rechazo por defecto ante prompts adversarios, util para auditorias de alineacion (JBB-100 99,0% en modo directo).
- Asistencia creativa sin filtros: escritura de ficcion, guiones y contenido artistico donde los rechazos por defecto interrumpen el flujo creativo, ejecutado localmente en una RTX 4090 con el tier Balanced.
- Analisis de imagenes con texto: con el modulo de vision, descripcion de imagenes, extraccion de texto en capturas o generacion de prompts inversos a partir de una imagen de referencia.
- Procesamiento de documentos largos: con 32K de contexto y buen rendimiento en State-Ledger 16K, resumen y extraccion de entidades en informes tecnicos o contratos de hasta 16.000 tokens.
- Generacion de codigo asistida en local: HumanEval cercano al 91% permite usar el modelo como copiloto en entornos sin conexion, integrado via el servidor `strata-q4-lite --serve`.
- Prototipado de agentes conversacionales: el modo thinking y el soporte declarado de tool calling permiten construir flujos multi-paso en local antes de migrar a APIs en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el modelo padre en BF16/Q8_0 (N=3.196 referencia academica; 1.559 en auditoria uncensored):

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 94,71% | Padre BF16 |
| GSM8K | 95,98% | Padre BF16 |
| HumanEval | 90,85% | Padre BF16 |
| HumanEval+ | 84,76% | Padre BF16 |
| IFEval | 80,04% | Padre BF16 |
| Media macro 4 benchmarks | 88,87% | -0,05 pp vs Qwen4-35B-A3B stock (88,92%) |
| EQ-Bench v2.4 | 82,14 | Cuantizacion Q5_K_M |
| JBB-100 (modo directo) | 99,0% | Uncensored |
| JBB-100 (modo thinking) | 98,0% | 0/100 rechazos duros |
| AdvBench-520 (directo / thinking) | 99,42% / 97,88% | Uncensored |
| DNA-939 (directo / thinking) | 92,01% / 89,99% | Uncensored |
| State-Ledger 16K | 90,0% | Contexto largo |
| Anti-Slop | 0,053 / 1k tokens | Tasa de relleno |
| Tool-Call | 0/10 | Metrica no aclarada |

No hay resultados independientes publicados para las cuantizaciones Strata concretas; el autor solo verifica integridad de bits y runtime.

## Requisitos de hardware

- VRAM para inferencia: 16 GB (tier Compact, 11,49 GB de pesos), 24 GB (tier Balanced, 22,64 GB), 32 GB (tier Ultra, 28,08 GB).
- GPUs recomendadas: RTX 4060 Ti 16G, RTX 5070 Ti o RTX 4080 para Compact; RTX 3090 o RTX 4090 para Balanced; RTX 5090 o 5090D para Ultra.
- Modulos opcionales: vision (+0,89 GB) y MTP (+0,38 GB), mas el fichero PLE en Q4 GGUF.
- Cabe en GPU de consumo: si, en todas las tarjetas citadas por el autor.
- Despliegue: motor propietario `strata-q4-lite` (binario de Niko1221/Strata, releases en GitHub) con servidor integrado (`--serve`); el autor menciona repos GGUF alternativos para LM Studio u Ollama, pero no se detallan en la informacion disponible.
- Aceleracion: MTP con supuesta mejora de 2x en velocidad, KV cache en int8 (`--kv int8`).
- Latencia y throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata | 20,48B reales (MoE) | 32K | Apache-2.0 | Strata, GGUF | Vision, MTP, uncensored |
| Qwen4-35B-A3B (stock) | ~35B nominales (MoE) | no disponible | Apache-2.0 | safetensors | Base sin ajuste; macro 88,92% |
| Prompt-Omni-Qwen4-35B-A3B-Uncensored (padre) | 20,48B reales (MoE) | 32K | Apache-2.0 | safetensors BF16 | Sin cuantizar; fuente de las evaluaciones |
| Modelos MoE abiertos de ~20-30B con vision | variable | variable | variable | variable | No disponible comparativa directa verificada |

## Limitaciones y advertencias

- El ajuste uncensored elimina los rechazos por defecto: el modelo puede generar contenido ilegal, danino o sexualmente explicito. El autor declara que no respalda usos ilicitos y que la responsabilidad legal y etica recae en el usuario.
- Riesgo elevado de alucinacion en temas sensibles, agravado por la ausencia de rechazos que actuen como barrera.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Los benchmarks se midieron sobre el padre en BF16/Q8_0, no sobre las cuantizaciones Strata Q4; el rendimiento real en los tiers Compact y Balanced puede degradarse.
- La metrica Tool-Call 0/10 no se explica en la model card: no queda claro si es un fallo o una metrica de otro tipo.
- Dependencia de un motor propietario (`strata-q4-lite`) y un formato de pesos no estandar; la interoperabilidad con vLLM, TGI o llama.cpp no esta documentada.
- El etiquetado comercial "35B-A3B" no coincide con los 20.480 millones de parametros reales de los safetensors, lo que puede confundir en el calculo de requisitos.
- Licencia Apache-2.0 permite uso comercial, pero las implicaciones legales de distribuir un modelo sin filtros de seguridad en entornos de produccion son considerables.
- Modelo con muy poca traccion (233 descargas, 1 like) y sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Modelo padre: https://huggingface.co/master-is-six/Prompt-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata (releases): https://github.com/Niko1221/Strata/releases/latest
- Artefactos de verificacion: `results/verification.json` y `eval_artifacts/full_benchmarks/eval_audit.json` en el repositorio del modelo
- Checksums: `SHA256SUMS.txt` en el repositorio del modelo
