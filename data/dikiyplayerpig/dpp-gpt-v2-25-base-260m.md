# dikiyplayerpig/dpp-gpt-V2.25-base-260m

## Resumen

dpp-gpt V2.25 Base es un modelo de lenguaje de 260 millones de parametros entrenado desde cero por un unico desarrollador (dikiyplayerpig), orientado a generacion de texto en ruso, ingles y frances. Se trata de una version de preentrenamiento continuado (CPT) de la familia dpp-gpt V2, que amplia el vocabulario del tokenizador de 16k a 32k y suma 12.700 millones de tokens adicionales hasta alcanzar un presupuesto total de 43.700 millones de tokens.

Es relevante porque demuestra un ciclo completo de entrenamiento de un transformer estilo Llama en hardware gratuito (Kaggle TPU v5e-8 con JAX), incluyendo una tecnica de transplante de vocabulario con inicializacion por media de subpalabras y decodificacion WSD. El modelo incorpora habilidades especializadas de preentrenamiento: aritmetica programatica verificada, ortografia por letras y traduccion RU/EN/FR.

Al ser un modelo base sin fine-tuning conversacional, su uso principal es la continuacion de texto y el ajuste posterior (SFT, DPO) por parte de terceros. Existe una variante hermana con chat y RL, dpp-gpt-V2.25-Pro-260m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (`LlamaForCausalLM`) con GQA |
| Parametros totales | 293M (259M unicos; embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (`rope_theta = 50000`, `rms_norm_eps = 1e-5`) |
| Tipos de cuantizacion | GGUF: `f16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `Q3_K_M`, `Q2_K` |
| Idiomas soportados | Ruso, ingles, frances |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (transformers), GGUF, `.pth` solo pesos |
| Capas / hidden / cabezas / KV | 20 / 1024 / 16 / 4 (GQA) |
| FFN (SwiGLU) | 2816 |
| Vocabulario | 32.768 (BPE propio, digitos individuales, token de tool, sin merges `\r`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama clasica con 20 capas, dimension oculta de 1024, 16 cabezas de atencion y 4 cabezas KV (GQA), FFN SwiGLU de dimension 2816 y embeddings atados. El tokenizador es un BPE propio de 32.768 entradas, con digitos separados y un token especial de herramienta.

El entrenamiento se realizo integramente desde cero en JAX sobre Kaggle TPU v5e-8, con pesos maestros en `fp32` y decodificacion WSD (warmup-stable-decay). El presupuesto total es de 43.700 millones de tokens (11.800M en V2.1, 19.200M en V2.2 y 12.700M en V2.25). En esta version se trasplanto el vocabulario de 16k a 32k: 14.938 tokens se copiaron 1 a 1 y 17.830 se inicializaron como la media de los embeddings de sus subpalabras en el vocabulario original, sin inicializaciones aleatorias. La mezcla de los 12.700M tokens adicionales fue: 44,5% web y educativa limpia (FineWeb-Edu EN, FineWeb2-HQ RU/FR, Zyda-2, Cosmopedia v1/v2), 24,5% codigo (Stack-Edu Python, codigo web, sintetico), 15,0% matematicas generadas programaticamente y verificadas en Python, 10,5% conocimiento y texto (Wikipedia, MCQ, poesia, hechos) y 5,5% habilidades de letras y traducciones. No se aplico RLHF ni DPO: es un modelo base.

## Capacidades

- Continuacion de texto libre en ruso, ingles y frances.
- Aritmetica de varios digitos: suma, resta y multiplicacion con numeros hasta 5000 con precision del 100% en la prueba heredada de 3000 tareas; operaciones con numeros hasta 100.000 millones con el 78,33% de acierto global.
- Habilidades de letras: analisis de letras, deletreo, mayusculas.
- Traduccion entre RU, EN y FR como habilidad de preentrenamiento.
- Conocimiento factual basico y respuesta a preguntas de opcion multiple.
- Generacion de codigo (Python principalmente) a nivel de continuacion, no de agente.
- Compatibilidad con la plantilla de chat embebida en los GGUF para LM Studio y `llama.cpp`, con prefijos `.` y `..` para las etiquetas think preentrenadas.
- No incluye tool calling conversacional ni razonamiento multi-paso guiado; esos usos requieren fine-tuning posterior.

## Casos de uso

- Completado de texto y generacion de contenido en ruso, ingles o frances: funciona como modelo base para autocompletar documentos, articulos o ficciones breves con ventana de 8192 tokens.
- Ajuste ligero (SFT/LoRA) para tareas verticales: al ser Apache 2.0 y 260M de parametros, puede adaptarse en una unica GPU consumer a clasificacion, resumen o extraccion.
- Investigacion en entrenamiento de modelos pequenos: es un caso practico de CPT con transplante de tokenizador, WSD y mezclas de datos verificables.
- Prototipado de asistentes de codigo Python en entornos limitados: el modelo genera continuaciones de codigo y puede servir de base antes de incorporar datos de instrucciones.
- Generacion de problemas y ejercicios aritmeticos: la capacitacion programatica da una base solida para construir entornos sinteticos de matematicas.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines con llama.cpp, Ollama o vLLM usando GGUF cuantizados en hardware modesto.

## Benchmarks y rendimiento

Evaluacion base en 0-shot. `avg5 BPB` se mide sobre cortes fijos de validacion (16 documentos x 3000 bytes) de Wikipedia RU/EN/FR, FineWeb2-HQ RU, FineWeb-Edu EN, CulturaX RU/EN/FR y Stack-Edu Python. Los benchmarks estandar usan `lm-evaluation-harness` en 0-shot (`acc_norm` en HellaSwag, ARC-Easy y PIQA).

| Etapa | Tokens totales | BPB avg5 | HellaSwag EN | HellaSwag RU | HellaSwag FR | ARC-Easy | PIQA | bench_math (2200) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.2 Pro Base (16k) | 31.0B | 0.879 | 28.81% | 27.25% | 28.25% | 39.18% | 57.73% | 47.2% |
| 2.25 CPT fase 1 | 32.8B | 0.891 | - | - | - | - | - | 43.9% |
| 2.25 CPT fase 2 | 34.5B | 0.848 | 29.21% | - | - | - | - | 58.9% |
| 2.25 CPT fase 3 | 39.1B | 0.811 | 30.75% | - | - | 46.68% | 63.11% | 76.7% |
| 2.25 CPT final | 43.7B | 0.798 | 31.26% | 29.08% | 30.55% | 46.84% | 62.79% | 77.1% |

Ademas, el modelo reporta un 78,33% (2350/3000) en una prueba heredada de aritmetica con numeros hasta 100.000 millones, con el 100,0% (750/750) en `+`, `−`, `×` hasta 5000 y el 99,87% (749/750) en sumas hasta 100.000 millones.

## Requisitos de hardware

- VRAM estimada en `fp16`: aproximadamente 0,6 GB para los 293M de parametros mas la memoria de activaciones; con cuantizacion `Q4_K_M` baja a unos 0,2-0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU.
- Entrenamiento o ajuste completo: cabe en GPUs como la RTX 3090/4090 con optimizador en 8 bits; en `fp16` puro con AdamW los 293M de parametros requieren del orden de 2-3 GB de estado del optimizador mas activaciones.
- Opciones de despliegue: `llama.cpp`, LM Studio, Ollama (a traves de GGUF), transformers con `safetensors` y vLLM para servidores.
- Rendimiento y latencia: la card reporta hasta 157.000 tokens/s con TPU v5e-8 durante el entrenamiento y reduce el numero de tokens entre un 9 y un 13% respecto al tokenizador de 16k en RU/EN/FR. No se publican latencias de inferencia.
- El repositorio ocupa 2,8 GB, lo que incluye el conjunto completo de GGUF y safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dpp-gpt V2.25 Base | 260M | 8192 | RU/EN/FR | Apache 2.0 | Modelo base con capacitaciones aritmeticas y de traduccion |
| dpp-gpt V2.2 Base | 260M | 8192 | RU/EN/FR | Apache 2.0 | Version previa con vocabulario de 16k y 31B de tokens |
| dpp-gpt V2.25 Pro | 260M (no disponible en detalle) | no disponible | RU/EN/FR | Apache 2.0 | Variante con chat y RL de la misma familia |

## Limitaciones y advertencias

- Modelo base sin fine-tuning conversacional: puede repetir texto, no sigue instrucciones y no mantiene conversaciones coherentes sin ajuste posterior.
- Riesgo de alucinacion alto en tareas factuales abiertas: el tamaño y la mezcla orientada a matematica y codigo limitan la cobertura de conocimiento.
- Cobertura limitada a ruso, ingles y frances; no esta destinado a otros idiomas.
- La ventana de 8192 tokens es pequena para contextos largos en produccion.
- Durante la etapa intermedia del transplante de tokenizador se observo un retroceso temporal de BPB (de 0,879 a 1,496), recuperado tras 3.500M de tokens adicionales; los checkpoints intermedios no se recomiendan.
- Los benchmarks de razonamiento comun (HellaSwag, PIQA) estan en rangos bajos para el tamaño del modelo; la fortaleza declarada se concentra en aritmetica, letras y traduccion.
- Licencia Apache 2.0 permite uso comercial; el autor no ofrece garantias de calidad ni soporte.
- Los resultados de benchmark son reportados por el autor y no han sido replicados externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-base-260m
- Modelo base: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-base-260m
- Variante Pro (chat y RL): https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.25-Pro-260m
