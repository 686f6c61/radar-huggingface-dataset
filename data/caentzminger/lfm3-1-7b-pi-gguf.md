# caentzminger/LFM3-1.7B-pi-GGUF

## Resumen

LFM3-1.7B-pi-GGUF es la version cuantizada en formato GGUF del modelo caentzminger/LFM3-1.7B-pi, a su vez derivado de LiquidAI/LFM3-1.7B con el adaptador LoRA de harness-hub/LFM3-1.7B-pi fusionado en los pesos base. Lo publica el usuario caentzminger el 26 de diciembre de 2026 y su proposito es ofrecer copias listas para `llama.cpp` de un modelo de 1.728.801.600 parametros orientado a generacion de texto conversacional y a uso como agente ("pi").

El repositorio incluye seis ficheros GGUF con cuantizaciones que van desde BF16 (3,47 GB) hasta Q4_0 (1,05 GB), con matrices de importancia (imatrix) generadas a partir de 505.803 tokens de trazas publicas de pi y 450.000 caracteres de WikiText-2. La conversión se realizo desde la fusion en FP32 con `llama.cpp` b13709 y no implica ningun entrenamiento adicional: son cuantizaciones post-entrenamiento de un modelo ya fusionado.

Su relevancia ahora es practica: permite ejecutar un modelo de ~1,7B con ventana de contexto de 32768 tokens en GPU de consumo, con licencia LFM Open License v1.0 y soporte de plantilla Jinja para tool calling. La model card advierte de que la decodificacion especulativa con los drafters DSpark y DFlash2 de Liquid es experimental y altera salidas greedy en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B, familia LFM3) |
| Parametros totales | 1.728.801.600 (~1,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (segun el ejemplo de `llama-server -c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (identificador Hub: `other`, `lfm1.0`) |
| Formato de pesos | GGUF (safetensors en el modelo base caentzminger/LFM3-1.7B-pi) |

Tabla de ficheros publicados:

| Fichero | Tamano | Imatrix | KL medio vs F32 |
|---|---|---|---|
| `LFM3-1.7B-pi-BF16.gguf` | 3,47 GB | no | 0,0003 |
| `LFM3-1.7B-pi-Q8_0.gguf` | 1,85 GB | no | 0,0038 |
| `LFM3-1.7B-pi-Q6_K.gguf` | 1,43 GB | si | 0,0148 |
| `LFM3-1.7B-pi-Q5_K_M.gguf` | 1,26 GB | si | 0,0343 |
| `LFM3-1.7B-pi-Q4_K_M.gguf` | 1,10 GB | si | 0,0973 |
| `LFM3-1.7B-pi-Q4_0.gguf` | 1,05 GB | si | 0,1520 |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base LiquidAI/LFM3-1.7B (tipo de transformer, atencion, etc.). Lo que si se documenta es el proceso de construccion de estos GGUF: primero se fusiono el adaptador LoRA de harness-hub/LFM3-1.7B-pi sobre los pesos de LiquidAI/LFM3-1.7B mediante `W + (alpha / r) * B @ A`, almacenando el resultado en FP32 (revisiones y comprobaciones en caentzminger/LFM3-1.7B-pi). Despues se convirtio con `convert_hf_to_gguf.py --outtype f32` de `llama.cpp` b13709, renombrando una clave de configuracion del tokenizer (`extra_special_tokens` a `additional_special_tokens`) sobre una copia temporal.

Las cuantizaciones Q6_K, Q5_K_M, Q4_K_M y Q4_0 se calibraron con una matriz de importancia generada con `llama-imatrix -c 2048 -b 2048 --parse-special` sobre 505.803 tokens de trazas publicas de pi (TeichAI/DeepSeek-v4-Pro-Agent) mas 450.000 caracteres de WikiText-2 (Salesforce/wikitext); las trazas se barajaron con semilla fija, se renderizaron con la plantilla de chat del modelo y se cortaron a 6000 tokens por conversacion. BF16 y Q8_0 no usaron imatrix. Como referencia interna del autor, Q4_K_M sin imatrix puntuo 0,118 frente a 0,097 con ella; mantener los embeddings de tokens a 8 bits apenas cambio el resultado (0,096 en Q4_K_M, 0,152 en Q4_0) y aumento los ficheros entre un 4 % y un 6 %. No hubo entrenamiento, fine-tuning ni quantization-aware training: Q4_0 es una cuantizacion plana, no la version QAD de Liquid.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Uso como agente: el modelo se distribuye con adaptador de harness-hub orientado a sesiones de agente "pi", y la model card recomienda Q8_0 como opcion por defecto para uso con agentes.
- Soporte de plantilla de chat Jinja (`--jinja` en `llama-server`), necesaria para tool calling y formato de conversacion.
- Ventana de contexto de 32768 tokens.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Decodificacion especulativa experimental con los drafters LiquidAI/LFM3-1.7B-DSpark-GGUF y LiquidAI/LFM3-1.7B-DFlash2-GGUF (con caveats, ver limitaciones).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes conversacionales ligeros: el modelo esta ajustado con el adaptador pi y soporta plantilla Jinja, por lo que puede gestionar sesiones multi-turno de agente con hasta 32768 tokens de contexto en una GPU de consumo.
- Ejecucion local en estaciones de desarrollo: con Q4_K_M (1,10 GB) o Q8_0 (1,85 GB) se puede servir con `llama-server` en un portatil o en una RTX 4090 para prototipar flujos de agente sin depender de API externa.
- Automatizacion de tareas de texto en pipelines: al ser un GGUF compatible con `llama.cpp` y con endpoints compatibles, puede integrarse en scripts de procesamiento por lotes (resumen, clasificacion, extraccion) con control total de la latencia.
- Asistente de codigo o de edicion en entornos con recursos limitados: un modelo de 1,7B cuantizado a 4 bits cabe en VRAM muy reducida y permite autocompletado o generacion de fragmentos cortos dentro de un IDE.
- Evaluacion de adaptadores y merges: el repositorio documenta KL frente a F32 para cada cuantizacion, lo que lo hace util como referencia para medir el impacto de la cuantizacion en un adaptador concreto antes de desplegarlo.
- Servidor de chat interno con despliegue autocontenido: `llama-server -hf caentzminger/LFM3-1.7B-pi-GGUF:Q8_0 --jinja -c 32768 --temp 0.1 --top-k 50 --repeat-penalty 1.1` ofrece una configuracion de referencia lista para usar en pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que ninguna cuantizacion se ha evaluado en tareas: un piloto de 10 tareas con los ficheros Q8_0 solo comprobo que el entorno de prueba funcionaba y es demasiado pequeno para reportarse. Los unicos datos numericos son las divergencias KL frente al GGUF F32 (ver tabla de especificaciones), que miden deriva de probabilidades y no rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; sumar KV cache y buffers): BF16 ~3,5 GB; Q8_0 ~1,9 GB; Q6_K ~1,4 GB; Q5_K_M ~1,3 GB; Q4_K_M ~1,1 GB; Q4_0 ~1,1 GB.
- Con contexto de 32768 tokens el KV cache anade memoria adicional no cuantificada en los datos proporcionados; para contextos largos conviene reservar margen sobre las cifras anteriores.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cualquier GPU con >=4 GB de VRAM puede cargar las cuantizaciones de 4-5 bits, y >=2,5 GB para Q4_0 en contextos cortos.
- Cabe en GPU de consumo: si, practicamente todas las tarjetas consumer modernas (RTX 3060, RTX 4060, RTX 4090, etc.) pueden ejecutar Q4_K_M o Q8_0; el BF16 requiere ~4 GB o mas.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando de referencia en la model card), cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.) y endpoints compatibles. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Decodificacion especulativa: soportada de forma experimental con DSpark/DFlash2 (ejemplo: `llama-server -hf caentzminger/LFM3-1.7B-pi-GGUF:Q8_0 --jinja -md LFM3-1.7B-DFlash2-BF16.gguf --spec-type draft-dflash2 --spec-draft-n-max 7`), pero con el caveat de no reproducibilidad descrito abajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-pi-GGUF (este) | 1,73B | 32768 | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 | LFM Open License v1.0 | GGUF con merge de adaptador pi; KL documentado vs F32 |
| caentzminger/LFM3-1.7B-pi | 1,73B | No disponible | safetensors (FP32 en la fusion) | LFM Open License v1.0 | Modelo base del que derivan los GGUF; mismo merge |
| harness-hub/LFM3-1.7B-pi | No disponible | No disponible | adaptador LoRA | No disponible | Adaptador pi; su model card contiene resultados y limitaciones del adaptador |
| LiquidAI/LFM3-1.7B | No disponible | No disponible | No disponible | LFM Open License v1.0 | Modelo base original de LiquidAI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a disponibilidad, licencia y formato.

## Limitaciones y advertencias

- No hay evaluacion en tareas de ninguna cuantizacion publicada; el piloto de 10 tareas con Q8_0 es demasiado pequeno para extraer conclusiones sobre calidad.
- La decodificacion especulativa con DSpark y DFlash2 es experimental: en pruebas en CUDA cambio salidas greedy, incluso donde el modelo no estaba cerca de un empate. Ocurre tambien con el GGUF base de Liquid, la causa es desconocida y se recomienda no usar drafter si se necesita comportamiento reproducible.
- Las trazas usadas para la imatrix son datos publicos elegidos por su parecido con sesiones de pi; no se comprobo si solapan con los datos de entrenamiento del adaptador.
- La metrica KL mide la deriva de probabilidades del siguiente token frente a F32, no la calidad en tareas; solo es comparable entre cuantizaciones de este mismo modelo.
- Q4_0 es una cuantizacion plana y no la variante quantization-aware (QAD) de Liquid.
- Restricciones de licencia: LFM Open License v1.0 (fichero `LICENSE`). Al ser ficheros modificados respecto al modelo base, las condiciones de uso comercial deben revisarse en el texto de la licencia; no se detallan en la informacion proporcionada.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento fuera del idioma o idiomas de entrenamiento del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 1,7B; no se han publicado evaluaciones de fidelidad.
- El repo ocupa 10,2 GB en total; conviene descargar solo el fichero GGUF necesario (la opcion sugerida es Q8_0 para uso con agentes).

## Enlaces

- Repositorio GGUF: https://huggingface.co/caentzminger/LFM3-1.7B-pi-GGUF
- Modelo base del merge: https://huggingface.co/caentzminger/LFM3-1.7B-pi
- Modelo original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Adaptador LoRA pi: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Drafter DSpark (experimental): https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark-GGUF
- Drafter DFlash2 (experimental): https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Dataset de trazas para imatrix: https://huggingface.co/datasets/TeichAI/DeepSeek-v4-Pro-Agent
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
