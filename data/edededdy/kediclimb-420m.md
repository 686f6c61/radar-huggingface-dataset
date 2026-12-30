# edededdy/KediClimb-420M

## Resumen

KediClimb-420M es un modelo de lenguaje causal de arquitectura Llama, con 413.587.200 parámetros (0,414B), desarrollado por el usuario edededdy y publicado bajo licencia Apache 2.0. Se trata de un modelo en fase de preentrenamiento, entrenado desde cero sobre el dataset OptimalScale/ClimbMix en un único equipo local con una APU AMD Ryzen AI 9 HX 370 (GPU integrada Radeon 890M, arquitectura gfx1150) mediante PyTorch con ROCm.

El modelo no es un asistente conversacional afinado: es un checkpoint de preentrenamiento en curso, con solo 54 pasos de optimizador y 663.552 tokens procesados (0,66M), lo que equivale a una fracción mínima de un entrenamiento completo. Su interés es principalmente técnico y experimental: demuestra un flujo de preentrenamiento de un LLM de ~0,4B en hardware de consumo AMD usando ROCm, con una arquitectura y tokenizador propios (tokenizador KediClimb-32K con dígitos, operadores y etiquetas think/chat personalizados).

La relevancia actual radica en su carácter reproducible y de bajo coste: sirve como referencia para quienes quieren experimentar con preentrenamiento local, estudiar configuraciones de Llama a escala pequeña (hidden size 1280, 21 capas, GQA 10/2) o validar pipelines de entrenamiento en ROCm. No obstante, su calidad de generación es todavía muy limitada y no está destinado a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con RoPE y GQA) |
| Parametros totales | 413.587.200 (0,414B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: hidden size 1280, 21 capas, 10 cabezas de atención y 2 cabezas KV (GQA), intermediate size 3584 con SwiGLU, vocabulario de 32768 tokens con tokenizador KediClimb-32K personalizado, RoPE estándar con theta=10000.0 (preparado para YaRN), precisión bfloat16. Tamaño del repositorio: 0,8 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM estándar: transformer decoder-only con normalización RMSNorm, activación SwiGLU en el bloque feed-forward, atención con RoPE y atención de consultas agrupadas (GQA) con 10 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de memoria en la caché KV. La ventana de contexto es de 1024 tokens y el vocabulario de 32768 tokens proviene de un tokenizador propio denominado KediClimb-32K, que incluye tokens especiales para dígitos, operadores y etiquetas think/chat.

El entrenamiento se realiza sobre el dataset OptimalScale/ClimbMix, un corpus de preentrenamiento a gran escala, pero el estado publicado corresponde a un progreso muy temprano: 54 pasos de optimizador (864 micro-pasos de batch único), 663.552 tokens vistos (0,66M) y una pérdida EMA de 7,6384 frente a una última pérdida de 7,0449. El throughput medido es de 805,5 tokens por segundo en una APU AMD Ryzen AI 9 HX 370 con Radeon 890M (gfx1150) usando ROCm PyTorch. No se documenta el uso de RLHF, DPO ni técnicas de alineación; es un checkpoint puramente de preentrenamiento. El repositorio se actualiza periódicamente y al interrumpir el entrenamiento de forma ordenada, usando `super_squash_history` de Hugging Face para compactar el historial.

## Capacidades

- Generación de texto autoregresiva básica en inglés, limitada por el estado temprano del preentrenamiento.
- Tokenizador personalizado con soporte para dígitos, operadores y etiquetas think/chat, orientado a futuros usos de razonamiento y conversación.
- Arquitectura preparada para contexto de 1024 tokens con RoPE configurable (theta=10000.0) y lista para YaRN en caso de extenderse la ventana.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- Sin capacidades de visión, audio ni modalidades adicionales.
- El modo think está previsto a nivel de tokenizador, pero no hay evidencia de que el modelo haya aprendido a usarlo con 0,66M tokens vistos.

## Casos de uso

- Investigación sobre preentrenamiento local en hardware AMD: el modelo y su configuración sirven como referencia reproducible para validar pipelines de entrenamiento con ROCm PyTorch en APUs de consumo, midiendo throughput (805,5 tokens/s) y comportamiento de la pérdida.
- Estudio de arquitecturas Llama a escala pequeña: permite analizar el efecto de configuraciones concretas (hidden 1280, 21 capas, GQA 10/2, SwiGLU 3584) en modelos de ~0,4B sin necesidad de infraestructura de datacenter.
- Desarrollo de tokenizadores personalizados: el tokenizador KediClimb-32K con tokens de dígitos, operadores y etiquetas think/chat es útil como base para experimentos de tokenización orientados a matemáticas y razonamiento.
- Punto de partida para fine-tuning experimental: al ser un checkpoint Apache 2.0 con pesos safetensors y arquitectura estándar Llama, puede cargarse con transformers y usarse como inicialización para ajustes posteriores una vez completado el preentrenamiento.
- Benchmarking de eficiencia energética y de memoria en GPUs integradas: el modelo permite medir consumo, VRAM y latencia en Radeon 890M y comparar con otras plataformas (CUDA, CPU) en tareas de inferencia y entrenamiento.
- Docencia y formación técnica: sirve para explicar el ciclo completo de preentrenamiento de un LLM (dataset, tokenizador, optimizador, EMA loss, checkpoints) con un ejemplo real y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento publicados son de entrenamiento: pérdida EMA de 7,6384, última pérdida de 7,0449, throughput de 805,5 tokens/s y 663.552 tokens procesados en 54 pasos de optimizador.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,83 GB solo para pesos (413,6M parámetros × 2 bytes), más la caché KV y activaciones; en la práctica, menos de 2 GB en bfloat16 y alrededor de 0,3-0,5 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. El autor lo entrenó en una Radeon 890M integrada (gfx1150) con ROCm.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (código de ejemplo en la model card con AutoModelForCausalLM y AutoTokenizer en bfloat16); al ser arquitectura Llama estándar, es compatible con llama.cpp, Ollama y vLLM una vez convertido a los formatos correspondientes (no se documenta conversión a GGUF en el repositorio).
- Latencia y throughput estimados: 805,5 tokens/s medidos durante el entrenamiento en Radeon 890M; no se han publicado cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| KediClimb-420M | 413,6M | 1024 | Apache 2.0 | Preentrenamiento temprano (0,66M tokens) | Hugging Face |
| SmolLM2-360M | ~360M | 8192 | Apache 2.0 | Entrenado y afinado | Hugging Face |
| Qwen2.5-0.5B | ~0,5B | 32768 | Apache 2.0 | Entrenado y afinado | Hugging Face |
| Llama-3.2-1B | ~1,2B | 131072 | Llama 3.2 Community License | Entrenado y afinado | Hugging Face |

La comparación debe interpretarse con cautela: KediClimb-420M es un checkpoint de preentrenamiento con 0,66M tokens vistos, mientras que los modelos de referencia están completamente entrenados y afinados para instrucciones. En parámetros y contexto, KediClimb-420M es el más pequeño y con la ventana más corta; su ventaja es la licencia Apache 2.0 y la reproducibilidad del entrenamiento local en ROCm. No se dispone de benchmarks comparativos publicados para KediClimb-420M.

## Limitaciones y advertencias

- Estado de entrenamiento muy temprano: 54 pasos de optimizador y 663.552 tokens vistos; la pérdida (7,04-7,64) indica que el modelo aún no genera texto coherente.
- No es un modelo afinado para instrucciones ni conversación; no debe usarse en producción ni como asistente.
- Riesgo elevado de alucinación y de texto incoherente por la falta de entrenamiento.
- Contexto limitado a 1024 tokens, insuficiente para la mayoría de aplicaciones prácticas.
- Solo inglés; sin soporte multilingüe documentado.
- Sesgos desconocidos: al estar entrenado con una fracción mínima de ClimbMix, no hay evaluación de sesgos ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el estado del modelo lo hace inadecuado para ello en la práctica.
- El repositorio se actualiza periódicamente, por lo que los pesos pueden cambiar sin aviso; conviene fijar una revisión concreta.
- No se documentan cuantizaciones publicadas ni conversiones a GGUF; habría que generarlas.
- El tokenizador personalizado puede presentar diferencias de comportamiento frente a tokenizadores estándar y requerir validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edededdy/KediClimb-420M
- Dataset de entrenamiento: https://huggingface.co/datasets/OptimalScale/ClimbMix
