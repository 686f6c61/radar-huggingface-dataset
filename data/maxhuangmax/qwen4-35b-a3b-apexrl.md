# maxhuangmax/Qwen4-35B-A3B-ApexRL

## Resumen

Qwen4-35B-A3B-ApexRL es un ajuste fino (post-entrenamiento) publicado por el usuario maxhuangmax sobre el modelo base Qwen/Qwen4-35B-A3B. Combina refuerzo verificado con recompensas (RLVR) y RPO ponderado por margen en varias oleadas sobre el checkpoint BF16, con el objetivo declarado de acelerar la ejecución en un solo GPU (entre un 37,5 % y un 41,4 % menos de tiempo de pared) y de mejorar el rendimiento en tareas de ejecución de ingeniería, llamada a herramientas y código interactivo.

La arquitectura es un mezcla de expertos (MoE) multimodal de 35B de parámetros totales con 3,8B activos, heredada intacta del base: ventana de contexto nativa de 1.048.576 tokens, salida larga nativa de hasta 128.000 tokens, torre de visión para imagen y vídeo, y control nativo de esfuerzo de razonamiento en cuatro niveles (off, low, high, xhigh). El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial y despliegue en producción sin restricciones de investigación.

Es relevante porque demuestra que un ajuste fino ligero con RLVR puede lograr ganancias notables en tareas concretas (de 60 % a 96 % en ToolCall estricto, de 0 % a 50 % en código WebGL/Three.js) sin sacrificar las capacidades nativas del base (multimodalidad, contexto de 1M, decodificación de salida larga), y todo ello manteniendo el formato de pesos estándar de transformers y compatibilidad con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados) basada en Qwen4-35B-A3B; torre de visión nativa |
| Parametros totales | 35B |
| Parametros activos | 3,8B |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings = 1048576); salida nativa verificada hasta 128.000 tokens |
| Tipos de cuantizacion | BF16 (repo principal); FP8 blockwise [128, 128] para expertos enrutados en la variante ApexRL-FP8; GGUF Q4_K_M y Q8_0 en la variante ApexRL-GGUF |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards en BF16); GGUF y mmproj-BF16.gguf en la distribución GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts multimodal con 35B parámetros totales y 3,8B activos por token, y una torre de visión para entrada de imagen y vídeo. El post-entrenamiento se realizó en BF16 con múltiples oleadas de RLVR (refuerzo verificado con recompensas) y RPO ponderado por margen, manteniendo congelados los embeddings (embed_tokens), la cabeza de salida (lm_head) y la torre de visión, junto con todos los componentes de configuración del preprocesador multimodal.

La innovación técnica más destacable es la corrección de la curva de razonamiento: la versión base mostraba un comportamiento no monótono de la longitud de la cadena de pensamiento según nivel de esfuerzo (0 → 1103 → 3006 → 1945 caracteres), y ApexRL la convierte en una curva estrictamente monótona (0 → 602 → 1538 → 2006 caracteres), lo que da control predecible sobre la verbosidad. Además, el modelo reduce la verbosidad del razonamiento en un 32-41 % respecto al base sin degradar la calidad, y mantiene intactos el contexto de 1M, la salida de 128K y el control de esfuerzo en cuatro niveles. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo en cuatro niveles (off, low, high, xhigh) y curva de verbosidad estrictamente monótona.
- Razonamiento matemático: resolución de problemas de competición (AIME 2025, 80 %; MATH-500, 100 % en single-pass).
- Generación y depuración de código Python (HumanEval, 100 %) y síntesis de código en general (MBPP+, 75 %).
- Generación de código interactivo 3D/WebGL (Three.js) con ejecución verificada (50 % single-pass, 83,3 % con votación K=8).
- Llamada a herramientas (tool calling / function calling) con esquema JSON estricto (96 % single-pass).
- Capacidades de agente y razonamiento multipaso: el RLVR se centró en ejecución sin relleno (sin marcadores TODO ni stubs), útil en tareas de agente con múltiples pasos.
- Multimodalidad nativa de entrada: visión (imagen) y vídeo, con tokenizadores especializados (image_token_id, video_token_id) y preprocesador intactos.
- Multilingüe en inglés y chino.
- Salida extensa: decodificación de hasta 128.000 tokens verificada en vLLM con max_model_len=131072.
- Ejecución de tareas de razonamiento con supermotor a tiempo de test (votación mayoritaria / verificador con K=8) que eleva el rendimiento a 92,4-94,4 % según se documenta.

## Casos de uso

- Atención al cliente automatizada con herramientas: el modelo puede gestionar conversaciones multiturno con contexto largo y encadenar herramientas mediante tool calling con esquema JSON estricto, gracias a una ventana de 1M tokens que mantiene el historial completo sin recortes.
- Asistentes de agente para tareas de ingeniería: su entrenamiento para ejecución sin relleno (sin TODOs ni stubs) lo hace adecuado para pipelines autónomos donde el modelo debe cerrar tareas completas en una sola pasada; la reducción del 32-41 % de verbosidad del razonamiento reduce coste y latencia.
- Generación de código en producción: con 100 % en HumanEval y soporte de tool calling, puede integrarse en flujos de CI/CD para autogeneración de pruebas, corrección de parches o comentarios automáticos en pull requests.
- Creación de prototipos web 3D e interfaz interactiva: la capacidad demostrada en Three.js/WebGL (de 0 % a 50 % single-pass y 83,3 % con votación) permite generar escenas o demos interactivas cuyo código se ejerce directamente en navegador.
- Análisis multimodal de imagen y vídeo: la torre de visión intacta y el soporte de token de vídeo permiten tareas de descripción, extracción de información o verificación visual-descriptiva en entornos donde los datos de entrada son audiovisuales.
- Documentación y extracción de información de documentos extensos: con 1M de contexto y salida de 128K, puede resumir o responder sobre libros técnicos, informes o repositorios completos sin técnicas de chunking.
- Evaluación y pruebas de razonamiento matemático: adecuado para banca de pruebas de matemáticas y ciencias de posgrado (GPQA Diamond 86,7 %, AIME 80 %) con opción de verificación con K=8 para elevar la fiabilidad.
- Servicio en producción con un solo GPU: el throughput declarado (132-160 tok/s en flujo único y 2.350-2.425 tok/s en lotes) y la compatibilidad con vLLM lo hacen viable en servidores de un único GPU de 96 GB.

## Benchmarks y rendimiento

Los resultados provienen de la model card del autor, sobre un banco reproducible de 251 ítems en 10 suites, con vLLM y BF16, con esfuerzo nativo de 4 niveles y presupuesto de 16K tokens. La columna K=8 corresponde a un supermotor de votación mayoritaria / verificador a tiempo de test.

| Suite | Base Qwen4-35B-A3B | ApexRL single-pass | Delta | ApexRL K=8 |
|---|---|---|---|---|
| ToolCall (JSON esquema estricto) | 60,0 % | 96,0 % | +36,0 % | 100,0 % |
| HumanEval (Python) | 84,0 % | 100,0 % | +16,0 % | 100,0 % |
| MATH-500 (matemática competición) | 95,0 % | 100,0 % | +5,0 % | 100,0 % |
| GSM8K (matemática escolar) | 96,7 % | 96,7 % | 0,0 % | 96,7 % |
| GPQA Diamond (ciencia PhD) | 86,7 % | 86,7 % (30 % más rápido) | 0,0 % | 96,7 % |
| AIME 2025 (olimpiada) | 73,3 % | 80,0 % | +6,7 % | 80,0 % |
| IFEval (restricciones estrictas) | 73,3 % | 80,0 % | +6,7 % | 93,3 % |
| MBPP+ (síntesis de código) | 65,0 % | 75,0 % | +10,0 % | 85,0 % |
| Three.js 3D (WebGL ejecutable) | 0,0 % | 50,0 % | +50,0 % | 83,3 % |
| MMLU-Pro (10 opciones) | 90,0 % | 86,0 % | -4,0 % | 94,0 % |

Resumen agregado: ApexRL single-pass resuelve 221/251 (88,0 %) en 1.019,7 s frente a 201/251 (80,1 %) del base en 1.630,8 s (+20 ítems resueltos y 37,5 % menos tiempo de pared). Con K=8 el autor indica 92,4 % single-model y 94,4 % con enrutamiento entre dos checkpoints. Los datos no proceden de un benchmark independiente de terceros.

## Requisitos de hardware

- VRAM estimada en BF16: el peso completo de 35B parámetros en BF16 ocupa aproximadamente 70 GB; con los 33 shards y el overhead de vLLM, la model card cita un GPU de 96 GB como entorno de referencia (836K tokens de caché KV en BF16). En FP8 blockwise la variante ApexRL-FP8 reduce el peso de los expertos enrutados y está pensada para vLLM en un solo GPU.
- En GGUF Q4_K_M el tamaño cabría en GPU de consumo de 24 GB, con el mmproj-BF16.gguf añadido para la parte multimodal; Q8_0 requiere aproximadamente 16 GB adicionales respecto a Q4_K_M.
- GPU recomendadas: H100/H200 de 80-96 GB para BF16 con contexto largo y lotes grandes; A100 80 GB para BF16 sin maximizar el contexto; para cuantizaciones GGUF resultan adecuadas RTX 4090 (24 GB) o RTX 6000 Ada en Q4_K_M.
- Opciones de despliegue: vLLM (probado con max_model_len=131072 y max_tokens=128000, y con 1M de contexto según la configuración), llama.cpp, Ollama y LM Studio a través de la distribución GGUF; transformers para uso directo; imagen image-text-to-text y endpoints compatibles.
- Rendimiento declarado: 132-160 tok/s en flujo único y 2.350-2.425 tok/s en lotes sobre un único GPU de 96 GB; latencia de la tarea evaluada 37,5 % menor que el base (1.019,7 s frente a 1.630,8 s en el banco de 251 ítems).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas de rendimiento |
|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL | 35B totales, 3,8B activos | 1M (salida 128K) | Apache 2.0 | 88,0 % en banco propio; 96 % ToolCall; 100 % HumanEval |
| Qwen4-35B-A3B (base) | 35B totales, 3,8B activos | 1M | Apache 2.0 | 80,1 % en banco propio; 60 % ToolCall; 84 % HumanEval |
| ApexRL-FP8 (hermano) | 35B totales, 3,8B activos | 1M | Apache 2.0 | FP8 blockwise [128,128] para expertos; no se publica rendimiento comparativo |
| ApexRL-GGUF (hermano) | 35B totales, 3,8B activos | dependiente del runtime | Apache 2.0 | Q4_K_M y Q8_0 con mmproj-BF16; no se publica rendimiento comparativo |

Las comparaciones con modelos abiertos o cerrados de 552B a 2,74T parámetros aparecen en la card como gráficas (benchmark_vs_frontier.png), pero no se dispone de la tabla numérica de esa comparación en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento RLVR puede amplificar sesgos presentes en el modelo base, y la card no aporta mitigaciones específicas.
- Alucinación: el modelo mantiene la tendencia general de los modelos de lenguaje a generar contenido plausible pero incorrecto, especialmente en tareas fuera de las suites entrenadas; se recomienda verificación externa en producción.
- Idiomas: solo se declaran inglés y chino. El español no figura entre los idiomas soportados, por lo que la calidad en castellano no está garantizada y puede degradarse frente a los idiomas declarados.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar la licencia y los avisos de copyright; no impone restricciones de uso adicionales.
- Resultados de benchmarks: el banco de 251 ítems es propio del autor, no independiente; las ganancias de 37,5 % y de cobertura deben tratarse como declaraciones del autor, no como rendimiento validado por terceros.
- Multi-checkpoint: los resultados K=8 requieren un supermotor de votación / verificador y, en el mejor caso (94,4 %), enrutar dos checkpoints, lo que multiplica el coste de cómputo.
- En un paquete de 0,0 GB en el momento de creación de la ficha (repositorio recién publicado, con 0 descargas y 0 likes), no hay archivos de pesos visibles en el repositorio principal; conviene verificar la disponibilidad de los shards antes de planificar despliegues.
- Contexto de 1M en BF16: requiere mucha memoria de caché KV; la card cita 836K tokens de caché en 96 GB, por lo que contextos cercanos a 1M no caben en GPU de consumo ni con cuantizaciones de pesos, ya que el KV cache permanece en BF16.
- Salida de 128K: si bien está verificada, su coste de cómputo y memoria es alto; los niveles de esfuerzo xhigh alargan la cadena de pensamiento y consumen presupuesto de tokens.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-FP8
- Variante GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
