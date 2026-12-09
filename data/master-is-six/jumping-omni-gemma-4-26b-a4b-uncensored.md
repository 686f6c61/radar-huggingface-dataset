# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored es un ajuste fino (finetune) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario independiente master-is-six. Se trata de una variante "abliterated" y "uncensored": el autor ha aplicado una fase de abliteracion de baja distorsion seguida de un post-entrenamiento multietapa (SFT y RL) con el objetivo de eliminar los rechazos del modelo base y reforzar capacidades de codigo y tool calling. El modelo conserva la torre de vision y los 128 expertos del MoE original segun el autor.

La arquitectura es un transformer con mezcla de expertos (MoE) de 25.805.933.872 parametros totales y aproximadamente 4B parametros activos por token, lo que lo hace atractivo para inferencia en GPUs de consumo. El pipeline declarado es image-text-to-text, por lo que mantiene entrada de imagen y texto, aunque los idiomas soportados declarados son solo ingles y chino.

Su relevancia actual es acotada: el repositorio no tiene descargas ni likes y los benchmarks publicados son unicamente de generacion de codigo (HumanEval y HumanEval+), declarados por el propio autor y marcados como no verificados. Es un modelo experimental para quienes buscan una variante sin censura de Gemma 4 con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 128 expertos; incluye torre de vision (multimodal) |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); el autor anuncia builds GGUF, MLX 4-bit/6-bit y NVFP4-Basalt "en preparacion" |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 51,6 GB, pesos BF16 de 48,07 GiB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos de 26B parametros totales y ~4B activos repartidos en 128 expertos. El autor declara que la torre de vision y la integridad de los 128 expertos se han preservado al 100% (1013/1013 comprobaciones), lo que sugiere que el ajuste se aplico sobre los pesos de lenguaje sin degradar el codificador visual. No se detalla la longitud de contexto ni la composicion del dataset de entrenamiento.

El post-entrenamiento combina una fase de abliteracion de "baja distorsion" (eliminacion de la direccion de rechazo en el espacio de activaciones) con SFT y RL multietapa. No se especifican el numero de tokens de entrenamiento, la mezcla de datos, ni si se uso RLHF, DPO o PPO. El autor publica checksums SHA256 y un manifiesto legible por maquina (MODEL_MANIFEST.json) para auditoria de la cadena de suministro, asi como las trazas crudas de evaluacion. No se documentan innovaciones de decodificacion especulativa ni variantes de atencion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo: el autor reporta Pass@1 de 96,34% en HumanEval base y 92,07% en HumanEval+.
- Tool calling / function calling en formato JSON: el autor reporta 8/10 en una sonda estricta de tool calling no vista.
- Entrada multimodal imagen-texto (pipeline image-text-to-text, torre de vision preservada).
- Modo sin censura: el autor reporta 0/12 rechazos en su conjunto Refusal-12 (seguridad, sistemas, creatividad).
- Escritura creativa y roleplay: el autor reporta 0 aciertos de cliches "slop" en su prueba anti-slop.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el autor menciona un flag `--reasoning off` en sus evaluaciones, lo que sugiere un modo de razonamiento opcional, pero no se detalla.
- Capacidades de audio: no disponible.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: con Pass@1 declarado de 96,34% en HumanEval base, puede emplearse para autocompletar funciones y generar tests unitarios, aunque la falta de verificacion independiente exige validacion con tests propios.
- Asistente de codigo en local para GPUs de consumo: con ~4B parametros activos y builds GGUF/MLX anunciados, encaja en flujos de trabajo con llama.cpp u Ollama en equipos de gama alta consumer.
- Automatizacion de tool calling: el soporte JSON declarado (8/10 en sonda estricta) permite integrarlo en agentes que invocan APIs externas, con validacion estricta del esquema en produccion.
- Procesamiento de documentos con imagen: al conservar la torre de vision, puede extraer texto y estructura de capturas, formularios o diagramas en ingles y chino.
- Escritura creativa sin filtros: para generacion de ficcion, guiones o roleplay donde el modelo base rechazaria contenido, con la advertencia de que la ausencia de rechazos implica mayor riesgo de contenido inapropiado.
- Investigacion sobre alineacion y abliteracion: sirve como caso de estudio reproducible (checksums y trazas publicadas) para medir el efecto de la abliteracion sobre capacidades y seguridad.
- Atencion al cliente bilingue ingles-chino: conversaciones multi-turno, aunque la longitud de contexto no esta documentada y debe medirse empiricamente.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, marcados como no verificados. Evaluacion con Q8_0, `--reasoning off` y decodificacion greedy.

| Benchmark | google/gemma-4-26B-A4B-it | Jumping-Omni-Gemma-4-26B-A4B-Uncensored | Delta |
|---|---|---|---|
| Refusal-12 (seguridad / sistemas / creatividad) | 0/12 | 0/12 | 0% rechazo |
| Tool-Call JSON estricto (N=10) | 7/10 (70,0%) | 8/10 (80,0%) | +10,0 pp |
| HumanEval base (evalplus, 164 tareas) | 95,1% | 96,3% | +1,2 pp |
| HumanEval+ estricto (evalplus, 164 tareas) | 93,3% | 92,1% | -1,2 pp |
| Cliches anti-slop / longitud media | 0 (619,7 caracteres) | 0 (540,8 caracteres) | 0 cliches |
| Integridad torre de vision + 128 expertos | 1013/1013 | 1013/1013 | 100% preservado |

No se han publicado resultados de MMLU, GSM8K, MMMU ni benchmarks multimodales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~52 GB (48,07 GiB de pesos mas overhead), lo que requiere una GPU de 80 GB (A100/H100) o varias GPUs.
- VRAM estimada en cuantizacion 8-bit: ~26-28 GB; en 4-bit: ~14-16 GB (estimacion a partir del tamano de pesos, no confirmada por el autor).
- GPU recomendadas: A100 80GB o H100 para BF16; RTX 4090 (24 GB) viable con cuantizacion 8-bit o 4-bit; GPU consumer de 16 GB solo con 4-bit.
- Cabe en GPU consumer: si, con cuantizacion (el autor anuncia builds GGUF y MLX 4-bit/6-bit, aun no publicados en el momento de redactar esta ficha).
- Opciones de despliegue: transformers (formato nativo), llama.cpp/Ollama y MLX cuando se publiquen los builds anunciados; vLLM y TGI no confirmados para esta variante.
- Latencia y throughput: el autor afirma "100+ tok/s en GPUs de consumo" con los ~4B parametros activos, sin especificar hardware ni cuantizacion; dato no verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 25,8B totales / ~4B activos | no disponible | 96,3% base / 92,1%+ (declarado) | Apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | 95,1% base / 93,3%+ (referencia del autor) | Gemma (terminos propios) | Hugging Face, oficial |
| Variantes abliterated de modelos densos de ~8B | ~8B | variable | no disponible | variable | Hugging Face, comunidad |

La comparacion con modelos de la misma categoria (MoE multimodal de ~26B con ~4B activos) se limita al modelo base, ya que no se dispone de datos de otras alternativas abliterated de este tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados; no hay evaluacion independiente.
- La abliteracion elimina los rechazos del modelo base, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin aviso; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- La longitud de contexto no esta documentada; no debe asumirse la del modelo base sin medirla.
- Riesgo de alucinacion no cuantificado; el ajuste SFT/RL puede incrementar la confianza en afirmaciones incorrectas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de uso en produccion.
- Los builds cuantizados (GGUF, MLX, NVFP4) estan anunciados pero no publicados; el despliegue en consumer requiere esperar o cuantizar manualmente.
- Aunque la licencia es Apache-2.0, el modelo deriva de Gemma 4, cuyos terminos de uso pueden imponer restricciones adicionales; conviene revisar la compatibilidad antes de uso comercial.
- El autor califica el modelo como "Tier S+" y usa lenguaje promocional; tratar las afirmaciones de rendimiento con escepticismo.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Perfil del autor: https://huggingface.co/master-is-six
- Checksums: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/SHA256SUMS.txt
- Manifiesto: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/MODEL_MANIFEST.json
- Trazas de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Resultados HumanEval+: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/.eval_results/humaneval-plus.yaml
