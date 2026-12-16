# mesutfelat/mesutfelat-Bilge-9B-base-MLX-8bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-8bit es una conversión comunitaria a MLX en 8 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Se trata de un modelo de generación de texto preentrenado (no instruct, sin plantilla de chat) orientado principalmente al turco, con soporte secundario de inglés. La conversión la realizó un particular (mesutfelat) de forma independiente y no cuenta con aprobación, certificación ni respaldo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.

El modelo emplea una arquitectura de tipo transformer (familia Qwen3, según los tags del repositorio) cuantizada a 8 bits con grupos afines de 64 pesos, cada uno con escala y sesgo en bfloat16. Los pesos ocupan 9,60 GB decimales en Apple Silicon, lo que equivale a 8,50 bits por parámetro original incluyendo cabeceras y metadatos. Está pensado para ejecutarse localmente en equipos con chips de Apple mediante la librería `mlx-lm` (versión 0.31.1).

Su relevancia radica en que permite ejecutar un modelo de 9B parámetros en memoria unificada de Apple con pérdida mínima de calidad frente a bfloat16: la perplejidad apenas cambia un +0,07% y la coincidencia del token más probable es del 92,47%. Es, por tanto, una opción práctica para inferencia local en turco sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repo) |
| Parametros totales | 9B (denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (rope_theta = 1000000 en config) |
| Tipos de cuantizacion | 8 bits, grupos afines de 64 pesos con escala y sesgo bfloat16; embeddings y cabeza de salida tambien a 8 bits; pesos de normalizacion en bfloat16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (formato MLX), 9,60 GB decimales |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del modelo base BILGEM-AI/Bilge-9B-base, un transformer de 9B parámetros de la familia Qwen3 según las etiquetas del repositorio. La conversión a MLX cuantiza las proyecciones del transformer a 8 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16), incluyendo también el embedding de tokens y la cabeza de salida; los pesos de normalización permanecen en bfloat16. Se partió de la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo fuente, copiando `rope_theta` (1000000) al nivel superior de `config.json` para compatibilidad con `mlx-lm` 0.31.1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo es de tipo base (completado de texto) y carece de plantilla de chat. La configuración de generación del autor sugiere temperatura 0,6, top-p 0,9 y penalización de repetición 1,1, aunque en `mlx-lm` esta última requiere un procesador de logits separado.

## Capacidades

- Generación de texto y completado de secuencias en turco e inglés.
- Modelo base preentrenado: no incluye ajuste instruct ni plantilla de chat, por lo que no está optimizado para seguir instrucciones conversacionales.
- Evaluado en tareas de modelado de lenguaje (perplejidad), respuesta extractiva a preguntas (QA) y clasificación de noticias en turco.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Compatible con inferencia local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Completado de texto en turco para aplicaciones de escritura asistida: al ser un modelo base, puede utilizarse para autocompletar frases o párrafos en turco, con la configuración de muestreo sugerida (temperatura 0,6, top-p 0,9).
- Clasificación de noticias en turco: el modelo obtiene un 90,00% de precisión en la tarea `trmteb/news-cat` con 5 demostraciones, por lo que es adecuado para categorizar titulares o textos periodísticos en categorías como deportes, salud, economía, política o magacín.
- Respuesta extractiva a preguntas sobre documentos en turco: alcanza 53,12 de exact match y 75,00 de F1 en `mteb/TurHistQuadRetrieval`, útil para sistemas de búsqueda de respuestas en corpus históricos o documentales turcos.
- Evaluación de modelos y benchmarking local: el paquete incluye scripts de reproducción y comparativa de nueve builds MLX frente a un control fp32, lo que lo hace útil como referencia para medir el impacto de la cuantización en Apple Silicon.
- Inferencia en portátiles y equipos de sobremesa Apple: con 9,60 GB de pesos y un pico de asignación MLX de 10,04 GB, cabe en equipos con memoria unificada de 16 GB o superior, permitiendo prototipado sin GPU dedicada.
- Investigación en PLN turca: sirve como modelo base para fine-tuning en tareas downstream en turco (análisis de sentimiento, NER, resumen) partiendo de un checkpoint preentrenado en ese idioma.
- Generación de texto offline y privada: al ejecutarse localmente con `mlx-lm`, permite procesar texto en turco sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Evaluación en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando esta versión de 8 bits con el mismo modelo en bfloat16:

| Metrica | Este modelo | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 20,80 | 20,79 | +0,07% [-0,13, 0,26] |
| QA exact match | 53,12 | 53,24 | -0,12 [-1,32, 1,07] |
| QA word F1 | 75,00 | 75,36 | -0,36 [-1,17, 0,49] |
| Precision en noticias | 90,00 | 89,00 | +1,00 [0,25, 2,00] |

Frente a bf16, la KL media (bf16 ‖ este modelo) fue de 0,03917 nats por posición y el ID del token más probable coincidió en el 92,47% de las posiciones. La perplejidad se calculó sobre 88.150 posiciones de 350 entradas turcas de `trmteb/news-cat`, `trmteb/75haber`, `trmteb/scifact-tr` y `trmteb/tquad`, con entradas limitadas a 512 tokens. El QA extractivo usó 3 demostraciones y 802 preguntas sobre 254 pasajes de `mteb/TurHistQuadRetrieval`. La clasificación de noticias usó 5 demostraciones y 400 ítems de `trmteb/news-cat`.

Rendimiento medido con un prompt de 402 tokens y 256 tokens generados en modo greedy: velocidad mediana de decodificación de 32,0 tokens/s (rango 5,3–32,0) y procesamiento de prompt mediano de 529,9 tokens/s. El pico de asignación MLX fue de 10,04 GB. El autor advierte de que el Mac estaba compartido con otras cargas y que el throughput puede variar sustancialmente en un equipo inactivo; una segunda pasada en orden inverso dio una mediana de 8,7 tokens/s.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,60 GB de pesos; pico de asignación MLX medido de 10,04 GB.
- Hardware de referencia: Apple M3 Max con 128 GB de memoria unificada.
- Cabe en equipos Apple con memoria unificada de 16 GB o superior, dejando margen para el contexto y el runtime.
- No está pensado para GPU NVIDIA: el formato es MLX (safetensors con cuantización MLX) y requiere Apple Silicon.
- Despliegue: `mlx-lm` 0.31.1 (carga con `load(".")` y generación con `generate`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación mediana de 32,0 tokens/s y procesamiento de prompt de 529,9 tokens/s en las condiciones medidas (Mac compartido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-8bit | 9B (cuantizado 8 bits) | No disponible | Perplejidad 20,80 en turco; QA EM 53,12; noticias 90,00 | bilge-community-1.0 | Hugging Face (MLX) |
| BILGEM-AI/Bilge-9B-base (bf16) | 9B | No disponible | Perplejidad 20,79; QA EM 53,24; noticias 89,00 | bilge-community-1.0 | Hugging Face (modelo fuente) |
| Otras builds MLX de Bilge-9B del mismo autor | 9B | No disponible | Comparadas en el dataset de benchmark del autor | bilge-community-1.0 | Hugging Face (dataset de benchmark) |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes (por ejemplo, Qwen u otros modelos turcos) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no sigue instrucciones de forma fiable y no debe usarse directamente como asistente conversacional sin ajuste.
- Conversión comunitaria no oficial: no ha sido aprobada, probada, certificada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Licencia `bilge-community-1.0` (etiquetada como "other"): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no se documentan aquí sus restricciones concretas.
- Riesgo de alucinación propio de un modelo base preentrenado; no se han publicado evaluaciones de factualidad.
- Cobertura lingüística limitada a turco e inglés; no se documenta rendimiento en otros idiomas.
- Las evaluaciones fueron realizadas por el autor con prompts y muestras propios, distintos de los del publicador; el solapamiento con datos de entrenamiento es desconocido y el modelo original en PyTorch no fue evaluado en estas tareas.
- En precisión, el 29,76% de las posiciones presentaron empates en el token máximo frente a fp32; la coincidencia de token ID con fp32 fue del 81,93%.
- Las mediciones de velocidad se tomaron en un Mac compartido con otras cargas; el throughput puede variar mucho en condiciones distintas.
- Restricción de hardware: el formato MLX solo es compatible con Apple Silicon; no se puede ejecutar en GPU NVIDIA sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de benchmark MLX: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
