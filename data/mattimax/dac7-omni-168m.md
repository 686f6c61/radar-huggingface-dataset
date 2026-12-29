# Mattimax/DAC7-Omni-168M

## Resumen
DAC7-Omni-168M es un modelo multimodal de tamano compacto desarrollado por el usuario Mattimax, disenado como una prueba de concepto reproducible de un transformer con pesos compartidos por ciclos (looped transformer) entrenado desde cero sobre aproximadamente 1.000 millones de tokens reales, con una mezcla del 60 % en italiano, 20 % en ingles y 20 % en Python.

El modelo resuelve el problema del coste computacional y de memoria de los transformers convencionales mediante una arquitectura que reutiliza un bloque central de 4 capas aplicado en 2 ciclos, mas 4 capas de entrada (stem) y 4 de salida (tail), lo que da 16 capas efectivas con solo 168,1 millones de parametros en el modulo de lenguaje (268,8 millones en la variante Omni completa con proyecciones de vision y audio).

Su relevancia actual reside en combinar tres cosas poco frecuentes en un modelo de este tamano: entrenamiento desde cero (no es un fine-tuning), soporte multimodal con encoders congelados de CLIP y Whisper, y una ventana de contexto de 32.768 tokens gracias a escalado RoPE con YaRN. Se publica bajo licencia Apache 2.0 tanto en formato `transformers` como en pesos originales sin cuantizar y en una variante GGUF complementaria.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (4 stem + 4 core x 2 loops + 4 tail = 16 capas efectivas), expuesto como LlamaForCausalLM de 16 capas; GQA (16 cabezas de atencion, 4 cabezas KV); SwiGLU con dim=1024 y ffn_dim=2816; RMSNorm (eps=1e-6) |
| Parametros totales | 168,1 M en el modulo de lenguaje; 268,8 M en el modelo Omni completo; 213.156.864 segun los metadatos del Hub para el repo completo |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (escalado RoPE YaRN, rope_scale=16.0, original_max_pos=2048) |
| Tipos de cuantizacion | BF16 (pesos originales sin cuantizar), INT8 dinamico (pesos del LM), F16 y Q8_0 en el repositorio GGUF complementario |
| Idiomas soportados | Italiano e ingles (principalmente italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float16, ~426 MB) para `transformers`; `dac7_omni_bf16.pt` y `dac7_int8.pt` (PyTorch); GGUF (BF16, F16, Q8_0) en repo separado |

## Arquitectura y entrenamiento
La arquitectura es un transformer con pesos compartidos por ciclos: un bloque core de 4 capas se aplica dos veces, flanqueado por un stem de 4 capas y un tail de 4 capas, lo que suma 16 capas efectivas con un coste de parametros equivalentes a menos capas. El modulo de atencion usa GQA con 16 cabezas de consulta y 4 cabezas de clave-valor, y la capa feed-forward emplea activacion SwiGLU con dimension oculta 1024 y dimension de FFN 2816. El tokenizador es propio, `MINC-BPE-32k`, con un vocabulario de 32.000 entradas y 41 tokens especiales.

El entrenamiento parte de cero (from-scratch) sobre aproximadamente 1.000 millones de tokens reales con composicion declarada de 60 % italiano, 20 % ingles y 20 % Python, seguido de varias fases de ajuste supervisado (SFT) cuya iteracion se etiqueta como `sft_v3` y `sft_v4`. No se menciona en la informacion disponible el uso de RLHF ni de DPO. La parte multimodal anade encoders congelados de `openai/clip-vit-base-patch32` para imagen y video y el encoder de `openai/whisper-tiny` para audio, junto con proyecciones entrenables (`vision_proj`, `audio_conv`, `audio_proj`, `video_temporal_emb`). La model card menciona informes propios de benchmarks (`ab_benchmark.json`, `benchmark_report.json`) declarados sin fuga de datos.

## Capacidades
- Generacion de texto autoregresiva en italiano e ingles con el tokenizador propio MINC-BPE-32k.
- Razonamiento conversacional multi-turno en italiano, con funcionamiento sin rechazos en las pruebas declaradas.
- Tool calling / function calling: en la version v4 se obtienen 3/3 respuestas JSON validas sobre 3 herramientas no vistas (`convert_currency`, `set_alarm` y `send_email`), con argumentos exactos en dos de ellas y una clave duplicada menor en la tercera.
- Generacion de codigo Python, aunque con resultados muy limitados (0/5 pruebas unitarias pasadas en la v4 frente a 1/5 en la v3).
- Capacidades multimodales de entrada (imagen, video y audio) mediante los encoders congelados de CLIP y Whisper, con proyecciones entrenables; el rendimiento real en vision zero-shot es muy bajo (respuestas fuera de tema en imagenes no vistas).
- Ventana de contexto larga de 32.768 tokens para prompts extensos o conversaciones largas con YaRN.

## Casos de uso
- Prototipos de asistente conversacional en italiano: el modelo gestiona conversaciones multi-turno con una ventana de 32.768 tokens y responde de forma fluida en italiano, lo que permite construir un chatbot de demostracion y evaluar el coste real de servir un modelo de 168 M.
- Investigacion sobre transformers con ciclos (looped): el repositorio proporciona `modeling_dac7.py` y los pesos originales sin cuantizar, de modo que un equipo puede reproducir experimentos sobre comparticion de pesos entre capas y ahorro de parametros comparando con un Llama equivalente desplegado en 16 capas.
- Evaluacion de pipelines de tool calling en entornos de bajo recurso: con solo 168 M de parametros y cuantizacion Q8_0, el modelo cabe en CPU y GPU de gama baja y puede usarse como banco de pruebas para validar esquemas de funciones y parsers JSON antes de migrar a modelos mayores.
- Aprendizaje de infraestructura de despliegue: al publicarse en safetensors (compatible con `transformers` y TGI), TGI y GGUF, sirve para montar una pila completa de inferencia local (llama.cpp, Ollama, TGI) en portatiles o equipos de laboratorio sin GPU de datacenter.
- Pruebas de cuantizacion y comparativas de memoria: el repositorio incluye BF16, F16, INT8 y Q8_0, lo que permite medir impacto de cuantizacion en perplejidad y latencia sobre un modelo de tamano reducido con informes de benchmark ya incluidos (`ab_benchmark.json`, `benchmark_report.json`).
- Experiencias academicas de entrenamiento desde cero en un idioma distinto del ingles: la composicion declarada (60 % italiano) sirve como caso de estudio sobre curvas de aprendizaje en italo-english desde 1.000 millones de tokens y sobre la reutilizacion de encoders congelados de CLIP y Whisper para multimodalidad barata.

## Benchmarks y rendimiento
Los unicos datos disponibles en la informacion proporcionada son los declarados por el autor en la model card, etiquetados como sin fuga de datos (zero data leakage):

| Capacidad | v3 (`sft_v3_final`) | v4 (`sft_v4_final`, esta version) |
|---|---|---|
| Tool calling (3 herramientas no vistas) | 3/3 JSON_OK, 100 % de argumentos exactos | 3/3 JSON_OK (`convert_currency` y `set_alarm` exactos; clave duplicada menor en `send_email`) |
| Python (5 pruebas unitarias no vistas) | 1/5 TEST=True (`fattoriale`) | 0/5 TEST=True (sobreajuste leve tras pasos extra de SFT) |
| Conversacion multi-turno en italiano | Cero rechazos; alucinaciones factuales | Cero rechazos; italiano fluido, repeticiones ocasionales |
| Vision zero-shot | Fuera de tema en imagenes no vistas | Fuera de tema en imagenes no vistas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo en float16 ocupa aproximadamente 426 MB en disco para el backbone de 168 M desplegado como 16 capas; con la variante Omni de 268,8 M en BF16 se situa en el rango de 500 a 550 MB de pesos, de modo que la inferencia cabe holgadamente en 8 GB de VRAM con cuantizacion Q8_0 o INT8 y con margen amplio incluso en F16.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 lo ejecutan sin problemas. En datacenter, A100 y H100 lo ejecutan sobradamente, aunque estan desproporcionados para este tamano.
- Si cabe en consumer GPU: si, cabe en GPU de consumo y en CPU, especialmente en la variante GGUF Q8_0/F16 del repositorio `Mattimax/DAC7-168M-GGUF`.
- Opciones de despliegue: `transformers` (los pesos safetensors se cargan con `AutoModelForCausalLM` y `AutoTokenizer`), vLLM y TGI (el repo incluye tags `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama via los GGUF del repo complementario, y el script propio `infer_dac7.py` con modo consola y modo `--chat` para los pesos `.pt` originales.
- Latencia y throughput estimados: no se han publicado medidas de latencia ni de throughput en la informacion disponible; con 168 M de parametros y contexto de 32.768 tokens, el rendimiento vendra dominado por la longitud de contexto y por la longitud de generacion solicitada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| DAC7-Omni-168M | 168,1 M LM / 268,8 M Omni | 32.768 tokens | Italiano, ingles | Apache 2.0 | Tool calling 3/3 JSON; Python 0/5 en v4 | Hugging Face (safetensors, PyTorch, GGUF) |
| Llama 3.2 1B (referencia de la misma familia tecnica citada en la model card) | ~1.240 M | 128K tokens | Multilingue | Llama 3.2 Community License | No disponible en la informacion proporcionada | Hugging Face |
| TinyLlama 1.1B (alternativa comun en el mismo rango) | ~1.100 M | 2.048 tokens | Ingles principalmente | Apache 2.0 | No disponible en la informacion proporcionada | Hugging Face |

La comparativa se ofrece con caracter orientativo: no se han aportado cifras de benchmarks de los modelos alternativos en la informacion disponible, y DAC7 combina rasgos atipicos (looped transformer, multimodalidad con encoders congelados, contexto de 32.768 tokens) que no se encuentran replicados en modelos de su tamano.

## Limitaciones y advertencias
- Riesgo alto de alucinacion: la propia model card reconoce alucinaciones factuales en conversacion multi-turno en italiano.
- Rendimiento muy limitado en tareas de codigo: 0/5 pruebas unitarias en Python pasadas en la version v4, con sobreajuste leve atribuido a pasos extra de SFT.
- Vision y audio practicamente no funcionales en zero-shot: las respuestas son fuera de tema en imagenes no vistas, a pesar de las proyecciones multimodales entrenables.
- Repeticiones ocasionales en la generacion en italiano con la version actual.
- Cobertura idiomática restringida a italiano e ingles, con sesgo claro hacia el italiano por la composicion del dataset (60 %).
- `MINC-BPE-32k` es un tokenizador propio, lo que implica que herramientas y plantillas pensadas para tokenizadores estandar (Llama, GPT) pueden requerir ajustes.
- Tamanos de contexto de 32.768 tokens en un modelo de 168 M: aunque el mecanismo YaRN esta configurado (rope_scale=16.0, original_max_pos=2048), no hay evaluaciones publicadas de degradacion a longitudes extremas; conviene validar la calidad del contexto largo antes de usarlo en produccion.
- Licencia Apache 2.0 favorable al uso comercial, pero el modelo no acompana garantias de calidad; para produccion real conviene evaluar contra modelos de referencia de mayor tamano.
- Los encoders multimodales son modelos congelados de terceros (`openai/clip-vit-base-patch32` y `openai/whisper-tiny`), cuyas licencias y condiciones de uso deben revisarse por separado de la licencia del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo 2026-12-29: no existe validacion independiente de los resultados declarados por el autor.

## Enlaces
- Repositorio principal en Hugging Face: https://huggingface.co/Mattimax/DAC7-Omni-168M
- Repositorio GGUF complementario: https://huggingface.co/Mattimax/DAC7-168M-GGUF
- Encoder de vision referenciado: https://huggingface.co/openai/clip-vit-base-patch32
- Encoder de audio referenciado: https://huggingface.co/openai/whisper-tiny
