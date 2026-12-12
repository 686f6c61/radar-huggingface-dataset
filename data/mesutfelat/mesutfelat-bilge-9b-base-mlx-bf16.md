# mesutfelat/mesutfelat-Bilge-9B-base-MLX-bf16

## Resumen

mesutfelat-Bilge-9B-base-MLX-bf16 es una conversión comunitaria del modelo base Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). Esta versión, publicada por el desarrollador independiente mesutfelat, adapta los pesos originales en bfloat16 al formato MLX para su ejecución nativa en Apple Silicon, sin modificar los valores numéricos de los parámetros. Se trata de un modelo de completado de texto (no instruct, sin plantilla de chat) orientado principalmente al turco, con soporte secundario de inglés.

El modelo cuenta con 9.031.693.312 parámetros (aproximadamente 9B) y una arquitectura derivada de Qwen3, según las etiquetas del repositorio. La conversión mantiene `rope_theta` en 1.000.000 y conserva el tokenizer, la configuración de generación y los ficheros de licencia del modelo original sin alteraciones. El repositorio ocupa 18,1 GB y los pesos suman 18,06 GB decimales, lo que corresponde a 16 bits por parámetro original incluyendo cabeceras y metadatos.

La relevancia de esta ficha radica en dos factores: por un lado, Bilge es uno de los pocos modelos base de gran tamaño entrenados específicamente para turco por una institución pública; por otro, esta conversión permite ejecutar el modelo en Macs con chip Apple Silicon mediante MLX, un ecosistema que hasta ahora contaba con pocas alternativas para modelos de 9B en turco. La licencia `bilge-community-1.0` incorpora Apache 2.0 con términos adicionales de uso aceptable, lo que condiciona su explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3 (según tags del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible (rope_theta = 1.000.000, longitud máxima no declarada) |
| Tipos de cuantizacion | bf16 (esta conversión); el repo original puede ofrecer otras, no confirmado |
| Idiomas soportados | tr (principal), en (secundario) |
| Licencia | bilge-community-1.0 (Apache 2.0 + términos adicionales) |
| Formato de pesos | safetensors en formato MLX (no GGUF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3` en el repositorio, que sugiere una familia de transformers decoder-only con atención causal estándar y RoPE con `rope_theta` de 1.000.000, valor habitual en contextos largos. No se especifican en la documentación proporcionada el número de capas, la dimensión oculta, el número de cabezas de atención ni si emplea técnicas como GQA o atención lineal. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre el número de tokens, la composición del corpus, si hubo fases de RLHF, DPO o ajuste instructivo. El modelo se describe explícitamente como "pretrained text completion model", es decir, un modelo base sin alineación conversacional ni plantilla de chat.

La conversión realizada por mesutfelat no altera los pesos: se limita a transformar los tensores bfloat16 originales al formato MLX y a ajustar el `config.json` para compatibilidad con mlx-lm 0.31.1 (copia de `rope_theta` al nivel superior y almacenamiento de `eos_token_id` como lista `[1]` en lugar de escalar). La verificación de conversión reportada incluye una comparación numérica: con MLX y PyTorch en fp32, la coincidencia del token más probable fue del 100,00%, la KL media de 1,98e-09 nats y la diferencia absoluta máxima de logits de 0,0147. En bf16, la coincidencia estricta bajó al 82,85% frente a PyTorch fp32, un dato relevante para evaluar la fidelidad numérica de la conversión.

## Capacidades

- Generación de texto y completado de texto libre en turco e inglés, sin plantilla de chat ni formato instructivo.
- Razonamiento y conocimiento factual derivado del preentrenamiento, sin garantías de alineación.
- Capacidad multilingüe limitada a turco e inglés según la model card; no se declaran otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión, audio ni otras modalidades.
- No dispone de plantilla de chat: requiere prompts de completado y decodificación configurada manualmente (temperatura 0,6, top-p 0,9, repetition penalty 1,1 según la configuración de generación del modelo original).

## Casos de uso

- Completado de texto en turco para asistentes de redacción: el modelo puede continuar frases y párrafos en turco con coherencia estilística, adecuado para herramientas de autocompletado en editores y CMS donde no se requiere formato conversacional.
- Evaluación académica de modelos base en turco: investigadores pueden usar esta conversión MLX para reproducir experimentos de perplejidad y QA extractiva sobre conjuntos como trmteb, con la ventaja de ejecutarse en hardware Apple Silicon sin GPU dedicada.
- Clasificación de noticias y etiquetado temático: con prompts few-shot (5 demostraciones reportadas por el autor), el modelo alcanza un 89,00% de accuracy en categorización de noticias turcas sobre trmteb/news-cat, útil para pipelines de moderación o enrutado editorial.
- Extracción de respuestas en documentos turcos: en QA extractiva sobre TurHistQuadRetrieval logra un 53,24 de exact match y 75,36 de F1 de palabra, aplicable a sistemas de búsqueda de respuestas sobre corpus históricos o administrativos en turco.
- Prototipado local en Mac para desarrolladores: gracias a MLX y a los 18,32 GB de asignación máxima medida, permite experimentar con un modelo de 9B en turco en un M3 Max de 128 GB sin depender de servicios en la nube.
- Generación de borradores y resúmenes en turco en entornos con requisitos de soberanía de datos: al ejecutarse localmente y derivar de un modelo de una institución pública turca, encaja en escenarios donde la residencia del dato es crítica, siempre que se respete la licencia.
- Investigación sobre fidelidad numérica de conversiones: el repositorio documenta con detalle las métricas de concordancia entre MLX y PyTorch, lo que lo convierte en un caso de estudio útil para quienes trabajan en portabilidad de pesos entre frameworks.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación del propio autor de la conversión, ejecutada en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Resultado | Intervalo 95% |
|---|---:|---|
| Perplejidad (menor es mejor) | 20,79 | [19,52; 22,13] |
| QA exact match | 53,24 | [49,23; 57,57] |
| QA F1 de palabra | 75,36 | [72,21; 78,67] |
| Accuracy en noticias | 89,00 | [86,00; 92,00] |

Detalles metodológicos reportados: perplejidad calculada sobre 88.150 posiciones de 350 entradas turcas (trmteb/news-cat, 75haber, scifact-tr, tquad), con BOS incluido y entradas truncadas a 512 tokens. QA extractiva con 3 demostraciones y 802 preguntas sobre 254 pasajes de mteb/TurHistQuadRetrieval. Clasificación de noticias con 5 demostraciones y 400 ítems de trmteb/news-cat. El autor advierte que estos prompts y muestras difieren de la evaluación del publicador original y que se desconoce el solapamiento con el entrenamiento.

En cuanto a rendimiento de inferencia, con un prompt de 402 tokens y 256 tokens generados en decodificación greedy, la velocidad mediana fue de 6,8 tokens/s (rango 5,2–7,5) y el procesamiento de prompt de 416,7 tokens/s, con una asignación máxima de MLX de 18,32 GB. Una segunda pasada en orden inverso dio 7,8 tokens/s (rango 6,7–10,2). El autor señala que la máquina estaba compartida con otras cargas, por lo que estas cifras deben tomarse como orientativas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,32 GB de asignación máxima medida en MLX para la versión bf16, coherente con los 18,06 GB de pesos.
- GPU recomendadas: no aplica GPU dedicada en esta conversión; está pensada para Apple Silicon con memoria unificada. El autor la probó en un M3 Max de 128 GB.
- ¿Cabe en GPU de consumo? No en el sentido tradicional: al ser formato MLX, requiere Apple Silicon. En un Mac con 24 GB o más de memoria unificada podría caber, aunque no se documenta prueba en configuraciones menores.
- Opciones de despliegue: mlx-lm 0.31.1 o superior. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI en este formato; para esos ecosistemas habría que usar el modelo original en PyTorch o generar una conversión GGUF, no disponible en este repo.
- Latencia y throughput: 6,8–7,8 tokens/s en decodificación greedy y 416,7 tokens/s en procesamiento de prompt, medidos en un M3 Max compartido con otras cargas.

## Comparativa con modelos similares

La información disponible no incluye comparaciones con otros modelos. Se ofrece una comparación estructural basada en los datos del repositorio y conocimiento general, marcando como "no disponible" lo que no se puede verificar.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-bf16 | 9,03B | no disponible | tr, en | bilge-community-1.0 | MLX safetensors |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B (según esta conversión) | no disponible | tr, en | bilge-community-1.0 | safetensors PyTorch |
| Qwen3-8B (referencia de familia) | ~8B | no disponible en esta ficha | multilingüe | Apache 2.0 (según familia) | safetensors, GGUF |
| Modelos base turcos de 7-9B (p. ej. familia Trendyol, Cosmos) | variable | no disponible | tr, en | variable | variable |

No se han publicado resultados de benchmarks comparativos en la información disponible. La comparación con Qwen3-8B se justifica por la etiqueta `qwen3` del repositorio, pero no se confirma que Bilge-9B-base sea un fine-tune directo de Qwen3 ni que comparta su tokenizer.

## Limitaciones y advertencias

- Es un modelo base sin alineación: no sigue instrucciones de forma fiable, no tiene plantilla de chat y puede generar contenido inapropiado o incoherente en modo conversacional.
- Riesgo de alucinación inherente a los modelos de preentrenamiento; no se documentan mitigaciones como RLHF o DPO.
- Idiomas limitados a turco e inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Longitud de contexto no declarada; aunque `rope_theta` = 1.000.000 sugiere soporte de contextos largos, no hay confirmación oficial ni pruebas publicadas.
- La licencia `bilge-community-1.0` incorpora Apache 2.0 con términos adicionales de uso aceptable; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial. Existen restricciones de uso que pueden afectar a producción.
- Esta conversión es no oficial: el autor declara explícitamente que no está aprobada, probada, certificada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Las métricas de evaluación proceden de un único evaluador, con prompts propios y posible solapamiento desconocido con el entrenamiento; no son comparables con benchmarks estándar.
- El rendimiento medido (6,8–7,8 tokens/s) se obtuvo en una máquina compartida; en un Mac inactivo podría variar sustancialmente.
- La fidelidad numérica en bf16 frente a PyTorch fp32 es del 82,85% de coincidencia estricta, lo que implica divergencias en la generación respecto a la implementación de referencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-bf16
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- mlx-lm (librería de inferencia): no se proporciona URL en la información disponible
- Paper, blog o demo oficial: no disponible en la información proporcionada
