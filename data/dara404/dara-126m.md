# dara404/DaRa-126M

## Resumen

DaRa-126M es un modelo de lenguaje base bilingue sueco-ingles de unos 126 millones de parametros, desarrollado por el usuario dara404 y publicado bajo licencia Apache-2.0. Se entrena desde cero con aproximadamente 14.000 millones de tokens de datos abiertos, sin reutilizar pesos de otros modelos, y sigue la arquitectura Qwen3 (compatible con llama.cpp).

El modelo esta disenado para tareas de lengua sueca: evaluar y ordenar frases por verosimilitud (gramatica, orden de palabras, genero), traduccion corta sueco-ingles con un prompt simple, y como punto de partida para ajuste fino. Su tamano reducido permite ejecutarlo en CPU o en el navegador (135 MB en cuantizacion Q8_0), lo que lo hace adecuado para entornos con recursos limitados y uso offline.

Es relevante porque cubre un nicho poco atendido —modelos pequenos de alta calidad para sueco— y porque su proceso de entrenamiento (crecimiento de capas por duplicacion con matrices de salida a cero, mezcla de datos educativos y paralelos) esta documentado de forma inusual para un modelo de este tamano. No es un modelo de instrucciones ni de chat: para eso existe la variante DaRa-126M-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Qwen3), atencion multi-cabeza completa |
| Parametros totales | 126.371.840 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF, 135 MB); pesos originales en float32 (505 MB) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q8_0) |

Datos adicionales de arquitectura: 8 capas, ancho 1024, 16 cabezas, MLP SwiGLU con tamano oculto 2752, normalizacion RMSNorm con query/key norm por cabeza, RoPE con base 500.000 y vocabulario de 24.576 tokens (BPE a nivel de byte entrenado en sueco e ingles).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la misma disposicion que la arquitectura Qwen3 de llama.cpp, lo que permite ejecutar el GGUF sin modificaciones en llama.cpp y wllama. Los pesos en estructura Qwen3 reproducen los logits originales con diferencia maxima de 0.0 en float32.

El entrenamiento se realizo por etapas desde cero, continuando entre checkpoints con el mismo tokenizador. La primera etapa (M4-L) uso 4 capas x ancho 1024 con 3.000 millones de tokens (mitad sueco, mitad ingles) y contexto 256, con una memoria de n-gramas (tablas de bigramas/trigramas con hash) que se desactivo y elimino antes de las etapas siguientes. La etapa LK1 amplio el contexto a 4.096 tokens con unos 100 millones de tokens. Despues se duplico cada capa para llegar a 8 capas, poniendo a cero las matrices de salida de la copia, de modo que el modelo crecido daba logits identicos al de 4 capas. Las etapas ML2 (2.870 millones de tokens de texto web nuevo) y ML3 (8.000 millones de tokens con mezcla de web y PDF sueco, texto educativo ingles, Cosmopedia v2, SYNTH, texto paralelo sueco-ingles y unos 56 millones de tokens de datos de instrucciones generados por otro modelo abierto) completaron el entrenamiento.

El optimizador combino Muon para matrices ocultas y AdamW para el resto, con esquema warmup-stable-decay, precision mixta bf16, una unica ejecucion y una semilla. Se eliminaron todos los documentos que solapaban con elementos de evaluacion mediante 13-gramas. El total asciende a unos 14.000 millones de tokens. La informacion sobre el hardware queda truncada en la model card ("one NVIDIA" sin especificar).

## Capacidades

- Generacion de texto autoregresiva (modelo base, continua texto).
- Evaluacion y ordenacion de frases suecas por log-verosimilitud: gramaticalidad, eleccion de formas (en/ett), orden de palabras, genero.
- Traduccion corta sueco-ingles y ingles-sueco con prompts "Svenska: <texto>\nEngelska:" y "Engelska: <texto>\nSvenska:".
- Punto de partida para ajuste fino en tareas especificas sueco-ingles.
- Reconocimiento de formato de chat (por la pequena mezcla de datos de instrucciones) y posible generacion de texto similar a llamadas a herramientas, aunque no esta entrenado para seguir instrucciones de forma fiable.
- No dispone de tool calling funcional, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Revision gramatical y estilo en sueco: el modelo puntua frases y puede discriminar formas correctas e incorrectas (por ejemplo, "Jag har en hund." frente a "Jag har ett hund."), util para herramientas de correccion ortografica y gramatical que ordenen alternativas por probabilidad.
- Traduccion breve sueco-ingles en entornos offline: con el prompt "Svenska: ...\nEngelska:" genera traducciones de frases cortas, adecuado para traductor de bolsillo o funciones de traduccion en aplicaciones de escritorio sin conexion.
- Generacion asistida en el navegador: al ejecutarse via wllama con el GGUF de 135 MB, permite autocompletado de texto en aplicaciones web sin servidor, con privacidad total para el usuario.
- Ajuste fino para dominios suecos concretos: como base, sirve para fine-tuning en clasificacion de textos, normalizacion o generacion de boletines internos con poco presupuesto de computo.
- Filtrado y ordenacion de candidatos en pipelines NLP: puntuacion por log-verosimilitud para reordenar salidas de sistemas de reconocimiento de voz o de traduccion automatica en sueco.
- Formacion e investigacion: modelo de 126 M entrenado desde cero con proceso documentado, util como banco de pruebas reproducible para experimentos de tokenizacion, curriculum de datos y crecimiento de capas.
- Prototipado rapido en CPU: permite validar ideas de generacion de texto en sueco en portatiles sin GPU, con latencias bajas por la carga de 135 MB.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card afirma cualitativamente que el modelo es claramente superior a SmolLM2-135M en tareas de lengua sueca y debil frente a SmolLM2-135M en conocimiento y razonamiento en ingles (entrenado con unas 140 veces mas datos).

## Requisitos de hardware

- VRAM estimada en float32: ~505 MB de pesos; en Q8_0: 135 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: practicamente cualquier GPU con >= 1 GB de memoria; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060/3060/4090 y similares.
- Despliegue: llama.cpp (verificado con build b13145 usando `llama-completion`), wllama en navegador, Transformers con `AutoModelForCausalLM`, y text-generation-inference por compatibilidad del pipeline.
- Latencia y throughput: no disponibles numericamente; por el tamano y la cuantizacion Q8_0 se espera ejecucion en tiempo real en CPU moderada, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| DaRa-126M | 126 M | 4.096 | sv, en | Apache-2.0 | Base bilingue sueco-ingles, desde cero con ~14 B tokens |
| SmolLM2-135M | 135 M | 2.048 (segun version) | en dominante | Apache-2.0 | Mejor en ingles, debil en sueco segun la model card |
| Qwen3 (arquitectura base) | variable | variable | multilingue | Apache-2.0 (segun variante) | Arquitectura adoptada por DaRa-126M |

Los datos de comparativas numericas no estan disponibles en la informacion proporcionada; los valores de SmolLM2-135M y Qwen3 procedural de fuentes generales no se detallan aqui.

## Limitaciones y advertencias

- No es fiable para hechos memorizados: afirma informacion incorrecta con seguridad.
- Debil en matematicas, programacion, razonamiento largo y documentos extensos.
- No sigue instrucciones de forma fiable ni mantiene conversaciones; la mezcla de datos de instrucciones es solo del 0,4 %.
- Contexto limitado a 4.096 tokens.
- En ingles es menos capaz que SmolLM2-135M, que se entreno con aproximadamente 140 veces mas datos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion, pero el modelo no debe usarse como unica fuente de informacion ni para decisiones sobre personas (contratacion, credito, salud, derecho).
- Riesgo de sesgos y alucinaciones por su tamano y datos web; no se han publicado evaluaciones de sesgo.
- El modelo es base, no Instruct: no usar directamente como asistente sin ajuste fino o prompt apropiado.

## Enlaces

- Hugging Face: https://huggingface.co/dara404/DaRa-126M
- Variante Instruct: https://huggingface.co/dara404/DaRa-126M-Instruct
- wllama: https://github.com/ngxson/wllama
- Datasets citados: https://huggingface.co/datasets/epfml/FineWeb2-HQ , https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu , https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus , https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu , https://huggingface.co/datasets/PleIAs/SYNTH
