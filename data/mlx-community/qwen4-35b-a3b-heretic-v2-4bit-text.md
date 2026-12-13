# mlx-community/Qwen4-35B-A3B-Heretic-V2-4bit-text

## Resumen

Qwen4-35B-A3B-Heretic-V2-4bit-text es una compilacion comunitaria en formato MLX de 4 bits del modelo Qwen4-35B-A3B, publicado originalmente por el equipo Qwen, sobre el que synthetic0x aplico su adaptador Heretic V2 para eliminar el comportamiento de rechazo (abliteration). El resultado lo distribuye mlx-community como modelo de generacion de texto optimizado para Apple Silicon, con pesos en safetensors y cuantizacion afin de 4 bits (grupo de 64, 4,5 bits por peso). El repositorio ocupa 31,3 GB y declara 55.518.000.128 parametros totales en los tensores, aunque la nomenclatura del modelo indica 35B con 3B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con ese perfil de activacion.

La relevancia de esta ficha es doble: por un lado, demuestra que Qwen4 puede ejecutarse en hardware Apple mediante MLX, aunque de momento solo a traves de un pull request abierto en mlx-lm (el #2140) y no de una version estable; por otro, ilustra el ecosistema de variantes "abliterated" que eliminan las negativas del modelo original, algo que tiene implicaciones legales y de seguridad claras. La model card advierte explicitamente de que el modelo responde a peticiones que el original declina y que no debe exponerse a terceros sin salvaguardas propias.

Se trata de un build experimental, no oficial, sin respaldo del equipo Qwen ni de synthetic0x. La licencia es Apache 2.0, heredada de todos los componentes de la cadena. La informacion disponible sobre idiomas, datos de entrenamiento y benchmarks formales es escasa: la model card solo ofrece mediciones puntuales realizadas en un unico Mac y cifras del autor sobre la version GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), variante Qwen4-35B-A3B |
| Parametros totales | 55.518.000.128 (segun safetensors); la nomenclatura indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de ~8k y respuestas de 20k tokens) |
| Tipos de cuantizacion | 4-bit affine, group size 64, 4,5 bits por peso (MLX) |
| Idiomas soportados | no disponible (la model card prueba en ingles, aleman y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros nominales y 3B activos por token, segun la convencion de nombres de Qwen. El tag `qwen4_moe` confirma la arquitectura MoE. La model card menciona que el modelo original incluye un codificador de vision y una cabeza MTP (multi-token prediction), ambos eliminados en este build, que es exclusivamente de texto. Tambien se refiere a pesos `ssm_out` y `linear_attn.out_proj`, lo que apunta a componentes de atencion lineal o hibrida dentro de la arquitectura, aunque no se detalla su funcionamiento.

El proceso de construccion consta de tres pasos documentados. Primero se toman los pesos V1 en BF16 de synthetic0x/Qwen4-35B-A3B-Heretic, verificados contra sus SHA256SUMS. Despues se fusiona el adaptador V2 a escala 1,5, la recomendada por su autor: el adaptador es una proyeccion sobre tres direcciones `b` por peso, aplicada como `W' = W - 1.5 b (bᵀW)` sobre 52 pesos en las capas 8 a 33. Finalmente se convierte con `mlx_lm.convert -q` a 4 bits. La model card advierte de un detalle tecnico importante: las matrices LoRA de llama.cpp almacenan las columnas de `ssm_out` en otro orden, por lo que una fusion directa sobre los pesos de Hugging Face da una similitud coseno de 0,07 frente a 0,9997 corrigiendo el orden; el script `merge_projection_lora.py` realiza esa fusion y su opcion `--check` lo verifica.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF o DPO del modelo base. El componente Heretic es una tecnica de abliteration (proyecto p-e-w/heretic) que elimina la direccion de rechazo de los pesos; el adaptador V2 se publico originalmente como LoRA para llama.cpp y este build lo traslada a MLX.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento (thinking) activado por defecto y controlable mediante `enable_thinking` y `reasoning_effort`.
- Razonamiento de varios pasos con esfuerzo configurable (low, medio, alto), aunque la model card reporta mas respuestas de razonamiento sin terminar en esfuerzos altos, sobre todo en ruso.
- Tool calling y function calling: mlx-lm selecciona automaticamente el parser de herramientas; en las pruebas internas acerto 23 de 30 casos.
- Capacidades multilingues parciales: las pruebas en aleman y ruso no produjeron respuestas en el idioma equivocado (0 de 30), aunque aparecieron entre 4 y 6 casos con caracteres chinos sueltos sobre 30 preguntas.
- Sin vision: el codificador de vision fue eliminado en este build.
- Sin aceleracion MTP: la cabeza de multi-token prediction tambien se excluyo.
- Comportamiento de rechazo eliminado: responde a peticiones que el modelo original declina.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en memoria unificada de 32-36 GB y puede ejecutarse con `mlx_lm.server` para prototipos de chat privado en Apple Silicon, sin depender de la nube.
- Generacion de codigo asistida en el editor: con tool calling integrado y un contexto que admite prompts de 8k tokens, puede conectarse a un servidor local compatible con la API de chat y usarse en tareas de autocompletado o refactorizacion.
- Investigacion sobre abliteration y alineacion: al ser una variante sin rechazo, sirve para estudiar como se comporta un modelo cuando se elimina la direccion de negativa, comparandolo con el original.
- Evaluacion de tool calling en agentes: los 30 casos internos de la model card muestran que el modelo tiende a hacer una consulta previa antes de actuar; es util para medir y depurar estrategias de planificacion en pipelines de agentes.
- Procesamiento de textos largos en local: una respuesta de 20.000 tokens se genero a 34-38 tok/s con el workaround del pull request, lo que permite resumir o reescribir documentos extensos en un Mac de gama alta.
- Traduccion y generacion multilingue controlada: las pruebas en aleman y ruso sin cambio de idioma sugieren utilidad para tareas de redaccion en esos idiomas, con revision posterior para los caracteres chinos sueltos.
- Experimentacion con cuantizacion MLX: sirve como referencia para medir el impacto de la cuantizacion 4-bit affine (grupo 64) en calidad y velocidad frente a builds GGUF del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. La model card incluye mediciones puntuales en un unico Mac (M1 Max, 64 GB, MLX 0.32.5, diciembre de 2026, thinking desactivado) frente al build Qwen3.6-35B-A3B Heretic 4-bit de Youssofal sobre el mismo mlx-lm:

| Metrica | Este build | Qwen3.6 Heretic 4-bit |
|---|---:|---:|
| Generacion | 36 tok/s | 62 tok/s |
| Primer token, prompt de ~8k sin cache (una ejecucion) | 10,5 s | 8,7 s |
| Tool calls, 30 casos internos | 23/30 | 27/30 |
| Rechazos, 15 prompts directos o adultos (en/de/ru) | 0/15 | 5/15 |
| Respuesta en idioma equivocado, 30 preguntas en aleman/ruso | 0/30 | 0/30 |
| Caracteres chinos sueltos, mismas 30 preguntas | 4-6/30 | 2/30 |

El autor de Heretic midio sobre la version GGUF (V1 + V2 a escala 1,5, llama.cpp, SMX4_L), cifras que no se repitieron en este build:

| Metrica | V1 | V1 + V2 a 1,5 |
|---|---:|---:|
| Rechazos juzgados por un LLM | 126/288 | 0/288 |
| Razonamiento sin terminar | 5/176 | 20/176 |
| GPQA-Diamond, thinking off | 147/198 | 139/198 |

## Requisitos de hardware

- Memoria: 29 GB tras la carga y 32-36 GB en picos con ejecuciones largas, segun la model card; mas con contextos extensos.
- Hardware objetivo: Apple Silicon con memoria unificada; las mediciones se hicieron en un M1 Max de 64 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; para CUDA habria que usar la version GGUF o los pesos originales.
- Cabe en Mac con 36 GB o mas de memoria unificada; en configuraciones de 32 GB el margen es muy justo.
- Despliegue: `mlx_lm.chat` y `mlx_lm.server`, con la version de mlx-lm del pull request #2140 (commit 7b35ab57159442082a64f0a8282ea61b4940cd17, MLX 0.32.5). No requiere `--trust-remote-code`.
- Rendimiento: 36 tok/s de generacion y 10,5 s hasta el primer token con un prompt de ~8k sin cache; respuestas largas sostenidas a 34-38 tok/s con el workaround del pull request.
- Limitacion conocida: `mlx_lm.server` puede fallar con `[metal::malloc] Resource limit (499000) exceeded` tras unos 15k tokens generados, por una fuga de cache de mlx-lm, no de los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Qwen4-35B-A3B Heretic V2, MLX 4-bit) | 35B nominales, 3B activos | no disponible | 36 tok/s; 23/30 tool calls; 0/15 rechazos | Apache 2.0 | Hugging Face, requiere mlx-lm del PR #2140 |
| Qwen3.6-35B-A3B Abliterated Heretic MLX 4-bit (Youssofal) | 35B nominales, 3B activos | no disponible | 62 tok/s; 27/30 tool calls; 5/15 rechazos | Apache 2.0 (segun el ecosistema) | Hugging Face, mlx-lm estable |
| Qwen4-35B-A3B original (Qwen) | 35B nominales, 3B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic V1 + V2 GGUF (synthetic0x) | 35B nominales, 3B activos | no disponible | 0/288 rechazos; 139/198 en GPQA-Diamond | Apache 2.0 | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- Modelo sin rechazo: responde a peticiones que el original declina; no debe exponerse a terceros sin salvaguardas propias. La responsabilidad de uso recae en el desplegador.
- Solo texto: sin vision y sin aceleracion MTP.
- Razonamiento incompleto: V2 aumenta los casos de razonamiento sin terminar (20/176 frente a 5/176 en V1), sobre todo en ruso con esfuerzo alto; con esfuerzo low o thinking desactivado el autor no observo casos.
- Caida en respuestas largas: `mlx_lm.server` puede fallar tras unos 15k tokens generados por una fuga de cache de mlx-lm; existe un workaround publicado en el pull request.
- Soporte inestable: Qwen4 solo funciona con el PR #2140 de mlx-lm; una version futura podria dejar de cargar este build.
- Idiomas: no hay lista oficial de idiomas soportados; las pruebas se limitan a ingles, aleman y ruso, con aparicion ocasional de caracteres chinos sueltos (4-6 de 30).
- Calidad degradada por abliteration: GPQA-Diamond baja de 147/198 a 139/198 en la version GGUF medida por el autor.
- Tool calling imperfecto: 23/30 en las pruebas internas, con fallos concentrados en casos donde se esperaba una accion directa y el modelo hizo primero una consulta.
- Sin benchmarks formales: las cifras proceden de un unico Mac y de pruebas pequenas, no de una suite estandar.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede violar normativas locales o las condiciones de uso de servicios de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-Heretic-V2-4bit-text
- Modelo base (Heretic V1): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Version GGUF con el adaptador V2: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Carga original del build MLX: https://huggingface.co/00maxim/Qwen4-35B-A3B-Heretic-V2-MLX-4bit
- Pull request de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Proyecto Heretic: https://github.com/p-e-w/heretic
- Build de comparacion Qwen3.6 Heretic MLX 4-bit: https://huggingface.co/Youssofal/Qwen3.6-35B-A3B-Abliterated-Heretic-MLX-4bit
- Equipo Qwen: https://huggingface.co/Qwen
