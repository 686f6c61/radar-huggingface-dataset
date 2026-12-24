# Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw

## Resumen

Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw es una cuantizacion de Qwen4-35B-A3B realizada con el metodo HonkQuant en formato EXL3, orientada a inferencia local con ExLlamaV3. El modelo base es un MoE multimodal (image-text-to-text) de Qwen con 35B de parametros de nombre y aproximadamente 11,73B de parametros en los pesos publicados en el Hub; esta variante comprime los pesos a un promedio de 5,00 bits por peso (bpw) con un tamano de repo de 44,3 GB y un consumo estimado de 20,4 GiB de VRAM.

La relevancia practica de esta ficha es que permite ejecutar el modelo base con menos de la mitad de memoria que su version BF16 (64,7 GiB) y por debajo de la version FP8 oficial (37,0 GiB), manteniendo una fidelidad muy cercana: PPL 7,58 frente a 7,58 del BF16 y 7,59 del FP8, con un KLD medio de 0,0294 frente al 0,0241 del FP8. Ademas conserva capacidades del modelo original como vision, decodificacion especulativa MTP-1 y atencion lineal GDN.

Es un artefacto de cuantizacion publicado el 20 de diciembre de 2026, con 35 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion temprana y poca validacion comunitaria acumulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal del modelo base Qwen/Qwen4-35B-A3B; incluye atencion completa, atencion lineal GDN, expertos compartidos y expertos enrutados; cuantizacion EXL3 (codigo `exl3`, codebook `mul1`) |
| Parametros totales | 11.726.216.832 segun metadatos de pesos completos del Hub; el modelo base se denomina 35B-A3B (nombre, no dato exacto de parametros totales del base) |
| Parametros activos | No disponible (la denominacion del base sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 5,00 bpw promedio (4,80 bpw en capas, 8,01 bpw en `lm_head`, NG8 PLE, 6,0 bpw en vision, embeddings BF16); existe variante HonkQuant 3,20 bpw del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (la licencia de la cuantizacion sigue la del modelo base Qwen/Qwen4-35B-A3B; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors con configuracion EXL3, libreria `exllamav3` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con dos tipos de atencion: atencion completa y atencion lineal GDN. Segun la tabla de receta de cuantizacion, la arquitectura contiene 50 tensores de atencion completa, 90 de atencion lineal GDN, 120 de expertos compartidos y 30.720 de expertos enrutados, ademas de un `lm_head` de proyeccion a vocabulario. Tambien incluye un modulo de vision y soporte de decodificacion especulativa MTP-1, con evaluacion especifica de aceptacion de tokens.

Esta variante no se ha reentrenado: Honkware aplica cuantizacion post-entrenamiento con el metodo HonkQuant (`honkquant_v1`) en formato EXL3. La cuantizacion es mixta por grupo: atencion completa, GDN, expertos compartidos y `lm_head` se mantienen a 8,00 bpw; los expertos enrutados se cuantizan entre 4,0 y 6,0 bpw con un promedio de 4,61 bpw; el modulo de vision queda a 6,0 bpw y los embeddings en BF16. La calibracion usa hessianos de afinidad Empirical-Bayes para MoE y un reajuste de escala en FP32 con doble hessiano. La evaluacion de fidelidad se realizo con el script oficial `exllamav3/eval/qbench.py` sobre `wikitext-2-raw-v1` (32 secuencias de 2.048 tokens, con un suelo de ruido BF16 de 0,0149) y con `eval2k` sobre 98.256 tokens. No se dispone de datos sobre composicion del dataset de entrenamiento del modelo base, numero de tokens ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino, con soporte multimodal de entrada imagen-texto a texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo, segun el tag `qwen4` y la evaluacion MTP-1 Coding del autor.
- Decodificacion especulativa MTP-1 integrada, con aceleracion medida de 1,94x en la evaluacion de aceptacion de tokens.
- Atencion lineal GDN, que reduce el coste de atencion en contextos largos respecto a atencion completa pura.
- MoE con expertos compartidos y enrutados, con cuantizacion diferenciada por grupo de modulos.
- Compatibilidad con servidores de inferencia locales mediante ExLlamaV3 y TabbyAPI, con API compatible con OpenAI.
- No se indica en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: el modelo acepta pares imagen-texto y texto generado, por lo que puede usarse para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos con imagenes.
- Chat en ingles y chino: la ventana de idiomas declarada (en, zh) permite desplegar un asistente bilingue en entornos con usuarios de ambos idiomas sin segundo modelo.
- Servidor local compatible con OpenAI: TabbyAPI expone una API HTTP compatible con OpenAI, lo que facilita sustituir un endpoint remoto por inferencia local en aplicaciones existentes.
- Generacion de codigo asistida: el modelo base tiene evaluacion de codigo con aceptacion MTP-1 y el tag `qwen4`; puede integrarse en editores o scripts de revision de codigo en local con 20,4 GiB de VRAM.
- Aceleracion de inferencia con MTP-1: en despliegues con TabbyAPI se obtiene decodificacion especulativa nativa con una ganancia medida de 1,94x en la prueba de aceptacion del autor, util para reducir latencia en tareas de generacion larga.
- Prototipado de investigacion con presupuesto de VRAM reducido: permite reproducir evaluaciones del modelo base con 20,4 GiB en lugar de los 64,7 GiB del BF16, viable en una GPU de 24 GB o en configuraciones multi-GPU de consumo.
- Despliegue con menor huella: existe una variante de 3,20 bpw de 14,6 GiB para entornos con menos memoria, con una perdida de PPL de +0,30% frente al BF16.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a fidelidad de cuantizacion frente al modelo base BF16 y FP8 oficial, no a benchmarks estandar de tareas como MMLU o HumanEval.

| Variante | VRAM | Mean KLD (menor es mejor) | Med KLD | p99 KLD | PPL (delta frente a BF16) |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 64,7 GiB | - | - | - | 7,58 |
| FP8 oficial | 37,0 GiB | 0,0241 | 0,0079 | 0,2664 | 7,59 (+0,01%) |
| HonkQuant 5.00 (este repo) | 20,4 GiB | 0,0294 | 0,0095 | 0,3315 | 7,58 (+0,01%) |
| HonkQuant 3.20 | 14,6 GiB | 0,0881 | 0,0276 | 1,0914 | 7,61 (+0,30%) |

| Variante | 2K Top-1 | KV Q6_6 KL | KV Q4_4 KL |
|---|---:|---:|---:|
| BF16 (referencia) | 100,0% | - | - |
| FP8 oficial | 97,9% | 0,0059 | 0,0080 |
| HonkQuant 5.00 (este repo) | 97,8% | 0,0067 | 0,0084 |
| HonkQuant 3.20 | 96,3% | 0,0162 | 0,0175 |

| Variante | qbench p90 KLD | eval2k Mean KL | MTP-1 Coding (acc/4) |
|---|---:|---:|---:|
| FP8 oficial | 0,0531 | 0,0072 | - |
| HonkQuant 5.00 (este repo) | 0,0655 | 0,0082 | 2,71 (1,94x) |
| HonkQuant 3.20 | 0,1865 | 0,0256 | 2,86 (1,94x) |

No se han publicado resultados de benchmarks estandar de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,4 GiB para la variante de 5,00 bpw, segun el autor; la variante de 3,20 bpw requiere 14,6 GiB; el FP8 oficial requiere 37,0 GiB y el BF16 64,7 GiB.
- GPU recomendadas: no disponibles de forma explicita en la informacion; por el consumo de 20,4 GiB, la variante de 5,00 bpw cabe en GPUs de 24 GB (por ejemplo, RTX 4090) y en GPUs de datacenter como A100, H100 o L40S con margen para la cache KV.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con 3,6 GiB de margen para cache KV y activaciones; la variante de 3,20 bpw (14,6 GiB) deja mas margen y es mas adecuada para tarjetas de 16 GB con cuidado en el contexto.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI con decodificacion especulativa MTP-1 nativa), text-generation-webui con el loader de ExLlamaV3, y la API Python directa de ExLlamaV3 con version `>= 1.7.0`.
- Despliegue con llama.cpp, Ollama o TGI: no contemplado en la informacion; el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no se publican valores absolutos; el autor reporta una aceleracion de 1,94x en la evaluacion de aceptacion MTP-1 Coding para esta variante y para la de 3,20 bpw.

## Comparativa con modelos similares

| Variante | BPW | VRAM | PPL (delta) | Mean KLD | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 16 | 64,7 GiB | 7,58 | - | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 8 | 37,0 GiB | 7,59 (+0,01%) | 0,0241 | Apache 2.0 | Publico en Hugging Face |
| Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw | 5,00 | 20,4 GiB | 7,58 (+0,01%) | 0,0294 | Apache 2.0 | Este repositorio |
| Honkware/Qwen4-35B-A3B-exl3-HQ-3.20bpw | 3,20 | 14,6 GiB | 7,61 (+0,30%) | 0,0881 | Apache 2.0 | Publico en Hugging Face |

La comparativa natural es entre las cuatro variantes del mismo modelo base; no se dispone de datos sobre modelos de otros autores con los que comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce perdida frente al BF16: el KLD medio es de 0,0294 frente al 0,0241 del FP8 oficial y el p99 de 0,3315 frente a 0,2664 del FP8.
- En la metrica MTP-1 Coding la variante de 5,00 bpw obtiene 2,71, inferior a 2,86 de la variante de 3,20 bpw; el autor no explica esta inversion, por lo que la aceleracion especulativa debe validarse en la carga de trabajo concreta.
- Solo se declaran los idiomas ingles y chino; no hay informacion sobre rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no se publica en la informacion disponible; las evaluaciones se limitan a 2K tokens (2.048 y eval2k de 98.256 tokens), por lo que el comportamiento en contextos largos no esta verificado.
- No hay soporte de tool calling, agentes o funcion calling declarado; la pipeline es `image-text-to-text` y el modelo base es de Qwen, pero las capacidades de herramientas no estan documentadas en esta ficha.
- La licencia Apache 2.0 remite a la del modelo base Qwen/Qwen4-35B-A3B; el autor indica que la cuantizacion no anade restricciones, pero conviene revisar la model card del base para condiciones de uso comercial y atribucion.
- El repositorio tiene 35 descargas y 0 likes, sin validacion comunitaria; los numeros de fidelidad son evaluaciones del propio autor y no de terceros.
- El formato EXL3 es especifico de ExLlamaV3 (`>= 1.7.0`), lo que limita el portabilidad fuera de ese ecosistema (TabbyAPI, text-generation-webui); no hay pesos GGUF ni soporte de Ollama en la informacion disponible.
- No se dispone de datos sobre sesgos, toxicidad o tasas de alucinacion especificas de esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante HonkQuant 3.20 bpw: https://huggingface.co/Honkware/Qwen4-35B-A3B-exl3-HQ-3.20bpw
- Coleccion HonkQuant: https://huggingface.co/collections/Honkware/honkquant-6b27a76180608db659ac8d97
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- HonkQuant: https://github.com/Honkware/honkquant
