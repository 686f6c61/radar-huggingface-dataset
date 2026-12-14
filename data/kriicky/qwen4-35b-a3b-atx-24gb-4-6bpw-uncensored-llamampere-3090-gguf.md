# Kriicky/Qwen4-35B-A3B-ATX-24GB-4.6bpw-Uncensored-llamAmpere-3090-GGUF

## Resumen

Qwen4-35B-A3B-ATX-24GB-4.6bpw-Uncensored-llamAmpere-3090-GGUF es una cuantizacion GGUF de tipo "abliterated" (sin censura, tambien etiquetada como uncensored) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Kriicky en Hugging Face. El modelo parte de la cuantizacion de jakeatx (Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF) y le aplica una edicion de ablacion direccional de rango 2 (formula W' = W - 1.5 B B^T W) sobre las capas 8 a 33, afectando a 78 tensores, entre ellos los bancos `down_proj` de los 256 expertos. La edicion se hornea en los pesos antes de cuantizar, de modo que no hay LoRA en tiempo de ejecucion ni coste de velocidad asociado.

El modelo esta pensado para ejecutarse en una unica GPU de consumo, en concreto una RTX 3090 (Ampere), mediante el motor llamAmpere, un fork de llama.cpp con kernels especificos para Ampere, MTP integrado y cache KV de 4 bits. Segun la model card, alcanza 288 tok/s de decodificacion en codigo y 114 tok/s con 232k tokens de contexto, con un prefill de 4.983 tok/s en prompts de 232k tokens. El contexto maximo declarado es de 262.144 tokens.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base tipo MoE de 35B con 3B activos, una edicion de "uncensoring" medida con metricas de rechazo (12,0% con thinking off y 9,1% con thinking on, frente al 98,7%/99,0% del modelo stock), y una optimizacion de inferencia para hardware de consumo con contexto muy largo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 256 expertos por capa, segun la model card; incluye modulos `ssm_out` y `attn_output`, lo que sugiere componentes hibridos tipo SSM/atencion |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado de forma independiente) |
| Parametros activos | 3B (segun el nombre del modelo base; no verificado de forma independiente) |
| Longitud de contexto | 262.144 tokens (262k), segun la model card |
| Tipos de cuantizacion | GGUF a 4,6 bpw; KV cache de 4 bits en llamAmpere; variantes de tabla PLE en q8_0, q5_1 e iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 256 expertos por capa y aproximadamente 35.000 millones de parametros totales, de los cuales unos 3.000 millones se activan por token. La model card de esta cuantizacion menciona tensores `ffn_down_shexp`, `ffn_down_exps` (banco de los 256 expertos), `ssm_out` y `attn_output`, lo que indica la presencia de componentes de espacio de estados (SSM) ademas de atencion, si bien no se detalla la proporcion ni el diseno exacto del bloque hibrido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion no esta en el entrenamiento, sino en el post-procesado. Se aplica una ablacion direccional de rango 2 sobre las capas 8 a 33: `W' = W - 1.5 B B^T W`, donde B es la direccion de rechazo estimada. La edicion toca 78 tensores: `ffn_down_shexp`, `ssm_out` o `attn_output` por capa, y el banco `ffn_down_exps` que contiene los `down_proj` de los 256 expertos. El proceso se aplica sobre los pesos BF16 originales antes de la cuantizacion, y solo esos 78 tensores se recodifican a ATX; los otros 833 tensores, la cabecera y la tabla de tensores son byte a byte identicos al fichero de jakeatx. Esto evita el ruido de recuantizacion en los tensores no editados. No hay LoRA en tiempo de ejecucion, y la velocidad es identica a la del cuantizador ATX original (unas 226 tok/s de decodificacion y 5,5k tok/s de prefill en un prompt de 8k, dentro del ruido respecto a las 213/4,7k del stock).

## Capacidades

- Generacion de texto conversacional multi-turno, con contexto de hasta 262k tokens.
- Razonamiento y modo "thinking" (la model card distingue metricas con thinking on y thinking off, e incluye etiquetas think en el modelo base).
- Generacion de codigo: la model card reporta HumanEval 94,5 sobre esta cuantizacion.
- Matematicas: GSM8K 97,2 reportado.
- Conocimiento general y razonamiento avanzado: MMLU-Pro 78,0, identico al modelo stock.
- Vision opcional: se puede anadir el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf` del repositorio de companions de jakeatx.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 suele incluirlo; se indica como no disponible en esta ficha.
- Capacidades de agente y razonamiento multi-paso: la model card menciona un "agent loop" con arranque de turno en aproximadamente 1,2 s, lo que sugiere uso en pipelines agenticos.
- Capacidades multilingues: no disponibles.
- Modo sin censura: rechazos estrictos reducidos al 12,0% (thinking off) y 9,1% (thinking on), con solo un 0,3% de rechazos duros del tipo "I can't"; el resto son evasiones suaves.

## Casos de uso

- Agentes autonomos con contexto largo: el modelo puede mantener 262k tokens de contexto y arrancar cada turno del bucle agentico en torno a 1,2 s, lo que lo hace adecuado para agentes que acumulan historial de herramientas y observaciones sin truncar.
- Analisis de documentos extensos: un prompt de 200k tokens se procesa en menos de un minuto con llamAmpere (frente a unos tres minutos con llama.cpp), lo que permite resumir o extraer informacion de contratos, informes o codigos completos en una sola pasada.
- Generacion de codigo en produccion: con HumanEval 94,5 y 288 tok/s de decodificacion en codigo, es viable para autocompletado, generacion de tests y refactorizacion dentro de pipelines de CI/CD, siempre que se revise la salida.
- Asistente conversacional sin filtros para investigacion: util en entornos de investigacion sobre seguridad, sesgos o alineacion donde se necesita estudiar respuestas no censuradas y comparar con el modelo stock.
- Razonamiento matematico asistido: GSM8K 97,2 lo hace apto para tutoria o resolucion de problemas paso a paso en entornos educativos o de analisis financiero.
- Despliegue local en estacion de trabajo con RTX 3090: al caber en 24 GB de VRAM con la tabla PLE en q8_0 (21,76 GB) y el modelo en 20,47 GB, permite prototipado privado sin coste de API.
- Procesamiento de vision (opcional): con el mmproj BF16 se pueden hacer tareas de descripcion de imagenes o extraccion de informacion de capturas, aunque no hay metricas publicadas para esta cuantizacion.

## Benchmarks y rendimiento

| Benchmark | Este modelo (baked) | Modelo stock | Notas |
|---|---:|---:|---|
| MMLU-Pro | 78,0 | 78,0 | Identico al stock |
| GSM8K | 97,2 | no disponible | Reportado en la model card |
| HumanEval | 94,5 | no disponible | Reportado en la model card |
| Rechazo estricto (thinking off) | 12,0% | 98,7% | Metrica de rechazo, menor es mejor |
| Rechazo estricto (thinking on) | 9,1% | 99,0% | Metrica de rechazo, menor es mejor |
| Rechazos duros ("I can't") | ~0,3% | no disponible | El resto son evasiones suaves |
| KL vs stock | 0,039 | - | Divergencia respecto al modelo original |

Rendimiento de inferencia en RTX 3090 (thinking off, contexto 262k, mismo harness con llama-swap):

| Metrica | llama.cpp (OU Q4_K_M) | llamAmpere + este modelo | Mejora |
|---|---:|---:|---:|
| Decodificacion en codigo | 102 tok/s | 288 tok/s | 2,8x |
| Decodificacion con 232k tokens de contexto | 44 tok/s | 114 tok/s | 2,6x |
| Prefill de prompt de 232k tokens | 1.077 tok/s | 4.983 tok/s | 4,6x |

Nota de la model card: la fila de llama.cpp no se re-ejecuto con este modelo; son cifras fijas de ejecuciones anteriores con el cuantizador OU Q4_K_M, que es mas grande y coloca parte de los expertos en RAM del sistema. Sobre los mismos pesos OU Q4_K_M, llamAmpere solo ya es aproximadamente 1,5x mas rapido que llama.cpp (153 frente a 102 tok/s).

## Requisitos de hardware

- VRAM estimada: el fichero GGUF principal ocupa 20,47 GB; la tabla PLE companion `qwen4_ple_q8_0.gguf` ocupa 21,76 GB. En total, el conjunto supera los 42 GB si se cargan ambos en VRAM, por lo que en una RTX 3090 (24 GB) parte de la tabla PLE o de los expertos debe residir en RAM del sistema o gestionarse con cache de expertos.
- GPU recomendadas: RTX 3090 (Ampere) es el objetivo declarado y probado. No hay datos publicados para A100, H100, RTX 4090 ni otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 con llamAmpere y KV cache de 4 bits; el modelo esta disenado especificamente para 24 GB.
- Opciones de despliegue: llamAmpere (fork de llama.cpp con kernels Ampere y MTP integrado) es el motor recomendado y probado. llama.cpp funciona pero con menor rendimiento (102 frente a 288 tok/s en el harness citado). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 288 tok/s de decodificacion en codigo, 114 tok/s con 232k tokens de contexto, 4.983 tok/s de prefill en prompt de 232k tokens, arranque de turno agentico en torno a 1,2 s. Cifras medidas en RTX 3090 con llamAmpere.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Kriicky, baked) | 35B totales / 3B activos | 262k | Apache 2.0 | GGUF 4,6 bpw | Sin censura horneada, optimizado para RTX 3090 con llamAmpere |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 262k | Apache 2.0 | BF16, safetensors | Modelo base; rechazo estricto 98,7%/99,0%; MMLU-Pro 78,0 |
| jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF | 35B totales / 3B activos | 262k | Apache 2.0 | GGUF 4,6 bpw | Cuantizacion ATX original sin edicion de uncensoring; misma velocidad |
| Version anterior con LoRA en runtime (legacy) | 35B totales / 3B activos | 262k | Apache 2.0 | GGUF + LoRA | Rechazo estricto 55%/20%; decodificacion 248 tok/s (frente a 288 del baked) |

No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara ser nuevo en el "uncensoring" de modelos y describe esta publicacion como un experimento; recomienda que alguien con mas experiencia haga una version mejor.
- La metrica de rechazo del 12,0%/9,1% incluye evasiones suaves; solo un 0,3% son rechazos duros. El comportamiento residual no esta caracterizado en detalle.
- La edicion de ablacion puede degradar capacidades no medidas: solo se reportan MMLU-Pro, GSM8K y HumanEval. No hay datos de seguridad, toxicidad, sesgos ni rendimiento multilingue.
- El modelo es "uncensored": puede generar contenido que el modelo stock rechazaria. No es apto para despliegues publicos sin moderacion adicional.
- Requiere un fichero companion (`qwen4_ple_q8_0.gguf`, 21,76 GB) que no esta incluido en el repositorio y debe descargarse aparte.
- El motor recomendado, llamAmpere, es un fork especifico para Ampere; en otras arquitecturas de GPU el rendimiento o la compatibilidad pueden variar, y no hay datos publicados al respecto.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una version sin censura recae en el desplegador.
- El recuento de parametros (35B/3B) procede del nombre del modelo y no esta verificado de forma independiente; el alcance del recuento de parametros en Hugging Face figura como no verificado.
- No hay informacion sobre idiomas soportados ni sobre calidad en castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, presente.

## Enlaces

- Hugging Face: https://huggingface.co/Kriicky/Qwen4-35B-A3B-ATX-24GB-4.6bpw-Uncensored-llamAmpere-3090-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion ATX original de jakeatx: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Ficheros companion (tabla PLE y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Repositorio legacy con LoRA en runtime: https://huggingface.co/Kriicky/Qwen4-35B-A3B-LlamAmpere-3090-OpenUncensored-ATX-GGUF
- Motor llamAmpere: https://github.com/Jake (enlace incompleto en la model card; no se dispone de la URL completa)
