# LinaTea/Qwen3.5-0.8B-Instruct-Native1M

## Resumen

Qwen3.5-0.8B-Instruct-Native1M es un checkpoint derivado del modelo instruct oficial Qwen/Qwen3.5-0.8B, publicado por el usuario LinaTea en Hugging Face. El modelo parte de la arquitectura Qwen3.5 de 852.985.920 parametros (aproximadamente 0,85 mil millones) y aplica dos modificaciones principales: la extension del contexto nativo hasta 1.048.576 tokens mediante RoPE original (rope_theta = 1e7, partial_rotary_factor = 0.25, sin YaRN) y un proceso de cuantizacion con entrenamiento (QAT) en formato W4A8, con pesos INT4 y activaciones INT8 en bloques de 32.

El checkpoint conserva la torre de vision multimodal original (153 tensores visuales identicos byte a byte al modelo oficial) y simula durante el entrenamiento una cache KV q4_0, de modo que el modelo queda adaptado a inferencia con cache KV de 4 bits. El ajuste se realizo sobre las ultimas 4 capas del transformer y la normalizacion final (unos 83 millones de parametros entrenables), manteniendo congelado el resto del tronco de texto.

Es relevante porque combina tres factores poco habituales en modelos de este tamano: contexto nativo de un millon de tokens sin tecnicas de interpolacion, cuantizacion QAT que reduce la brecha frente al modelo en bf16 (PPL de 19,24 frente a 23,73 con PTQ, sobre WikiText) y preservacion de capacidades multimodales. La licencia Apache 2.0 facilita su uso comercial, aunque el alcance real del ajuste es limitado y el autor no presenta resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Qwen3.5), con torre de vision |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (nativo, RoPE original) |
| Tipos de cuantizacion | W4A8 (pesos INT4 Q4_0 bloque 32, activaciones INT8 Q8_0 bloque 32), cache KV q4_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con una torre de vision multimodal preservada integra. La extension de contexto se logra sin YaRN, usando el RoPE original con rope_theta = 1e7 y partial_rotary_factor = 0.25, y se entreno con secuencias de 1.001.000 tokens. El proceso de QAT simula pesos Q4_0, activaciones Q8_0 y cache KV q4_0 mediante estimadores straight-through durante el entrenamiento, de modo que el checkpoint queda alineado con esa configuracion de inferencia cuantizada.

El entrenamiento es deliberadamente acotado: solo se ajustaron las ultimas 4 capas del transformer mas la normalizacion final (aproximadamente 83 millones de parametros), con el resto del tronco congelado. Los datos provienen exclusivamente del split de entrenamiento de WikiText-103, con validacion en el split de validacion del mismo corpus, usando el optimizador Adafactor durante 10 pasos sobre secuencias fragmentadas de 1M tokens. No se emplearon conjuntos de test de benchmarks.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato instruct.
- Procesamiento de imagenes gracias a la torre de vision multimodal preservada del modelo oficial.
- Generacion de codigo, segun las comprobaciones puntuales del autor.
- Formateo de tool calling / function calling, segun las comprobaciones puntuales del autor.
- Manejo de contexto muy largo (hasta 1.048.576 tokens) con calidad de perdida relativamente estable entre 262K y 1M.
- Capacidades multilingues: no disponibles como dato verificado, aunque el ejemplo de la model card usa una consulta en chino.
- No se documenta modo thinking explicito ni soporte de audio.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar libros completos, expedientes o bases de codigo de hasta un millon de tokens en una sola pasada, gracias al contexto nativo sin YaRN.
- Resumen de repositorios de codigo: util para generar descripciones de proyectos completos o identificar dependencias cruzadas en ficheros distribuidos a lo largo de un arbol de directorios grande.
- Procesamiento de imagenes con contexto textual largo: la torre de vision permite combinar capturas, diagramas o documentos escaneados con instrucciones extensas en una misma ventana.
- Prototipado en hardware limitado: al ser un modelo de ~0,85B con cuantizacion W4A8 y cache KV de 4 bits, es adecuado para entornos con poca VRAM o despliegues en CPU/GPU de gama baja.
- Extraccion de informacion estructurada de corpus largos: con tool calling se puede integrar en pipelines que consulten APIs tras leer grandes volumenes de texto.
- Experimentacion en investigacion sobre cuantizacion y contexto largo: sirve como referencia para estudiar el efecto de QAT y cache KV de 4 bits en modelos pequenos.
- Asistentes conversacionales con memoria extendida: util en escenarios donde se requiere mantener historial de conversacion muy largo sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta perdidas de validacion (NLL y PPL) sobre WikiText, que no constituyen puntuaciones de benchmark:

| Contexto | Loss | PPL |
|---|---:|---:|
| 8K | 2.9570 | 19.24 |
| 262K | 2.6880 | 14.70 |
| 1M | 2.6830 | 14.63 |

Comparativa a 8K frente al checkpoint oficial:

| Modelo | Loss | PPL |
|---|---:|---:|
| Oficial instruct, bf16 | 2.9206 | 18.55 |
| Oficial instruct, PTQ W4A8 + q4 KV | 3.1666 | 23.73 |
| Este checkpoint, QAT W4A8 + q4 KV | 2.9570 | 19.24 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,7 GB; en W4A8 con cache KV q4_0 el modelo cabe holgadamente en GPUs consumer de 4-8 GB, aunque el contexto de 1M tokens incrementa el uso de memoria por la cache KV.
- GPU recomendadas: tarjetas consumer como RTX 3060, RTX 4060 o superiores; para contextos cercanos a 1M puede requerirse mayor memoria o particionado.
- Cabe en GPU consumer: si, en la mayoria de modelos con 6 GB o mas, especialmente con cache KV de 4 bits.
- Opciones de despliegue: transformers con AutoModelForImageTextToText (segun la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Qwen3.5-0.8B-Instruct-Native1M (este) | 852.985.920 | 1.048.576 | apache-2.0 | QAT W4A8, multimodal, contexto nativo 1M |
| Qwen/Qwen3.5-0.8B (base oficial) | no disponible | no disponible | no disponible | Checkpoint original en bf16, sin QAT |
| Otros modelos de ~1B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se adaptaron las ultimas 4 capas; persiste el error de cuantizacion en las capas iniciales.
- El presupuesto de QAT fue muy reducido (10 pasos sobre WikiText), por lo que la calidad mas alla de la longitud de entrenamiento no esta garantizada.
- El autor no presenta resultados de benchmarks; las comprobaciones de identidad, codigo y tool calling son puntuales.
- Riesgo de alucinacion inherente a modelos de este tamano, agravado por el ajuste limitado.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene validar el comportamiento en el dominio concreto antes de produccion.
- El contexto de 1M tokens implica un coste de memoria y latencia elevado; no se han publicado mediciones de throughput.

## Enlaces

- Hugging Face: https://huggingface.co/LinaTea/Qwen3.5-0.8B-Instruct-Native1M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
