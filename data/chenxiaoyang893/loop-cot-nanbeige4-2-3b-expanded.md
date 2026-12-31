# chenxiaoyang893/Loop-CoT-Nanbeige4.2-3B-Expanded

## Resumen

Loop-CoT-Nanbeige4.2-3B-Expanded es un checkpoint de investigacion publicado por Xiaoyang Chen y colaboradores (10 autores en total) como parte del paper "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). Se trata de uno de los 16 modelos de SFT de cadena de pensamiento larga controlados que acompanan al estudio, disenados para medir de forma aislada el efecto del bucle (looping) sobre la longitud del razonamiento.

El modelo parte de Nanbeige4.2-3B-Base y lo expande a una variante "Untied Expanded" de 44 capas independientes, inicializadas mediante copia exacta de pesos (Δ=0,0), hasta alcanzar 7.318.812.672 parametros en precision bfloat16. La receta de entrenamiento emplea el subconjunto de matematicas del dataset SII-GAIR-NLP/801 con trayectorias de hasta 32.768 tokens, bajo un protocolo estricto de iso-FLOPs que permite comparar de forma justa el coste computacional frente a las variantes con bucles.

Su relevancia radica en que sirve como punto de control experimental para la comunidad de razonamiento: no es un modelo de proposito general, sino una referencia reproducible con semilla fija (42) para evaluar si el looping reduce la longitud de la cadena de pensamiento manteniendo precision en benchmarks matematicos como AIME26, HMMT o IMO-Ans.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer expandido "untied" (44 capas independientes), derivado de Nanbeige4.2-3B-Base; tag `looped-transformer` |
| Parametros totales | 7.318.812.672 (7,32B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrenamiento con trayectorias de hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es un transformer expandido de 44 capas con pesos independientes (untied), construido sobre Nanbeige4.2-3B-Base mediante copia exacta de pesos (Δ=0,0). Es la contraparte "Expanded" del protocolo Method 1 del paper: un LLM preentrenado con bucles reconvertido a una variante sin atar capas, con el objetivo de aislar el efecto del looping frente a una arquitectura equivalente en FLOPs. El checkpoint usa codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`.

El entrenamiento es de tipo SFT de cadena de pensamiento larga (long-CoT) sobre el subconjunto de matematicas de `SII-GAIR-NLP/801`, filtrado a $L \le 32{,}768$ y con particion disjunta por problemas (13.324 entrenamiento / 656 validacion / 1.304 test). Se ejecutaron 5 epocas con batch global de 128, optimizador AdamW con tasa de aprendizaje coseno de $4\times 10^{-5}$ a $4\times 10^{-6}$ y warmup de 10 pasos, semilla 42. El protocolo se denomina "Untied Expanded SFT, Strict Iso-FLOPs" y permite comparaciones justas de coste computacional entre las 16 variantes liberadas. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Razonamiento matematico de cadena de pensamiento larga, con trayectorias de hasta 32.768 tokens.
- Generacion de texto en ingles con estilo de "thinking" extenso (etiquetas think en el flujo de razonamiento, segun la model card del protocolo long-CoT).
- Resolucion de problemas de competicion (AIME, HMMT, IMO) y preguntas cientificas de nivel avanzado (GPQA-Diamond).
- Modo de decodificacion recomendado: `temperature=1.0`, `top_p=0.7`, `max_tokens=32,768`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo esta orientado a CoT de un solo turno.
- Capacidades multilingues: limitadas al ingles (`en`).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de longitud de CoT: el modelo actua como control "Expanded" en comparaciones iso-FLOPs frente a variantes con bucles, gracias a su semilla fija (42) y receta documentada.
- Investigacion academica sobre eficiencia de razonamiento: permite medir si el bucle reduce tokens de cadena de pensamiento manteniendo precision en AIME26, HMMT, IMO-Ans y GPQA-D.
- Evaluacion de tecnicas de "budget forcing" o truncado de CoT: su entrenamiento con trayectorias largas (hasta 32.768 tokens) lo hace adecuado para estudiar el trade-off precision-longitud.
- Generacion de soluciones matematicas con traza verificable: las trayectorias se pueden puntuar con `math-verify==0.8.0`, tal como hace el paper, para construir pipelines de evaluacion automatica.
- Linea base en comparativas de arquitecturas: sirve como referencia cuantitativa para papers que propongan variantes con bucle, atencion lineal o SSM de tamano similar.
- Analisis de distribucion de longitudes de respuesta: util para estudiar como modelos SFT de CoT largo asignan tokens a problemas de distinta dificultad (AIME frente a GPQA).
- Punto de partida para SFT adicional: al ser un checkpoint de investigacion con licencia Apache 2.0, puede servir de base para afinar en dominios matematicos o cientificos concretos.

## Benchmarks y rendimiento

Resultados del paper (tablas 1 y 2), evaluados con `temperature=1.0`, `top_p=0.7`, `max_tokens=32,768`, 8.720 trayectorias en 6 benchmarks y `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6 benchmarks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 76,77 | 67,08 | 66,88 | 55,97 | 41,06 | 72,98 | 63,46 |
| Longitud media (tokens) | 15.654 | 19.442 | 17.752 | 21.452 | 26.165 | 11.700 | 18.694 |

No se proporcionan en la informacion disponible numeros de otras variantes del estudio ni comparaciones directas con modelos externos (MMLU, HumanEval, GSM8K no aparecen).

## Requisitos de hardware

- Inferencia en bfloat16: con 7,32B parametros, requiere aproximadamente 14,6 GB solo de pesos, mas cache KV; en la practica, 18-22 GB de VRAM con contexto moderado y bastante mas con trayectorias de 32.768 tokens.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100 80 GB, H200, o dos RTX 4090 de 24 GB con paralelismo caso de soportar el reparto.
- Consumer GPU: cabe en una RTX 4090 (24 GB) en bfloat16 para contextos cortos, pero no para generacion de 32K tokens sin tecnicas de ahorro de memoria (paged attention, quantizacion o sharding). En GPUs de 12-16 GB solo cabria con cuantizacion (no publicada en el repo).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; vLLM, TGI, llama.cpp y Ollama dependen de que se publique soporte para el codigo personalizado (no confirmado en la informacion disponible). GGUF no esta disponible.
- Latencia y throughput estimados: no disponibles. La evaluacion del paper usa hasta 32.768 tokens de salida por trayectoria, lo que implica latencias altas en cualquier configuracion.

## Comparativa con modelos similares

La informacion disponible no documenta los resultados de las otras 15 variantes long-CoT del estudio; como aproximacion se compara con el checkpoint base del que deriva. Para modelos externos de 3B-7B con razonamiento matematico no hay datos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Macro 6 benchmarks | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Loop-CoT-Nanbeige4.2-3B-Expanded | 7,32B | no disponible (entrenado a 32K) | 63,46 % | Apache 2.0 | Hugging Face (chenxiaoyang893) |
| Nanbeige4.2-3B-Base | ~3B | no disponible | no disponible | no disponible en la informacion dada | como base declarada |
| Otras 15 variantes Loop-CoT del paper | no disponible | no disponible | no disponible | Apache 2.0 (presumido, no confirmado) | Hugging Face (autor) |

## Limitaciones y advertencias

- Es un modelo de investigacion: no esta destinado a uso en produccion ni ha pasado auditorias de seguridad documentadas.
- Solo admite ingles (`en`); no hay datos de calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de CoT largo sin RLHF/DPO documentado.
- Entrenado exclusivamente sobre el subconjunto de matematicas de `SII-GAIR-NLP/801`: el rendimiento fuera de dominio (codigo, dialogo, agentes) no esta validado.
- Requiere `trust_remote_code=True` por el `custom_code` del repositorio, lo que implica ejecutar codigo de terceros al cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint es experimental y sin garantias de rendimiento.
- El repositorio no incluye cuantizaciones oficiales (GGUF, AWQ, GPTQ); pesos solo en bfloat16, lo que limita el despliegue en hardware reducido.
- Sin datos de descargas ni likes en el Hub: falta de validacion por la comunidad fuera del paper.
- Las evaluaciones del paper usan `avg@32`/`avg@8` y muestreo estocastico; resultados en un solo disparo seran mas bajos y varian segun temperatura.
- No se documenta la longitud de contexto oficial del modelo ni politicas de seguridad; no asumir 32K como ventana de inferencia sin comprobarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Nanbeige4.2-3B-Expanded
- Paper arXiv: https://arxiv.org/abs/2612.45939
- Codigo: https://github.com/Lankshdj/Loop
- Dataset: https://huggingface.co/datasets/SII-GAIR-NLP/801
