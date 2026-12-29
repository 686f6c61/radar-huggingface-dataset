# dikiyplayerpig/dpp-gpt-V2.25-base-260m

## Resumen
dpp-gpt V2.25 Base es un modelo de lenguaje de tipo Llama (`LlamaForCausalLM`) de 259 millones de parámetros únicos (293 millones totales, con embeddings de entrada y salida compartidos), desarrollado íntegramente desde cero por un único autor bajo el identificador `dikiyplayerpig`. Está entrenado en ruso, inglés y francés, y se distribuye como modelo base (solo preentrenamiento y preentrenamiento continuado), sin ajuste conversacional. Su relevancia radica en que documenta de forma muy detallada una línea de entrenamiento completa realizada con recursos gratuitos (Kaggle TPU v5e-8 en JAX), incluyendo una migración de tokenizador de 16k a 32k vocabulario y 12.700 millones de tokens adicionales de preentrenamiento continuado.

La versión 2.25 parte del modelo `dpp-gpt-V2.2-base-260m` (31.000 millones de tokens acumulados) y añade 12.700 millones de tokens limpios hasta alcanzar un presupuesto total de 43.700 millones de tokens, en cuatro sesiones sobre TPU v5e-8 a hasta 157.000 tokens por segundo. El resultado es una mejora medible en perplejidad (BPB medio de 0,879 a 0,798) y en tareas de aritmética y opción múltiple evaluadas con `lm-evaluation-harness`.

Se trata de un modelo pequeño, orientado a experimentación, docencia e investigación sobre entrenamiento desde cero y preentrenamiento continuado, con especial énfasis en habilidades aritméticas programáticas y soporte multilingüe limitado a tres idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`), con GQA y FFN SwiGLU |
| Parametros totales | 293M en total; 259M únicos (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-5`) |
| Tipos de cuantizacion | GGUF en `f16` y `Q8_0`; pesos `safetensors` en precisión nativa |
| Idiomas soportados | Ruso, inglés, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (para transformers), GGUF (`f16`, `Q8_0`), `.pth` solo pesos |
| Capas / ocultas / cabezas / cabezas KV | 20 / 1024 / 16 / 4 |
| Dimension FFN | 2816 |
| Vocabulario | 32.768 (BPE propio, numeros de un digito, `<\|im_start\|>tool`, sin merges `\r`) |
| Modelo base | `dikiyplayerpig/dpp-gpt-V2.2-base-260m` |
| Tamano del repositorio | 1,9 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer estándar de estilo Llama con 20 capas, dimensión oculta de 1024, 16 cabezas de atención y 4 cabezas KV mediante atención de consultas agrupadas (GQA). La FFN usa SwiGLU con dimensión intermedia de 2816 y los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros únicos a 259M frente a los 293M totales. El tokenizador es un BPE propio de 32.768 entradas, migrado desde el vocabulario de 16k del modelo 2.2: 14.938 tokens se copiaron uno a uno y 17.830 se inicializaron como la media de los embeddings de sus subtokens en el vocabulario anterior, sin inicializaciones aleatorias. Esta migración reduce el número de tokens entre un 9 % y un 13 % en ruso, inglés y francés.

El preentrenamiento continuado añadió 12.700 millones de tokens en cuatro sesiones sobre TPU v5e-8 con JAX, usando pesos maestros en `fp32` y decaimiento WSD. La mezcla de datos se compone aproximadamente de: web y contenido educativo limpio (44,5 %, con FineWeb-Edu EN, FineWeb2-HQ RU/FR, Zyda-2 y Cosmopedia v1/v2; se descartó CulturaX por ruidoso), código (24,5 %, Stack-Edu Python y código web/sintético), matemáticas (15,0 %, 17 generadores programáticos verificados en Python con aritmética hasta 10^40), conocimiento y texto (10,5 %, Wikipedia RU/EN/FR, MCQ, poesía y hechos) y habilidades de letras y traducción (5,5 %). El presupuesto total acumulado es de 43.700 millones de tokens (11.800M en 2.1, 19.200M en 2.2 y 12.700M en 2.25).

## Capacidades
- Generación de texto autoregresiva sin plantilla conversacional impuesta; funciona como modelo de completación pura.
- Capacidades aritméticas fuertes para su tamaño, entrenadas específicamente con generadores verificados: 100,0 % en sumas, restas y multiplicaciones hasta 5000, y 99,87 % en sumas hasta 100.000 millones.
- Habilidades de deletreo, análisis de letras y mayúsculas/minúsculas, entrenadas mediante datos sintéticos.
- Traducción entre ruso, inglés y francés.
- Generación de código Python (parcial, dado el peso de Stack-Edu en la mezcla).
- Capacidad multilingüe limitada a ruso, inglés y francés.
- Soporte de plantilla de chat base con etiquetas ChatML integradas (`<|im_start|>`, token `<|im_start|>tool`); en LM Studio se puede prefijar con "." o ".." para inducir modos con etiquetas think.
- No incluye ajuste conversacional ni RL; no dispone de soporte nativo de tool calling en producción, aunque el tokenizador incluye el token reservado.
- Sin capacidades de visión, audio ni modo razonador entrenado explícitamente.

## Casos de uso
- Investigación sobre preentrenamiento continuado: el modelo documenta paso a paso la migración de vocabulario de 16k a 32k y el efecto en BPB, útil como caso de estudio reproducible para experimentos de CPT.
- Generación de texto corto en ruso o francés: completaciones de párrafos, resúmenes simples y reescrituras sin necesidad de GPU dedicada.
- Pruebas de aritmética de precisión: el modelo resuelve sumas, restas y multiplicaciones con números grandes a tasas altas; sirve para validar pipelines de evaluación aritmética.
- Prototipado de servidores de inferencia: por su tamaño (menos de 2 GB en GGUF `f16`), permite probar despliegues en `llama.cpp`, Ollama o vLLM en portátiles y entornos embebidos.
- Educación técnica: ejemplo didáctico de entrenamiento desde cero con JAX/TPU, con documentación de mezclas de datos y curvas de pérdida.
- Preentrenamiento base para ajuste posterior: al estar liberado bajo Apache 2.0 y en `safetensors`, sirve como punto de partida para fine-tuning específico de dominio o para conversión a plantillas chat.
- Generación de pares de traducción sintéticos RU-EN-FR como datos de aumento para otros modelos.

## Benchmarks y rendimiento
Evaluación base 0-shot con `lm-evaluation-harness` (acc_norm para HellaSwag, ARC-Easy y PIQA). BPB medido sobre slices fijos de Wikipedia RU/EN/FR, FineWeb2-HQ RU, FineWeb-Edu EN, CulturaX y Stack-Edu Python.

| Etapa | Tokens totales | BPB `avg5` ↓ | HellaSwag EN | HellaSwag RU | HellaSwag FR | ARC-Easy | PIQA | `bench_math` (2200) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.2 Pro Base (16k) | 31.000M | 0,879 | 28,81 % | 27,25 % | 28,25 % | 39,18 % | 57,73 % | 47,2 % |
| 2.25 CPT fase 1 (plateau) | 32.800M | 0,891 | — | — | — | — | — | 43,9 % |
| 2.25 CPT fase 2 (decay) | 34.500M | 0,848 | 29,21 % | — | — | — | — | 58,9 % |
| 2.25 CPT fase 3 (decay) | 39.100M | 0,811 | 30,75 % | — | — | 46,68 % | 63,11 % | 76,7 % |
| 2.25 CPT final | 43.700M | 0,798 | 31,26 % | 29,08 % | 30,55 % | 46,84 % | 62,79 % | 77,1 % |

Benchmark aritmético legado (3000 tareas, números hasta 100.000 millones): 78,33 % (2350/3000), con 100,0 % (750/750) en `+`, `−`, `×` hasta 5000 y 99,87 % (749/750) en suma hasta 100B.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,5 GB en `f16` en pesos puros; ~0,6-1 GB considerando contexto de 8192 tokens y overhead de runtime. En GGUF `Q8_0` ronda 0,3 GB.
- GPU recomendadas: cualquiera con más de 1 GB de memoria; el modelo cabe holgadamente en GPU integrada, CPU, RTX 3060, RTX 4090, A100 o H100. Es especialmente adecuado para ejecución en CPU en portátiles.
- Cabe en cualquier GPU de consumo actual (GTX 1060 6GB, RTX 3060 12GB, RTX 4090 24GB) además de Apple Silicon y CPU.
- Opciones de despliegue: `llama.cpp`, LM Studio (con GGUF), Ollama, transformers (con `AutoModelForCausalLM`), vLLM o TGI con los pesos `safetensors`.
- Latencia y throughput estimados: no disponible (el autor reporta 157.000 tok/s durante entrenamiento en TPU v5e-8, pero no datos de inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dpp-gpt V2.25 Base | 259M únicos / 293M | 8192 | RU, EN, FR | Apache 2.0 | Base, sin chat; épica aritmética fuerte |
| SmolLM2-135M | 135M | 8192 | EN (principal), multilingüe parcial | Apache 2.0 | Base y chat disponibles; más pequeño |
| Qwen2.5-0.5B Base | 494M | 32768 | Varios (EN/ES/FR y otros) | Apache 2.0 | Más grande, cobertura multilingüe amplia |
| Llama 3.2 1B Base | 1.240M | 8192 | EN (y multilingüe) | Llama 3.2 Community License | Tamaño mayor, licencia restrictiva |

No se han publicado comparaciones directas frente a estos modelos en la model card; la tabla es cualitativa.

## Limitaciones y advertencias
- Es un modelo base sin ajuste conversacional; no responde a instrucciones ni a plantillas de chat de forma fiable.
- Sesgos heredados de los datasets web (FineWeb, Wikipedia, Stack-Edu); la model card no reporta auditorías de sesgo.
- Riesgo de alucinación alto en preguntas factuales, propio de un modelo 260M entrenado con 43,7B tokens.
- Contexto limitado a 8192 tokens; no maneja documentos largos con fiabilidad si superan la ventana.
- Cobertura multilingüe limitada estrictamente a ruso, inglés y francés; otros idiomas probablemente degradados.
- Sin soporte de tool calling productivo ni capacidades multimodales.
- Sin evaluación de seguridad, toxicidad ni robustez adversarial.
- Licencia Apache 2.0 permite uso comercial con atribución, pero no se garantiza soporte ni actualizaciones.
- Es un modelo experimental de un solo autor; puede contener fallos de tokenización o patrones extraños en outputs largos.

## Enlaces
- Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-base-260m
- Modelo base: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-base-260m
- Versión Pro con chat y RL: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-Pro-260m
