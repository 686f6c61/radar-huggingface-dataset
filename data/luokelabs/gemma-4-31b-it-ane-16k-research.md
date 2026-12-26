# luokelabs/gemma-4-31B-it-ane-16k-research

## Resumen

Gemma 4 31B IT para Apple Neural Engine (16K de contexto) es una conversión experimental de luokelabs del modelo denso instruido Gemma 4 31B de Google, compilado para ejecutarse en la Apple Neural Engine mediante Core AI (macOS 27). La distribución está cuantizada a aproximadamente 3,8 bits por peso y ocupa 17,3 GB en el repositorio, lo que permite ejecutar un modelo de 31 000 millones de parámetros en un Mac de Apple silicon con 32 GB de memoria unificada.

El interés de la ficha radica en que demuestra una vía alternativa a la GPU para inferencia de modelos grandes en local: el runtime del repositorio empareja los paquetes `.aimodel` de la ANE con el drafter MTP de Google en la GPU para aplicar decodificación especulativa. En un Mac mini (M6, 32 GB) el modelo alcanza 26,1 tok/s en decodificación con MTP en prompts cortos y 20,1 tok/s a 15K de contexto, frente a 19,9 y 11,2 tok/s respectivamente con MLX 4-bit en GPU, con un consumo de 0,92 J por token generado frente a 2,24 J.

Se trata de una publicación de investigación de Luoke Labs, no de un modelo usado en sus productos, sin garantías de soporte ni actualizaciones. Los pesos están en formato Core AI `.aimodel` y no cargan en transformers, MLX ni llama.cpp; la ejecución requerirá el repositorio de GitHub y macOS 27. La licencia declarada es Apache-2.0, con sujeción adicional a los términos de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: google/gemma-4-31B-it-qat-q4_0-unquantized), compilado en 10 chunks multifunción de 6 capas para Apple Neural Engine |
| Parametros totales | 31 000 millones (31B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16 000 tokens (con entry points especificos para niveles de 4K, 8K y 16K) |
| Tipos de cuantizacion | Capas 0-35: LUT de 4 bits (tabla de 16 entradas por tensor, repetida cada 128 canales de salida, escala fp16 por canal). Capas 36-59: LUT vectorial de 3 bits (pares de pesos, codebook de 64 entradas) sobre pesos rotados con Hadamard por bloques. Media aproximada: ~3,8 bits por peso |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (sujeto tambien a los terminos de Gemma 4) |
| Formato de pesos | Paquetes Core AI `.aimodel` (chunks `L00-05` ... `L54-59`, `head.aimodel`), embeddings en `embed_f16.npy` y `final_norm.npy`; no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B parámetros derivado del Gemma 4 31B instruido de Google, cuantizado a 4 bits en la versión QAT original (`qat-q4_0-unquantized`) y recompilado por luokelabs en 60 capas repartidas en 10 chunks multifunción de 6 capas cada uno. Cada chunk expone entry points para 1, 8, 32 y 64 tokens, y para niveles de contexto de 4K, 8K y 16K; el `head.aimodel` contiene la normalización final y la cabeza de salida, mientras que las embeddings de tokens se consultan en CPU. La conversión usa la cadena Core AI (macOS 27) sobre ANEMLL Forge (MIT).

El proceso de cuantización combina GPTQ, destilación capa a capa y destilación del modelo completo frente a los logits en fp32, empleando WikiText-2 y texto de chat autogenerado. La decodificación especulativa se obtiene emparejando estos chunks con el drafter MTP de Google (`gemma-4-31B-it-qat-assistant-4bit-mlx`) ejecutado en la GPU mediante MLX. No se detalla en la información disponible si esta versión incorpora torres de visión o audio: según las limitaciones declaradas, no están incluidas.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés y chino.
- Razonamiento y conocimiento general heredados del modelo base Google Gemma 4 31B IT.
- Generación de código, evaluada en el piloto con HumanEval+ (90,6% en 160 ítems).
- Seguimiento de instrucciones, evaluado en el piloto con IFEval (82,8% en 160 ítems).
- Conocimiento en chino, evaluado en el piloto con CMMLU (67,2% en 160 ítems).
- Decodificación especulativa mediante el drafter MTP en GPU, con ganancias frente a MLX puro.
- Ejecución en modo greedy únicamente.
- No incluye soporte de visión ni de audio: las torres multimodales han sido excluidas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Prototipado de inferencia local en Apple silicon: permite probar un modelo de 31B en un Mac de 32 GB sin depender de la GPU exclusivamente, delegando la decodificación del transformer a la ANE y reservando la GPU para el drafter MTP.
- Investigación sobre decodificación especulativa heterogénea: sirve de banco de pruebas para medir cómo la decodificación en ANE frente a MLX en GPU afecta al throughput a 1K, 8K y 15K de contexto y al coste energético por token (0,92 J frente a 2,24 J).
- Asistentes conversacionales de larga duración en local: la ventana de 16K tokens permite mantener conversaciones multi-turno extensas sobre documentos de moderado tamaño en un equipo de escritorio sin conexión a la nube.
- Generación de código asistida en máquinas de desarrollador: el 90,6% en el piloto de HumanEval+ (160 ítems) indica una calidad utilizable para autocompletado y explicación de código, siempre que se acepte el modo greedy y el inglés o el chino como idiomas.
- Evaluación de pipelines de cuantización agresiva: los chunks con 4 bits LUT en las capas 0-35 y 3 bits vectorial con rotación Hadamard en las capas 36-59 documentan un método reutilizable para cuantizar modelos a ~3,8 bits sin degradación severa (KL de 0,220 frente a 0,172 del modelo GPU de 4,5 bits).
- Benchmarking energético de inferencia on-device: la medición de julios por token generado hace del modelo una referencia para comparar eficiencia entre ANE, GPU y CPU en un mismo Mac.
- Integración en flujos de chat de escritorio para macOS 27: los paquetes `.aimodel` con entry points por longitud de prompt y nivel de contexto permiten seleccionar la variante de chunk adecuada según la fase de prefill o decodificación.

## Benchmarks y rendimiento

Rendimiento medido en Mac mini (M6, 32 GB), decodificación greedy, comparado con el mismo modelo en GPU (MLX 4-bit QAT + MTP):

| Métrica | ANE (este modelo) | GPU (MLX) |
|---|---|---|
| Decodificación con MTP, prompts cortos | 26,1 tok/s | 19,9 tok/s |
| Decodificación con MTP, contexto 1K / 8K / 15K | 32,1 / 20,5 / 20,1 tok/s | 17,8 / 13,8 / 11,2 tok/s |
| Prefill, 500–1000 tokens | 220–235 tok/s | 236–244 tok/s |
| Prefill, 15K tokens | 69,6–75,1 s | 71,4 s |
| Energía por token generado (máquina completa) | 0,92 J | 2,24 J |
| KL frente a fp32 (ref64) / top-1 | 0,220 / 59 de 64 | 0,172 / 61 de 64 |

Piloto de calidad sobre 160 ítems (IFEval / HumanEval+ / CMMLU):

| Modelo | IFEval | HumanEval+ | CMMLU |
|---|---|---|---|
| Este modelo (ANE, ~3,8 bits) | 82,8% | 90,6% | 67,2% |
| Modelo GPU (4,5 bits) | 85,9% | 93,8% | 68,8% |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 32 GB de memoria unificada en Apple silicon; el autor indica que quedan 3–5 GB libres durante la ejecución. El repositorio ocupa 17,3 GB y la caché de compilación necesita 30 GB adicionales de disco.
- GPU recomendadas: Apple silicon de 32 GB (medido en un Mac mini M6); no hay datos publicados para otras configuraciones de memoria.
- Compatibilidad con GPU de consumo x86: no disponible; el formato `.aimodel` solo funciona en Apple silicon con macOS 27 y Core AI.
- Opciones de despliegue: exclusivamente el runtime de github.com/luokelabs/gemma4-31b-ane, con Python 3.13, macOS 27, Xcode command line tools y MLX para el drafter MTP en GPU. No es compatible con vLLM, llama.cpp, Ollama, TGI, MLX directo ni transformers.
- Latencia y throughput estimados: 26,1 tok/s con MTP en prompts cortos; 20,1 tok/s a 15K de contexto; prefill de 220–235 tok/s en 500–1000 tokens y 69,6–75,1 s para 15K; 0,92 J por token.
- Limitaciones de rendimiento: la decodificación cae aproximadamente a la mitad si otra aplicación satura la GPU; se observan estancamientos ocasionales de 300–900 ms en la ANE tras periodos de inactividad.
- Tiempo de arranque: la primera carga compila el modelo para la ANE durante varios minutos, una vez por compilación de macOS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| luokelabs/gemma-4-31B-it-ane-16k-research | 31B denso | 16K | ~3,8 bits, `.aimodel` para ANE | 26,1 tok/s (corto), 20,1 tok/s (15K), 0,92 J/token | Apache-2.0 + términos Gemma 4 | Hugging Face, runtime propio en GitHub |
| google/gemma-4-31B-it-qat-q4_0-unquantized | 31B denso | No disponible en esta información | QAT 4 bits, sin cuantizar | No disponible | Términos de Gemma 4 | Hugging Face (modelo base) |
| Gemma 4 31B IT ejecutado en GPU con MLX 4-bit QAT + MTP | 31B denso | No disponible en esta información | 4,5 bits, MLX | 19,9 tok/s (corto), 11,2 tok/s (15K), 2,24 J/token | Términos de Gemma 4 | No disponible como publicación independiente en esta información |

La comparación con modelos de otros fabricantes de tamaño similar (por ejemplo, alternativas de 30B denso) no está cubierta en la información proporcionada.

## Limitaciones y advertencias

- Publicación de investigación: Luoke Labs declara explícitamente que no es un modelo usado en sus productos y que no hay garantías de soporte ni de actualizaciones.
- Solo funciona en Macs con 32 GB de memoria unificada; con menos memoria no hay información sobre viabilidad.
- Deja únicamente 3–5 GB de memoria libre durante la ejecución, lo que puede afectar a otras aplicaciones concurrentes.
- Modalidad exclusivamente de texto: las torres de visión y audio del modelo base no están incluidas.
- Decodificación greedy únicamente; no se documenta muestreo.
- Rendimiento degradado cuando otra aplicación satura la GPU (la decodificación cae aproximadamente a la mitad) y estancamientos de 300–900 ms en la ANE tras inactividad.
- Las mediciones proceden de una única máquina (Mac mini M6, 32 GB); no hay validación en otros equipos.
- Requiere macOS 27 con Core AI y la primera carga requiere compilar el modelo, con varios minutos de espera y 30 GB de caché en disco.
- Los pesos no son portables: no cargan en transformers, MLX ni llama.cpp.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones de seguridad ni de sesgos en la información disponible.
- Idioma: solo inglés y chino; no hay datos sobre el rendimiento en castellano.
- Licencia Apache-2.0 con la obligación adicional de cumplir los términos de Gemma 4; conviene revisar ambos textos antes de un uso comercial.
- La cuantización a ~3,8 bits introduce una degradación medible frente al modelo GPU de 4,5 bits (KL de 0,220 frente a 0,172; 59 de 64 aciertos top-1 frente a 61 de 64).
- Los resultados del piloto se basan en 160 ítems, una muestra reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luokelabs/gemma-4-31B-it-ane-16k-research
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Repositorio de código: https://github.com/luokelabs/gemma4-31b-ane
- Resultados y caveats: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/results.md
- Receta de cuantización: https://github.com/luokelabs/gemma4-31b-ane/blob/main/docs/quantization.md
- Términos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- ANEMLL Forge: https://github.com/Anemll/anemll-forge
- Instalación de uv: https://docs.astral.sh/uv/
