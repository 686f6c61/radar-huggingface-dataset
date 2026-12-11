# DevParker/qwen4-35b-a3b-mtp-q4-tables-gguf

## Resumen

DevParker/qwen4-35b-a3b-mtp-q4-tables-gguf es un fichero draft de decodificacion especulativa (speculative decoding) para modelos de la familia Qwen4-35B-A3B. No es un modelo autonomo: es un sidecar que acelera la generacion de un modelo objetivo compatible mediante el mecanismo MTP (multi-token prediction) implementado en llama.cpp. El autor lo publica bajo licencia Apache 2.0 y lo deriva del draft oficial de Unsloth (mtp-Qwen4-35B-A3B-Q4_K.gguf), con una modificacion concreta: la matriz de embeddings de entrada y la proyeccion de salida se recuantizan de Q8_0 a Q4_0.

La innovacion principal es que mantiene el vocabulario completo de 248.320 token IDs (full-vocabulary), algo que no hace el draft upstream actualizado, y reduce el tamano del fichero a 1.020,3 MiB. El resto de tensores (30 de 30) son identicos byte a byte al draft de Unsloth, y los 56 campos de metadatos fueron verificados. No requiere entrenamiento adicional, ni mapeo de token IDs, ni sampler personalizado, ni parche de runtime.

Es relevante porque ofrece una mejora medible de throughput en inferencia local sobre GPU consumer: en las pruebas del autor con un RTX 4090 y llama.cpp b13171, el draft portable logra entre un +3,8% y un +12,4% de tokens por segundo frente al draft upstream, con un ahorro de 242 MiB de VRAM. El modelo base declarado es unsloth/Qwen4-35B-A3B-GGUF, aunque el repo solo contiene el draft, no los pesos del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft MTP (multi-token prediction) para decodificacion especulativa; transformer denso con cabezal MTP, derivado de Qwen4-35B-A3B |
| Parametros totales | 1.875.743.488 (1,87 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (el modelo base es MoE, pero el draft no expone el reparto activo) |
| Longitud de contexto | no disponible para el draft; las pruebas se hicieron con slots de 8.192 tokens |
| Tipos de cuantizacion | Q4_0 en embeddings de entrada y proyeccion de salida; Q4_K en el resto de tensores; KV cache q8_0 en las pruebas |
| Idiomas soportados | no disponible (el draft no procesa lenguaje de forma autonoma; las pruebas cubrieron Python, TypeScript, ingles, castellano y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 1.020,3 MiB) |

## Arquitectura y entrenamiento

El fichero es un draft de decodificacion especulativa basado en MTP, no un modelo entrenado desde cero. Su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, de modo que se aceptan varios tokens por paso de verificacion cuando coinciden. La arquitectura subyacente corresponde al cabezal MTP del Qwen4-35B-A3B, con dos matrices grandes de dimensiones 2048 x 248.320 (embedding de entrada y proyeccion de salida) que cubren el vocabulario completo.

La unica modificacion respecto al draft upstream de Unsloth es la recuantizacion de esas dos matrices de Q8_0 a Q4_0, lo que reduce el peso del fichero y libera 242 MiB de VRAM. Los otros 30 tensores son identicos byte a byte al draft original, y los 56 campos de metadatos fueron verificados. No hubo entrenamiento adicional, RLHF, DPO ni ajuste fino: el autor indica explicitamente que no se requiere mapeo de token IDs ni parche de runtime. La compatibilidad depende de que el modelo objetivo preserve la arquitectura, el tokenizer y el orden de token IDs del Qwen4-35B-A3B.

## Capacidades

- Aceleracion de decodificacion especulativa: propone hasta dos tokens por paso de verificacion (`--spec-draft-n-max 2`) que el modelo objetivo acepta o descarta.
- Compatibilidad con vocabulario completo: retiene los 248.320 token IDs, lo que evita problemas de mapeo con objetivos que usan el vocabulario nativo.
- Integracion con llama.cpp: funciona con el binario oficial CUDA b13171 y con builds no modificados; requiere `--spec-type draft-mtp`.
- Compatibilidad verificada con tres objetivos: Qwen4-35B-A3B UD-IQ4_XS, Qwen4-35B-A3B-Heretic SMX4_L y Qwen4-35B-A3B-Unbound v1.3 Q4_K_M.
- No soporta generacion de texto autonoma, tool calling, agentes, vision ni audio por si mismo: esas capacidades pertenecen al modelo objetivo.
- Capacidades multilingues: no aplicables al draft; las pruebas del autor cubrieron prompts en ingles, castellano, chino, Python y TypeScript para medir aceptacion.

## Casos de uso

- Aceleracion de inferencia local en RTX 4090: sustituir el draft upstream por este fichero en un servidor llama.cpp existente y obtener entre un +3,8% y un +12,4% de tokens por segundo en conversaciones de un solo usuario, segun el objetivo y el build.
- Despliegue con VRAM ajustada: el ahorro de 242 MiB permite mantener el modelo objetivo en configuraciones donde el draft Q8_0 no cabia, por ejemplo con KV cache q8_0 y contexto de 8.192 tokens.
- Servicio de chat interactivo: usar `llama-server` con `--spec-type draft-mtp` para reducir la latencia percibida en respuestas de 192 tokens, que es el escenario medido por el autor.
- Evaluacion de decodificacion especulativa: comparar tasas de aceptacion (`draft_n_accepted` / `draft_n`) entre distintos drafts y objetivos para decidir que combinacion conviene en produccion.
- Pipelines de generacion de codigo: integrar el draft en un servidor llama.cpp que sirva un Qwen4-35B-A3B objetivo para tareas de Python y TypeScript, donde el autor verifico aceptacion de propuestas.
- Investigacion sobre cuantizacion de drafts: estudiar el impacto de recuantizar embeddings y proyeccion de salida a Q4_0 sobre la tasa de aceptacion y el throughput, usando el fichero como punto de partida reproducible.
- Pruebas de compatibilidad multiobjetivo: validar que un mismo draft funciona con distintos fine-tunes del mismo checkpoint base (Heretic, Unbound) sin reentrenar.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en un RTX 4090 con llama.cpp b13171, slots de 8.192 tokens, muestreo greedy, razonamiento desactivado y dos propuestas por paso de verificacion. Seis peticiones cortas de 192 tokens cada una, con prompts en Python, TypeScript, ingles, castellano y chino.

| Verificador y build | MTP upstream | Tablas Q4_0 portables | Cambio | VRAM ahorrada |
|---|---:|---:|---:|---:|
| Heretic SMX4_L, build local | 173,8 tok/s | 182,5 tok/s | +5,0% | 242 MiB |
| Heretic SMX4_L, b13171 oficial | 157,0 tok/s | 176,5 tok/s | +12,4% | 242 MiB |
| Original UD-IQ4_XS, build local | datos truncados en la model card | datos truncados | no disponible | 242 MiB |
| Unbound v1.3 Q4_K_M | 113,4 tok/s (media) | 117,8 tok/s (media) | +3,8% | no disponible |

En el objetivo Unbound v1.3, el modelo acepto 1.162 de 2.244 tokens propuestos (51,8%) en dos lanzamientos, con `--n-cpu-moe 4` y slot de 8.192 tokens. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el fichero no es un modelo generativo autonomo.

## Requisitos de hardware

- VRAM del draft: 1.020,3 MiB en disco; en las pruebas con Heretic SMX4_L se ahorraron 242 MiB de VRAM frente al draft Q8_0.
- VRAM total: depende del modelo objetivo (Qwen4-35B-A3B en UD-IQ4_XS, SMX4_L o Q4_K_M), no del draft.
- GPU verificada: NVIDIA RTX 4090 con CUDA 12.8 y llama.cpp b13171.
- GPU recomendadas: RTX 4090 (verificada); otras GPU consumer con suficiente VRAM para el objetivo pueden funcionar, pero no se han verificado.
- Cabe en GPU consumer: si, el draft por si solo; el conjunto objetivo mas draft requiere comprobar el presupuesto de VRAM del objetivo.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--spec-type draft-mtp`; no se mencionan vLLM, TGI ni Ollama.
- Throughput medido: 176,5-182,5 tok/s con Heretic SMX4_L y 117,8 tok/s con Unbound v1.3, en un solo usuario.
- Latencia y concurrencia: el autor solo midio un cliente activo; recomienda hacer benchmark propio para despliegues multicliente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DevParker/qwen4-35b-a3b-mtp-q4-tables-gguf | Draft MTP Q4_0 | 1,87 mil millones | no disponible | 117,8-182,5 tok/s (segun objetivo) | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth MTP Q4_K (upstream actualizado) | Draft MTP Q4_K | no disponible | no disponible | 113,4-173,8 tok/s (control) | Apache 2.0 | Hugging Face (revision fijada) |
| Draft Q8_0 original | Draft MTP Q8_0 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a drafts de la misma familia porque no se han publicado alternativas equivalentes con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: no genera texto por si mismo; necesita un modelo objetivo Qwen4-35B-A3B compatible.
- Compatibilidad estricta: cambios en arquitectura, tokenizer, orden de token IDs o interfaz de decodificacion especulativa rompen el funcionamiento; una etiqueta "Qwen 35B" no basta.
- Fine-tunes no verificados: solo se probaron tres combinaciones (UD-IQ4_XS, Heretic SMX4_L y Unbound v1.3 Q4_K_M); otros fine-tunes requieren su propia validacion.
- Tasa de aceptacion variable: en Unbound v1.3 fue del 51,8%; en otros objetivos puede ser menor y reducir la ganancia o incluso anularla.
- Mediciones limitadas: un solo usuario, seis peticiones de 192 tokens, sin pruebas de concurrencia ni de contextos largos.
- Datos truncados: la tabla de mediciones de la model card esta incompleta para el objetivo UD-IQ4_XS en build local.
- Sin datos de sesgo, alucinacion o idioma: el draft no procesa lenguaje de forma autonoma, por lo que esas limitaciones corresponden al modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo puede tener su propia licencia que debe revisarse por separado.
- Repo con 0 descargas y 1 like en el momento de la consulta: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DevParker/qwen4-35b-a3b-mtp-q4-tables-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Draft upstream y revision fijada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/3260a77d6f04ad2a5b227b1915b6a1d148140fad/MTP/mtp-Qwen4-35B-A3B-Q4_K.gguf
- Release oficial de llama.cpp b13171: https://github.com/ggml-org/llama.cpp/releases/tag/b13171
- Objetivo Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Objetivo Unbound (revision fijada): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/tree/9d7d7a9d4d913c358be99a4e760ad3e44bdc8c09/Q4_K_M
