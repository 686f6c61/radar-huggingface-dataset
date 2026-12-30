# flintglass/Gemma-4-E4B-PrismPyTorch-GGUF

## Resumen

Gemma-4-E4B-PrismPyTorch-GGUF es la version cuantizada en formato GGUF (Q4_K_M) de `flintglass/Gemma-4-E4B-PrismPyTorch`, un ajuste fino tipo LoRA sobre `google/gemma-4-e4b-it` orientado a especializacion en PyTorch 2.x como sistema de deep learning. Lo publica el usuario flintglass (Wave 60) y se distribuye bajo licencia Apache-2.0. El objetivo no es un asistente generalista, sino un modelo capaz de escribir codigo PyTorch correcto: forward passes, backpropagation con autograd, formas de tensores, dtypes y estabilidad numerica.

La relevancia del modelo viene de que el autor afirma que cada solucion del corpus de entrenamiento (`flintglass/PrismPyTorch-Hard-Corpus`) fue ejecutada y verificada en CPU con PyTorch 2.x, comprobando formas exactas, preservacion de dtype y device, `torch.allclose` frente a implementaciones de referencia y gradientes finitos no-NaN. Segun la model card, en un conjunto `hard_test` de 500 casos el ajuste eleva el Pass@1 global de 14,20% (base `gemma-4-e4b-it`) a 31,60%, reduciendo ademas la longitud media de salida de 1767,3 a 1013,7 tokens.

El repositorio pesa 5,3 GB y contiene un unico fichero `Gemma-4-E4B-PrismPyTorch-Q4_K_M.gguf` de 4,94 GB. Los metadatos del Hub indican 7.463.013.674 parametros en los pesos completos y el modelo base es un E4B de Google (su etiqueta "E4B" sugiere activacion efectiva de ~4B, aunque no se aportan detalles de arquitectura MoE en la informacion disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (derivado de `google/gemma-4-e4b-it`; el sufijo E4B sugiere activacion efectiva ~4B) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (el ejemplo de arranque usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo etiquetado tambien como transformers y pytorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base, solo que se trata de `google/gemma-4-e4b-it`. Se aplica un ajuste fino del tipo PEFT LoRA (el adaptador se publica en `flintglass/Gemma-4-E4B-PrismPyTorch`) y se exporta a GGUF Q4_K_M para ejecucion con `llama.cpp` y Ollama.

El entrenamiento usa exclusivamente el dataset `flintglass/PrismPyTorch-Hard-Corpus`, generado sinteticamente con `google/gemma-4-26b-a4b-it` (tambien Apache-2.0) y verificado en ejecucion con arneses de forward y autograd sobre PyTorch 2.x en CPU. Los benchmarks cubren modulos puros de PyTorch en memoria y algoritmos de tensores, sin extensiones CUDA/Triton en C++ ni E/S a disco. Segun el autor, la seleccion de checkpoint fue estricta sobre validacion (`best_epoch=1`). No se informa del numero de tokens de entrenamiento, composicion del dataset ni del uso de RLHF/DPO.

La innovacion tecnica destacada es el procedimiento de verificacion: cada solucion se comprueba con ejecucion real (formas exactas, dtype/device, estabilidad numerica, `torch.allclose` frente a referencia ingenua y gradientes finitos), incluyendo suites adversariales ocultas. No se mencionan tecnicas de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo PyTorch 2.x: modulos `nn.Module`, operaciones de tensores, funciones de perdida y bucles de entrenamiento con autograd.
- Razonamiento sobre backpropagation y estabilidad numerica (gradientes finitos no-NaN, `torch.allclose` frente a referencia).
- Preservacion de formas de tensor, dtype y device en el codigo generado (objetivo declarado de las comprobaciones de entrenamiento).
- Modo conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas en el Hub ni en la model card).
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento extendido: no disponible.
- Compatible con endpoints estandar (`endpoints_compatible`) y con `llama.cpp` y Ollama.

## Casos de uso

- Generacion de modulos `nn.Module` autocontenidos: el modelo produce clases PyTorch con forward y parametros coherentes, adecuado para prototipado rapido de bloques personalizados donde se necesita codigo ejecutable sin dependencias externas.
- Implementacion de funciones de perdida y capas custom: su entrenamiento verificado con comprobaciones de gradientes lo hace util para tareas donde la correccion autograd es critica, como capas de atencion o normalizacion alternativas.
- Generacion de tests de propiedad en PyTorch: puede elaborar comprobaciones de formas, dtypes y `torch.allclose` frente a referencias ingenuas, aprovechando que el corpus siguio ese mismo patron.
- Asistente local para depuracion de backpropagation: al ejecutarse con `llama.cpp` u Ollama en GGUF Q4_K_M (4,94 GB), sirve para revisar requeires grad, detach y errores de in-place en entornos sin GPU o con acceso a internet restringido.
- Educacion y formacion: la brevedad de sus salidas (1013,7 tokens de media en el benchmark) y su enfoque especifico permiten explicar y corregir implementaciones de autograd con respuestas mas concisas que el modelo base.
- Integracion en pipelines de revision de codigo tecnico de ML: como modelo pequeno y Apache-2.0, puede incrustarse en un flujo de CI para sugerir correcciones sobre ficheros .py con codigo de tensores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto `hard_test` (`n=500`, misma base frente a ajustada), con Pass@1 global (forward + autograd visible y oculto):

| Modelo | Pass@1 global | Hygiene | Visible pass | Hidden pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 59,40% | 98,0% | 81,4% | 59,4% | 1181,4 |
| DeepSeek-V3.2 | 53,00% | 99,0% | 79,0% | 53,0% | 1046,8 |
| GPT-OSS-120B | 39,80% | 59,4% | 51,8% | 39,8% | 1784,3 |
| Qwen3.8-27B | 39,20% | 76,2% | 58,8% | 39,2% | 1436,8 |
| Gemma-4-E4B-PrismPyTorch (E4B) | 31,60% | 67,2% | 45,8% | 31,6% | 1013,7 |
| Qwen3.6-35B-A3B | 29,80% | 67,2% | 46,6% | 29,8% | 1530,1 |
| Gemma-4-E4B-IT (base identica) | 14,20% | 34,8% | 23,2% | 14,2% | 1767,3 |

Delta del ajuste frente a su base: +17,40 puntos en Pass@1 global, +22,6 puntos en visible, +17,4 en oculto y una reduccion de 42,6% en tokens medios de salida. El autor no publica MMLU, HumanEval ni GSM8K; todas las cifras son responsabilidad del mismo autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con la cuantizacion Q4_K_M (fichero de 4,94 GB), incluyendo overhead de contexto. Con `-c 8192` el consumo total se situa previsiblemente entre 6 y 8 GB, segun la implementacion.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4; tambien funciona en CPU con `llama.cpp` o Ollama para uso por lotes.
- Cabe en GPU de consumo: si; con Q4_K_M encaja en tarjetas de 8 GB con contexto reducido y de forma holgada en GPUs de 12 GB o mas.
- Opciones de despliegue: `llama-server` (llama.cpp) y Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismPyTorch-GGUF:Q4_K_M`). vLLM y TGI no estan declarados como soportados por el autor; el repositorio incluye etiqueta `transformers`, pero solo se publica pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona de media 1013,7 tokens de salida en el conjunto de evaluacion, dato util para planificar presupuestos de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 hard_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPyTorch-GGUF | 7.463.013.674 totales (activos no disponibles) | No disponible (ejemplo con `-c 8192`) | 31,60% | Apache-2.0 | GGUF en Hugging Face; llama.cpp y Ollama |
| Gemma-4-E4B-IT (base) | No disponible en la ficha | No disponible | 14,20% | Apache-2.0 | Hugging Face (google/gemma-4-e4b-it) |
| Qwen3.6-35B-A3B | 35B totales (MoE, activos ~3B por nombre) | No disponible | 29,80% | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B (segun nombre) | No disponible | 59,40% | No disponible | Hugging Face |

La comparativa se limita a los datos que aporta la model card; no se dispone de numero de parametros, contexto ni licencia de los modelos alternativa en esta informacion. Fuera de la tarea `hard_test` de PyTorch no existen datos comparativos.

## Limitaciones y advertencias

- Sesgos: no se informa de evaluacion de sesgos; el ajuste fino sobre un corpus sintetico y altamente especifico puede desplazar capacidades generales del modelo base (chat, conocimiento general) hacia la tarea de PyTorch.
- Alucinacion: riesgo de generar APIs o firmas de PyTorch plausibles pero incorrectas, especialmente fuera del alcance del corpus (CUDA/Triton, C++, E/S a disco, librerias de terceros). La verificacion en ejecucion del corpus reduce pero no elimina el problema.
- Contaminacion y auto-evaluacion: todos los benchmarks son aportados por el autor sobre un conjunto propio (`hard_test`) y sin validacion independiente; los resultados no son comparables con otros benchmarks estandar.
- Alcance limitado: las pruebas cubren modulos puros en memoria; el rendimiento real con extensiones C++/CUDA, triton o entrenamiento a gran escala no esta caracterizado.
- Idiomas: no se listan; no hay certeza de soporte multilingue.
- Cobertura de cuantizacion: solo se publica Q4_K_M; si se necesita mayor precision (Q8, F16) hay que cuantizar a partir del adaptador LoRA o del modelo base, proceso no documentado.
- Licencia: Apache-2.0 declarada, pero el modelo base pertenece a Google (`google/gemma-4-e4b-it`); conviene revisar los terminos de Gemma para produccion, ya que la compatibilidad de licencias no esta detallada.
- Numero de descargas y likes: 0 en el momento de la consulta, modelo publicado el 2026-12-30; no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPyTorch-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPyTorch
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
