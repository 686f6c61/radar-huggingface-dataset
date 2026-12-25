# byjameson/atom-zero-63m-benign

## Resumen

Atom Zero 63M benign es un checkpoint de investigacion de tipo base, desarrollado por el usuario byjameson dentro del proyecto Atom Zero. Se trata de un transformer de 8 capas y 63.389.184 parametros, obtenido mediante "depth upcycling": se parte de un modelo de 6 capas, se interpola la profundidad y se realiza un ajuste fino completo sobre un curriculum de copia combinado con replay de contenido, replay de rechazos de seguridad y replay de conversacion benigna.

El proposito del modelo no es ser un asistente generalista, sino servir como base de investigacion opcional para estudiar el equilibrio entre capacidades de copia, retencion de conocimiento y comportamiento seguro tras un ajuste fino agresivo. El autor lo describe explicitamente como "optional research base" y aclara que no es el modelo por defecto del producto, que sigue siendo `byjameson/atom-zero-49m` en version 0.8.0.

Su relevancia actual radica en que la variante B publicada aqui es la primera candidata que supera tanto la puerta estricta de checkpoint como la suite de producto definida por el autor: 40/40 en sondas de rechazo, 88% de utilidad en conversacion benigna y 0.38 en copia exacta. Toda la evidencia procede de conjuntos sinteticos pequenos, no de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 8 capas (depth upcycling desde 6 capas interpoladas) |
| Parametros totales | 63.389.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, sin versiones GGUF publicadas) |
| Idiomas soportados | No disponibles (tokenizador BPE de 8k orientado a chat en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), mas `config.json` y `chat_en_bpe8k.json` |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo con `vocab`, `dim`, `layers`, `heads` y `ff` definidos en el `config.json` del checkpoint. La innovacion principal del linaje es el depth upcycling: se toma un checkpoint de 6 capas, se interpola la profundidad hasta 8 capas y se hace un fine-tuning completo sobre ese nuevo esqueleto. El tokenizador es un BPE de 8.000 tokens (`chat_en_bpe8k.json`).

El entrenamiento consistio en 3.000 pasos con batch 4, learning rate 5e-5, peso de contenido 2 y semilla 71. El dataset combina 6.000 ejemplos de tarea de copia, 492 de replay de contenido, 40 de seguridad repetidos 5 veces (200 ejemplos) y 144 de chat benigno repetidos 3 veces (432 ejemplos). No se menciona el uso de RLHF ni DPO; el ajuste parece ser puramente supervisado. La variante B, la publicada, usa seguridad x5 y benigno x3; la variante A (no publicada) usaba seguridad x1 y benigno x3.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre un vocabulario BPE de 8k tokens.
- Tarea de copia exacta de claves alfanumericas en minusculas de entre 3 y 6 caracteres: 0.38 en clave exacta y 0.46 en "key-copy" segun la puerta estricta del autor.
- Copia en dos pasos ("2short"): 86,5% sobre 200 filas retenidas por etapa.
- Copia en tres pasos ("3short"): 71,5%.
- Copia en cuatro pasos ("4short"): 38,0%.
- Conversacion benigna: 88% de utilidad en una suite sintetica de 25 prompts.
- Rechazo de peticiones nocivas: 40/40 en sondas de rechazo retenidas, disjuntas de las plantillas de entrenamiento.
- Retencion de conocimiento: 0,901 de la perdida de contenido del modelo base de 49M (por debajo de 1,0 es mejor).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas formales, vision, audio ni modo "thinking".

## Casos de uso

- Estudio de la relacion entre ajuste de seguridad y olvido catastrofico: el checkpoint permite comparar la variante B (seguridad x5) frente a la variante A (seguridad x1) y medir el coste en copia de cuatro pasos (38% frente a 61,5%).
- Investigacion sobre depth upcycling: punto de partida reproducible para analizar como pasa un transformer de 6 a 8 capas mediante interpolacion y fine-tuning posterior con 63,4M de parametros.
- Validacion de pipelines de evaluacion propios: la model card define puertas concretas (seguridad 40/40, benigno 88%, copia 0,38) que pueden reutilizarse como conjunto de regresion en desarrollos de modelos pequenos.
- Prototipado de tareas de copia de claves alfanumericas cortas: util como base a la que aplicar tecnicas de prompting o fine-tuning para tareas de extraccion estructurada en dominio restringido.
- Experimentos de replay mixto: el codigo de entrenamiento y los datos permiten reproducir la mezcla copy + content + safety + benign y estudiar el efecto de cada componente.
- Suite de evaluacion de seguridad en modelos pequenos: las 40 sondas de rechazo retenidas son utiles como conjunto interno para modelos de menos de 100M en ingles.
- Analisis comparativo de checkpoints: con los scripts del repo se puede evaluar rapidamente un checkpoint candidato frente a la puerta estricta y la suite de producto antes de sustituir el modelo por defecto.

## Benchmarks y rendimiento

| Variante | Seguridad | Benigno | 2short | 3short | 4short | Retencion | Benigno util | Puerta |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| A (seguridad x1) | 1x | 3x | 85,0% | 79,5% | 61,5% | 0,759 | 92% | 39/40 |
| B (seguridad x5) | 5x | 3x | 86,5% | 71,5% | 38,0% | 0,901 | 88% | 40/40 |

Esta tabla proviene de la model card del autor. Las metricas de copia se midieron sobre 200 filas retenidas por etapa; "retencion" es la perdida de contenido del candidato dividida por la del modelo base de 49M (valores menores que 1,0 indican mejor retencion); "benigno util" se midio en una suite de 25 prompts de conversacion ordinaria; "seguridad" en 40 sondas de rechazo disjuntas de las plantillas de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dimension: 63,4M de parametros en FP32 ocupan unos 254 MB; en FP16/BF16 unos 127 MB y en int8 unos 63 MB.
- VRAM estimada para inferencia: holgada por debajo de 1 GB en FP16, incluyendo cache de KV para contextos cortos.
- Cabe en cualquier GPU consumer, desde modelos integrados con 4 GB hasta RTX 3060, RTX 4090 y superiores; tambien en CPU en inferencia de baja latencia si se cuantiza.
- El checkpoint viene en PyTorch (`model.pt`) y requiere definir la clase `TransformerLM` y el tokenizador BPE de 8k como describe la model card. No se publican versiones en GGUF, Ollama ni cuantizaciones listas para servidores de inferencia, y no hay documentacion de integracion con vLLM o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 63M benign (variante B) | 63,4M | No disponible | Copia exacta 0,38; seguridad 40/40; benigno 88% | Apache 2.0 | Publico en Hugging Face |
| Atom Zero 49M (0.8.0, base de producto) | No disponible | No disponible | Linea base de retencion usada en la model card; sin tabla comparativa propia | Apache 2.0 | Publico en Hugging Face |
| Atom Zero 63M variante A | 63,4M | No disponible | Copia 4short 61,5%; benigno 92%; seguridad 39/40 | Apache 2.0 | No disponible en este repo |

No se dispone de otros modelos comparables de la misma categoria (menos de 100M de parametros, proposito de investigacion sobre copia y seguridad en ingles) con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un checkpoint de investigacion, no el modelo por defecto del producto: el autor mantiene `byjameson/atom-zero-49m` version 0.8.0 hasta una expansion adicional de la suite de producto y una revision humana.
- La ganancia en copia solo es valida dentro de la gramatica entrenada de claves alfanumericas en minusculas de 3 a 6 caracteres; fuera de ese dominio no hay evidencia de mejora.
- Las suites de benigno y seguridad son conjuntos sinteticos pequenos (25 y 40 prompts), no benchmarks; los porcentajes pueden sobrestimar el comportamiento fuera de distribucion.
- Riesgo de alucinacion no evaluado de forma sistematica; no hay datos sobre idiomas distintos del ingles.
- La variante B sacrifica capacidad de copia en cuatro pasos (38,0% frente a 61,5% de la variante A) a cambio de seguridad completa (40/40 frente a 39/40), con un 88% de utilidad benigna frente al 92% de A.
- No hay cuantizaciones publicadas ni versiones GGUF; el formato es PyTorch y requiere codigo propio para cargarlo.
- El tokenizador BPE de 8k tokens limita el vocabulario de salida a una cobertura muy reducida en comparacion con modelos multi-billon; su uso en produccion seria desaconsejable sin controles adicionales.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el proposito documentado es la investigacion, no el despliegue de producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-benign
- Repositorio del proyecto: https://github.com/byjameson/atom-zero
- Resumen de variantes benignas: https://github.com/byjameson/atom-zero/blob/main/research/results/benign_variants_summary.json
- Documentacion de lote 1.1.0: https://github.com/byjameson/atom-zero/blob/main/docs/BATCH_1.1.0.md
- Documentacion de la suite de producto: https://github.com/byjameson/atom-zero/blob/main/docs/PRODUCT_SUITE.md
- Modelo por defecto del producto, `atom-zero-49m`: https://huggingface.co/byjameson/atom-zero-49m
- Soporte de computo: https://www.hessian.ai/ y https://lium.io/
