# 1bit-MONSTER/qwen3.5-4b-loom

## Resumen

`1bit-MONSTER/qwen3.5-4b-loom` es un paquete de despliegue para el runtime Loom (ecosistema HRX de ROCm) construido sobre el checkpoint GGUF `Qwen3.5-4B-Q6_K.gguf` de `unsloth/Qwen3.5-4B-GGUF`, es decir, una cuantizacion Q6_K de 3,53 GB del modelo Qwen3.5-4B de 4.000 millones de parametros con capacidad de vision (pipeline `image-text-to-text`). No se trata de un modelo nuevo ni de un ajuste fino: el autor empaqueta el GGUF sin modificar junto con programas `.loom` y un `model.json`, orientados a ejecucion en GPU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con decodificacion especulativa DFlash y servidor compatible con la API de OpenAI (`loom-serve`, endpoint `/v1/chat/completions`).

El paquete es relevante porque documenta de forma medible el compromiso entre tamano y fidelidad numerica: el autor fija un umbral propio de "mismo top-1 token >= 95 %" frente a las logits del BF16 de referencia y elige la cuantizacion mas pequena que lo supera con margen estadistico (Q6_K: 96,814 ± 0,275 % de coincidencia top-1, KLD medio 0,004362; Q4_K_XL queda descartado con 93,21 ± 0,39 %). Ademas, publica cifras de rendimiento frente a llama.cpp ROCm sobre la misma maquina, con mejoras de decodificacion del 37 % al 63 % y de prefill del 56 % al 69 % en documentos de hasta 32k tokens.

La ficha describe el paquete tal como lo publica el autor. Se conserva el termino original `dflash` de sus etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`) heredada de Qwen3.5-4B; no se detalla en la informacion disponible |
| Parametros totales | 4B (segun el identificador `Qwen3.5-4B`; no se publica el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens verificados en las mediciones de rendimiento (contexto nativo no especificado) |
| Tipos de cuantizacion | Q6_K (paquete principal, 3,53 GB); la escalera medida incluye ademas Q8_0 (4,48 GB), UD-Q4_K_XL (2,91 GB) y BF16 de referencia (8,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado en `.loom` con `model.json`), compatible con llama.cpp |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento propio: reutiliza el checkpoint `Qwen3.5-4B-BF16.gguf` de `unsloth/Qwen3.5-4B-GGUF` (revision `e87f1764`, sha256 `9e6e2841a75f503ccb330831832fd7861266e187e0dbf149a954219ccb8c197a`, PPL 10,9758 ± 0,48056) y publica una cuantizacion Q6_K (sha256 `fdedd781…`). La innovacion tecnica del card no es arquitectonica sino de infraestructura: el runtime Loom ejecuta el GGUF en la GPU integrada Strix Halo con decodificacion especulativa DFlash (profundidad 3) mediante un drafter del mismo modelo base (`base_model:drafter:unsloth/Qwen3.5-4B-GGUF`), ademas de espera activa de completados GPU (`completion_spin_ns=4294967295`) y un pool de memoria de reserva fija (`--pool_backing=fixed`). El paquete se genero con el flujo `loom-skills` sobre un Ryzen AI Max+ 395.

La cuantizacion se valido con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens de `wikitext-2-raw` (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`). La regla de seleccion es explicita: la cuantizacion medida mas pequena que supera el 95 % de coincidencia top-1 con margen de al menos un error estandar. Q6_K cumple con 96,814 ± 0,275 % (+1,81 = 6,6 SE); Q8_0 cumple con 98,43 ± 0,20 %; UD-Q4_K_XL no cumple (93,21 ± 0,39 %). No se documenta en el card el uso de RLHF, DPO ni datos de entrenamiento del modelo base; la model card muestra un interruptor de razonamiento con etiquetas think desactivado por defecto en el ejemplo de peticion (`"enable_thinking": false`).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat servida en `/v1/chat/completions`.
- Procesamiento de imagen y texto (`image-text-to-text`, etiqueta `vision`).
- Razonamiento opcional controlado por la bandera `enable_thinking` de la plantilla de chat.
- Decodificacion especulativa con DFlash (profundidad 3) y modo sin drafting (`draft_depth` 0) seleccionable.
- Servicio tipo OpenAI API con prefijo `http://127.0.0.1:8080/v1`.
- Soporte de multiples peticiones concurrentes: medido con 4 flujos en paralelo (216,3 tok/s agregados de decodificacion).
- Contexto largo verificado hasta 32k tokens tanto en decodificacion como en prefill.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning explicito: no disponible; solo la bandera de thinking.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32k tokens de contexto verificado y un servicio compatible con API de OpenAI, de modo que se puede sustituir un endpoint existente sin reescribir el cliente; en Strix Halo rinde 61,9 tok/s de decodificacion a 32k y 77,96 tok/s tras un prompt de ~2k con drafting activo.
- Asistente multimodal sobre documentos escaneados: su pipeline `image-text-to-text` permite enviar imagenes junto con texto y recibir descripciones o extracciones; encaja en flujos ligeros de claseificacion de tickets, recibos y capturas, con prefill de 2.800 tok/s a ~1k tokens que reduce la latencia del primer token.
- Servicio de inferencia en equipos de escritorio o nodos de borde con GPU AMD integrada: el paquete Q6_K ocupa 3,53 GB y el card documenta rendimiento concreto en Ryzen AI Max+ 395 (gfx1151), por lo que es una alternativa viable a devolver modelos a servidores con GPU discreta cuando el presupuesto energetico o de hardware es limitado.
- Procesado por lotes de documentos largos (hasta 32k tokens): con 2.144,5 tok/s de prefill a 32k, un documento extenso se preprocesa en decenas de segundos; util para resumen, clasificacion y extraccion de entidades en pipelines nocturnos.
- Comparacion y evaluacion de cuantizaciones: el paquete incluye la escalera Q6_K / Q8_0 / UD-Q4_K_XL / BF16 con KLD y coincidencia top-1 medidos, de modo que sirve de referencia reproducible para decidir cuantizacion en investigacion de despliegue.
- Servidor de prueba con concurrencia moderada: con 4 flujos simultaneos agrega 216,3 tok/s, adecuado para equipos pequenos o una demo en producción interna con pocos usuarios concurrentes.
- Base para experimentos de decodificacion especulativa: al incluir drafter y configuracion de profundidad de borrador, permite medir de forma directa el efecto del drafting (80,26 frente a 51,47 tok/s en decodificacion corta con Q6_K).

## Benchmarks y rendimiento

Fidelidad numerica frente al BF16 de referencia (KLD y coincidencia top-1, llama.cpp fork `345dbad3c`, 16 ventanas × 512 tokens de wikitext-2-raw):

| Fichero | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| `Qwen3.5-4B-BF16.gguf` (referencia) | 8,42 GB | 0,0000 | 100,00 % |
| `Qwen3.5-4B-Q6_K.gguf` (este paquete) | 3,53 GB | 0,004362 | 96,814 ± 0,275 % |
| `Qwen3.5-4B-Q8_0.gguf` (paquete anterior) | 4,48 GB | 0,0011 | 98,43 ± 0,20 % |
| `Qwen3.5-4B-UD-Q4_K_XL.gguf` (paquete anterior) | 2,91 GB | 0,0168 | 93,21 ± 0,39 % |

Throughput en Ryzen AI Max+ 395 (gfx1151), `loom-benchmark perf.py`, `hrx-loom 0.3.0`, preset `chat`:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q6_K (este paquete) | con drafting (DFlash, profundidad 3) | 80,26 | 77,96 | 2800,3 | 2812,6 |
| Q6_K (este paquete) | sin drafting (`draft_depth` 0) | 51,47 | 48,88 | 2810,4 | 2864,1 |
| Q8_0 (paquete anterior) | con drafting (DFlash, profundidad 3) | 75,50 | 69,48 | 2828,9 | 3009,0 |
| Q8_0 (paquete anterior) | sin drafting (`draft_depth` 0) | 46,37 | 45,31 | 3063,1 | 3128,9 |

Loom frente a llama.cpp ROCm `llamacpp-rocm/b1395` sobre el mismo GGUF, maquina y prompts (drafting activo en Loom, desactivado en llama.cpp en las filas de un flujo):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 61,1 | 92,8 | +52 % | 78,6 | 118 % |
| Decode tok/s, 2k de contexto | 54,6 | 89,2 | +63 % | 76,9 | 116 % |
| Decode tok/s, 32k de contexto | 45,2 | 61,9 | +37 % | 57,7 | 107 % |
| Prefill tok/s, documento de 1k | 1764,1 | 2750,3 | +56 % | 6078,9 | 45 % |
| Prefill tok/s, documento de 2k | 1713,3 | 2845,5 | +66 % | 6024,1 | 47 % |
| Prefill tok/s, documento de 8k | 1628,7 | 2751,9 | +69 % | 5715,0 | 48 % |
| Prefill tok/s, documento de 16k | 1497,7 | 2516,6 | +68 % | 5349,1 | 47 % |
| Prefill tok/s, documento de 32k | 1269,9 | 2144,5 | +69 % | 4741,8 | 45 % |
| 4 flujos, decode agregado tok/s | 170,7 | 216,3 | +27 % | 311,1 | 70 % |

No hay resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible; las unicas metricas de calidad son las de fidelidad numerica de cuantizacion (KLD y coincidencia top-1) y la perplejidad de la referencia BF16 (10,9758 ± 0,48056). Nota metodologica del autor: la comparacion con llama.cpp usa drafting en Loom y sin drafting en llama.cpp en las filas de un flujo, no es la misma eleccion en ambos motores; los valores son medianas de 1 sesion y una diferencia dentro de ±3 % se considera empate.

## Requisitos de hardware

- VRAM/espacio de pesos: 3,53 GB para el Q6_K (paquete principal), 4,48 GB para Q8_0, 2,91 GB para UD-Q4_K_XL y 8,42 GB para BF16 de referencia. La memoria real de ejecucion incluye el pool fijo (`--pool_backing=fixed`) y la cache KV para el contexto servido (el autor usa `-c 35024` en llama.cpp, lo que implica soportar 32k de contexto).
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), con backend ROCm y `--device=amdgpu://`. No se documentan mediciones en GPU NVIDIA ni en otras AMD.
- Cabe en GPU integrada: si, el conjunto de la plataforma Strix Halo con memoria unificada es el escenario medido.
- Opciones de despliegue: `loom-serve` (multiplataforma HRX/ROCm, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y llama.cpp ROCm, usado por el autor como referencia. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: en Strix Halo con Loom y drafting, 92,8 tok/s de decode en prompt corto y 61,9 tok/s a 32k; prefill de 2.750 a 2.845 tok/s entre 1k y 2k y 2.144,5 tok/s a 32k; 216,3 tok/s agregados con 4 flujos sin drafting. Sin drafting, el mismo Q6_K baja a 51,47 tok/s de decode (48,88 tras prompt de ~2k).
- Requisito de CPU durante la inferencia: la configuracion medida activa espera activa (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo GPU en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.5-4b-loom` (Q6_K) | 4B | 32k verificado | 92,8 tok/s decode; 2.750 tok/s prefill (Strix Halo, Loom) | Apache-2.0 | HF, 286 descargas |
| `unsloth/Qwen3.5-4B-GGUF` (BF16) | 4B | no disponible | Solo referencia de fidelidad: KLD 0,0000, PPL 10,9758 | Apache-2.0 (heredada) | HF, modelo base |
| `1bit-MONSTER` paquete Q8_0 (anterior) | 4B | 32k verificado | 75,50 tok/s decode con drafting; 98,43 % top-1 | Apache-2.0 | HF, paquete anterior |
| `1bit-MONSTER` paquete UD-Q4_K_XL (anterior) | 4B | no disponible | 93,21 % top-1 (por debajo del umbral del autor) | Apache-2.0 | HF, paquete anterior |

No se dispone en la informacion proporcionada de comparativas con modelos de otra familia o de otros autores; la comparativa se limita a las variantes del mismo Qwen3.5-4B publicadas por el autor.

## Limitaciones y advertencias

- Los datos de rendimiento son de 1 sesion y medianas de 1 repeticion por fila; el propio autor reconoce una ventana de ruido de ±3 % en la misma ejecucion, por lo que las diferencias pequenas no son concluyentes.
- La comparacion frente a llama.cpp no usa la misma configuracion de decodificacion especulativa en ambos motores (drafting activo en Loom, desactivado en llama.cpp), lo que favorece a Loom en las filas de un flujo.
- Toda la evidencia de rendimiento procede de una unica maquina (Ryzen AI Max+ 395, gfx1151) con ROCm 0.3.0 de `hrx-loom`; no hay datos en otras GPU, en sistemas NVIDIA, ni con vLLM o TGI.
- El umbral de "95 % de mismo top-1" es una regla de seleccion propia del autor, medida en 16 ventanas de 512 tokens de `wikitext-2-raw` en CPU, no una evaluacion de calidad de tareas.
- El autor advierte que `Qwen3.5-4B-UD-Q4_K_XL.gguf` no supera su umbral (93,21 ± 0,39 %); no se recomienda su uso si se replica este criterio.
- Los codigos sha256 de los ficheros estan truncados en el card (`fdedd781…`, `10cc391b…`, `b252c561…`), por lo que no se puede verificar la integridad del paquete solo con la informacion publicada.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en el card; se heredan del modelo base Qwen3.5-4B, que no se documenta aqui.
- Idiomas soportados y cobertura multilingue: no disponibles.
- Tool calling y function calling: no documentados; no asumir su disponibilidad en producción.
- La licencia Apache-2.0 se declara en los metadatos, pero no hay una clausula explicita sobre el uso comercial del paquete ni sobre la redistribucion de los programas `.loom`; conviene revisar el EULA de HRX/ROCm junto con la licencia del modelo base.
- El despliegue usa espera activa (`completion_spin_ns=4294967295`) y un pool de memoria fijo, comportamiento que puede no ser adecuado en equipos donde la CPU se comparte con otros servicios.
- El paquete tiene 286 descargas y 0 "likes" en la fecha consultada: la validacion por terceros es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Loom / HRX (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
