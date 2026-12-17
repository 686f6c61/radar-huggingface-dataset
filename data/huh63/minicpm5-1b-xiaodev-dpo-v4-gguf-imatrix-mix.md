# hUh63/MiniCPM5-1B-XiaoDev-DPO-v4-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-XiaoDev-DPO-v4-GGUF-imatrix-mix es un conjunto de cuantizaciones GGUF publicadas por el usuario hUh63 sobre el modelo XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled, un modelo de 1.000 millones de parametros derivado de openbmb/MiniCPM5-1B y sometido a un proceso de destilacion de razonamiento y a un ajuste posterior mediante DPO (Direct Preference Optimisation). El modelo base cubre chino e ingles y esta orientado a generacion de texto, razonamiento, instrucciones estrictas y llamadas a herramientas (tool calling) en entornos de borde y dispositivos con recursos limitados.

La relevancia de esta publicacion reside en la escalera completa de cuantizaciones (de F16 a Q2_K) generada a partir de una unica matriz de importancia (imatrix) y de una mezcla dinamica por tensor que promueve los tensores sensibles al error (embedding, proyecciones de atencion, ffn_down y output). El paquete incluye tambien una plantilla de chat sin modo de razonamiento y sumas SHA256 para verificar las descargas. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-1B; detalles internos no disponibles) |
| Parametros totales | 1B (segun el nombre del modelo y la model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (todas con imatrix y mezcla por tensor) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-1B, sobre el que XiaoDev aplico un proceso de destilacion de razonamiento (etiquetado como Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled) que combina senales de varios modelos profesores. Sobre esa base, la version DPO v4 aplica un ajuste por preferencias con LoRA de rango 16 y alpha 32 restringido a las capas 18 a 23 (q, k, v, o, gate, up, down), lo que supone 2,80 millones de parametros entrenables y deja congeladas las capas 0 a 17. El entrenamiento usa beta 0,1, tasa de aprendizaje 1e-4 con calentamiento lineal del 10 % y decaimiento coseno hasta 1e-5, acumulacion de gradiente sobre 3 pares por paso (115 pasos por epoca) y una funcion de perdida que suma la perdida logistica por pares de DPO y un 0,05 de NLL por token sobre la respuesta elegida para anclar el modelo a la politica base.

El conjunto de preferencias de v4 contiene 6173 pares, de los que se usaron 345 de entrenamiento y 36 de validacion bajo restricciones de presupuesto de CPU. Las familias sinteticas anadidas respecto a v3 son tres: seleccion multiple en chino (943 pares, respuestas de una sola letra), formato de instrucciones (1200 pares con restricciones de numero de lineas, longitud, JSON, traduccion y listas numeradas) y uso de herramientas (410 pares que ensenan a emitir llamadas, a no llamarlas cuando no procede y a responder a partir del resultado de la herramienta). El resto son pools naturales en chino e ingles, multirruido y de utilidad y rechazo seguro. Todas las cuantizaciones se derivaron del fichero F16 mediante una matriz de importancia unica y una mezcla dinamica por tensor que decide el K-quant base y promueve los tensores sensibles al error.

## Capacidades

- Generacion de texto en chino e ingles con plantilla ChatML.
- Razonamiento y respuestas a preguntas de seleccion multiple y aritmetica en chino, con supresion de divagaciones.
- Seguimiento estricto de instrucciones de formato: numero de lineas, respuestas si/no, longitud maxima, palabra unica, JSON, traduccion y listas numeradas.
- Soporte de tool calling / function calling: emision correcta de llamadas, abstenerse de llamar cuando no procede y responder a partir del resultado devuelto.
- Conversacion multirruido en chino e ingles (pares sinteticos de dos turnos).
- Modo de razonamiento conmutable: la plantilla de chat incluida fuerza `enable_thinking=false`; la model card menciona etiquetas think para el modo con razonamiento.
- Rechazo seguro ante peticiones daninas (familia hh_harmless).
- Destilacion de razonamiento a partir de modelos profesores de mayor tamano.

## Casos de uso

- Atencion al cliente en dispositivos de borde: el modelo puede gestionar conversaciones multirruido en chino e ingles con cuantizaciones de 538 a 712 MiB, adecuadas para terminales, moviles o mini-PC sin GPU dedicada.
- Asistentes de voz o agentes locales con tool calling: la familia de entrenamiento dedicada a uso de herramientas permite emitir llamadas a funciones y responder con el resultado, integrable en pipelines de automatizacion domotica o de consulta a APIs locales.
- Clasificacion y extraccion con formato estricto: las familias de formato de instrucciones ensenan a devolver JSON, respuestas si/no o listas numeradas, util para tareas de etiquetado y extraccion de datos en procesos por lotes.
- Generacion de codigo ligero y scripts: con 1B de parametros y soporte de ChatML, puede emplearse en autocompletado de scripts, generacion de comandos de shell o plantillas de configuracion en entornos con recursos limitados.
- Prototipado e investigacion de DPO: al publicarse la receta completa (LoRA r=16, beta 0,1, LR 1e-4, 115 pasos por epoca), sirve como referencia reproducible para estudiar ajustes por preferencias sobre modelos de 1B.
- Evaluacion comparativa de cuantizaciones: la escalera de PPL en chino e ingles por nivel de cuantizacion permite medir el compromiso entre tamano y calidad en aplicaciones de borde.
- Traduccion y reescritura: la familia de instrucciones incluye tareas de traduccion, y el soporte bilingue zh/en cubre casos de reescritura y resumen en ambos idiomas.

## Benchmarks y rendimiento

La model card publica una escalera de perplejidad (PPL) sobre texto retenido (8 KB de Wikipedia en chino y 8 KB de WikiText-2, contexto de 512 tokens, menor es mejor):

| Tier | Tamano | BPW | PPL zh | PPL en |
|---|---:|---:|---:|---:|
| F16 | 2066 MiB | 16,00 | 35,23 | 31,88 |
| Q8_0 | 1279 MiB | 16,00 | 35,29 | 31,93 |
| Q6_K | 1004 MiB | 16,00 | 35,26 | 32,14 |
| Q5_K_M | 798 MiB | 16,00 | 35,88 | 32,29 |
| Q4_K_M | 712 MiB | 16,00 | 36,64 | 32,84 |
| IQ4_XS | 700 MiB | 16,00 | 36,87 | 33,92 |
| Q3_K_M | 591 MiB | 16,00 | 42,52 | 35,28 |
| Q2_K | 538 MiB | 16,00 | 81,17 | 56,68 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que la seccion de resultados quedo truncada en la parte de perplejidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 538 MiB (Q2_K) y 2066 MiB (F16) de pesos; con overhead de contexto y kv-cache, el rango practico va de aproximadamente 0,8 GB a 3 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU con llama.cpp. En GPU, cualquier tarjeta con 2 a 4 GB de VRAM es suficiente (GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060). En servidores, A100 o H100 no aportan ventaja significativa para un modelo de 1B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM, y en modo CPU en equipos con 1 a 2 GB de RAM libre.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los endpoints compatibles con la API de Hugging Face estan marcados en los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Recomendacion de la model card: Q4_K_M como opcion por defecto, Q6_K para casi sin perdida, Q3_K_M si hay menos de 1 GB de RAM y Q2_K solo como emergencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-XiaoDev-DPO-v4 (este) | 1B | no disponible | zh, en | Apache 2.0 | GGUF | Destilado con DPO v4 y escalera imatrix |
| openbmb/MiniCPM5-1B | 1B | no disponible | zh, en | Apache 2.0 | safetensors (base) | Modelo base original sin ajuste DPO |
| XiaoDev/MiniCPM5-1B-...-Distilled (base de este) | 1B | no disponible | zh, en | Apache 2.0 | safetensors | Destilacion de razonamiento previa a DPO v4 |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica del modelo) | multilingue | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con soporte multilingue amplio |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparativa se limita a parametros, idiomas, licencia y formato.

## Limitaciones y advertencias

- Modelo de 1B: la capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano; la perplejidad en chino (35,23 en F16) indica un margen de mejora considerable.
- Riesgo de alucinacion: al ser un modelo pequeno destilado, puede generar hechos inexactos, especialmente en preguntas factuales fuera del dominio de entrenamiento.
- Cobertura linguistica restringida a chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- El conjunto de entrenamiento DPO es reducido en la practica (345 pares de entrenamiento y 36 de validacion de un pool de 6173), lo que limita la generalizacion del ajuste.
- Las cuantizaciones Q2_K y Q3_K_M degradan notablemente la perplejidad (81,17 y 42,52 en chino respectivamente); Q2_K esta marcada como solo de emergencia.
- El autor advierte de descargar un solo fichero, no la carpeta completa, y de verificar las sumas SHA256.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilacion pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-XiaoDev-DPO-v4-GGUF-imatrix-mix
- Modelo base (XiaoDev): https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- Modelo original openbmb/MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
