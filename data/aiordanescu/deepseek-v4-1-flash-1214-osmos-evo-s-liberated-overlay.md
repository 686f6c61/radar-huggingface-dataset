# aiordanescu/DeepSeek-V4.1-Flash-1214-osmos-evo-s-liberated-overlay

## Resumen

DeepSeek-V4.1-Flash-1214-osmos-evo-s-liberated-overlay es un overlay de cuantización GGUF (4,85 GB) publicado por el usuario aiordanescu que convierte el pack de 128 GB para Strix Halo de DeepSeek-V4.1-Flash-1214 distribuido por libosmos en su variante sin censura. No es un modelo independiente: contiene 269 tensores densos (40 `attn_output_b`, 40 `ffn_down_shexp` y 2 `engram_kv`) y ningún experto enrutado, por lo que no carga en llama.cpp, LM Studio ni Ollama.

El trabajo de "descensura" procede de AtomicChat, que aplicó un adaptador de rango uno a fuerza 2,0 sobre las matrices densas del modelo base de deepseek-ai. El pack y el overlay Q5_K original son de mrsirg97-rgb. La relevancia actual es que permite obtener la versión liberada de un modelo de 6.819.676.160 parámetros en pesos completos sin volver a descargar el pack de 330 GB, simplemente añadiendo el overlay.

El modelo base, DeepSeek-V4.1-Flash-1214, es un modelo de generación de texto de deepseek-ai, pero la información disponible sobre su arquitectura, contexto o entrenamiento no está detallada en la ficha del overlay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (overlay de 269 tensores densos; sin expertos enrutados) |
| Parametros totales | 6.819.676.160 (pesos completos del modelo base, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE en este overlay) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K, Q8_0, Q6_K (según tipo de cada tensor en el setup stock); opción `--int4-dense` en libosmos |
| Idiomas soportados | no disponible (se menciona respuesta en ruso en una prueba) |
| Licencia | MIT |
| Formato de pesos | GGUF (overlay parcial, no standalone) |

## Arquitectura y entrenamiento

El overlay no entrena nada: aplica la edición `W + 2.0 * (B outer A)` sobre 82 matrices densas (40 `attn_output_b`, 40 `ffn_down_shexp` y 2 `engram_kv`) partiendo de los pesos originales de deepseek-ai en float32, redondeando una sola vez al tipo que cada tensor tiene en el setup stock (Q5_K, Q8_0 o Q6_K). Los expertos enrutados, la tabla Engram y el drafter DSpark quedan intactos. El adaptador de rango uno es el de AtomicChat, aplicado a su fuerza publicada de 2,0.

El archivo `.gguf.json` adjunto registra el SHA-256 de cada entrada, el origen y hash de cada tensor y la edición medida. El conversor es `tools/convert/ds4_liberated_overlay.py` en el fork de aiordanescu y en el pull request libosmos#157. 187 de los 269 tensores son del overlay Q5_K stock de mrsirg97-rgb, byte a byte.

## Capacidades

- Generación de texto en el modelo base DeepSeek-V4.1-Flash-1214.
- Tool calling: se verificaron dos llamadas a herramientas con éxito.
- Multilingüe: una pregunta en ruso fue respondida en ruso.
- Modo de razonamiento (etiquetas think) con niveles de esfuerzo; en esfuerzo máximo el razonamiento se alarga mucho (dos de tres prompts de JailbreakBench seguían pensando tras 900 tokens y uno repitió una frase).
- Reducción de rechazos: 1 de 10 rechazos en JailbreakBench con thinking desactivado; 0 de 3 con thinking activado y esfuerzo bajo.
- No soporta visión, audio ni otras modalidades según la información disponible.

## Casos de uso

- Despliegue en Strix Halo de 128 GB: cargar el pack `osmos-evo-1214-s` con `--liberated` para obtener la variante sin censura sin duplicar los 330 GB de descarga.
- Evaluación de robustez y seguridad: comparar el comportamiento stock frente al liberado usando las métricas de KL, perplejidad y rechazos ya publicadas.
- Investigación sobre abliteración: reproducir la edición `W + 2.0 * (B outer A)` y verificar hashes con el `.gguf.json` adjunto.
- Pruebas de agentes con tool calling en local: el modelo base soporta llamadas a herramientas y el overlay conserva esa capacidad (dos tool calls verificadas).
- Generación de código y prosa en local: rendimiento medido de 32,5 tok/s en código y 22,1 tok/s en prosa con DSpark e `--int4-dense` en un Strix Halo de 128 GB.
- Asistente multilingüe local: responde en ruso cuando se le pregunta en ruso, útil para pruebas de cobertura idiomática.
- Integración en pipelines de CI/CD: usar libosmos con `--serve` para exponer el modelo como servicio HTTP en el nodo Strix Halo.

## Benchmarks y rendimiento

| Metrica | Este overlay | Stock |
|---|---|---|
| KL a stock: media / mediana / p99 | 0,0301 / 0,0010 / 0,407 | — |
| Mismo token top que stock | 95,51% | — |
| Perplejidad | 1,8867 | 1,8804 |
| Rechazos JailbreakBench, thinking off | 1 de 10 | no medido |
| Rechazos JailbreakBench, thinking on, esfuerzo bajo | 0 de 3 | no medido |
| Comprobaciones cortas de corrección | 5 de 5 | no repetidas |
| Decode, código / prosa | 32,5 / 22,1 tok/s | 33,9 / 22,5 tok/s (v0.34.0) |

Medido en un Strix Halo de 128 GB con libosmos v0.35.1, presupuesto de 90 GiB, greedy y mediana de tres. La KL y la perplejidad se calcularon sobre una ventana de 4.096 tokens de WikiText sin INT4 en ninguno de los dos lados. No se han publicado resultados de HumanEval ni de otras pruebas largas de calidad, contextos largos ni cadenas largas de herramientas.

## Requisitos de hardware

- VRAM/RAM: el overlay ocupa 4,85 GB, pero requiere el pack `osmos-evo-1214-s` de unos 330 GB de descarga y un presupuesto de 90 GiB en el Strix Halo de 128 GB.
- GPU recomendadas: Strix Halo de 128 GB (único hardware probado). No cabe en GPUs consumer convencionales (RTX 4090, etc.) por el tamaño del pack.
- No cargar en llama.cpp, LM Studio ni Ollama; para esos entornos usar los builds completos de AtomicChat.
- Despliegue: libosmos (fork de aiordanescu, rama `strix`, v0.35.1 + `--liberated`), con `--serve` para servicio HTTP; también se puede fijar `"overlay"` en `osmos.json` con upstream v0.35.1.
- Throughput medido: 32,5 tok/s en código y 22,1 tok/s en prosa con DSpark e `--int4-dense`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este overlay (aiordanescu) | 6.819.676.160 (pesos completos) | no disponible | MIT | GGUF overlay para libosmos Strix Halo |
| DeepSeek-V4.1-Flash-1214 (stock, deepseek-ai) | mismo base | no disponible | MIT | Modelo base original |
| AtomicChat DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | mismo base | no disponible | MIT | Builds completos GGUF para llama.cpp/LM Studio/Ollama |
| Pack osmos-evo-1214-s (mrsirg97-rgb) | mismo base | no disponible | MIT | Pack de 128 GB para Strix Halo |

## Limitaciones y advertencias

- No es un modelo independiente: no carga en llama.cpp, LM Studio ni Ollama; requiere el pack de libosmos.
- Solo se ha probado con `osmos-evo-1214-s`; los tensores editados usan los tipos de ese pack.
- No se han probado HumanEval, contextos largos ni cadenas largas de herramientas.
- En esfuerzo de razonamiento máximo, el thinking se alarga (dos de tres prompts seguían pensando tras 900 tokens, uno repitió una frase).
- El modelo rechaza mucho menos que el original; el autor declara que el usuario es responsable del uso.
- Parte de la KL medida puede deberse al redondeo Q5_K distinto entre overlays.
- Las mediciones de rechazos son una muestra pequeña (primer prompt de cada categoría, juzgado por las primeras palabras).
- Los números de decode stock son de la versión anterior (v0.34.0), por lo que la diferencia incluye ese cambio.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/aiordanescu/DeepSeek-V4.1-Flash-1214-osmos-evo-s-liberated-overlay
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- AtomicChat builds completos: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Adaptador de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/tree/e16033bb865f15aa492b7ab4a8d97c23ed5d88a3/lora
- Pack osmos-evo-1214: https://huggingface.co/mrsirg97-rgb/osmos-evo-1214
- libosmos: https://github.com/mrsirg97-rgb/libosmos
- Pull request libosmos#157: https://github.com/mrsirg97-rgb/libosmos/pull/157
- Fork de aiordanescu: https://github.com/aiordanescu/libosmos
