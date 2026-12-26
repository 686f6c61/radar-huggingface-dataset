# Mateenkhan1122/alif-english-01-100m

## Resumen

MSSE-100M-English-1 es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) disperso, desarrollado desde cero por Abdul Mateen (usuario Mateenkhan1122) y publicado bajo el identificador Mateenkhan1122/alif-english-01-100m. Forma parte de la familia MSSE (Multi-scale Sparse Expert) y cuenta con 98.550.272 parámetros totales, de los cuales unos 61 millones se activan por token.

Es un modelo base preentrenado en inglés, sin etapas posteriores de ajuste de instrucciones ni alineamiento de seguridad. Emplea 12 capas y un tamaño oculto de 512, con atención de consultas agrupadas (GQA) y una combinación de atención local deslizante de 4096 tokens y capas globales. Su relevancia radica en ser una implementación pequeña y autocontenida de MoE disperso con expertos compartidos, útil como banco de pruebas académico y como punto de partida para experimentos de entrenamiento e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts disperso (12 capas, hidden 512, GQA 8Q/2KV, atención local 4096 + capas globales) |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | Entrenado hasta 2048 tokens; máximo configurado 8192 (no entrenado más allá de 2048) |
| Tipos de cuantizacion | FP16 safetensors publicado; sin versiones GGUF/AWQ/GPTQ oficiales |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La arquitectura consta de 12 capas con dimensión oculta 512. La atención usa 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention). Cada capa combina expertos: un experto compartido que siempre se ejecuta y 6 expertos enrutados, de los cuales se seleccionan los 2 mejores por token. Los bloques de expertos usan SwiGLU con tamaño intermedio 512. La routerización incorpora una pérdida auxiliar de equilibrado de carga con coeficiente 0,01. Además, se aplica RMSNorm con pre-norm, embeddings posicionales rotatorios (theta 500.000), pesos de embedding de entrada y salida compartidos y capas lineales sin sesgo. El vocabulario es de 48.000 tokens con un tokenizador propio (MSSE-Tokenizer).

El reparto de parámetros es: expertos 66.060.288, embedding de tokens (compartido) 24.576.000, atención 7.864.320, routers 36.864 y normalización 12.800. El entrenamiento emplea AdamW (betas 0,9/0,95), learning rate pico 6e-4, 200 pasos de warmup seguidos de decaimiento coseno hasta el 10 % del pico, weight decay 0,1, clipping de gradiente 1,0 y precisión mixta (bfloat16/float16). Se procesaron lotes de 131.072 tokens por paso durante unos 3.815 pasos, con un objetivo de 500 millones de tokens, usando la semilla 1234. Los datos provienen del dataset MSSE-Dataset-English y fueron empaquetados en secuencias de longitud fija terminadas con el token `</s>`. La pérdida reportada es aproximadamente 2-3 (dato aproximado del autor). No hubo etapa de instrucción ni de alineamiento.

## Capacidades

- Generación de texto en inglés a partir de un prompt, en modo base (sin seguimiento fiable de instrucciones).
- Modelo de lenguaje causal entrenado hasta 2048 tokens, con ventana local de 4096 en capas locales y capas globales (3, 7 y 11).
- Arquitectura MoE dispersa con expertos compartidos y enrutamiento top-2, lo que permite examinar routing y activación por token.
- Capacidades de código, matemáticas, razonamiento o vision: no documentadas ni evaluadas.
- Tool calling / function calling: no soportado (modelo base sin instrucción).
- Uso como modelo de agente o razonamiento multi-paso: no disponible.
- Idiomas: principalmente inglés; rendimiento débil fuera del inglés según el propio autor.

## Casos de uso

- Investigación académica sobre MoE dispersos: permite estudiar el enrutamiento top-2 con expertos compartidos, medir la carga entre expertos y analizar la pérdida auxiliar de equilibrado en un modelo pequeño y reproducible.
- Educación y experimentación didáctica: su tamaño (~98,6 M de parámetros, repo de 0,2 GB) permite inspeccionar el código (`model.py`), cargar los pesos manualmente y ejecutar inferencia en local sin infraestructura compleja.
- Banco de pruebas para pipelines de cuantización: sirve para validar herramientas de cuantización y comparar calidad de texto frente a FP16 en un modelo de bajo coste.
- Ajuste fino (fine-tuning) experimental: al ser un modelo base, se puede adaptar a una tarea concreta de generación de texto en inglés, siempre que se respete la licencia CC-BY-4.0.
- Estudio comparativo de arquitecturas híbridas de atención: la combinación de atención local deslizante y capas globales permite experimentar con configuraciones de ventana y su efecto en la generación.
- Prototipado de inferencia personalizada: la decodificación se realiza con el bucle manual que propone la tarjeta (temperatura 0,8, sampling multinomial), útil para explorar estrategias de decodificación (temperatura, top-k) sin dependencias de frameworks de alto nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta solo reporta una pérdida aproximada de 2-3, sin evaluaciones separadas de perplejidad, MMLU, HellaSwag u otras métricas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB para los pesos (98,55 M de parámetros × 2 bytes), más overhead de activaciones y caché KV; cabe holgadamente en una GPU con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, sin problemas, en todas las gamas actuales.
- Opciones de despliegue: al usar código propio (`model.py`) y no ser compatible con `AutoModelForCausalLM`, no hay integración directa documentada con vLLM, llama.cpp, Ollama o TGI; el despliegue se hace con PyTorch y `safetensors`, tal como describe el código de uso de la tarjeta.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Params totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MSSE-100M-English-1 | 98,55 M | 2048 entrenado / 8192 configurado | CC-BY-4.0 | Hugging Face | MoE disperso, inglés, base |
| MSSE-100M-Urdu-1 a -7 | ~100 M | 2048 | CC-BY-4.0 | Hugging Face | Familia del mismo autor en urdu |
| Alternativas públicas de ~100 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo base pequeño: puede producir texto falso, repetitivo o incoherente; no sigue instrucciones de forma fiable.
- Puede reflejar sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Rendimiento débil fuera del inglés, según el propio autor; entrenado solo para inglés.
- Entrenado con secuencias de 2048 tokens: aunque la configuración admite 8192, no hay garantía de calidad más allá de 2048.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de atribución y las condiciones del dataset fuente.
- No usar en decisiones médicas, legales, financieras o de seguridad, ni en contextos donde un error pueda causar daño.
- La pérdida de ~2-3 no es una medida de utilidad; no hay benchmarks que avalen el rendimiento.
- No es compatible con `AutoModelForCausalLM`; requiere el código `model.py` del repositorio.
- El autor pide no usar el modelo para ataques, malware, fraude, acoso, invasión de privacidad o desinformación; estas son recomendaciones, no condiciones de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-english-01-100m
- Tokenizador: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-English
- Repositorios de la familia: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6 , https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
