# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit

## Resumen

mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit es una conversión comunitaria a MLX del modelo base BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM, orientado a generación de texto en turco e inglés. La conversión, realizada por un autor independiente (mesutfelat) a título personal, cuantiza las proyecciones del transformer a 4 bits con grupos afines de 64 pesos y mantiene la cabeza de salida en 8 bits, con los pesos de normalización en bfloat16. No es una versión oficial ni está avalada por TÜBİTAK.

El modelo ocupa 5,38 GB en disco (4,76 bits por parámetro original incluyendo cabeceras y metadatos) y está pensado para ejecutarse en Apple Silicon mediante mlx-lm 0.31.1. Al tratarse de un modelo base preentrenado, no dispone de plantilla de chat: su uso natural es la continuación de texto y el ajuste posterior. Su relevancia radica en ofrecer una alternativa cuantizada y ejecutable localmente en hardware Apple de un modelo turco de 9B, con métricas de evaluación publicadas frente a la versión bf16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, según tags del repositorio) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio está sin verificar; no se infiere el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; `rope_theta` = 1000000; evaluación con entradas truncadas a 512 tokens |
| Tipos de cuantizacion | 4 bits (proyecciones y embeddings) con grupos afines de 64 pesos y escala/bias en bfloat16; cabeza de salida en 8 bits con grupos de 64; normalización en bfloat16 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | safetensors (formato MLX); biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo deriva de BILGEM-AI/Bilge-9B-base, un modelo base preentrenado de 9B parámetros con arquitectura transformer y tags que lo asocian a la familia Qwen3. La conversión a MLX cuantiza las proyecciones del transformer a 4 bits con cuantización afín y grupos de 64 pesos, cada uno con escala y bias en bfloat16; los embeddings de tokens se cuantizan también a 4 bits y la cabeza de salida (output head) se mantiene en 8 bits con cuantización afín y grupos de 64. Los pesos de normalización permanecen en bfloat16. Se partió de la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo fuente, copiando `rope_theta` (1000000) al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1, y se añadieron las entradas `quantization` y `quantization_config` de MLX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card indica que el modelo fuente es un modelo base de continuación de texto sin plantilla de chat, y que la conversión dejó sin modificar byte a byte `tokenizer.json`, `tokenizer_config.json`, `generation_config.json` y los tres ficheros de licencia. La configuración de generación del modelo fuente sugiere temperatura 0,6, top-p 0,9 y penalización de repetición 1,1.

## Capacidades

- Generación de texto y continuación de texto (modelo base, sin plantilla de chat).
- Conocimiento centrado en turco e inglés, con evaluación específica en tareas turcas (perplejidad, QA extractiva y clasificación de noticias).
- Ajuste posterior (fine-tuning) y uso como punto de partida para tareas concretas, al ser un modelo base.
- Ejecución local en Apple Silicon mediante MLX y mlx-lm.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Continuación de texto en turco en aplicaciones editoriales: el modelo puede completar frases y párrafos en turco con decodificación voraz o muestreo (temperatura 0,6, top-p 0,9), adecuado para prototipos de redacción asistida en local.
- Clasificación de noticias en turco: la evaluación publicada muestra un 91,00 de precisión en `trmteb/news-cat` con 5 demostraciones, por lo que el modelo puede usarse en pipelines de categorización de titulares y artículos (spor, sağlık, ekonomi, siyaset, magazin).
- Respuesta a preguntas extractiva sobre pasajes turcos: con 3 demostraciones alcanza 52,37 de exact match y 73,32 de F1 en `mteb/TurHistQuadRetrieval`, útil para prototipos de QA documental en turco.
- Ajuste fino para dominios turcos específicos: al ser un modelo base de 9B y 5,38 GB en MLX, puede servir de base para fine-tuning en Apple Silicon en tareas de dominio (legal, sanitario, atención al ciudadano).
- Generación de texto bilingüe turco-inglés en entornos con memoria unificada limitada: el formato 4 bits + cabeza 8 bits reduce el uso de memoria a 5,99 GB de pico en MLX, lo que permite ejecutarlo en equipos Apple de gama alta.
- Evaluación y benchmarking de cuantizaciones: el autor publica scripts de reproducción y comparativas entre nueve builds y un control fp32, por lo que el modelo sirve como referencia para estudiar el impacto de la cuantización en modelos turcos.
- Prototipado de asistentes de texto sin conexión: al ejecutarse localmente con mlx-lm, es adecuado para demos offline en macOS con Apple Silicon.

## Benchmarks y rendimiento

Evaluación en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, frente al mismo modelo en MLX a precisión bf16:

| Metrica | Este modelo | bf16 | Cambio [intervalo 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,42 | 20,79 | +3,04% [2,72; 3,38] |
| QA exact match | 52,37 | 53,24 | -0,87 [-2,89; 1,22] |
| QA word F1 | 73,32 | 75,36 | -2,04 [-3,52; -0,53] |
| Precision en noticias | 91,00 | 89,00 | +2,00 [0,50; 3,51] |

Datos adicionales de la evaluación:

- KL media (bf16 ‖ este modelo): 0,09695 nats por posición; el token más probable coincidió en el 83,49% de las posiciones.
- Cuantización uniforme de 4 bits: 5,08 GB y perplejidad 27,448; usar 8 bits solo en la cabeza de salida añadió 295 MB y redujo la perplejidad un 21,95% (intervalo 95% [-22,49; -21,40]%).
- Muestra adicional de 220 documentos (60.866 posiciones): perplejidad 20,637 frente a 26,268 de la cuantización uniforme de 4 bits, cambio relativo de -21,44% (intervalo 95% [-21,99; -20,89]%).
- Frente a fp32 (mismos pesos bf16 convertidos en carga): mismo token ID en el 78,43% de las posiciones; en el 30,03% hubo empate en primera posición; KL media (fp32 ‖ este modelo) de 0,06610 nats por posición.
- La perplejidad se calculó sobre 88.150 posiciones de 350 entradas turcas (347 entradas truncadas distintas) de `trmteb/news-cat`, `trmteb/75haber`, `trmteb/scifact-tr` y `trmteb/tquad`, con BOS y entradas limitadas a 512 tokens.
- La QA extractiva usó 3 demostraciones y 802 preguntas sobre 254 pasajes distintos de `mteb/TurHistQuadRetrieval`; 5 spans de referencia superan el presupuesto de 32 tokens de generación.
- La tarea de noticias usó 5 demostraciones y 400 ítems de test y validación de `trmteb/news-cat`; 17 ítems empatados; repartiendo el crédito entre máximos empatados la precisión es 92,02%.
- El autor advierte de que estos prompts y muestras difieren de la evaluación del editor y que el solapamiento con entrenamiento es desconocido.

## Requisitos de hardware

- VRAM/memoria: 5,38 GB de pesos en disco (4,76 bits por parámetro original); pico de asignación MLX de 5,99 GB medido por el autor.
- Hardware de referencia: Apple M3 Max con 128 GB de memoria unificada.
- No está pensado para GPU NVIDIA: el formato es MLX (Apple Silicon). No se dispone de datos de ejecución en CUDA.
- Opciones de despliegue: `mlx-lm` 0.31.1 (carga con `load(".")` y generación con `generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento medido: con un prompt de 402 tokens y 256 tokens voraces, velocidad mediana de decodificación de 9,3 tokens/s (rango 9,0–52,4) y procesamiento de prompt mediano de 588,5 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit | 9B (según nombre; recuento no verificado) | No disponible | bilge-community-1.0 | MLX safetensors, 4 bits + cabeza 8 bits | Conversión comunitaria; 5,38 GB; perplejidad 21,42 en turco |
| BILGEM-AI/Bilge-9B-base (bf16) | 9B (según nombre) | No disponible | bilge-community-1.0 | PyTorch/safetensors bf16 | Modelo fuente oficial de TÜBİTAK BİLGEM; perplejidad 20,79 en la misma evaluación |
| Bilge-9B-base en MLX uniforme 4 bits | 9B (según nombre) | No disponible | bilge-community-1.0 | MLX safetensors, 4 bits | 5,08 GB; perplejidad 27,448; peor que la variante con cabeza en 8 bits |

No se dispone de comparativas con otros modelos turcos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: no ha sido aprobada, probada, certificada ni avalada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Es un modelo base sin plantilla de chat: no está diseñado para diálogo instruccional sin ajuste previo.
- Riesgo de alucinación propio de un modelo base de continuación de texto; no se han publicado evaluaciones de factualidad.
- La cuantización introduce degradación medible: perplejidad +3,04% frente a bf16 y caída de QA F1 de 2,04 puntos; el autor señala que la coincidencia de token no establece corrección.
- Los benchmarks publicados son exploratorios, usan prompts y muestras distintos de los del editor original, y el solapamiento con datos de entrenamiento es desconocido.
- Cobertura lingüística limitada a turco e inglés; no se documentan otros idiomas.
- La licencia bilge-community-1.0 ("other") puede imponer restricciones de uso comercial; debe revisarse el fichero LICENSE antes de usar en producción.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni soporte documentado para CUDA.
- El contexto efectivo no está documentado; la evaluación se realizó con entradas truncadas a 512 tokens.
- La configuración de generación del modelo fuente recomienda temperatura 0,6, top-p 0,9 y penalización de repetición 1,1, pero en mlx-lm la penalización de repetición requiere un logits processor separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark completo MLX de Bilge-9B: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
- Resultado de búsqueda web sin relación con el modelo (no relevante): https://www.cliffordchance.com/content/dam/cliffordchance/briefings/2022/01/arbitration-for-cryptoasset-and-smart-contract-disputes.pdf
