# ayunabe/ZUIHO_Nano_45M

## Resumen

ZUIHO_nano_45M es un modelo de lenguaje causal en japonés desarrollado por el usuario independiente ayunabe, publicado en Hugging Face bajo licencia Apache-2.0. Se presenta como una compresión extrema de un modelo mayor (ZUIHO v4.1, de 0.813B parámetros) mediante una técnica propietaria denominada "smooth hyperbolic super-cell": cada celda `int64` almacena 16 pesos de 4 bits (o 8 códigos PQ-16) como planos de bits ortogonales, de modo que el fichero final ocupa 278,3 MB y el modelo declara 45,5 millones de parámetros aparentes.

La propuesta central es mantener la calidad del modelo profesor (0.813B) con una huella de memoria muy reducida: 0,28 GB de VRAM en inferencia según el autor. El modelo está entrenado desde cero sobre corpus japoneses (llm-jp-corpus-v4, fineweb-2-edu-japanese, Wikipedia, entre otros) y afinado con datasets SFT en japonés como magpie-sft-v1.0 o databricks-dolly-15k-ja. Incorpora mecanismos poco habituales en modelos de este tamaño, como memoria paramétrica tipo product-key (PKM-1M con 1.048.576 slots), "wide-span engram" con 393.216 entradas y caché KV multirresolución.

Es relevante porque explora una vía distinta a la cuantización convencional (GPTQ, AWQ, GGUF): en lugar de comprimir un modelo ya entrenado, empaqueta pesos durante el guardado con una transformación geométrica (disco de Poincaré, curvatura β=1.85) y afirma que la recuperación mantiene coseno de similitud de 0,9936-0,9944 con factor 16×, frente al límite teórico de Johnson-Lindenstrauss (0,2499) de los esquemas de superposición lineal. Se trata de un modelo de investigación, no de un producto validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con super-cell lineal `int64` (16 pesos 4-bit por celda), memoria dual PKM-1M + Wide-Engram, GQA, activación ReLU², Canon-Conv y value-residual; 24 capas |
| Parametros totales | 45.504.000 (45,50M, 0,046B aparentes); capacidad efectiva declarada equivalente a 0,813B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos empaquetados de forma nativa en 4-bit dentro de celdas `int64`; la model card indica carga en FP32 (`dtype=torch.float32`) para inferencia |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (278,3 MB); requiere `trust_remote_code=True` y código custom |
| Modelo base | ayunabe/ZUIHO_0.5B_1.2B_V2 (fine-tune) |
| Fecha de publicacion | 10 de diciembre de 2026 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 24 capas con atención de consultas agrupadas (GQA), activación ReLU al cuadrado y componentes propietarios: Canon-Conv, value-residual y una caché KV multirresolución. El rasgo distintivo es la capa `SuperCellLinear16x`, que sustituye matrices densas por celdas `int64` donde cada una aloja 16 pesos de 4 bits codificados como planos de bits ortogonales sobre un disco hiperbólico suavizado (curvatura β=1.85). El autor sostiene que este esquema evita la interferencia que sufren los métodos de superposición lineal tipo Engram, cuyo coseno de recuperación decae según el límite de Johnson-Lindenstrauss (0,2499 a 16×), mientras que el suyo se mantiene en 0,9936-0,9944. Además, el modelo integra memoria paramétrica product-key con 1.048.576 slots y memoria "wide-engram" con 393.216 entradas, que actúan como RAG paramétrico.

El entrenamiento parte de cero ("from-scratch") sobre corpus japoneses: llm-jp-corpus-v4 en sus variantes wiki, kaken, wiki-manufacturing y sip_comprehensive_pdf, fineweb-2-edu-japanese, Wikipedia, wiki40b-ja y fineweb-2. La fase de instrucción (SFT) emplea llm-jp/magpie-sft-v1.0, Japanese_wikipedia_conversation_100K, databricks-dolly-15k-ja, japanese_alpaca_data, llm-japanese-dataset y japanese-math-synthetic-108k. El autor declara que no se usaron JCommonsenseQA, xwinograd_ja, JamC-QA ni JNLI en ninguna fase (0% de contaminación). No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. El empaquetado en super-celdas se realiza en 4 segundos sin reentrenamiento, según la model card.

## Capacidades

- Generación de texto causal en japonés, con soporte conversacional multi-turno.
- Razonamiento de sentido común en japonés (evaluado en JCommonsenseQA y XWinograd-JA).
- Memoria paramétrica de gran capacidad: PKM-1M con 1.048.576 slots y Wide-Engram con 393.216 entradas, orientadas a recuperación de conocimiento sin contexto externo.
- Caché KV multirresolución activada por defecto (`photon_kv=True`), pensada para eficiencia en contextos largos.
- Capacidad matemática limitada: el dataset de SFT incluye japanese-math-synthetic-108k, pero no se publican resultados en benchmarks matemáticos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta visión, audio ni modo de razonamiento extendido (thinking).
- Multilingüismo: únicamente japonés.

## Casos de uso

- Procesamiento de texto japonés en dispositivos con recursos limitados: con 0,28 GB de VRAM, el modelo puede ejecutarse en GPUs de gama baja o en entornos embebidos para tareas de generación y clasificación de texto en japonés.
- Prototipado rápido de asistentes conversacionales en japonés: la ventana de memoria paramétrica permite mantener respuestas coherentes sobre conocimiento general sin necesidad de recuperar documentos externos en cada consulta.
- Filtrado y etiquetado de corpus japoneses: su bajo coste de inferencia permite procesar grandes volúmenes de texto para clasificación temática o detección de contenido, siempre con validación humana.
- Investigación en compresión de modelos: sirve como banco de pruebas reproducible para estudiar el empaquetado de pesos en super-celdas hiperbólicas frente a cuantizaciones convencionales.
- Educación e investigación lingüística del japonés: generación de ejemplos, reformulación de frases y respuestas a preguntas de sentido común a partir de los benchmarks declarados (52,9% en JCommonsenseQA byte_norm).
- Despliegue en entornos sin GPU dedicada: al ocupar 278 MB en disco y requerir código custom ligero, puede integrarse en servicios contenedorizados con CPU y pequeñas GPUs para tareas de baja latencia en japonés.
- Evaluación comparativa de técnicas de memoria (PKM, Engram): útil para investigadores que quieran medir el impacto de memorias paramétricas en modelos de menos de 100M de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (flexeval, 0-shot, FP32, batch_size=8). No están verificados de forma independiente.

| Modelo | Parametros | xwinograd_ja byte_norm (raw) | jcommonsenseqa_mc byte_norm (raw) | Macro byte_norm |
|---|---:|---:|---:|---:|
| ZUIHO_nano_45M (este modelo) | 0,046B | 51,93% (51,62%) | 52,90% (57,82%) | 52,42% |
| ZUIHO v4.1 (profesor sin comprimir) | 0,813B | 52,55% (52,76%) | 52,64% (58,53%) | 52,60% |
| ayunabe/ZUIHO_0.5B_1.2B_V2 | 0,515B | 52,76% (53,49%) | 52,64% (56,30%) | 52,70% |
| Qwen2.5-0.5B (Base, 18T tokens) | 0,494B | 53,81% (58,19%) | 45,67% (48,61%) | 49,74% |
| Qwen2.5-0.5B-Instruct | 0,494B | 54,22% (57,77%) | 48,35% (50,31%) | 51,29% |
| ayunabe/ZUIHO-0.5B-base-1.2B | 0,515B | 52,03% (51,82%) | 43,88% (52,64%) | 47,96% |

Además, el autor reporta una perplejidad de 23,677 en Wikipedia-40 no vista, frente a 22,240 del profesor de 0,813B.

## Requisitos de hardware

- VRAM estimada: 0,28 GB (280 MB) en FP32 según la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor no especifica modelos concretos. Funciona en RTX 4090, A100 o H100, pero está claramente sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (incluso integradas con suficiente memoria compartida), así como en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` y código custom del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos empaquetado en super-celdas no es estándar.
- Latencia y throughput: no disponibles. El tamaño reducido sugiere latencias bajas, pero no hay cifras publicadas.
- Almacenamiento: 278,3 MB en disco (0,3 GB de repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro byte_norm (JCommonsenseQA + XWinograd-JA) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ZUIHO_nano_45M | 0,046B aparentes (0,813B efectivos declarados) | no disponible | 52,42% | Apache-2.0 | Hugging Face, requiere código custom |
| Qwen2.5-0.5B (Base) | 0,494B | 32.768 tokens (estándar de la familia, no confirmado en la información disponible) | 49,74% | Apache-2.0 | Hugging Face, transformers estándar |
| Qwen2.5-0.5B-Instruct | 0,494B | 32.768 tokens (estándar de la familia, no confirmado en la información disponible) | 51,29% | Apache-2.0 | Hugging Face, transformers estándar |
| ZUIHO v4.1 (profesor) | 0,813B | no disponible | 52,60% | no disponible | No referenciado como modelo público independiente |

La comparación directa es difícil: ZUIHO_nano_45M declara una huella 10-18 veces menor que Qwen2.5-0.5B con un rendimiento ligeramente superior en la media de los dos benchmarks japoneses, pero emplea un formato de pesos no estándar y carece de validación externa. Para aplicaciones en producción con japonés, Qwen2.5-0.5B-Instruct ofrece mayor ecosistema, contexto documentado y soporte en herramientas estándar.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor advierte de que no garantiza completamente su comportamiento. No hay validación independiente de los benchmarks declarados.
- Formato de pesos no estándar: requiere `trust_remote_code=True` y código custom; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa, lo que complica el despliegue en producción.
- La cifra de 45,5M de parámetros es "aparente": la capacidad efectiva declarada equivale a 0,813B, lo que puede inducir a error en comparaciones superficiales.
- Idiomas: solo japonés. No apto para castellano ni otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin pruebas propias.
- Riesgo de alucinación: como todo modelo de lenguaje de tamaño reducido, especialmente en un modelo de 0,046B aparentes; la memoria paramétrica PKM/Engram puede recuperar información obsoleta o incorrecta sin señal clara de incertidumbre.
- Sesgos: no se documenta ninguna evaluación de sesgos; los corpus japoneses empleados (Wikipedia, fineweb-2, kaken) pueden arrastrar sesgos de dominio y de representación.
- Sin datos sobre tool calling, agentes, matemáticas o código: no recomendable para pipelines que requieran estas capacidades sin evaluación previa.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y la naturaleza experimental del empaquetado desaconsejan su uso en producción crítica sin auditoría.
- Fecha de creación futura (10 de diciembre de 2026) y cero descargas en el momento de la consulta: ecosistema y comunidad prácticamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayunabe/ZUIHO_nano_45M
- Modelo base: https://huggingface.co/ayunabe/ZUIHO_0.5B_1.2B_V2
- Dataset llm-jp-corpus-v4 (variante wiki): https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_wiki
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset llm-jp/magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset databricks-dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset japanese-math-synthetic-108k: https://huggingface.co/datasets/yamaTK/japanese-math-synthetic-108k
- Benchmark JGLUE (JCommonsenseQA): https://github.com/yahoojapan/JGLUE
- Benchmark XWinograd: https://huggingface.co/datasets/Muennighoff/xwinograd
- Herramienta flexeval: https://github.com/llm-jp/flexeval
- Paper, blog o demo adicional: no disponible en la información proporcionada.
