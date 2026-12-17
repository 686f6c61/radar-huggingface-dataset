# bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Q8_0-GGUF es una cuantización en formato GGUF de 8 bits del modelo orcarouter/Qwen4-35B-A3B-abliterated, una variante "abliterated" (refusal direction eliminada) del Qwen4-35B-A3B de Qwen. El autor de la cuantización es bspar, que la generó directamente desde los safetensors BF16 del modelo base sin matriz de importancia ni recuantización, manteniendo todas las matrices del cuerpo en Q8_0 y conservando en BF16 la tabla de embeddings, la tabla engram (n-gram) y el proyector de visión.

El modelo es un transformer MoE (Mixture of Experts) con 35B de parámetros totales y aproximadamente 3B activos por token, según indica su nombre. El repositorio completo ocupa 80,6 GB repartidos en dos archivos GGUF divididos (38,7 GB el cuerpo y 41,0 GB la tabla engram) más un proyector de visión de 0,9 GB. Su relevancia radica en ofrecer una versión abliterated cuantizada a 8 bits con evaluación rigurosa publicada que demuestra que la cuantización Q8_0 no introduce degradación medible frente al BF16 de referencia en una batería de 2.191 muestras.

La ficha se basa únicamente en los metadatos del Hub y la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con tabla engram (n-gram) y proyector de visión |
| Parametros totales | 56.376.690.560 (≈56,4B según metadatos del Hub; el nombre del modelo indica 35B) |
| Parametros activos | ≈3B (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (cuerpo), BF16 (embeddings, tabla engram, proyector de visión); build hermano Q8_XL |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 archivos + mmproj BF16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 en configuración MoE, con 35B parámetros totales y aproximadamente 3B activos por token. Incluye componentes adicionales poco habituales: una tabla engram (n-gram) almacenada en BF16 sin pérdida y un proyector de visión BF16 (mmproj), lo que confirma su pipeline image-text-to-text. La cuantización se realizó con llama.cpp v1.1.1 mediante `convert_hf_to_gguf.py` (con separación de `--ple-only` para la tabla engram y `--mmproj` para el proyector) y `llama-quantize` con `--token-embedding-type bf16`; no se usó matriz de importancia ni recuantización, y ningún peso del cuerpo queda por debajo de 8 bits. Los metadatos de split (`split.no`, `split.count`, `split.tensors.count` = 912) permiten cargar los dos archivos como un único modelo.

El modelo es una variante "abliterated" del Qwen4-35B-A3B original, es decir, se ha modificado la dirección de rechazo (refusal direction) para reducir las negativas del modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original, ya que la model card no los detalla.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text, con proyector de visión BF16).
- Razonamiento de múltiples pasos sobre narrativas largas (evaluado con MuSR) y sobre libros completos en contexto (InfiniteBench longbook).
- Function calling: evaluado con BFCL en las categorías multiple, parallel, parallel-multiple, variantes live e irrelevance.
- Seguimiento de instrucciones verificables (IFEval, puntuación estricta).
- Generación de código Python ejecutable (BigCodeBench) y depuración de código en bases grandes en contexto (InfiniteBench code debug).
- Modo conversacional (`conversational`) y compatibilidad con endpoints OpenAI-compatible.
- Al ser abliterated, presenta menor tasa de rechazos ante peticiones que el modelo original rechazaría.

## Casos de uso

- **Atención al cliente multilingüe (en/zh):** el modelo gestiona conversaciones multi-turno en inglés y chino con soporte de function calling (BFCL 77,8 en Q8_0), lo que permite integrarlo en sistemas de tickets y consultas con herramientas externas.
- **Agentes con function calling en producción:** la puntuación BFCL de 77,8 (Q8_0) y 79,5 (Q8_XL) lo hace adecuado para pipelines de agentes que invocan APIs en paralelo o de forma múltiple, con la ventaja de que la cuantización no degrada la capacidad de llamada a funciones frente al BF16.
- **Depuración de código en bases grandes:** con 86,0 en InfiniteBench code debug (Q8_0), puede localizar bugs inyectados en repositorios extensos cargados en contexto, útil en revisiones automatizadas de PR.
- **Generación de código Python para CI/CD:** BigCodeBench de 59,7 (Q8_0) indica capacidad para escribir funciones que pasan tests unitarios, integrable en pipelines de generación y validación de código.
- **Análisis de documentos largos y novelas:** InfiniteBench longbook choice de 87,0 (Q8_0) y MuSR de 71,2 muestran buen rendimiento en preguntas sobre textos completos en contexto, aplicable a resúmenes y QA documental.
- **Asistentes de visión:** el proyector BF16 permite tareas image-text-to-text, como descripción de imágenes o extracción de información de capturas y documentos escaneados.
- **Investigación sobre alineación y seguridad:** al ser una variante abliterated, sirve para estudiar el efecto de eliminar la dirección de rechazo y comparar comportamientos frente al Qwen4 original.
- **Despliegue local con llama.cpp/Ollama:** el formato GGUF Q8_0 y la división en dos archivos permiten ejecución en entornos con llama.cpp, oMLX u Ollama, con la ventaja de que la cuantización no introduce pérdida medible.

## Benchmarks y rendimiento

Datos publicados en la model card (porcentaje de acierto; la última columna es la semianchura de muestreo del 95 % para BF16):

| Tarea | n | BF16 | BF16 seed 2 | Q8_0 | Q8_XL | MLX 43 GB | +/- |
|---|---|---|---|---|---|---|---|
| MMLU-Pro | 500 | 84,2 | 83,8 | 84,2 | 83,6 | 83,6 | 3,2 |
| BFCL | 400 | 78,0 | 79,0 | 77,8 | 79,5 | 79,5 | 4,1 |
| IFEval | 541 | 92,1 | 91,3 | 92,6 | 92,1 | 93,2 | 2,3 |
| MuSR | 250 | 73,2 | 71,2 | 71,2 | 72,4 | 74,4 | 5,5 |
| Longbook choice | 100 | 84,0 | 86,0 | 87,0 | 83,0 | 84,0 | 7,2 |
| Code debug | 100 | 86,0 | 87,0 | 86,0 | 87,0 | 87,0 | 6,8 |
| BigCodeBench | 300 | 59,0 | 59,7 | 59,7 | 59,7 | 62,3 | 5,6 |

La conclusión del autor es que Q8_0 no muestra degradación medible frente a BF16: todas las puntuaciones quedan dentro de 3 puntos del referente y dentro de la semianchura de muestreo. El análisis por muestra (test exacto de McNemar) no encuentra diferencias significativas en ninguna tarea (todos los valores p ≥ 0,25). La comparación con el build MLX de 43 GB (≈6,2 bits por peso) tampoco muestra ventaja apreciable para 8 bits en esta batería. El harness fue Inspect con `inspect_evals` sobre API OpenAI-compatible, servido con oMLX Splash (KV cache int8, activaciones BF16, límite de salida de 16.000 tokens, seed de generación 1 y shuffle 42).

## Requisitos de hardware

- **VRAM estimada:** el repo completo ocupa 80,6 GB (38,7 GB cuerpo + 41,0 GB tabla engram + 0,9 GB proyector). Para cargar el modelo en memoria se necesitan al menos ~81 GB de VRAM o RAM combinada, más overhead de KV cache y activaciones.
- **GPU recomendadas:** no se especifican en la información disponible. Por tamaño, el modelo no cabe en GPUs consumer de 24 GB (RTX 4090) ni en 48 GB (A6000); requiere configuraciones con ≥80 GB por GPU (A100 80GB, H100 80GB) o descarga en CPU/RAM con offload.
- **Consumer GPU:** no cabe en ninguna GPU consumer actual de forma completa; sería posible con offload parcial a RAM, a costa de latencia.
- **Opciones de despliegue:** llama.cpp, oMLX (Splash engine, usado en la evaluación), Ollama y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints OpenAI-compatible.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF | ≈56,4B totales, ≈3B activos | no disponible | 84,2 (Q8_0) | Apache 2.0 | GGUF en HF |
| bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF | ≈56,4B totales, ≈3B activos | no disponible | 83,6 (Q8_XL) | Apache 2.0 | GGUF en HF |
| orcarouter/Qwen4-35B-A3B-abliterated | ≈56,4B totales, ≈3B activos | no disponible | no disponible (BF16 de referencia: 84,2) | Apache 2.0 | Safetensors BF16 en HF |
| Build MLX 43 GB de orcarouter (≈6,2 bits) | ≈56,4B totales, ≈3B activos | no disponible | 83,6 | Apache 2.0 | MLX en HF |

No se dispone de datos de otros modelos comparables (por ejemplo, de la familia Qwen4 sin abliterar) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y alineación:** al ser una variante abliterated, se ha eliminado la dirección de rechazo; el modelo puede responder a peticiones que el Qwen4 original rechazaría, con implicaciones de seguridad y cumplimiento en producción.
- **Riesgo de alucinación:** no hay datos específicos publicados; como todo LLM, puede alucinar, y la eliminación de la dirección de rechazo puede reducir la cautela ante preguntas sin respuesta.
- **Idiomas:** solo se declaran inglés y chino; el rendimiento en castellano no está evaluado ni garantizado.
- **Contexto:** la longitud de contexto no está disponible en la información proporcionada; las evaluaciones con InfiniteBench sugieren capacidad para textos largos, pero no se concreta el límite.
- **Licencia:** Apache 2.0 permite uso comercial, pero se aplican los términos de uso del modelo upstream Qwen4-35B-A3B y del modelo abliterated intermedio.
- **Tamaño de despliegue:** 80,6 GB de descarga y ~81 GB de memoria mínima; no es viable en GPUs consumer sin offload.
- **Tabla engram:** el segundo archivo GGUF contiene la tabla engram en BF16 (41,0 GB) y es imprescindible; no se puede cargar solo el cuerpo.
- **Metadatos inconsistentes:** el nombre indica 35B pero los metadatos del Hub reportan 56,4B de parámetros; conviene verificar el tamaño real antes de planificar recursos.
- **Evaluación:** los benchmarks provienen del propio autor de la cuantización, con muestras reducidas (100-541 por tarea) y semianchuras de hasta 7,2 puntos; los resultados deben interpretarse con esa incertidumbre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_0-GGUF
- Modelo base (abliterated): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermano Q8_XL: https://huggingface.co/bspar/Qwen4-35B-A3B-abliterated-Q8_XL-GGUF
- Harness de evaluación Inspect: https://inspect.aisi.org.uk/
