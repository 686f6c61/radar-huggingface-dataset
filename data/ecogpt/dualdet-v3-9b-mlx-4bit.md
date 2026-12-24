# ecogpt/dualdet-v3-9b-MLX-4bit

## Resumen

EcoSlop-9B (MLX 4-bit) es la build nativa para Apple Silicon (formato MLX) de `ecogpt/dualdet-v3-9b`, un detector multi-cabeza de texto generado por IA basado en el backbone denso `Qwen/Qwen3.5-9B-Base`. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT, y su proposito no es generar texto, sino clasificar documentos en una pasada hacia delante y devolver tres senales calibradas: la probabilidad de pasar como humano ante GPTZero 5.0b, la probabilidad de pasar ante Pangram 4.1 y una distribucion softmax de tres clases sobre `{human, raw_ai, humanized_ai}`.

El modelo es relevante porque traslada una tarea de deteccion de IA de 9B parametros al ecosistema MLX, sin dependencias de PyTorch ni CUDA, con 7,47 GB en disco y 8,1 GB de memoria unificada Metal en pico, de modo que corre en Macs de 16 GB o mas (M1-M5). La cuantizacion a 4 bits aplica proteccion selectiva de capas para conservar la paridad de veredictos frente a la referencia BF16 (8/8 acuerdos, `mean |Δgz5| = 0,127`, `max |Δp_human| = 0,030`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con Qwen3.5 GatedDeltaNet (backbone `Qwen/Qwen3.5-9B-Base`) mas cabezas de clasificacion multi-cabeza (`head_gz5`, `head_pg41`, `head_origin`) y modulo `MultiScalePool` |
| Parametros totales | 9B (segun la denominacion del modelo; recuento sin verificar por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (grupo de 64, ~7,24 bpw efectivos con proteccion selectiva en BF16/FP32); existe tier hermano de 8 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | EcoGPT Attribution License (`ecogpt-attribution`, etiquetada como `other`); el backbone Qwen3.5-9B-Base subyacente sigue siendo Apache 2.0 |
| Formato de pesos | Safetensors (MLX 4-bit); tamano del repo 7,5 GB (7,47 GB en disco) |

## Arquitectura y entrenamiento

El modelo parte del backbone denso `Qwen/Qwen3.5-9B-Base`, que emplea atencion GatedDeltaNet de Qwen3.5 junto con atencion de ventana deslizante, y anade tres cabezas de clasificacion en precision FP32 (`head_gz5`, `head_pg41`, `head_origin`) mas un modulo `MultiScalePool` en FP32. En una unica pasada hacia delante se calculan `p_gz5_human`, `p_pg41_human` y `origin_probs` (softmax de tres clases). No se trata de un modelo generativo en este uso: el pipeline declarado es `text-classification`.

La cuantizacion sigue un esquema tipo Unsloth-Dynamic-2.0 con proteccion selectiva de capas: se mantienen en BF16/FP32 las capas de frontera `{0, 1, 30, 31}`, las compuertas de control de GatedDeltaNet (`.in_proj_a`, `.in_proj_b`), `A_log` (FP32), `embed_tokens` (BF16), `MultiScalePool` (FP32) y las tres cabezas de clasificacion (FP32). El autor reporta paridad verificada en Apple M5 Pro con `mlx 0.33.0` y `mlx-lm 0.32.2`: 8/8 veredictos identicos frente a la referencia BF16, con `mean |Δgz5| = 0,127` y `max |Δp_human| = 0,030`, y estados ocultos MLX BF16 equivalentes a PyTorch CPU BF16 (`std 1,99160` frente a `1,99158`). No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion binaria calibrada de texto como humano frente a IA, con dos probabilidades independientes orientadas a los detectores GPTZero 5.0b y Pangram 4.1.
- Clasificacion de tres clases `{human, raw_ai, humanized_ai}` mediante softmax sobre `origin_probs`, lo que permite distinguir texto humano de texto de IA y de texto de IA humanizado.
- Inferencia en una sola pasada hacia delante por documento, con salida estructurada por documento.
- Ejecucion nativa en Apple Silicon mediante MLX sobre GPU Metal, sin PyTorch ni CUDA.
- Interfaz CLI incluida (`ecoslop_mlx.py`) con entrada por texto literal, fichero o stdin y salida JSON.
- API Python (`EcoSlopMLXEngine.score_texts`) para lotes de documentos.
- Procesamiento por lotes (batch 1 a 4 medidos).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio: es un clasificador.
- Cobertura linguistica limitada al ingles.

## Casos de uso

- Moderacion de contenidos en plataformas editoriales: clasificar envios de articulos o comentarios en `{human, raw_ai, humanized_ai}` en una sola pasada, para enrutar automaticamente a revision humana los casos marcados como `humanized_ai`, que son los de mayor riesgo reputacional.
- Auditoria academica en Mac local: evaluar redacciones o trabajos con la CLI en modo lote (`--file`, stdin, `--json`) sin enviar el texto a servicios en la nube, lo que evita problemas de privacidad del alumnado.
- Verificacion de encargos freelance: comprobar si un texto entregado como redaccion humana puntua bajo en `p_gz5_human` y `p_pg41_human`, con umbral configurable antes de aceptar el trabajo.
- Control de calidad en generacion de contenidos con LLM: actuar como filtro posterior a un modelo generativo y suprimir o rehacer salidas que no alcancen el umbral de humanidad, midiendo tambien cuanto de "humanizado" queda el resultado.
- Investigacion sobre deteccion de IA: usar las tres salidas simultaneas para analizar correlaciones entre clasificadores comerciales (GPTZero, Pangram) y etiquetas propias, o para estudiar ataques de evasion en generadores no vistas (el modelo padre reporta AUC de 0,9522 frente a generadores no vistos).
- Deteccion en pipelines editoriales de tamano medio sobre Mac de 16 GB: con 7,47 GB en disco y 8,1 GB de memoria unificada en pico, y 12,4-18,2 docs/s en M5 Pro, una unica maquina portatil puede procesar decenas de miles de documentos por hora sin infraestructura GPU.
- Emparejamiento con humanizadores del mismo ecosistema: combinar la salida de `ecogpt/humanizer-mini-9b-MLX-4bit` con la puntuacion de este detector para iterar sobre reescrituras hasta cruzar el umbral de humanidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta build MLX 4-bit. El autor remite a la evaluacion del modelo padre `ecogpt/dualdet-v3-9b`, con datos de "zero-leakage": AUC de 0,9501 en GZ5 held-out, AUC de 0,9522 en GZ5 con generadores no vistos, AUC de 0,9987 en Classroom 500v500 y 99,2% de recall de IA en Classroom con 1% de FPR. Se desconoce si esas cifras corresponden a la evaluacion BF16 del padre o a la cuantizada; en la model card figuran asociadas al padre.

| Metrica de la build MLX 4-bit | Valor |
|---|---|
| Paridad de veredicto frente a BF16 | 8/8 (100%) |
| `mean |Δgz5|` | 0,127 |
| `max |Δp_human|` | 0,030 |
| Velocidad en Apple M5 Pro (batch 1 / batch 4) | 12,4 / 18,2 docs/s (81 ms/doc) |
| Comparativa con el tier MLX 8-bit | 15,3 / 16,8 docs/s (66 ms/doc), `mean |Δgz5| = 0,019`, `max |Δp_human| = 0,006` |
| Ahorro de memoria de atencion con `mlx >= 0.33.0` | Hasta 21,3x en atencion de ventana deslizante (`ml-explore/mlx#5214`) |

## Requisitos de hardware

- Memoria unificada en pico: 8,1 GB Metal en Apple M5 Pro; el autor recomienda Mac de 16 GB o mas.
- Almacenamiento: 7,47 GB en disco (el repo Hugging Face ocupa 7,5 GB).
- Chips compatibles: Apple Silicon M1, M2, M3, M4 y M5, segun el autor.
- No esta disenado para GPU NVIDIA ni CUDA: el formato es MLX, no GGUF ni safetensors de transformers; el autor indica explicitamente dependencia cero de PyTorch y CUDA.
- Alternativa de mayor calidad en el mismo ecosistema: `ecogpt/dualdet-v3-9b-MLX-8bit`, 10,49 GB en disco y 11,0 GB en pico, recomendado para 16-24 GB o mas.
- Despliegue: MLX (`mlx >= 0.33.0`) y `mlx-lm >= 0.32.2`; la build incluye el script `ecoslop_mlx.py` para CLI y API. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Latencia y throughput medidos: 81 ms por documento con batch 1 y 66 ms en el tier de 8 bits; el autor afirma que esta build es unas 500 veces mas rapida en Apple Silicon que el fallback sin acelerar de PyTorch para Qwen3.5 GatedDeltaNet.

## Comparativa con modelos similares

| Modelo | Tipo y tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ecogpt/dualdet-v3-9b-MLX-4bit` (este) | Clasificador de deteccion de IA, 9B denso, MLX 4-bit | No disponible | 8/8 paridad con BF16; 12,4-18,2 docs/s en M5 Pro | EcoGPT Attribution | Hugging Face, solo Apple Silicon |
| `ecogpt/dualdet-v3-9b-MLX-8bit` | Mismo clasificador, MLX 8-bit, 10,49 GB | No disponible | 8/8 paridad; 15,3-16,8 docs/s; mayor fidelidad numerica | EcoGPT Attribution | Hugging Face, 16-24 GB+ |
| `ecogpt/dualdet-v3-9b` (padre) | Mismo clasificador sin cuantizar | No disponible | AUC 0,9501 GZ5 held-out; AUC 0,9522 generadores no vistos | EcoGPT Attribution | Hugging Face |
| `ecogpt/humanizer-mini-9b-MLX-4bit` | Humanizador, 9B, 5,06 GB | No disponible | No disponible | No disponible en la informacion | Hugging Face, Mac de 16 GB |

No se dispone de datos comparativos con detectores abiertos de otra familia (por ejemplo, clasificadores basados en DeBERTa o RoBERTa) en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica restringida al ingles: los textos en otras lenguas, incluido el castellano, no estan evaluados y su puntuacion no es fiable.
- Detector de caja negra orientado a clasificadores comerciales concretos (GPTZero 5.0b y Pangram 4.1): las probabilidades se calibran contra esas versiones y pueden degradarse si los proveedores cambian sus modelos.
- No es un oraculo de autoria: las tres salidas son probabilidades, no certezas, y la probabilidad `p_gz5_human` esta calibrada para replicar una prediccion concreta, no para emitir juicios de plagio o fraude.
- Riesgo de falsos positivos sobre texto humano muy generico, traducido desde otro idioma o escrito por no nativos; el autor no publica metricas en castellano.
- Riesgo de falsos negativos sobre texto de IA editado o humanizado manualmente: la propia existencia de la clase `humanized_ai` indica que el modelo la distingue, pero no se reportan tasas de error especificas por clase.
- Licencia EcoGPT Attribution con atribucion obligatoria tanto en uso comercial como no comercial, y la cartilla esta truncada en el extracto disponible: no se puede confirmar el alcance completo de las condiciones de atribucion ni de uso. El backbone subyacente Qwen3.5-9B-Base es Apache 2.0, con sus propios requisitos.
- No se ha verificado el recuento de parametros ni el contexto maximo; el autor advierte que el recuento de parametros de Hugging Face no esta verificado.
- Exclusivo de Apple Silicon: no hay pesos GGUF, safetensors de transformers en formato estandar ni soporte oficial para NVIDIA. Para produccion en servidores Linux con GPU NVIDIA hay que recurrir al modelo padre `ecogpt/dualdet-v3-9b` (formato y requisitos no detallados).
- La cuantizacion de 4 bits introduce deriva numerica respecto a BF16: `max |Δp_human| = 0,030` y `mean |Δgz5| = 0,127`, lo que puede mover casos situados cerca del umbral de decision; para umbrales estrictos se recomienda el tier de 8 bits.
- Requiere `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`; versiones anteriores pueden no soportar las optimizaciones de memoria de ventana deslizante citadas.
- Repo sin descargas ni likes registrados en la fecha consultada (2026-12-24), sin validacion comunitaria independiente.
- Los modelos del ecosistema `ecoslop` (humanizador mas detector) plantean un uso dual: el mismo autor publica herramientas para humanizar texto, lo que puede entrar en conflicto con las politicas de deteccion academica o editoriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Modelo padre: https://huggingface.co/ecogpt/dualdet-v3-9b
- Tier MLX 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Backbone base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Humanizadores del ecosistema: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit , https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit , https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit , https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Autor: https://huggingface.co/karsten-ml
- Licencia: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit/blob/main/LICENSE
- EcoGPT: https://ecogpt.com/
- MLX (pull request de optimizacion de atencion): https://github.com/ml-explore/mlx/pull/5214
- Cobertura externa de EcoGPT: https://www.wral.com/news/local/eco-gpt-promises-greener-ai-heres-what-we-found-october-2026/ y https://www.ecogpt.co/
