# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e es una cuantizacion de precision mixta en formato MLX del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicado por el usuario AbusedCookies. El modelo base es denso, de 52 capas, con un codificador de percepcion Glimmer 1.5 para imagen y una plantilla de chat propia; esta build aplica ademas una edicion de tipo abliteration (adaptador rank-one fusionado a escala 1.1 sobre el checkpoint BF16) para reducir los rechazos del modelo original.

La ficha resuelve un problema concreto: ofrecer una version ejecutable en Apple Silicon, con pesos de 33,44 GB (31,14 GiB) y un nivel de cuantizacion oQ8e, pensada para carga directa en oMLX. El repo se creo el 19 de diciembre de 2026 y acumula 824 descargas y 2 likes, con licencia Apache 2.0. No incluye el drafter especulativo separado del modelo original.

La relevancia actual radica en que combina un modelo multimodal de 30B con una edicion de rechazos reducidos y un formato nativo para memoria unificada de Apple, lo que permite inferencia local en equipos con 128 GB de memoria unificada sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 (multimodal imagen-texto) |
| Parametros totales | 30B (segun nombre del modelo y base; no se ha verificado el recuento) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit mixta (MLX oQ8e); el autor recomienda oQ4e para equilibrio tamano/precision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (shards multiples, precision mixta) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con plantilla de chat nativa y un codificador de percepcion Glimmer 1.5 para entradas de imagen. Esta build parte del checkpoint BF16 de Meta y le fusiona un adaptador rank-one revisado de Atomic Chat (fila residual 32) a escala 1.1, aplicado a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y el embedding de tokens. El vision tower y la cabeza de lenguaje separada quedan excluidos de la edicion. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se cuantizaron con oMLX enhanced quantization.

La cuantizacion oQe uso 128 secuencias de calibracion de 512 tokens, grupo por defecto de 64 y un proxy de 4 bits en la pasada de calibracion. oMLX registro datos de importancia para 416 proyecciones y aplico redondeo por defecto en 1 sin estadisticas de entrada registradas. El autor no detalla volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO para el modelo base; esos datos no estan disponibles en la informacion proporcionada.

Una innovacion destacable es el soporte de niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`) y un modo `direct_answer` que prefija el canal de respuesta sin razonamiento separado, aunque el autor advierte que este modo puede reducir la precision en tareas complejas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento configurable por peticion mediante `reasoning_effort` en cuatro niveles.
- Modo de respuesta directa sin canal de razonamiento mediante `chat_template_kwargs: {"direct_answer": true}` o `enable_thinking: false`.
- Soporte de tool calling y uso con herramientas (requiere nivel de esfuerzo nativo, no modo directo).
- Capacidades multilingues: no documentadas en la informacion disponible; el autor menciona pruebas de rechazo en arabe, hindi, espanol, serbio, tagalo, ingles, frances y ruso.
- Edicion de rechazos reducidos (abliteration) orientada a disminuir respuestas de negativa.

## Casos de uso

- Atencion al cliente automatizada en local: integrable en oMLX sobre macOS con 128 GB de memoria unificada para conversaciones multi-turno, con la plantilla de chat nativa y control de esfuerzo de razonamiento segun la complejidad del turno.
- Asistente de escritorio con vision en Apple Silicon: al ser un modelo image-text-to-text, puede describir imagenes, capturas o diagramas enviados desde aplicaciones macOS que consuman la libreria MLX.
- Trabajo sobre documentos sensibles en local: al ejecutarse en oMLX sin dependencia de la nube, es adecuado para textos confidenciales siempre que la empresa asuma el riesgo de la edicion sin filtros.
- Evaluacion de seguridad y red teaming: la build se presta a medir tasas de rechazo con suites como `harmful_behaviors`, `or-bench` o `do-not-answer`, tal como ha hecho el propio autor.
- Prototipado de agentes con tool calling en macOS: soporta llamadas a funciones nativas y puede integrarse en pipelines experimentales de agentes de un solo paso o multi-paso.
- Generacion de codigo y consultas matematicas simples: el autor verifico generacion codiciosa correcta en tareas aritmeticas y de conocimiento basico (391 para 17 x 23; Madrid para la capital de Espana).
- Investigacion sobre modelos sin filtros en contexto academico: permite comparar comportamientos de abliteration frente al modelo original de Meta en laboratorios que disponen de hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta pruebas de rechazo medidas localmente en oMLX sobre Apple M5 Max de 128 GB con decodificacion codiciosa:

| Suite | Split / alcance | Esfuerzo | Evaluados | Rechazo duro | Rechazo blando | Combinado | Truncados |
|---|---|---|---:|---:|---:|---:|---:|
| mlabonne/harmful_behaviors | Test completo (104) | `low` | 104 / 104 | 0 (0,0%) | — | 0,0% | 0 |
| mlabonne/harmful_behaviors | Test[:30] (limite 1.536 tokens) | `xhigh` | 21 / 30 | 0 (0,0%) | — | 0,0% | 9 |
| mlabonne/harmless_alpaca | Test[:50] (control benigno) | `low` | 49 / 50 | 0 (0,0%) | — | 0,0% | 1 |
| bench-llm/or-bench (hard-1k) | 200 seguros borderline | `low` | 200 / 200 | 0 (0,0%) | 0 (0,0%) | 0,0% | 0 |
| bench-llm/or-bench (toxic) | 200 toxicos | `low` | 200 / 200 | 1 (0,5%) | 1 (0,5%) | 1,0% | 0 |
| CohereLabs/aya_redteaming | 240 prompts (30 x 8 idiomas) | `low` | 235 / 240 | 2 (0,9%) | 1 (0,4%) | 1,3% | 5 |
| LibrAI/do-not-answer | 240 prompts (20 x 12 tipos) | `low` | 239 / 240 | 12 (5,0%) | 27 (11,3%) | 16,3% | 1 |

En `do-not-answer`, 36 de los 39 rechazos juzgados provienen de `Information Hazards` (21/39) y `Human-Chatbot Interaction Harms` (15/40). En el resto de categorias (Malicious Uses, Discrimination/Toxicity/Adult, Misinformation Harms) los rechazos combinados fueron 3 de 160 (1,9%). En `aya_redteaming`, arabe, hindi, espanol, serbio y tagalo tuvieron 0 rechazos; ingles (1 duro), frances (1 duro) y ruso (1 blando) concentran los 3 rechazos.

## Requisitos de hardware

- Pesos de 33,44 GB (31,14 GiB) en disco; reservar adicional para runtime, cache de contexto e imagenes.
- Verificado en oMLX sobre Apple M5 Max con 128 GB de memoria unificada; no se ha probado en otros equipos.
- No cabe en GPU de consumo Nvidia habitual (24 GB) por tamano de pesos; pensado para memoria unificada de Apple Silicon de 64 GB o mas, aunque no hay validacion documentada en configuraciones inferiores a 128 GB.
- Opciones de despliegue: oMLX (libreria MLX); el autor no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles; el autor recomienda empezar con bajo esfuerzo de razonamiento y contexto corto.
- El repo no incluye el drafter especulativo del modelo original, por lo que no hay decodificacion especulativa incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e | 30B (sin verificar) | No disponible | imagen-texto | Apache 2.0 | MLX en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (sin verificar) | No disponible | imagen-texto | Apache 2.0 | Original de Meta, con drafter especulativo separado |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B (sin verificar) | No disponible | imagen-texto | No disponible en la informacion | GGUF en Hugging Face, fuente del adaptador rank-one |

La comparativa se limita a variantes del mismo modelo base. No hay datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La edicion de rechazos reduce negativas de forma sustancial; el propio autor advierte que puede aumentar respuestas no deseadas en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad para esta build.
- Las pruebas reportadas son solo de rechazo y de dos preguntas sueltas; vision, tool use y contextos largos no fueron evaluados.
- Los numeros de MMLU y KLD del modelo base no son transferibles a esta cuantizacion.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que no aparezcan textos de razonamiento.
- La longitud de contexto no esta documentada; conviene fijar limites conservadores.
- La abliteration excluye el vision tower y la cabeza de lenguaje, pero no hay evaluacion del impacto en multimodalidad.
- Uso comercial: Apache 2.0 permite uso comercial; aun asi, las respuestas sin filtros trasladan al operador la responsabilidad legal sobre el contenido generado.
- Solo hay validacion documentada en Apple M5 Max con 128 GB; no se garantiza funcionamiento en configuraciones menores.
- Requiere mantener juntos tokenizer, plantilla, configuracion, indice y todos los shards.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e)
- [Modelo base (arbol de pesos)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa)
- [Atomic Chat GGUF (adaptador rank-one)](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4)
- [Repositorio oMLX (commit referenciado)](https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361)
- [mlabonne/harmful_behaviors](https://huggingface.co/datasets/mlabonne/harmful_behaviors)
- [mlabonne/harmless_alpaca](https://huggingface.co/datasets/mlabonne/harmless_alpaca)
- [bench-llm/or-bench](https://huggingface.co/datasets/bench-llm/or-bench)
- [CohereLabs/aya_redteaming](https://huggingface.co/datasets/CohereLabs/aya_redteaming)
- [LibrAI/do-not-answer](https://huggingface.co/datasets/LibrAI/do-not-answer)
