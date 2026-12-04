# beamster/Qwen3.8-Flash-Next-Sushi-2bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-2bpw es un empaquetado cuantizado del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario beamster para el motor de inferencia nativo sushi, diseñado específicamente para Apple Silicon. El objetivo declarado del autor es que el modelo quepa en un Mac de 48 GB de memoria unificada, algo que ningún otro pack de la familia Sushi consigue. Se trata, por tanto, de una distribución de pesos optimizada para hardware de consumo de Apple, no de un modelo nuevo.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, y el pack incluye la torre de visión Qwen3-VL ViT, la cabeza MTP (multi-token prediction) y una tabla de embeddings n-gram que se lee desde el SSD y nunca se carga en memoria de GPU. La cuantización combina EXL3 a 2 bits por peso para los expertos enrutados con cuantización afín de 8 bits para la parte densa (atención, GDN, expertos compartidos, hiperconexiones, indexador, embedding y lm_head).

Su relevancia actual reside en que demuestra que un MoE multimodal de gran tamaño puede ejecutarse en un portátil o sobremesa de Apple con 48 GB, a costa de una degradación de calidad medida y acotada (KLD de 0,208 frente al checkpoint bf16). El pack solo funciona con sushi v1.0.4 o superior sobre macOS 26.2 o posterior y no carga en transformers, vLLM, mlx-lm ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capas GDN, hiperconexiones, indexador, torre de visión Qwen3-VL ViT y cabeza MTP |
| Parametros totales | 21.142.110.099 (~21,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (YaRN x4 sobre los 262.144 nativos, según config.json) |
| Tipos de cuantizacion | Expertos enrutados en EXL3 a 2 bits por peso; parte densa en afín de 8 bits; tabla n-gram en afín de 4 bits con grupo de tamaño 32 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0, license: other), con condiciones para servicios comerciales a gran escala |
| Formato de pesos | safetensors (repo de 69,7 GB; ~65 GiB en disco: 35,0 GiB de pesos + 29,8 GiB de tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, más una capa MTP adicional. La parte densa incluye mecanismos de atención, capas GDN, expertos compartidos, hiperconexiones, un indexador y los módulos de embedding y lm_head. El pack incorpora además la torre de visión Qwen3-VL ViT, lo que habilita entrada de imagen y vídeo, y una cabeza MTP que permite decodificación multi-token. La ventana de contexto nativa es de 262.144 tokens, extendida a 1.048.576 mediante YaRN x4 configurado en el config.json.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO; esos datos corresponden a la model card de Qwen/Qwen3.8-Flash-Next, que no se incluye en la información proporcionada. La innovación técnica de este pack es la estrategia de cuantización mixta: EXL3 a 2 bits para los expertos enrutados (el grueso de los parámetros) y afín de 8 bits para la parte densa, más una tabla n-gram de 4 bits almacenada en disco y leída bajo demanda desde el SSD, lo que reduce la huella en memoria de GPU sin sacrificar el acceso a la tabla. El pack incluye la cabeza MTP y está pensado para aprovechar decodificación especulativa en el motor sushi.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento extendido (la evaluación del autor usa 12k tokens de razonamiento y 16k de salida).
- Comprensión de imagen y vídeo gracias a la torre de visión Qwen3-VL ViT incluida en el pack.
- Generación de código y resolución de problemas matemáticos, evidenciado por la evaluación en MMLU-Pro, OlympiadBench y LiveBench.
- Capacidades multimodales de entrada image-text-to-text, con pipeline declarado image-text-to-text.
- Cabeza MTP para decodificación multi-token y aceleración de la generación.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque la evaluación con LLMProbe Hard 50 sugiere capacidad de razonamiento complejo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en un Mac de 48 GB: el pack es el único de la familia Sushi que cabe en esa configuración, por lo que permite ejecutar un MoE multimodal de 21,1 mil millones de parámetros en un equipo de sobremesa o portátil de Apple sin conexión a la nube.
- Análisis de documentos largos: con hasta 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada, útil para resumen y extracción de información.
- Comprensión de imágenes y vídeo: la torre de visión incluida permite describir capturas, extraer texto de imágenes o analizar fotogramas de vídeo en flujos de trabajo locales de accesibilidad o catalogación.
- Razonamiento técnico y matemático: la evaluación en OlympiadBench y MMLU-Pro indica que puede emplearse para resolver problemas de nivel avanzado en entornos educativos o de investigación, con la ventaja de ejecutarse íntegramente en local.
- Prototipado de agentes con contexto largo: la ventana de un millón de tokens y la cabeza MTP facilitan iteraciones rápidas en el desarrollo de agentes que mantienen historiales extensos, siempre que se validen las capacidades de tool calling del modelo base.
- Evaluación de cuantizaciones: investigadores que comparan estrategias de compresión pueden usar este pack como referencia de 2 bits frente a Sushi-2.6bpw, Sushi-3bpw y Sushi-4bpw, con métricas KLD y acuerdo top-1 publicadas.
- Desarrollo de aplicaciones de privacidad estricta: al ejecutarse en hardware local Apple Silicon sin dependencia de servicios externos, es apto para datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (KLD frente al checkpoint bf16, 16 prompts x 512 tokens, 7186 posiciones, KV cache kv8) y una evaluación de razonamiento con LLMProbe Hard 50.

| Pack | Pesos en memoria de GPU (GiB) | KLD | Acuerdo top-1 |
|---|---|---|---|
| Sushi-4bpw | 63,68 | 0,0592 | 92,89 % |
| oMLX oQ5e | 83,97 | 0,0625 | 92,40 % |
| mlx-serve mixed-4-8bit | 70,13 | 0,0818 | 91,39 % |
| Sushi-3bpw | 49,33 | 0,1036 | 90,31 % |
| Sushi-2.6bpw | 43,95 | 0,1355 | 89,08 % |
| oMLX oQ4e | 69,21 | 0,1370 | 88,87 % |
| mlx-serve iQ-MLX 3.3bpw | 50,60 | 0,1987 | 86,28 % |
| Vontra 4-bit g32 (TensorFold) | 75,60 | 0,2074 | 85,01 % |
| **Sushi-2bpw** | **34,97** | **0,2080** | **85,94 %** |

Evaluación de razonamiento: LLMProbe Hard 50 (MMLU-Pro, OlympiadBench, LiveBench, NIST Juliet) con llmprobe 0.6.12, esfuerzo xhigh, 12k tokens de razonamiento y 16k de salida, KV y MTP a 8 bits: 42 correctas, 7 incorrectas, 1 parcial (límite de tokens), 84,0 %.

Efecto de la tabla n-gram según el pack:

| Tabla | Tamaño en disco | Incluida en | KLD con Sushi-2.6bpw | KLD con Sushi-3bpw | KLD con Sushi-4bpw |
|---|---|---|---|---|---|
| 4 bits, grupo 32 | 29,8 GiB | Sushi-2bpw, Sushi-2.6bpw, Sushi-3bpw | 0,1355 | 0,1036 | 0,0654 |
| bf16 | 95,4 GiB | Sushi-4bpw | 0,1303 | 0,1006 | 0,0592 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 34,97 GiB de pesos en memoria de GPU, más el coste del KV cache (kv8 en la evaluación) y de la cabeza MTP. El objetivo declarado es un Mac con 48 GB de memoria unificada.
- Almacenamiento: ~65 GiB en disco (35,0 GiB de pesos + 29,8 GiB de tabla n-gram de 4 bits). La tabla se lee desde el SSD y no se carga en GPU.
- GPU recomendadas: exclusivamente Apple Silicon con macOS 26.2 o posterior. No es compatible con A100, H100 ni RTX 4090, ya que no carga en transformers, vLLM, mlx-lm ni exllamav3.
- Cabe en consumer GPU de Apple: sí, en Macs de 48 GB; el autor recomienda Sushi-2.6bpw si el equipo dispone de 64 GB, ya que cuesta 9 GiB más a cambio de un KLD un 35 % menor.
- Opciones de despliegue: únicamente el motor sushi v1.0.4 o superior (fork de mlx-serve de ddalcu). No es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD (cuantizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushi-2bpw (este pack) | 21,1 mil millones | 1.048.576 | 0,2080 | Qwen Community 1.0 | Solo sushi, Apple Silicon |
| Sushi-2.6bpw | Mismo modelo base | 1.048.576 | 0,1355 | Qwen Community 1.0 | Solo sushi, Apple Silicon |
| Sushi-3bpw | Mismo modelo base | 1.048.576 | 0,1036 | Qwen Community 1.0 | Solo sushi, Apple Silicon |
| mlx-serve iQ-MLX 3.3bpw | Mismo modelo base | 1.048.576 | 0,1987 | Qwen Community 1.0 | mlx-serve (Apple Silicon) |

La comparativa se limita a otros packs del mismo modelo base, ya que la información proporcionada no incluye alternativas de otros fabricantes. Frente a mlx-serve iQ-MLX 3.3bpw, este pack logra un KLD un 4,7 % peor con 15,6 GiB menos de memoria de GPU. Frente a Sushi-2.6bpw, sacrifica un 35 % de KLD adicional a cambio de 9 GiB menos, lo que determina la elección según la memoria disponible del equipo.

## Limitaciones y advertencias

- Degradación de calidad medible: KLD de 0,2080 y acuerdo top-1 del 85,94 % frente al checkpoint bf16, el peor de los packs Sushi comparados salvo por Vontra 4-bit g32 en acuerdo top-1.
- Compatibilidad muy restringida: solo funciona con sushi v1.0.4 o superior en Apple Silicon con macOS 26.2 o posterior; no carga en transformers, vLLM, mlx-lm ni exllamav3, lo que limita su uso a ese ecosistema.
- Requiere ~65 GiB de disco y lectura continua de la tabla n-gram desde el SSD, lo que puede afectar la latencia en almacenamiento lento.
- Licencia Qwen Community 1.0 con condiciones específicas para servicios comerciales a gran escala; es necesario revisar el archivo LICENSE antes de un despliegue comercial.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe sin validación previa.
- Riesgo de alucinación inherente a los modelos de lenguaje, potencialmente amplificado por la cuantización agresiva a 2 bits en los expertos.
- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse sobre el modelo base.
- La evaluación LLMProbe Hard 50 es una muestra pequeña (50 preguntas) y no sustituye a una batería de benchmarks estándar.
- No se dispone de datos sobre tool calling ni capacidades de agente, por lo que no deben asumirse en producción sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor sushi (repositorio): https://github.com/beamivalice/sushi
- Documentación de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- mlx-serve (proyecto del que sushi es fork): https://github.com/ddalcu/mlx-serve
- Pack mlx-serve mixed-4-8bit: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-mixed-4-8bit
- Pack mlx-serve iQ-MLX 3.3bpw: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-3.3bpw
