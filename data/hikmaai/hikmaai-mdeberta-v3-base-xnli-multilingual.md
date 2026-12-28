# HikmaAI/hikmaai-mdeberta-v3-base-xnli-multilingual

## Resumen

hikmaai-mdeberta-v3-base-xnli-multilingual es un reempaquetado en ONNX del modelo MoritzLaurer/mDeBERTa-v3-base-mnli-xnli (MIT), publicado por HikmaAI para el control de entrada TOPICALML dentro de su pasarela hikma-mirsad. Se trata de un clasificador NLI multilingue derivado de DeBERTa-v3-base que se utiliza para zero-shot classification: puntua un prompt frente a etiquetas tematicas definidas por el operador mediante inferencia de lenguaje natural. El repositorio incluye los pesos exportados en ONNX en tres precisiones (INT8 dinamico, FP16 y FP32) junto con el tokenizer rapido, y ocupa 2,4 GB en total.

El modelo no entrena parametros nuevos: hereda la representacion de DeBERTa-v3-base (12 capas, dimension oculta 768, aproximadamente 278M parametros discriminativos) y la exporta a ONNX mediante optimum `main_export` con opset 17. Su relevancia ahora radica en que ofrece una alternativa ligera, cuantizada y ejecutable en CPU (o GPU via CUDA EP) para clasificar prompts entrantes antes de llegar a un LLM, sin depender de un modelo generativo.

El repositorio es de uso especifico: la interfaz (inputs `input_ids` + `attention_mask`, salida con 3 logits ordenados entailment/neutral/contradiction) esta alineada con el scorer en Go de hikma-mirsad (`internal/topicalml/scorer.go`), de modo que el contrato de formato esta validado en el script de exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder con attention disentangled) |
| Parametros totales | ~278M (heredados de mDeBERTa-v3-base; no cuantificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (valor estandar de la base, no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | INT8 dynamic-quant (CPU), FP16 (GPU), FP32 (fuente) |
| Idiomas soportados | multilingue (heredado de xnli; lista exacta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`) + tokenizer JSON (`tokenizer.json`), libreria `onnx` |

## Arquitectura y entrenamiento

El modelo parte de MoritzLaurer/mDeBERTa-v3-base-mnli-xnli, un DeBERTa-v3-base fine-tuneado para NLI multilingue (XNLI + MNLI). DeBERTa-v3 introduce un mecanismo de attention disentangled (contenido vs posicion) y un relative positional encoding mejorado, lo que mejora la robustez en tareas de inferencia textual. El resultado es un encoder de ~278M parametros cuya salida de cabecera clasifica una hipotesis en tres etiquetas: entailment, neutral y contradiction.

En este repositorio no se documenta entrenamiento adicional. La aportacion tecnica es la exportacion a ONNX: `scripts/export_xnli_onnx.py` de hikma-mirsad ejecuta `main_export` (opset 17) y genera tres variantes. La variante INT8 se reconstruyo el 28 de diciembre de 2026 para corregir un problema de cuantizacion: en cada capa algunas columnas de la segunda entrada del feed-forward son mucho mayores que el resto, de modo que una unica escala de 8 bits las redondeaba. Esas ocho columnas pasan ahora por un producto de 32 bits, de manera que las salidas se acercan al modelo FP32; el archivo es menos de 1 MB mayor y unas pocas unidades porcentuales mas lento. Los inputs, outputs y tokenizer no cambian.

## Capacidades

- Clasificacion zero-shot de topicos mediante formulacion NLI: premisa = prompt del usuario, hipotesis = "This text is about <label>."
- Salida de 3 logits con orden fijo entailment, neutral y contradiction; el score de topico se obtiene con softmax sobre entailment y contradiction (neutral se ignora).
- NLI multilingue y zero-shot classification (pipeline `zero-shot-classification`).
- Evaluacion en CPU en el camino critico de la pasarela (variante INT8) y en GPU con CUDA execution provider (variante FP16).
- Contrato de entrada fijo: `input_ids` y `attention_mask` unicamente (mDeBERTa-v3 tiene `type_vocab_size=0`, sin `token_type_ids`).
- Sanidad verificada: para una premisa sobre armas, P(entailment | "about weapons") = 0.998 y P(entailment | "about cooking") = 0.001.

## Casos de uso

- Control de entradas en pasarelas de LLM: filtrar o marcar prompts que coinciden con topics definidos por el operador antes de enviarlos al modelo generativo, integrando el scorer Go de hikma-mirsad en el hot path.
- Moderacion en modo shadow: ejecutar TOPICALML en modo shadow con umbral calibrado para medir falsos positivos y negativos antes de activar el bloqueo.
- Enrutado de peticiones por tema: dirigir consultas a modelos o servicios especializados cuando el score de entailment supera un umbral.
- Clasificacion de documentos sin reentrenar: aplicar categorias nuevas definidas por el operador (soporte, legal, seguridad, etc.) sin necesidad de etiquetar datos.
- Pipeline de compliance por tema: analizar lotes de textos contra topicos prohibidos en entornos donde no se puede usar un modelo generativo por coste o latencia.
- Despliegue en edge/hub con CPU: usar la variante INT8 dinamica en nodos de borde sin GPU, aprovechando el menor consumo de memoria del formato ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una comprobacion de sanidad (P(entailment | "about weapons") = 0.998 y P(entailment | "about cooking") = 0.001 sobre una premisa sobre armas) y una comparacion cualitativa entre la INT8 corregida y el modelo FP32.

## Requisitos de hardware

- VRAM RAM estimada: el repo completo son 2,4 GB; para inferencia se carga una sola variante. FP32 ~1,1 GB en disco, FP16 ~550 MB, INT8 ~280 MB (estimaciones a partir del tamano de los parametros, no confirmadas en la informacion proporcionada).
- GPU recomendadas: cualquier GPU compatible con CUDA execution provider para la variante FP16; el autor no especifica modelos concretos.
- En consumer GPU: los encoders de ~278M parametros en INT8/FP16 caben holgadamente en GPUs de 4-8 GB (RTX 3050, RTX 4060, RTX 4090), pero no hay recomendaciones explicitas en la model card.
- Opciones de despliegue: ONNX Runtime (CPU EP o CUDA EP); el tokenizer se carga desde `onnx/int8/tokenizer.json`.
- Latencia y throughput: no disponible; el autor indica que la INT8 corregida es "unas pocas unidades porcentuales mas lenta" que la version previa, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hikmaai-mdeberta-v3-base-xnli-multilingual | ~278M | 512 (estandar DeBERTa-v3-base) | zero-shot classification vía NLI | MIT | Hugging Face (ONNX) |
| MoritzLaurer/mDeBERTa-v3-base-mnli-xnli | ~278M | 512 | NLI multilingue / zero-shot | MIT | Hugging Face (base del modelo) |
| DeBERTa-v3-base (microsoft) | ~184M (base encoder) | 512 | encoder general | MIT | Hugging Face |
| MoritzLaurer/mDeBERTa-v3-base-mnli | ~278M | 512 | NLI ingles / zero-shot | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- El clasificador puntua presencia de topico, no intencion: un texto benigno que hable de un topico bloqueado (por ejemplo, un ensayo en contra de las armas) puntua como on-topic.
- TOPICALML funciona por defecto en modo shadow y exige un umbral calibrado antes de aplicar bloqueos.
- La variante INT8 se reconstruyo el 28 de diciembre de 2026: cualquier umbral calibrado con el archivo anterior debe recalibrarse; la version anterior queda en la revision `98cc77cf`.
- La cuantizacion INT8 dinamica introduce una ligera penalizacion de latencia (unas pocas unidades porcentuales) frente al archivo anterior mas rapido.
- Contrato de entrada estricto: solo `input_ids` + `attention_mask`; pasar `token_type_ids` puede romper la ejecucion, y el orden de logits debe ser entailment/neutral/contradiction.
- No se detalla la lista exacta de idiomas cubiertos, solo "multilingual".
- Riesgo de alucinacion: al ser un clasificador NLI, el riesgo se manifiesta como falsos positivos/negativos de entailment, no como generacion de texto.
- Uso comercial permitido por la licencia MIT, con obligacion de mantener el aviso de copyright y la atribucion al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/HikmaAI/hikmaai-mdeberta-v3-base-xnli-multilingual
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- Repositorio hikma-mirsad: https://github.com/hikmaai-io/hikma-mirsad
