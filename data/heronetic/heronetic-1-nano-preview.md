# Heronetic/heronetic-1-nano-preview

## Resumen
Heronetic 1 Nano (Preview) es un modelo de lenguaje pequeno (SLM) de tipo causal-LM desarrollado por Heronetic, con 218,1 millones de parametros totales de los cuales solo 37,0 millones se multiplican por token. El resto de parametros reside en tablas de busqueda DeepEmbed y n-gram, lo que reduce drasticamente el coste computacional por token. Esta disenado para inferencia eficiente y de baja latencia en tareas de clasificacion y generacion en ingles.

Se trata de un modelo base sin post-entrenamiento (sin RLHF ni DPO), publicado como preview el 25 de diciembre de 2026 bajo licencia Apache 2.0. Su arquitectura transformer de 16 capas con atencion local y global combinada, ventana de contexto de 2.048 tokens y tokenizador TokenMonster de 16K vocabulario lo posiciona como una alternativa ligera para despliegues en CPU o GPU de gama baja. Es relevante ahora por su enfoque en eficiencia mediante parametros condicionales (DeepEmbed) y n-gram lookup, una linea poco comun en modelos de este tamano.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (16 capas: 11 de atencion local, 5 global; ventana local 256) |
| Parametros totales | 218,1M (218.550.636 en metadatos del Hub) |
| Parametros activos | 37,0M multiplicados por token (el resto en tablas DeepEmbed y n-gram) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (la model card indica "coming soon") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; requiere codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo es un transformer causal de 16 capas con dimension oculta 384, 6 cabezas de atencion, MLP SwiGLU de dimension intermedia 1.280 y embeddings no atados. La atencion se reparte entre 11 capas de atencion local (ventana de 256 tokens) y 5 capas de atencion global, lo que reduce el coste de atencion en secuencias largas dentro de su contexto de 2.048 tokens. Dos mecanismos adicionales explican la diferencia entre los 218,1M parametros totales y los 37,0M multiplicados por token: DeepEmbed (6 tablas con escalado MLP por token) y una tabla de busqueda n-gram con 325.000 bigramas y 82.500 trigramas. El tokenizador es TokenMonster con vocabulario de 16K.

El preentrenamiento cubrio 20B posiciones (aproximadamente 50B tokens) usando los optimizadores MuonEq-R y AdamW. El proceso comenzo con TST (training-time self-training u objetivo equivalente segun la notacion del autor), siguio con prediccion estandar del siguiente token y termino con una fase de cooldown. La mezcla de datos incluye Nemotron/ClimbMix, DCLM-X, IFM 360v2, Cosmopedia y Pretrain-behaviors. No se ha realizado post-entrenamiento en esta version preview.

## Capacidades
- Generacion de texto autoregresiva en ingles con decodificacion por muestreo (temperatura, top_k) y cache KV.
- Clasificacion de texto puntuando etiquetas como continuaciones del prompt (metodo `classify` de la libreria incluida).
- Inferencia en streaming token a token mediante `TextStreamer` o el metodo `stream` de `heronetic_nano`.
- Ejecucion sin dependencia de Transformers usando el archivo unico `heronetic_nano.py` (solo requiere `torch` y `safetensors`).
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente multi-paso.
- Soporte multilingue limitado al ingles.

## Casos de uso
- Clasificacion de sentimiento o categoria en pipelines de moderacion de bajo coste: el metodo `classify` puntua etiquetas como continuaciones del texto, adecuado para volumen alto en CPU.
- Generacion de continuaciones de texto en entornos con latencia estricta: sus 37,0M parametros activos por token permiten respuestas rapidas en dispositivos sin GPU dedicada.
- Prototipado de aplicaciones de lenguaje natural en investigacion: al ser un modelo base de 218,1M con licencia Apache 2.0, sirve como punto de partida para fine-tuning en tareas especificas en ingles.
- Clasificacion de comentarios o resenas en tiempo real: el modelo puede procesar entradas cortas dentro de su contexto de 2.048 tokens con coste computacional minimo.
- Filtrado previo de contenido en pipelines de datos: generar o puntuar fragmentos para descartar texto de baja calidad antes de alimentar modelos mayores.
- Pruebas de concepto de generacion de texto en navegador o dispositivos edge: el repo ocupa 0,4 GB y la libreria `heronetic_nano.py` simplifica el despliegue sin dependencias pesadas.
- Benchmarking academico de eficiencia: al publicar un indice de inteligencia y metricas zero-shot, sirve como referencia para comparar tecnicas de parametros condicionales (DeepEmbed, n-gram lookup).

## Benchmarks y rendimiento
Evaluaciones zero-shot publicadas por el autor:

| Benchmark | Resultado (%) | Baseline aleatorio (%) |
|---|---:|---:|
| HellaSwag | 35,48 | 25,00 |
| ARC-Easy | 45,45 | ~25,00 |
| ARC-Challenge | 26,71 | ~25,00 |
| PIQA | 63,66 | 50,00 |
| ArithMark-3 | 38,00 | N/A |
| Intelligence Index v1 (Open SLM Leaderboard) | 18,45 | — |
| Intelligence Index v2 (estimado) | 15,7 | — |

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,9 GB para pesos (218,1M x 4 bytes) mas cache KV y activaciones; con cuantizacion a 8 bits o 4 bits (cuando este disponible) bajaría a unos 250-500 MB.
- Cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060 o superiores, y probablemente en CPU con suficiente RAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, o la libreria incluida `heronetic_nano.py` (solo torch y safetensors). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; el script incluye un flag `--speed` para medirlas localmente.

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Intelligence Index v1 | Licencia |
|---|---|---|---|---|
| Heronetic 1 Nano Preview | 218,1M | 2.048 | 18,45 | Apache 2.0 |
| heron1i-flash-lite-v2 | 9,9M | No disponible | 11,11 | No disponible en la informacion proporcionada |
| heron1i-flash-lite | 9,9M | No disponible | 10,31 | No disponible en la informacion proporcionada |

Ambos comparables son de la misma familia Heronetic. No se proporcionan otros modelos de la misma categoria (SLM en ingles de ~200M) en la informacion disponible.

## Limitaciones y advertencias
- Es un modelo base sin post-entrenamiento: no esta alineado ni sigue instrucciones de forma fiable.
- No apto para aplicaciones de alto riesgo segun el propio autor; puede generar contenido danino o inexacto.
- Puede reflejar sesgos presentes en los datos de entrenamiento (Nemotron/ClimbMix, DCLM-X, IFM 360v2, Cosmopedia, Pretrain-behaviors).
- Solo soporta ingles.
- Ventana de contexto de 2.048 tokens, limitada para tareas que requieran documentos largos.
- Renderimiento numerico y de razonamiento bajo: PIQA 63,66% y ARC-Challenge 26,71%, cerca del azar en esta ultima.
- Licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero al requerir codigo personalizado (`trust_remote_code=True`) conviene auditar el codigo antes de desplegarlo.
- Cuantizaciones oficiales aun no disponibles.
- Estado preview: cabe esperar cambios en la version final.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Heronetic/heronetic-1-nano-preview
- Web del autor: https://heronetic.com
- Pagina del modelo: https://heronetic.com/models/heronetic-1-nano-preview/
- Articulo de lanzamiento: https://heronetic.com/articles/heronetic-1-nano-preview/
