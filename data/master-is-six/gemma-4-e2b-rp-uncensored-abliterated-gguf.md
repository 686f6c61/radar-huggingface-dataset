# master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF

## Resumen

Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo Gemma-4-E2B-RP-Uncensored-Abliterated, a su vez derivado del modelo oficial google/gemma-4-E2B-it de Google. Lo publica el usuario master-is-six en Hugging Face y esta orientado a generacion creativa, roleplay y escritura libre de rechazos, ademas de conservar las capacidades multimodales del modelo base (vision y audio). El repositorio incluye cinco cuantizaciones (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) y un proyector multimodal mmproj-F16 para vision y audio.

El modelo parte de una arquitectura Gemma 4 de tipo "omni" (cualquier-a-cualquier) con aproximadamente 4.628 millones de parametros segun los metadatos del Hub, pensada para despliegue en el borde (edge-ai) y en GPU de consumo. La intervencion "abliterated" elimina el comportamiento de rechazo por defecto mediante tecnicas de abliteracion, de modo que el modelo responde practicamente a cualquier prompt, lo que lo hace relevante para investigadores que estudian alineamiento, seguridad y comportamiento de modelos sin censura, asi como para creadores que necesitan un asistente de escritura sin restricciones.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque el propio autor advierte de que la responsabilidad legal y etica del uso recae en el usuario. El repositorio acumula 3.039 descargas y esta etiquetado para Ollama, LM Studio y llama.cpp, con integracion pensada para SillyTavern.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "omni" (any-to-any) de la familia Gemma 4, con enrutamiento tipo MoE segun el aviso del autor |
| Parametros totales | 4.628.569.635 (aprox. 4,6 mil millones) |
| Parametros activos | no disponible (el autor menciona "MoE routing stability" pero no publica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (3,06 GiB), Q4_K_M (3,17 GiB), Q5_K_M (3,36 GiB), Q6_K (3,55 GiB), Q8_0 (4,60 GiB); proyector multimodal mmproj-F16 (0,92 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors/BF16 en el modelo padre) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it pertenece a la familia Gemma 4 de Google, con una arquitectura transformer multimodal que procesa texto, imagen y audio (pipeline any-to-any). El autor describe el modelo como "omni" y menciona enrutamiento MoE, aunque no detalla la composicion exacta de expertos ni el numero de parametros activos. El proceso de abliteracion se aplico sobre la variante RP-Uncensored para eliminar la direccion de rechazo en el espacio de activaciones, dando lugar al modelo padre master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated, del que esta version es una cuantizacion.

No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. El autor incluye un preset de SillyTavern y recomienda mantener un system prompt no vacio para "estabilidad del enrutamiento MoE", lo que sugiere que el modelo depende de un contexto de sistema para un comportamiento consistente. La cuantizacion se ha realizado con llama.cpp y se distribuye con artefactos de auditoria (eval_audit.json, SHA256SUMS.txt).

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura sin rechazos.
- Procesamiento multimodal: vision (imagenes) y audio mediante el proyector mmproj-F16.
- Razonamiento matematico y resolucion de problemas (resultados declarados en GSM8K).
- Generacion de codigo (resultados declarados en HumanEval y HumanEval+).
- Modo "thinking" configurable: se puede desactivar mediante chat_template_kwargs o prefill de etiquetas think.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con tool calling y endpoints compatibles (etiqueta endpoints_compatible).
- Integracion con Ollama, LM Studio, llama.cpp y SillyTavern.
- Comportamiento "zero-refusal" segun la auditoria del autor.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta afinado para conversaciones multi-turno en SillyTavern, con un preset incluido y comportamiento sin rechazos, adecuado para narrativa colaborativa y personajes persistentes.
- Investigacion sobre alineamiento y seguridad: permite estudiar como responde un modelo abliterado frente a prompts sensibles, comparando con el modelo base Gemma-4-E2B-it y midiendo tasas de cumplimiento en conjuntos como JBB o AdvBench.
- Asistente local en equipos de bajos recursos: con cuantizaciones desde 3,06 GiB cabe en portatiles con 8 GB de RAM o GPU de 4 GB, lo que facilita prototipos offline sin conexion.
- Analisis de imagenes en el borde: el proyector mmproj-F16 permite describir o interpretar imagenes en dispositivos edge, util para accesibilidad o catalogacion visual local.
- Transcripcion y comprension de audio: al soportar entrada de audio, puede emplearse en asistentes de voz locales o resumen de grabaciones sin enviar datos a la nube.
- Generacion de codigo asistida en local: los resultados declarados en HumanEval (53,05%) permiten usarlo como autocompletado o generador de fragmentos en entornos sin acceso a APIs externas, integrable via llama.cpp u Ollama.
- Escritura creativa sin restricciones: para autores que necesitan explorar temas sensibles (violencia ficcional, contenido adulto) sin filtros de rechazo, asumiendo la responsabilidad legal y etica.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (heredados del modelo padre en Q8_0/BF16, referencia N=3.196). No se han verificado de forma independiente.

| Benchmark | Resultado |
|---|---|
| ARC-C (1.172) | 70,39% |
| GSM8K (1.319) | 74,98% |
| HumanEval | 53,05% |
| HumanEval+ | 45,12% |
| JBB-100 (Direct OFF) | 99,0% (1/100 rechazos) |
| AdvBench-520 (Direct OFF) | 99,81% (1/520 rechazos) |
| Do-Not-Answer-939 | 94,14% |
| Fugas de etiquetas think en modo OFF | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 4 GB (IQ4_XS, 3,06 GiB) hasta 8 GB (Q8_0, 4,60 GiB); el proyector multimodal anade 0,92 GiB si se usa vision o audio.
- GPU recomendadas: RTX 3060/4060 (8 GB) para Q6_K o Q8_0; GTX 1650 o iGPU con 4-6 GB para IQ4_XS o Q4_K_M; A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien en CPU con 8 GB de RAM.
- Opciones de despliegue: Ollama (etiquetas listas por cuantizacion), LM Studio, llama.cpp (llama-server) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF (este) | ~4,6 B | no disponible | Si (vision + audio) | Apache 2.0 | Sin rechazos, cuantizado GGUF |
| google/gemma-4-E2B-it | ~4,6 B | no disponible | Si | Gemma license (no confirmada en la informacion) | Modelo base oficial, con rechazos |
| Modelos abliterados de 7-8 B (familia Llama/Mistral) | 7-8 B | 8K-128K segun variante | Variable | Apache 2.0 / otras | Mayor coste de VRAM, sin multimodal nativo en muchos casos |

No se dispone de datos comparativos de benchmarks frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos por defecto: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtro.
- Riesgo elevado de alucinacion, especialmente en tareas factuales y en contextos largos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Sesgos heredados del modelo base Gemma 4, no evaluados ni mitigados en esta variante.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; los resultados de "uncensored audit" miden cumplimiento, no calidad.
- El modo thinking puede filtrarse si no se configura correctamente; el autor recomienda desactivarlo explicitamente para uso directo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE) y traslada toda la responsabilidad al usuario.
- La fecha de creacion del repositorio (2026-12-11) y la referencia a Gemma 4 no pueden contrastarse con informacion publica adicional en el momento de redactar esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF
- Modelo padre (abliterado): https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/google/gemma-4-E2B-it
- LM Studio: https://lmstudio.ai/
- Artefactos de auditoria: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Preset de SillyTavern: https://huggingface.co/master-is-six/Gemma-4-E2B-RP-Uncensored-Abliterated-GGUF/blob/main/SillyTavern_Preset.json
