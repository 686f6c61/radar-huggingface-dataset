# FlyinGodzilla/AMOR-GatedDeltaNet-440M

## Resumen

AMOR-GatedDeltaNet-440M es un modelo de lenguaje de 442.133.056 parametros desarrollado por FlyinGodzilla, presentado como un modelo base preentrenado (no ajustado para instrucciones) de tipo research. Su propuesta central es AMOR (Adaptive Metacognitive Output Router): un backbone recurrente Gated DeltaNet de 24 capas y anchura 1024 al que se anaden tres bloques de atencion que se activan de forma condicional segun la incertidumbre predictiva (entropia normalizada) del propio modelo. El modelo se entrena desde cero sobre FineWeb-Edu con 8.973.017.088 tokens y una longitud de contexto de 3.072 tokens.

La relevancia del modelo es fundamentalmente metodologica: explora el enrutado adaptativo entre un mecanismo recurrente eficiente (Gated DeltaNet) y atencion completa solo donde la entropia de salida supera un umbral congelado en inferencia. Incluye ademas routers destilados opcionales (predictores SiLU de anchura 512 con skips lineales) que estiman la entropia a partir del residual normalizado para habilitar prefill y decodificacion con cache.

Es un artefacto de investigacion con 27 descargas y 1 like en el Hub, con codigo custom en PyTorch (no es una integracion de `AutoModel.from_pretrained`), sin soporte GGUF ni endpoint de chat alojado, y con una media de 40,5% en ocho tareas de sentido comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone recurrente Gated DeltaNet (24 capas mixer-MLP, anchura 1024) + 3 bloques de atencion apilados con compuerta de entropia |
| Parametros totales | 442.133.056 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en precision original; no se distribuye GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (precision original); libreria PyTorch con codigo custom |
| Vocabulario del tokenizador | 128.256 |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-edu |
| Tokens de entrenamiento | 8.973.017.088 |
| Paso final de entrenamiento | 18.255 |
| Semilla | 42 |
| Tipo de modelo | Base preentrenado, no instruction-tuned |

## Arquitectura y entrenamiento

AMOR combina un backbone recurrente Gated DeltaNet completo con tres bloques de atencion anadidos despues del backbone. El bloque 0 recibe la salida normalizada final del backbone, mientras que los bloques 1 y 2 aplican su propia pre-normalizacion. Una LM head compartida y atada a los embeddings proporciona las tres evaluaciones de entropia y la prediccion final de salida. Cada bloque lee la entropia normalizada de salida, la compara con un umbral congelado en inferencia y anade una actualizacion de atencion solo cuando su compuerta se dispara. Las claves y valores provienen de proyecciones del residual stream y se retienen en todas las posiciones para recuperacion futura.

El backbone recurrente y los bloques de atencion se preentrenan de forma conjunta desde cero; "post-hoc" describe unicamente su posicion despues del backbone, no un entrenamiento posterior. El entrenamiento usa atencion densa con mascara de salida, de modo que el gating no reduce los FLOPs de atencion durante el entrenamiento. El modelo usa la compuerta de entropia nativa por defecto; opcionalmente se pueden activar routers destilados (tres predictores SiLU de anchura 512 con skips lineales, pesos y computo en fp32 bajo autocast, calibracion incluida) mediante `--router` o `load_model(..., use_router=True)`, lo que permite inferencia de secuencia completa, prefill y decodificacion con cache. El loader verifica el checksum de los pesos base y la configuracion del router. El corpus es FineWeb-Edu, con contexto de 3.072 tokens y 18.255 pasos finales. No se menciona RLHF ni DPO: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y cache (`generate.py`), en modo finalizacion de texto plano.
- Enrutado adaptativo interno por entropia: los bloques de atencion se activan condicionalmente segun la incertidumbre predictiva.
- Inferencia con router destilado opcional para estimar entropia sin evaluar la compuerta nativa.
- Capacidades de sentido comun y razonamiento linguistico basico, medidas en ocho tareas (LAMBADA, HellaSwag, PIQA, ARC-Easy, ARC-Challenge, WinoGrande, OpenBookQA, TruthfulQA-mc2).
- No dispone de soporte de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Multilingue: solo ingles.
- Modo thinking, vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre atencion condicional por entropia: el modelo permite reproducir la comparativa entre compuerta de entropia nativa y router destilado, evaluando el coste de activar bloques de atencion solo en tokens de alta incertidumbre.
- Estudio de arquitecturas hibridas recurrente-atencion: sirve como referencia de 440M para comparar Gated DeltaNet con transformers densos de tamano equivalente en tareas de sentido comun.
- Experimentos de eficiencia de prefill y decodificacion con cache: el router destilado (`--router`) posibilita medir latencia y throughput de la ruta con router frente a la ruta con compuerta nativa en secuencias completas.
- Evaluacion comparativa de escalado: junto a la variante de 1.5B, permite analizar como evoluciona la media de ocho tareas al aumentar la escala manteniendo el mismo esquema AMOR.
- Prototipado de modelos base en ingles: para estudios academicos que necesiten un modelo preentrenado pequeno sobre FineWeb-Edu con licencia MIT y trazabilidad completa de configuracion (`training_config.json`, `training_summary.json`).
- Reproducibilidad de entrenamiento: con semilla 42, paso final 18.255 y 8.973.017.088 tokens documentados, el repo sirve de base para replicar el preentrenamiento en un entorno Linux con GPU NVIDIA compatible.
- Integracion como componente en pipelines de investigacion en PyTorch: el loader propio con verificacion de checksum facilita cargas deterministas en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor (exactitud bruta en punto unico; la media emplea ocho tareas):

| Tarea | Accuracy (%) |
|---|---:|
| LAMBADA | 30,2 |
| HellaSwag | 31,8 |
| PIQA | 65,0 |
| ARC-Easy | 56,0 |
| ARC-Challenge | 24,6 |
| WinoGrande | 51,3 |
| OpenBookQA | 23,8 |
| TruthfulQA-mc2 | 40,9 |
| **Media ocho tareas** | **40,5** |

Los valores por tarea son estimaciones puntuales; la figura del autor representa la dispersion de repeticiones de evaluacion (desviacion estandar muestral de cinco reevaluaciones del mismo modelo fijo, centradas en la puntuacion canonica), que mide repetibilidad de evaluacion y no variacion entre entrenamientos independientes. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Entorno pensado: maquina Linux con GPU NVIDIA compatible, con PyTorch compilado para CUDA acorde al driver.
- Kernels requeridos: Gated DeltaNet necesita kernels acelerados compatibles (modulo `fla`, version reportada 0.4.2 en el entorno de pruebas); el fallback CPU lento esta documentado para Mamba2, no para Gated DeltaNet.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia de almacenamiento, el repo ocupa 3,5 GB en safetensors en precision original; a 16 bits de pesos serian aproximadamente 0,9 GB solo de pesos, mas cache y overhead (estimacion no publicada por el autor).
- GPU recomendadas: no se listan modelos concretos; el entorno de pruebas CUDA uso PyTorch 2.6.0+cu124, Transformers 5.0.0, Triton 3.2.0 y safetensors 0.7.0.
- Ruta CPU de referencia: PyTorch 2.6.0 y Transformers 4.51.3 (documentada como camino CPU probado).
- Opciones de despliegue: scripts propios (`generate.py`, `load_model`) con huggingface_hub, transformers, safetensors, einops y flash-linear-attention. No hay soporte declarado para vLLM, llama.cpp, Ollama, TGI ni GGUF/PocketPal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Rendimiento |
|---|---|---|---|---|---|
| AMOR-GatedDeltaNet-440M | 442.133.056 | 3.072 tokens | MIT | Safetensors + codigo PyTorch custom | Media 40,5% en ocho tareas de sentido comun |
| AMOR-GatedDeltaNet-1.5B | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible | Media no disponible; el autor lo remite como variante mayor |
| Alternativas de ~400-500M en el Hub | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye resultados de modelos externos comparables, por lo que no se puede construir una comparativa cuantitativa con las mismas tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo; el entrenamiento proviene de FineWeb-Edu, con los sesgos de la web filtrada por calidad.
- Riesgo de alucinacion: es un modelo base de 442M sin ajuste por instrucciones ni alineamiento; no debe usarse como asistente ni para respuestas factuales sin supervisacion.
- Rendimiento bajo en tareas de conocimiento: OpenBookQA 23,8%, ARC-Challenge 24,6% y LAMBADA 30,2% indican capacidad limitada de razonamiento complejo y recuperacion factual.
- Contexto limitado a 3.072 tokens, insuficiente para escenarios de documento largo o conversaciones extensas.
- Solo ingles: no hay soporte multilingue.
- Restricciones de licencia: MIT, uso comercial permitido segun la licencia, pero el modelo es de investigacion y no esta disenado para produccion.
- Despliegue no estandar: no es una integracion de `AutoModel.from_pretrained` de Transformers; requiere el loader y el script de generacion del repositorio.
- Sin GGUF ni paquetes tipo PocketPal; sin endpoint de chat alojado.
- Entorno sensible: versiones de kernels GPU deben coincidir con el entorno PyTorch/CUDA; los comandos de instalacion del autor no han sido verificados en un entorno limpio.
- Semantica de evaluacion: las figuras y tablas de benchmarks describen modelos con compuerta de entropia nativa, no con router destilado.
- El tokenizador se referencia externamente desde teknium/Llama-3.1-AlternateTokenizer, lo que introduce dependencia de un repo de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-440M
- Variante 1.5B: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-1.5B
- Paper (ICLR 2027): https://arxiv.org/abs/2602.13215
- Codigo: https://github.com/HaoranZhengRaul/AMOR
- Archivos del repo: https://huggingface.co/FlyinGodzilla/AMOR-GatedDeltaNet-440M/tree/main
- Tokenizador referenciado: https://huggingface.co/teknium/Llama-3.1-AlternateTokenizer
- Instalacion de PyTorch: https://pytorch.org/get-started/locally/
