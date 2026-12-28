# Nanthasit/sakthai-context-0.5b-merged-v4

## Resumen

SakThai Context 0.5B Merged v4 es un checkpoint fusionado en `bfloat16` derivado de `Qwen/Qwen2.5-0.5B-Instruct` y afinado sobre el dataset `Nanthasit/sakthai-combined-v13` para function calling en tailandes e ingles, cubriendo turnos simples, multi-turno, llamadas paralelas y deteccion de herramientas irrelevantes. Lo desarrolla el autor de Hugging Face Nanthasit, dentro de la familia SakThai (House of Sak).

El modelo resuelve un caso concreto: ejecutar llamadas a herramientas fiables en entornos con restricciones de memoria (edge, movil, CPU), donde un modelo de 3B o superior no es viable. Con 494.032.768 parametros de pesos completos y una ventana de contexto heredada de Qwen2.5 (32.768 tokens segun la familia base; no se detalla en la model card de esta version), el checkpoint ocupa un repositorio de 2,0 GB en `safetensors` y puede cuantizarse para inferencia en torno a 1 GB.

Es relevante ahora porque el autor lo marca explicitamente como **deprecado y superado** por `sakthai-context-0.5b-merged-v8` y `v9`, con 47,6 % en BFCL v3 AST frente a versiones posteriores mas capaces. La ficha conserva su interes como referencia historica de una iteracion que corrigio una regresion grave de v3 (60,8 % de seleccion) y como ejemplo de pipeline de evaluacion reproducible de tool calling en tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only tipo Qwen2 (familia Qwen2.5), checkpoint fusionado a pesos completos |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card de esta version (ventana nominal de la familia Qwen2.5: 32.768 tokens); el entrenamiento uso `MAX_LEN=1536` |
| Tipos de cuantizacion | No se publican artefactos cuantizados en este repositorio; los pesos estan en `bfloat16` |
| Idiomas soportados | Tailandes (`th`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `transformers`, pipeline `text-generation`) |

Otros metadatos: modelo base `Qwen/Qwen2.5-0.5B-Instruct`; datasets de entrenamiento `Nanthasit/sakthai-combined-v13` y benchmark `Nanthasit/sakthai-bench-v2`; repositorio de 2,0 GB; creado el 2026-12-15 y actualizado el 2026-12-26; 2.131 descargas y 0 likes.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa de la familia Qwen2/Qwen2.5 con 494 millones de parametros, inicializada desde la version instruct de 0.5B. El autor documenta que el modelo se entreno con TRL usando `completion_only_loss=True` (enmascaramiento de perdida solo en los turnos del asistente), empaquetado BFD y adaptadores `rsLoRA` con rango `r=16` y `alpha=32` aplicados a todas las proyecciones de atencion y MLP. Antes de la fusion se aplicaron dos epocas: la primera sobre GPU L4 en `bfloat16` con `lr=2e-4` y la segunda como continuacion en caliente con `lr=1e-4`, sin eventos de NaN registrados.

El dataset `Nanthasit/sakthai-combined-v13` parte de 6.237 conversaciones, de las que se excluyeron 158 huellas exactas de `sakthai-bench-v2` y 302 filas de herramientas reservadas (`web_search`, `get_news_headlines`), quedando 5.777 conversaciones limpias que produjeron 11.087 pares de turnos de asistente con `MAX_LEN=1536` y `PARALLEL_OVERSAMPLE=3`. El entrenamiento mantiene paridad total con el formato ChatML de `sakthai_render.py`, empleando las etiquetas `tools` y `tool_call` tal cual se usan en la inferencia (`eval_bench.py`), con argumentos JSON tipados como objeto y sin cadenas doblemente codificadas. No se documenta en la informacion disponible el uso de RLHF, DPO ni otros metodos de alineacion posterior.

## Capacidades

- Function calling y tool use en tailandes e ingles, en modalidad de turno unico, multi-turno y con llamadas en paralelo.
- Deteccion de irrelevancia: decide no invocar herramientas cuando la consulta no lo requiere (100 % "No Tools" en el benchmark del autor).
- Generalizacion a herramientas no vistas (`Held-Out Tools Selection`: 90,2 %, 37 de 41).
- Generacion de texto conversacional heredada de la base instruct de Qwen2.5, compatible con formatos de chat ChatML.
- Integracion con `transformers`, `text-generation-inference` y endpoints compatibles.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistentes de voz o chat en tailandes en dispositivos con poca memoria: el modelo decide la herramienta correcta con un 93,6 % de seleccion y cabe en torno a 1 GB cuantizado, lo que permite ejecutarlo en moviles y equipos de gama baja.
- Automatizacion de atencion al cliente con llamadas a APIs internas (consultar pedido, cambiar direccion, crear ticket): el modo de llamadas paralelas con 61,3 % en argumentos permite resolver varias acciones en un solo turno.
- Agentes edge para tareas domoticas o IoT: la capacidad de rechazar herramientas irrelevantes al 100 % en la particion de irrelevancia evita invocaciones espurias cuando el usuario conversa sin intencion de ejecutar una accion.
- Pipelines de enrutado de intenciones en back-office: seleccionar la herramienta/servicio adecuado entre un catalogo extenso (90,2 % en herramientas reservadas) antes de delegar en un modelo mayor.
- Chatbots bimodales tailandes-ingles en comercio electronico: el modelo alterna idiomas dentro de la misma conversacion y soporta el formato ChatML que ya consumen many frontends tipo chat-ui.
- Evaluacion comparativa y prototipado rapido: sirve como linea base ligera reproducible frente a adaptadores LoRA y versiones mayores de la misma familia (v8, v9, 1.5B y 3B) en el leaderboard del autor.
- Despliegue en entornos sin GPU: al ser un modelo de 0,5B en `bfloat16` y compatible con cuantizacion posterior a GGUF por herramientas externas, es apto para CPUs de portatil en tareas de baja concurrencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y la model card; ninguno esta verificado de forma independiente (`verified: false`). Dataset: `Nanthasit/sakthai-bench-v2`, particion `test`.

| Metrica | v4 (este modelo) | Baseline (`0.5b-merged`) | v3 (superado) |
|---|---:|---:|---:|
| Overall Selection (multiset-selection-v2) | 93,6 % | 91,4 % | 60,8 % |
| Overall Strict (name + arguments) | 45,7 % | 45,7 % | 14,7 % |
| Simple Selection / Arguments | 93,3 % / 30,0 % | 93,3 % / 38,0 % | 39,3 % / 14,7 % |
| Parallel Selection / Arguments | 92,7 % / 61,3 % | 84,7 % / 53,3 % | no disponible |
| Irrelevance Tools / No Tools | 92,7 % / 100,0 % | 93,3 % / 100,0 % | no disponible |
| Held-Out Tools Selection (n=41) | 90,2 % (37/41) | 90,2 % (37/41) | no disponible |
| Degeneraciones | 0 | 0 | no disponible |

Dato adicional citado por el autor: la familia recomienda `sakthai-context-0.5b-merged-v8` con 47,6 % en BFCL v3 AST (evaluacion externa, 1.240 filas), frente a versiones v9 y v10 con 44,2 % y 44,4 %. No hay resultados publicados para este v4 en BFCL v3.

## Requisitos de hardware

- VRAM estimada en inferencia: en `bfloat16`, aproximadamente 1,0-1,2 GB solo para pesos, mas cache KV y activaciones (en torno a 1,5-2 GB en funcion de la longitud de contexto). Cuantizado a 8 bits, aproximadamente 0,6-0,8 GB; a 4 bits, aproximadamente 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para `bfloat16`; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100, H100, L4 (la propia model card usa una L4 para su entrenamiento). Tambien cabe en GPUs integradas modernas y en CPU por cuantizacion.
- Cabe en GPU de consumo: si, desde modelos con 2 GB de VRAM en `bfloat16` y desde menos de 1 GB cuantizado.
- Opciones de despliegue: `transformers`, `text-generation-inference`, endpoints compatibles; para cuantizacion y CPU, herramientas derivadas como `llama.cpp` o `Ollama` tras conversion a GGUF (la model card no publica GGUF oficiales de esta version, a diferencia de la familia 3B).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Estado |
|---|---|---|---|---|---|
| `sakthai-context-0.5b-merged-v4` (este) | 0,494B | no disponible (familia Qwen2.5: 32.768) | 93,6 % seleccion / 45,7 % strict (bench-v2); sin BFCL v3 | Apache 2.0 | Deprecado; recomendado migrar a v8/v9 |
| `sakthai-context-0.5b-merged-v8` | 0,5B | no disponible | 47,6 % BFCL v3 AST; 84,4 % seleccion / 32,0 % strict | Apache 2.0 | Recomendado por el autor para 0.5B |
| `sakthai-context-0.5b-merged-v9` | 0,5B | no disponible | 44,2 % BFCL v3 AST; 83,8 % seleccion / 30,7 % strict | Apache 2.0 | Publico, sucesor |
| `sakthai-context-1.5b-tools-sft-v7` | 1,5B (LoRA) | no disponible | 65,6 % BFCL v3 AST; 90,6 % seleccion | Apache 2.0 | Recomendado para 1.5B |
| `sakthai-context-3b-merged-v8.1` | 3B | no disponible | 86,5 % BFCL v3 AST; 86,0 % seleccion; 78,8 % sin llamada | Apache 2.0 | Flagship de la familia |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,494B | 32.768 (segun familia) | No disenado especificamente para tool calling en tailandes | Apache 2.0 | Base |

La comparativa no dispone de cifras en el mismo benchmark (BFCL v3 AST) para el v4, por lo que la comparacion directa entre v4 y v8/v9 solo es fiable en `sakthai-bench-v2`.

## Limitaciones y advertencias

- Estado deprecado: la model card advierte explicitamente que v4 esta superado y recomienda `0.5b-merged-v8` o `v9`. No deberia adoptarse en nuevos despliegues.
- Brecha seleccion/argumentos: aunque la seleccion de herramienta alcanza el 93,6 %, la metrica estricta (nombre + argumentos) cae al 45,7 %, y los argumentos en llamadas simples solo aciertan el 30,0 %. El riesgo de invocar la herramienta correcta con parametros incorrectos es alto.
- Resultados no verificados: todas las metricas del `model-index` llevan `verified: false` y proceden del propio autor, en un benchmark propio con posible sesgo de diseno.
- Idiomas: el soporte documentado se limita a tailandes e ingles; el rendimiento fuera de ese par no se ha evaluado.
- Entrenamiento acotado a `MAX_LEN=1536`: el modelo se afino a esa longitud, por lo que la calidad mas alla de ese tramo de contexto no esta validada aunque la arquitectura base admita mas.
- Sesgos y alucinacion: no se publican analisis de sesgos; como modelo de 0.5B entrenado sobre datos conversacionales del autor, la generacion libre puede contener fabricaciones, especialmente fuera del dominio de tool calling.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-0.5B-Instruct, tambien Apache 2.0.
- Ausencia de artefactos GGUF propios y de informes de latencia/throughput: sera necesario medir rendimiento antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador LoRA asociado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Benchmark suite: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Sucesor recomendado (v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Sucesor (v9): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Modelo insignia de la familia (3B): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo equilibrado (1,5B): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
