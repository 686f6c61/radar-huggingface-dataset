# mlboydaisuke/Julia-1-CoreAI

## Resumen

Julia-1-CoreAI es la exportación a Core AI del modelo Julia-1 de Supersonic Labs, un clasificador de decisiones tipadas de 144 millones de parámetros construido sobre el encoder mmBERT-small (jhu-clsp/mmBERT-small). No genera texto: recibe un estado (un mensaje o un registro JSON) junto con una pregunta y entre 2 y 20 opciones definidas por el llamador, y devuelve una distribución de probabilidad sobre esas opciones en una sola pasada forward. Admite tres tipos de tarea: elección (`choice`), puntuación sobre una rúbrica ordenada (`score`) y respuesta booleana (`noul`).

El modelo se distribuye como bundle `.aimodel` para el runtime Core AI de Apple (iOS 27 / macOS 27), sucesor de Core ML, y está pensado para ejecución totalmente on-device en Apple Silicon, con soporte de GPU y Neural Engine. La conversión se realizó con `coreai-torch`, la herramienta de exportación de Apple. El repositorio ocupa 1,2 GB y contiene dos bundles, uno por ventana de contexto (512 y 1024 tokens).

Su relevancia radica en el nicho: frente a los LLM generativos, Julia-1 ofrece una latencia muy baja (16,00 ms por decisión en GPU de M4 Max con ventana de 1024 tokens, sin contar tokenización) y un contrato de grafo estricto y determinista, lo que lo hace adecuado para enrutamiento, moderación, clasificación y evaluación automática dentro de aplicaciones locales. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (mmBERT-small) + embedding de tipo + 2 capas transformer pre-norm + scorer |
| Parametros totales | 144 M (aproximado, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 o 1024 tokens (un bundle por ventana); presupuesto de cabecera de 256 tokens a S=512 y 512 tokens a S=1024 |
| Tipos de cuantizacion | fp32 (pesos y cómputo); no se documentan otras |
| Idiomas soportados | multilingüe (vocabulario de 256.000 tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | bundle `.aimodel` de Core AI (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El núcleo es mmBERT-small en disposición ModernBERT: 22 capas, dimensión oculta 384, 6 cabezas de 64 dimensiones, MLP con activación GLU de 1152 unidades, atención global en las capas 0, 3, …, 21 y ventana deslizante de radio inclusivo 64 en el resto, RoPE con θ = 160.000 y vocabulario de 256.000 tokens. Sobre el encoder se añade un embedding de tipo (choice/score/noul), dos capas transformer pre-norm de 384 de ancho con 6 cabezas y FFN ReLU de 1536, y un scorer final (LayerNorm → Linear → GELU → Linear a un logit). El checkpoint incluye además una cabeza de acciones (Linear 388 → 256, GELU, Linear 256 → 2) y un buffer de temperatura [1, 1, 1], pero ninguno de los dos está incluido en el grafo exportado porque la API de inferencia del publicador no los utiliza; `inference-policy.json` declara `calibration: null`.

El modelo no genera texto: la salida es `token_logits` de forma [1, S] en fp32, y la decisión se obtiene leyendo los logits en las posiciones marcadoras de cada opción (el token `[MASK]` que precede a cada opción) y aplicando softmax a temperatura 1. La fila de entrada sigue el formato `[CLS] tok("{type} question: {instructions}") [SEP] ([MASK] tok(" " + opción)[:48])… [SEP] tok(estado) [SEP]`, con cada pieza tokenizada por separado sin tokens especiales. La codificación es estricta: entre 2 y 20 opciones, cada una de como máximo 48 tokens, y se rechaza cualquier pregunta que requiera truncamiento en lugar de recortarla. No se documentan en la información disponible detalles sobre el dataset de entrenamiento (número de tokens, composición, RLHF/DPO) ni sobre el proceso de ajuste del modelo base.

## Capacidades

- Clasificación de decisiones tipadas: elección entre 2 y 20 opciones (`choice`), puntuación sobre rúbrica ordenada (`score`) y respuesta booleana (`noul`).
- Salida probabilística calibrada a temperatura 1 sobre todas las opciones en una sola pasada forward; sin calibración adicional.
- Procesamiento de estados estructurados: acepta mensajes de texto o registros JSON (serializados con `json.dumps`).
- Multilingüe, heredado del vocabulario de 256.000 tokens de mmBERT-small.
- Determinismo y paridad: la model card reporta coincidencia de argmax en 2.120/2.120 filas y deriva de repetición nula en la variante fp32.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento explícito; es un modelo de decisión, no un LLM generativo.
- Ejecución on-device en Apple Silicon con Core AI (GPU o Neural Engine).

## Casos de uso

- Enrutamiento de consultas en asistentes locales: dada una consulta de usuario y un conjunto de intenciones predefinidas, el modelo devuelve la probabilidad de cada intención en 16 ms, lo que permite enrutar sin llamar a un LLM generativo.
- Moderación de contenido on-device: clasificar mensajes como seguros o no seguros (tipo `noul`) o asignarles un nivel de riesgo sobre una rúbrica (`score`) dentro de una app iOS o macOS, sin enviar datos a la nube.
- Evaluación automática de respuestas: puntuar la calidad de una respuesta generada por otro modelo sobre una rúbrica ordenada de 1 a 5, usando el tipo `score` con el índice esperado Σ i·p_i.
- Extracción de decisiones en pipelines de datos: dado un registro JSON (p. ej., un ticket de soporte) y una pregunta con opciones, etiquetar el registro para su posterior procesamiento por lotes.
- Clasificación multilingüe de documentos: aprovechar el vocabulario de 256.000 tokens para etiquetar textos en varios idiomas con un único modelo local.
- Filtrado previo en agentes: decidir si una acción propuesta por un agente requiere confirmación humana (booleano) antes de ejecutarla, con latencia despreciable frente a un LLM.
- Control de calidad en CI/CD de aplicaciones Apple: ejecutar el bundle en pruebas automatizadas para verificar que las decisiones del modelo no cambian entre versiones, gracias al determinismo documentado.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento en hardware Apple, no de benchmarks académicos estándar (MMLU, HumanEval, GSM8K no se reportan).

| Variante | Ventana S | Cómputo | Filas | Argmax | Máx. \|Δp\| | Deriva por repetición | Carga | Mediana en caliente |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| fp32 | 1024 | GPU (M4 Max) | 2.120 | 2.120/2.120 | 8,58e-5 | 0 | 641 ms | 16,00 ms |
| fp32 | 512 | GPU (M4 Max) | 2.100 | 2.100/2.100 | 7,97e-5 | 0 | no disponible | no disponible |

Medido en macOS 27.0 build 26A428, coreai-build 3600.83.1, coreai-core 1.0.0b2, el 2026-09-30. El tiempo por pregunta incluye las entradas NumPy, el grafo y la recogida de marcadores, pero no la tokenización. La opción `cpu_only` existe como paridad, pero sus milisegundos se tomaron con otros procesos usando la CPU y son valores de referencia. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 1,2 GB e incluye dos bundles (S=512 y S=1024) en fp32; cada bundle se carga por separado.
- GPU recomendadas: Apple Silicon con Core AI (M4 Max medido); no se documenta soporte para A100, H100 ni RTX 4090, ya que el formato `.aimodel` es específico del runtime de Apple.
- Cabe en hardware de consumo Apple: sí, en equipos con M4 Max y presumiblemente en otros chips Apple Silicon compatibles con Core AI, aunque solo se aportan mediciones de M4 Max.
- Opciones de despliegue: runtime Core AI (iOS 27 / macOS 27) mediante bundles `.aimodel`; exportación con `coreai-torch`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 16,00 ms por decisión en GPU de M4 Max con ventana de 1024 tokens (sin tokenización); carga del bundle en 641 ms. Throughput no reportado explícitamente, pero implicaría del orden de 62 decisiones por segundo en ese hardware con procesamiento secuencial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Julia-1-CoreAI | 144 M | 512 / 1024 tokens | Clasificación de decisiones tipadas | Apache-2.0 | Hugging Face, bundle Core AI |
| laya-multilingual | no disponible (mmBERT-base) | no disponible | Clasificación de decisiones tipadas con el mismo contrato de grafo | no disponible | Core AI model zoo |
| SupersonicLabs/Julia-1 | 144 M | no disponible | Modelo de decisión original (PyTorch) | no disponible | Hugging Face |

La comparación con laya-multilingual es la más directa: comparte diseño y entradas de grafo, pero difiere en el renderizado de opciones (`label: description`, `level i: …`, `false: …` / `true: …`), por lo que un host de laya construye filas distintas para Julia y obtiene respuestas distintas. No se dispone de datos de rendimiento de laya-multilingual ni de Julia-1 original en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling, agentes, visión ni audio; cualquier caso de uso que requiera generación queda fuera de su alcance.
- Restricción estricta de entrada: entre 2 y 20 opciones, cada una de máximo 48 tokens, y rechazo (no truncamiento) de preguntas que no quepan en el presupuesto de cabecera (256 tokens a S=512, 512 a S=1024).
- Prohibición de `<mask>` literal en cualquier texto de entrada; el builder no estricto del publicador lo convierte en un espacio, lo que altera la semántica.
- El renderizado de opciones es específico del publicador: hosts construidos para laya-multilingual generan filas distintas y respuestas distintas.
- Sin calibración (`calibration: null`): las probabilidades son softmax directo a temperatura 1, sin ajuste posterior; pueden no estar bien calibradas para umbrales de decisión en producción.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni evaluación de robustez; al ser un clasificador, el riesgo principal es la clasificación errónea sistemática en dominios no representados, no la alucinación de texto.
- Licencia Apache-2.0 permite uso comercial, pero el formato `.aimodel` limita el despliegue al ecosistema Apple Core AI; no hay pesos en safetensors ni GGUF en este repositorio.
- Los datos de rendimiento provienen de una única máquina (M4 Max) y una única build de Core AI en beta; la reproducibilidad en otros equipos no está garantizada.
- El modelo base Julia-1 no documenta en esta información su dataset de entrenamiento ni su proceso de ajuste, lo que dificulta evaluar su cobertura idiomática real.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Julia-1-CoreAI
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1/tree/a85b127321d580d65176c89ced8273f305745d85
- Repositorio del zoo Core AI (Julia-1): https://github.com/john-rocky/coreai-model-zoo/blob/main/models/julia-1/README.md
- Repositorio del zoo Core AI (laya-multilingual): https://github.com/john-rocky/coreai-model-zoo/blob/main/models/laya-multilingual/README.md
- Bench de LLM en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard DeviceMark: https://devicemark.github.io/
