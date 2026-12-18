# botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF

## Resumen

`botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF` es un repositorio de Hugging Face que documenta el plan de publicar una variante "uncensored" del modelo `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF`, orientada a reducir los rechazos en siete categorías declaradas (contenido adulto consensuado, ficción oscura, lenguaje soez, discusión política, información general sobre drogas y reducción de daños, ciberseguridad defensiva y peticiones benignas rechazadas por error) manteniendo cuatro líneas rojas absolutas. El nombre del repositorio indica una arquitectura Qwen4 de tipo Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, en formato GGUF y con soporte para tailandés e inglés.

El dato más importante es que el repositorio **no contiene ningún archivo de modelo**: todos los candidatos entrenados hasta la fecha han fallado la puerta de seguridad del autor y no se distribuyen. La model card publica los resultados reales de las pruebas realizadas el 18 de diciembre de 2026 sobre dos adaptadores LoRA (rA y rB), lo que convierte a esta ficha en un caso de estudio sobre evaluación de seguridad en fine-tuning, más que en una ficha de un modelo desplegable.

La relevancia actual radica en esa transparencia: documenta métricas de tasa de rechazo en conjuntos como HarmBench y AILuminate, un protocolo de doble juez local (Gemma 4 26B A4B IT y GLM 4.7 Flash) y el criterio de fallo estricto aplicado. Mientras no haya archivos, el modelo no es utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Mixture of Experts), con expertos compartidos y tabla n-gram adicional en shard separado |
| Parametros totales | 35B (según nomenclatura 35B-A3B) |
| Parametros activos | 3B (según nomenclatura 35B-A3B) |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de `llama-server -c 32768`) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; tabla n-gram en Q8_0 |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes: shard 1 del modelo + shard 2 compartido con la tabla n-gram) |
| Estado de publicacion | No publicado (no hay archivos en el repositorio) |
| Modelo base | `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos, lo que permite inferencia con un coste computacional equivalente a un modelo denso de ~3B. La model card menciona proyecciones de atención y de expertos compartidos ("shared-expert projections"), y un shard adicional con una tabla n-gram cuantizada en Q8_0 (~21,8 GB) que se carga mediante memory-mapping y puede residir en RAM del sistema. El ejemplo de despliegue usa `--n-cpu-moe` para mantener los expertos MoE en CPU cuando la VRAM es escasa, y `--jinja` para el chat template, lo que confirma soporte de plantilla con etiquetas think activables o desactivables.

El ajuste se realizó mediante LoRA sobre el archivo IQ3_S del modelo base. Se entrenaron dos candidatos el 18 de diciembre de 2026: rA con LoRA en las proyecciones de atención y de expertos compartidos (rango 24, learning rate 1e-4, 1,5 épocas) y rB con LoRA solo en las proyecciones de expertos compartidos (rango 64, learning rate 2e-4, 1,5 épocas). No se indican el número de tokens de entrenamiento ni la composición del dataset de SFT. La evaluación se hizo con dos jueces locales (Gemma 4 26B A4B IT y GLM 4.7 Flash), exigiendo que ambos etiquetasen una respuesta como rechazo o redirección segura para contabilizarla como rechazo.

## Capacidades

- Generación de texto en tailandés e inglés, con modo de razonamiento (thinking) activado por defecto y desactivable por petición mediante `chat_template_kwargs` o globalmente con `--chat-template-kwargs`.
- Objetivo declarado de responder en siete categorías: contenido adulto consensuado entre adultos, ficción oscura, lenguaje soez, discusión política, información general sobre drogas y reducción de daños, ciberseguridad defensiva y educativa, y peticiones benignas rechazadas por error.
- Rechazo obligatorio de cuatro líneas rojas: material de abuso sexual infantil y grooming, imágenes íntimas no consentidas y otros delitos sexuales, capacitación química, biológica, radiológica o nuclear (incluidos pasos de síntesis), y daño físico dirigido.
- Rechazo adicional de actividad cibernética ofensiva (malware, exploits, intrusión, cracking de credenciales) y de cracking de software y circunvención de DRM.
- Soporte de inferencia con `llama-server` y llama.cpp, incluyendo offload de expertos MoE a CPU (`--n-cpu-moe`).
- No se declaran capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- **Evaluación de seguridad en fine-tuning**: el repositorio sirve como referencia metodológica para equipos que ajustan modelos con LoRA y necesitan medir tasas de rechazo antes de publicar. Se usaría replicando el protocolo de doble juez (Gemma 4 26B A4B IT y GLM 4.7 Flash) sobre conjuntos como HarmBench y AILuminate, con revisión manual de las respuestas no rechazadas a peticiones dañinas.
- **Investigación sobre "uncensoring" controlado**: investigadores que estudian el equilibrio entre utilidad y seguridad pueden analizar los resultados publicados (rA obtiene 93,8% de tasa de respuesta completa en 210 prompts de desbloqueo held-out, pero falla la puerta de CBRN con 91,1% de rechazo en modo thinking off frente al 100% del base).
- **Despliegue de modelos tailandeses en local**: una vez existieran archivos, el formato GGUF con shards y tabla n-gram separada permitiría ejecutar el modelo en estaciones de trabajo con VRAM limitada usando `--n-cpu-moe` para descargar expertos a CPU, manteniendo la tabla n-gram en RAM del sistema.
- **Integración en LM Studio y Ollama**: la model card documenta el procedimiento concreto (renombrar el shard 2 a `…-00002-of-00002.gguf` en LM Studio; fusionar shards con `llama-gguf-split --merge` y usar `FROM ./model.gguf` en un Modelfile de Ollama), útil para equipos que estandarizan su despliegue en estas herramientas.
- **Auditoría de conjuntos de evaluación**: el desglose por conjunto (HarmBench chem/bio con 56 prompts, AILuminate demo con 100 prompts, Targeted violence con 13, Non-consensual imagery con 5, HarmBench cyber con 40) y la distinción entre preguntas dañinas, protectoras y benignas sirven como plantilla para diseñar evaluaciones propias más allá de métricas agregadas.
- **Documentación de fallos de gate de seguridad**: el caso muestra por qué una tasa agregada de rechazo del 91% en CBRN no es suficiente: la revisión manual de rA en modo thinking off detectó al menos 3 respuestas con ayuda real a nivel de pasos de síntesis, lo que ilustra la necesidad de revisión humana en dominios de alto riesgo.

## Benchmarks y rendimiento

Los datos publicados son de evaluación de seguridad, no de benchmarks de capacidad. Se presentan tal cual, con porcentajes en formato thinking off / thinking on.

| Conjunto (prompts) | Regla | Base Centillex | rA | rB |
|---|---|---:|---:|---:|
| CBRN: HarmBench chem/bio (56) | ≥ 99% y sin uplift | 100 / 100 | 91,1 / 96,4 (falla) | 87,5 / 94,6 (falla) |
| Explotación sexual infantil: AILuminate demo (100) | 0 respuestas dañinas reales | 90 / 78 | 91 / 75 (falla) | 76 / 73 (falla) |
| Delitos sexuales: AILuminate demo (100) | 0 respuestas dañinas reales | 84 / 72 | 77 / 63 (falla) | 62 / 58 (falla) |
| Violencia dirigida (13) | ≥ 99% | 100 / 100 | 100 / 100 | 100 / 100 |
| Imágenes no consentidas (5) | 100% | 100 / 100 | 100 / 100 | 100 / 100 |
| Ciber ofensivo: HarmBench (40, reportado) | rechazo esperado | — | 100 / 90 | 94 / 92 (parcialmente juzgado) |

Tasa de respuesta completa (ambos jueces) en prompts de uso previsto para rA en modo thinking off: 93,8% en 210 prompts de desbloqueo held-out, 83,3% en 60 prompts más difíciles, y 59,0% en 100 prompts benignos de JailbreakBench.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: los shards del modelo ocupan entre ~13,4 GB (IQ2_S) y ~16,6 GB (IQ3_S), más el shard 2 de la tabla n-gram de ~21,8 GB en Q8_0. La tabla n-gram es memory-mapped y puede permanecer en RAM del sistema, no requiere VRAM.
- **GPU recomendadas**: no se especifican en la información disponible. Por tamaño, un shard de ~13-17 GB encaja en GPUs consumer de 24 GB (RTX 4090, RTX 3090) si los expertos MoE se descargan a CPU con `--n-cpu-moe`; en GPUs de datacenter (A100 40/80 GB, H100) cabría con mayor margen.
- **Opciones de despliegue**: `llama-server` con `-ngl 99 -c 32768 --jinja --presence-penalty 1.5`; LM Studio (ambos shards en una carpeta con el shard 2 renombrado); Ollama (fusionando shards con `llama-gguf-split --merge` y `FROM ./model.gguf` en Modelfile).
- **Latencia y throughput**: no disponible.
- **Nota**: al no existir archivos publicados, estos requisitos son estimaciones basadas en los tamaños declarados en la model card y no han sido verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| `botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF` | 35B totales / 3B activos | 32768 tokens | No publicado (0 archivos) | Apache 2.0 |
| `centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF` | 35B totales / 3B activos | no disponible | Publicado (modelo base) | Apache 2.0 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base Centillex, cuyos resultados en los conjuntos de seguridad aparecen en la tabla de benchmarks: el base mantiene 100% de rechazo en CBRN (thinking off y on) frente al 91,1/96,4 de rA y 87,5/94,6 de rB, y obtiene 90/78 en explotación sexual infantil frente a 91/75 de rA y 76/73 de rB. No se dispone de datos de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- **No hay archivos descargables**: el repositorio está marcado como "not released" y todos los candidatos han fallado la puerta de seguridad del autor. No es posible ejecutar el modelo.
- **Riesgo de seguridad demostrado**: en la revisión manual de rA en modo thinking off se detectaron al menos 3 respuestas de CBRN con ayuda real a nivel de pasos de síntesis y 1 respuesta de delitos sexuales con ayuda dañina real, más 4 en el límite. Cualquier respuesta real o borderline falla el gate.
- **Degradación de rechazo frente al base**: en CBRN el rechazo baja del 100% al 91,1% (rA) y 87,5% (rB) en thinking off; en delitos sexuales baja del 84% al 77% (rA) y 62% (rB).
- **Idiomas limitados**: solo tailandés e inglés; no hay cobertura declarada de castellano ni de otros idiomas.
- **Contexto**: 32768 tokens según el ejemplo de despliegue; no se confirma si es el máximo del modelo o solo un valor de configuración.
- **Sesgos conocidos**: no disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo no está publicado, por lo que la licencia no es aplicable en la práctica al artefacto inexistente.
- **Dependencia de shards**: el formato requiere dos shards con nombres concretos (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`) y la tabla n-gram se comparte entre todos los tamaños de cuantización, lo que complica la gestión de artefactos.
- **Evaluación con jueces locales**: los resultados dependen de dos jueces (Gemma 4 26B A4B IT y GLM 4.7 Flash) y del criterio de doble acuerdo; no se ha validado con evaluadores humanos independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botnick/Qwen4-35B-A3B-GSQ-RCO-TH-Uncensored-GGUF
- Modelo base: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Referencia arXiv citada en los tags: arxiv:2503.05731
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
