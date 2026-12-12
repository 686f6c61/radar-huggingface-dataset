# myalla/myT-LLM-162M-Stories

## Resumen

myT-LLM-162M-Stories es un modelo de lenguaje decoder-only de 162 millones de parámetros entrenado desde cero por Mahanth Yalla (M.Tech en IA, IISc Bengaluru) bajo el identificador de autor myalla. Forma parte de la familia myT-LLM, un proyecto de investigación que documenta el diseño, las ablaciones y el preentrenamiento de modelos fundacionales desde cero, y esta variante concreta está orientada a la generación de historias y texto narrativo en inglés.

Arquitectura transformer decoder-only de 12 capas con dimensión oculta de 768, atención con GQA (12 cabezas de consulta y 6 de clave/valor) más RoPE, FFN con SwiGLU fusionado de dimensión 2304 y una ventana de contexto de 1024 tokens. El vocabulario es de 100.352 tokens con un tokenizador BPE propio (`cl100k_maha`) y los pesos se distribuyen en bfloat16.

El modelo se entrenó con 4.200 millones de tokens, una cifra modesta pero coherente con su tamaño, y su interés actual reside en ser un ejemplo reproducible y ligero de preentrenamiento desde cero, útil para experimentación educativa y para estudiar el comportamiento de modelos pequeños en tareas narrativas. La licencia MIT y el formato de pesos en PyTorch plano (no safetensors ni GGUF) condicionan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, d=768, GQA + RoPE, SwiGLU fusionado) |
| Parametros totales | 162,0 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.pt` y `model_config.pt` (checkpoints PyTorch planos, no safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con dimensión oculta de 768 y FFN de 2304 con SwiGLU fusionado. La atención usa 12 cabezas de consulta y 6 de clave/valor (GQA), con codificación posicional rotatoria (RoPE). El vocabulario de 100.352 tokens corresponde a un tokenizador BPE propio denominado `cl100k_maha`. El entrenamiento se realizó en bfloat16 sobre 4.200 millones de tokens; no se detalla en la información disponible la composición exacta del dataset, más allá de la orientación a historias y texto narrativo que sugiere el nombre.

No se documentan en la información proporcionada fases de RLHF, DPO ni ajuste por instrucciones, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El proyecto incluye un informe técnico con ablaciones de diseño que puede consultarse en el repositorio de GitHub del autor.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación configurable (temperatura, top-k, top-p y penalización por repetición).
- Generación de narrativa e historias, que es el dominio declarado del modelo.
- Continuación de texto a partir de un prompt corto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de relatos cortos y ficción: el modelo puede continuar prompts narrativos con muestreo controlado (temp 0.72, top-k 50, top-p 0.92, repetition_penalty 1.18 según el quickstart), adecuado para prototipos de escritura asistida.
- Experimentación educativa en preentrenamiento: sirve como base reproducible para estudiar el efecto de la escala, la tokenización y las ablaciones de arquitectura en modelos pequeños, dado que el autor publica informe técnico y código.
- Generación de texto sintético para pruebas: útil para poblar fixtures y datasets de prueba en pipelines de NLP con texto narrativo en inglés.
- Investigación sobre tokenizadores: al usar un BPE propio (`cl100k_maha`) de 100.352 tokens, permite comparar el impacto del vocabulario frente a tokenizadores estándar en modelos de este tamaño.
- Fine-tuning ligero sobre dominios narrativos específicos: con 162 M de parámetros cabe en una sola GPU de consumo, lo que facilita ajustes sobre corpus propios de relatos.
- Demos y aplicaciones de bajo coste: su tamaño permite desplegarlo en entornos con recursos limitados para demostraciones de generación de texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para el modelo myT-LLM-162M-Stories en la información disponible. La model card incluye una tabla comparativa de la familia myT-LLM-390M (modelos de 392 M de parámetros), que no corresponde a este modelo de 162 M y por tanto no se reproduce aquí como si fueran resultados del modelo descrito.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,35-0,5 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta evaluación en una RTX 4060.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el quickstart oficial usa PyTorch puro con los módulos `architecture.py` y `tokenizer.py` incluidos en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni safetensors la integración con esos motores requeriría conversión manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tokens de entrenamiento | Contexto | Licencia | Formato de pesos |
|---|---:|---:|---:|---|---|
| myT-LLM-162M-Stories | 162 M | 4,2 B | 1024 | MIT | PyTorch plano |
| GPT-2 | 124 M | ~40 GB de texto | 1024 | MIT | PyTorch / safetensors |
| Cerebras-GPT-256M | 256 M | 5,1 B | 2048 | Apache 2.0 | safetensors |
| Pythia-410M | 405 M | 10,5 B | 2048 | Apache 2.0 | safetensors |

La comparación de rendimiento con estos modelos no está disponible para el modelo de 162 M; la model card solo ofrece métricas de la variante de 390 M de la misma familia, que no es directamente comparable por diferencia de tamaño.

## Limitaciones y advertencias

- Modelo de 162 M de parámetros entrenado con 4,2 B de tokens: su capacidad de razonamiento, conocimiento factual y coherencia a largo plazo es limitada en comparación con modelos de mayor escala.
- Riesgo elevado de alucinación y de deriva narrativa, especialmente en generaciones largas.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No se documentan fases de alineación (RLHF/DPO), por lo que puede producir contenido sesgado, tóxico o no deseado sin filtros adicionales.
- Los pesos se distribuyen como checkpoints PyTorch planos (`model.pt`), lo que requiere `torch.load` con `weights_only=False`; conviene auditar el origen antes de cargarlos en entornos de producción.
- La licencia MIT permite uso comercial, pero no hay garantías del autor sobre idoneidad para producción.
- No hay versiones cuantizadas ni formatos estándar de despliegue, lo que añade trabajo de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myalla/myT-LLM-162M-Stories
- Colección myT-LLM: https://huggingface.co/collections/myalla/myt-llm-6b1cd9826175265f252ca3e7
- Repositorio GitHub: https://github.com/Mahanth-Maha/myt-LLM
- Informe técnico (PDF): https://github.com/Mahanth-Maha/myt-LLM/blob/main/paper/myT_LLM_Technical_Report.pdf
- Sitio web del proyecto: https://mahanth-maha.github.io/myt-LLM/
- Página del autor: https://mahanthyalla.in
