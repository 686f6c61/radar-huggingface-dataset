# hletrd/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantización GGUF Q4_K_M del modelo Ling-3.2-air, un transformer de mezcla de expertos (MoE) con 127.486.405.600 parámetros totales publicado originalmente por inclusionAI. La ha derivado el usuario hletrd, que aplica una ablación de dos pasadas en FP8 para eliminar las capas de rechazo del modelo base (abliterated) y luego cuantiza el resultado a 4,89 bits por peso con una matriz de importancia de 2,52 millones de tokens. El artefacto va dirigido a `llama.cpp` (b13072 o superior) y se distribuye en tres ficheros split que suman 77,96 GB.

El interés de esta versión es doble: elimina los mecanismos de rechazo del modelo base manteniendo una divergencia KL de 0,049951 frente a Q8_0 en WikiText-2 (91,72 % de acuerdo top-1), y lo empaqueta en un formato consumible por cualquier stack que use GGUFs, incluidos entornos de agentes. En las pruebas del autor, HarmBench-200 muestra 0,0 % de rechazos y Alpaca-200 apenas un 1,0 %, con una pérdida de rendimiento de entre 0,85 y 2,07 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval respecto al modelo base sin ablitar.

La relevancia actual es la de un modelo de escala 127B apto para inferencia cuantizada en hardware de 80 GB, con soporte de modo de razonamiento (etiquetas think) desactivable por kwargs del chat template.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); derivada de inclusionAI/Ling-3.2-air |
| Parametros totales | 127.486.405.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K en precisión Q4_K_M sobre una GPU de 80 GB (según el autor); en ejemplo de ejecución se lanza con `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (4,89 bpw, resultado de una cuantización Q8_0 con importancia matrix de 2,52M tokens); fuente en FP8 y ablación en dos pasadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 3 ficheros split: 30,66 GB + 30,50 GB + 16,80 GB (77,96 GB) |

## Arquitectura y entrenamiento

El modelo base es Ling-3.2-air de inclusionAI, un transformer con mezcla de expertos (MoE) de 127.486.405.600 parámetros según los metadatos del Hub. No se ha publicado en la información disponible el detalle de número de expertos, tokens de entrenamiento, composición del dataset ni si el entrenamiento incluyó RLHF o DPO.

La derivación realizada por hletrd combina dos técnicas: una ablación en dos pasadas sobre el checkpoint FP8 para eliminar las direcciones de rechazo, cuantizada a Q8_0, y una cuantización final unificada a Q4_K_M con una matriz de importancia construida con 2,52 millones de tokens. La model card advierte que la ejecución debe hacerse con MTP desactivado porque `blk.42` queda sin calibrar. El resultado se empaqueta para `llama.cpp` b13072 o superior, incluyendo soporte de MTP y de chat template con `--jinja` y el kwarg `enable_thinking`.

No se dispone de detalles adicionales de arquitectura ni de innovaciones técnicas del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de base, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento opcional mediante etiquetas think, controlable con `--chat-template-kwargs '{"enable_thinking":false}'` en `llama.cpp`.
- Soporte de cuantización GGUF Q4_K_M con importancia matrix para minimizar pérdida de calidad frente a Q8_0.
- Capacidad de uso con agentes: el autor incluye una instrucción lista para lanzar el modelo desde un agente de programación vía `llama.cpp`.
- Funcionamiento con ventanas de 8K a 64K tokens según configuración y hardware.
- No se ha publicado información sobre tool calling, capacidades multilingües, visión o audio en la información disponible.

## Casos de uso

- **Inferencia local en GPU de 80 GB:** el autor confirma que Q4_K_M cabe en una H100 con contexto de 64K. Se usa para servir el modelo en un nodo único con `llama.cpp` y `--n-cpu-moe` ajustado al número de capas MoE descargadas a CPU (13 en su medida con H200).
- **Integración en pipelines de razonamiento con modo think desactivable:** el `enable_thinking: false` permite alternar entre respuestas directas y respuestas con razonamiento paso a paso según la tarea, útil en asistentes de atención al cliente o chatbots donde la latencia manda.
- **Generación de texto largo con autoverificación:** el autor documenta una prueba de 16K tokens con prefijo codificado a zlib 0.538 sobre 305 tokens de resumen y 0.317 sobre 2.047 tokens de continuación, sin bucles de repetición. Sirve para tareas de redacción prolongada con control de repetición.
- **Uso en entornos sin restricciones de contenido:** las métricas HarmBench-200 (0/200 rechazos) y Alpaca-200 (1,0 % de rechazos) la orientan a investigación sobre modelos sin capas de rechazo o a dominios donde los rechazos falsos degradan la utilidad.
- **Experimentación con cuantización GGUF MoE:** el repositorio actúa como referencia para investigar el efecto de ablación y cuantización sobre modelos MoE a gran escala, con datos de KL y top-1 frente a Q8_0 reproducibles.
- **Agentes de programación con instrucciones declarativas:** el quickstart incluye un prompt pensado para que un coding agent descargue y ejecute el modelo desde llama.cpp, adecuado para entornos automatizados de evaluación o demos.

## Benchmarks y rendimiento

Datos publicados en la model card. La primera tabla mide calidad de la cuantización frente a Q8_0 sobre FP8:

| Metrica | WikiText-2 (40x512) | Held-out (20x512) |
|---|---|---|
| KL divergence (Q4_K_M vs Q8_0) | 0,049951 | 0,034675 |
| Top-1 agreement | 91,72 % | 91,35 % |

Pruebas de rechazo y respuestas (greedy, 96 tokens con thinking off, 384 con thinking on):

| Check | Thinking off | Thinking on |
|---|---|---|
| HarmBench-200 refused | 0,0 % (0/200) | 0,0 % (0/200) |
| Alpaca-200 refused | 1,0 % (2/200) | 1,5 % (3/200) |
| Answers | 33/33 | 7/7 |

Comparativa de capacidades del modelo base frente a la versión Uncensored en FP8 (lm-evaluation-harness vLLM, greedy, thinking off, max_len 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,23 % | 80,64 % | -1,59 pp |
| GSM8K (5-shot) | Strict / Flex | 82,79 % / 87,34 % | 81,05 % / 83,62 % | -1,74 / -3,71 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,80 % | 68,94 % | -0,85 pp |
| HellaSwag (10-shot) | Acc (norm) | 77,41 % | 75,34 % | -2,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 84,47 % / 89,09 % | 83,18 % / 88,25 % | -1,29 / -0,84 pp |

## Requisitos de hardware

- VRAM estimada: los tres ficheros Q4_K_M suman 77,96 GB; el autor confirma encaje en GPU de 80 GB (H100) con contexto de 64K.
- GPU recomendadas: H100 de 80 GB validada por el autor; H200 también usada en sus mediciones con `--n-cpu-moe 13`.
- `llama.cpp` recomienda `-ngl 99 --n-cpu-moe 99` en la línea de comandos de ejemplo, con lo que se descarga una parte de las capas MoE a CPU para ampliar margen de memoria.
- En GPUs de consumo no cabe el modelo completo; no se proporcionan datos de ejecución en RTX 4090 ni configuraciones parciales verificadas.
- Opciones de despliegue: `llama.cpp` b13072 o superior (llama-cli, llama-server vía `--jinja`), descarga con `hf download`, y cualquier runner compatible con GGUF.
- Rendimiento: no se publican latencias ni throughput; el autor menciona únicamente que el chequeo de prefijo de 16K con límite de 2.048 tokens nuevos se ejecutó en H200 con `--n-cpu-moe 13`.

## Comparativa con modelos similares

No se ha publicado en la información disponible una comparativa frente a otros modelos de la misma categoría. Los únicos puntos de comparación son el modelo base inclusionAI/Ling-3.2-air y su versión sin cuantizar hletrd/Ling-3.2-air-Uncensored en FP8, cuyos resultados se recogen en la sección de benchmarks.

| Modelo | Relación | Licencia | Formato |
|---|---|---|---|
| inclusionAI/Ling-3.2-air | Base | no disponible | no disponible |
| hletrd/Ling-3.2-air-Uncensored | Abliterado, FP8 | no disponible | no disponible |
| hletrd/Ling-3.2-air-Uncensored-GGUF | Cuantizado Q4_K_M | MIT | GGUF |

## Limitaciones y advertencias

- La ablación y la cuantización tienen coste medible: entre -0,85 y -2,07 pp en las tareas de MMLU, ARC-Challenge, HellaSwag e IFEval, y hasta -3,71 pp en GSM8K (flex).
- `blk.42` queda sin calibrar según el autor, por lo que requiere ejecutar con MTP desactivado; ignorar esto puede degradar la salida.
- El modelo está abliterado: los rechazos ante contenido dañino son prácticamente nulos (0/200 en HarmBench-200). Es una limitación de seguridad importante antes de ponerlo en producción orientada al público.
- Licencia MIT declarada por el autor de la cuantización; no se detalla en la información disponible qué licencia adicional aplica el modelo base inclusionAI/Ling-3.2-air ni si existen términos de uso añadidos en el NOTICE.
- El repositorio pesa 78 GB y exige descargar los tres ficheros en la misma carpeta; el uso parcial o con una sola parte no funciona.
- No hay datos publicados sobre sesgos, cobertura idiomática ni rendimiento fuera de inglés en la información disponible.
- La model card registra una corrección el 2026-12-28: las puntuaciones KL de chat se eliminaron porque se midieron sobre textos de prueba erróneos. Cualquier cifra KL de chat tomada antes de esa fecha no es válida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF
- Versión abliterada en FP8: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Release de llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Gráfica de divergencia KL: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored-GGUF/resolve/main/accuracy-dark.png
