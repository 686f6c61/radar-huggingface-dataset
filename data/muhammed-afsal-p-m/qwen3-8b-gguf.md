# muhammed-afsal-p-m/Qwen3-8B-GGUF

## Resumen

Qwen3-8B-GGUF (imatrix) es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-8B, publicada por el usuario muhammed-afsal-p-m. El modelo base es un transformer denso de 8.190.735.360 parametros desarrollado por el equipo Qwen de Alibaba, disenado para generacion de texto, razonamiento con modo thinking, tool calling y conversacion multilingue en 19 idiomas. Esta version GGUF resuelve el problema de desplegar el modelo en hardware de consumo mediante cuantizacion por importancia (imatrix) calculada a partir del modelo BF16 original.

La relevancia de esta publicacion radica en su rigor metodologico: cada fichero cuantizado se ha medido contra el BF16 original mediante perplejidad, divergencia KL y tasa de mismo token superior, ademas de pruebas funcionales de thinking on/off y tool calling en cada variante. Se incluyen tanto K-quants estandar como I-quants, cubriendo desde GPUs de 6 GB hasta 12 GB o mas.

El repositorio ocupa 38,9 GB e incluye siete cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M), con licencia Apache 2.0 heredada del modelo base y compatibilidad con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa 16384 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | en, zh, hi, ml, ta, te, bn, ar, fr, de, es, pt, ru, ja, ko, vi, id, th, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8,19 mil millones de parametros. Esta publicacion no entrena el modelo, sino que lo cuantiza: parte del checkpoint BF16 original y genera una importance matrix calculada sobre 164.000 tokens de chat, codigo, matematicas, trazas de razonamiento (modo thinking) y texto multilingue, renderizados con la plantilla de chat propia de Qwen3. Esa matriz guia la asignacion de bits por peso durante la cuantizacion.

Cada fichero se ha evaluado contra el BF16 original con tres metricas: perplejidad (PPL), divergencia KL (KLD) y tasa de mismo token superior. La perplejidad del BF16 de referencia es 9,5927. Ademas, se realizaron pruebas funcionales de thinking on, thinking off y tool calling en cada cuantizacion, y pruebas de precision por idioma (ingles, malayo, hindi y codigo Python) mediante divergencia KL sobre 80 fragmentos de 512 tokens. No se dispone de informacion sobre la composicion exacta del dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo thinking activado por defecto, desactivable por peticion mediante `enable_thinking: false` o el sufijo `/no_think`.
- Tool calling / function calling verificado funcionalmente en todas las cuantizaciones.
- Razonamiento multi-paso y matematicas (evaluado con preguntas de razonamiento y matematicas en las pruebas del autor).
- Generacion de codigo y consultas SQL (incluido en las pruebas de preguntas).
- Capacidades multilingues en 19 idiomas, con medicion especifica de precision en malayo, hindi e ingles.
- Compatibilidad con APIs OpenAI-compatible mediante llama-server.
- Integracion con llama.cpp, Ollama y LM Studio.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 8 GB: la cuantizacion Q4_K_M (5,0 GB, ~7 GB de VRAM con 8K de contexto) permite ejecutar el modelo en una RTX 3070 o RTX 4060 con calidad cercana al original (KLD 0,0262, 93,18% de mismo token superior).
- Asistente de codigo en IDE o CLI: el modelo soporta tool calling y generacion de codigo; con Q5_K_M (5,8 GB) se obtiene alta calidad y 123,8 tok/s en una RTX 6000 Ada, adecuado para autocompletado y refactorizacion interactiva.
- Atencion al cliente automatizada multilingue: los 19 idiomas soportados y la ventana de contexto (configurable a 16K en llama-server) permiten gestionar conversaciones multi-turno con historial extenso en ingles, hindi, malayo, arabe o espanol, entre otros.
- Razonamiento con trazas verificables: el modo thinking permite obtener cadenas de razonamiento para tareas de matematicas o logica, y desactivarlo con `/no_think` cuando se prioriza latencia en respuestas simples.
- Procesamiento de documentacion tecnica en varios idiomas: la baja divergencia KL en malayo (0,0222 con Q4_K_M) e hindi (0,0220) indica que la cuantizacion preserva calidad en idiomas no ingleses, util para pipelines de resumen o extraccion.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/muhammed-afsal-p-m/Qwen3-8B-GGUF:Q4_K_M` permite levantar el modelo en minutos sin configuracion manual, adecuado para validar ideas antes de invertir en infraestructura.
- Evaluacion de agentes con tool calling en entornos con recursos limitados: IQ4_XS (4,6 GB, ~6 GB VRAM) mantiene tool calling funcional y 152,1 tok/s, lo que permite iterar sobre disenos de agentes en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos proporcionados son metricas de cuantizacion contra el BF16 original:

| Cuantizacion | Tamano | Bits/peso | VRAM aprox. | PPL | KLD media | Mismo token superior | Velocidad (tok/s, RTX 6000 Ada) |
|---|---|---|---|---|---|---|---|
| Q8_0 | 8,7 GB | 8,50 | ~10 GB | 9,6168 | 0,0015 | 98,14% | 89,2 |
| Q6_K | 6,7 GB | 6,57 | ~8 GB | 9,6072 | 0,0049 | 96,84% | 107,5 |
| Q5_K_M | 5,8 GB | 5,71 | ~7 GB | 9,6407 | 0,0092 | 95,75% | 123,8 |
| Q4_K_M | 5,0 GB | 4,91 | ~7 GB | 9,6697 | 0,0262 | 93,18% | 140,3 |
| IQ4_XS | 4,6 GB | 4,45 | ~6 GB | 9,8062 | 0,0353 | 92,45% | 152,1 |
| Q3_K_M | 4,1 GB | 4,03 | ~6 GB | 10,0569 | 0,0920 | 87,75% | 155,3 |
| IQ3_M | 3,9 GB | 3,80 | ~5 GB | 9,9729 | 0,1175 | 86,44% | 148,4 |

Divergencia KL por idioma (menor es mejor):

| Cuantizacion | Ingles | Malayo | Hindi | Codigo Python |
|---|---|---|---|---|
| Q8_0 | 0,0015 | 0,0011 | 0,0010 | 0,0011 |
| Q6_K | 0,0049 | 0,0033 | 0,0036 | 0,0029 |
| Q5_K_M | 0,0092 | 0,0072 | 0,0070 | 0,0053 |
| Q4_K_M | 0,0262 | 0,0222 | 0,0220 | 0,0137 |
| IQ4_XS | 0,0353 | 0,0301 | 0,0294 | 0,0185 |
| Q3_K_M | 0,0920 | 0,0840 | 0,0790 | 0,0525 |
| IQ3_M | 0,1175 | 0,0978 | 0,1012 | 0,0617 |

## Requisitos de hardware

- VRAM estimada (modelo + ~8K de contexto): Q8_0 ~10 GB, Q6_K ~8 GB, Q5_K_M ~7 GB, Q4_K_M ~7 GB, IQ4_XS ~6 GB, Q3_K_M ~6 GB, IQ3_M ~5 GB. Contextos mas largos requieren mas VRAM.
- GPU recomendadas: RTX 6000 Ada (mediciones del autor), A100/H100 para despliegues de produccion con contexto largo, RTX 4090 para Q8_0 o Q6_K, RTX 3070/4060 para Q4_K_M.
- Cabe en GPU de consumo: si, desde 6 GB (IQ4_XS, Q3_K_M, IQ3_M) hasta 8 GB (Q4_K_M, Q5_K_M) y 12 GB o mas (Q8_0).
- Opciones de despliegue: llama.cpp (probado con build b12345), Ollama (probado con 0.40.18), LM Studio y otras aplicaciones basadas en llama.cpp. Compatible con API OpenAI mediante llama-server.
- Latencia y throughput: 140,3 tok/s con Q4_K_M y 89,2 tok/s con Q8_0 en RTX 6000 Ada (temperatura 0, generacion). Las cuantizaciones mas pequenas alcanzan 148-155 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-GGUF (esta publicacion) | 8,19 B | no disponible | GGUF (7 cuantizaciones) | Apache 2.0 | Medicion de KLD por idioma y pruebas funcionales |
| Qwen/Qwen3-8B (BF16) | 8,19 B | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones GGUF de Qwen3-8B | 8,19 B | no disponible | GGUF | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de otros desarrolladores con los que comparar directamente en la documentacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones Q3_K_M e IQ3_M presentan perdida de calidad notable (KLD 0,0920 y 0,1175; mismo token superior 87,75% y 86,44%), por lo que no se recomiendan para tareas sensibles a la precision.
- Las pruebas funcionales son smoke tests (un prompt por caracteristica) que confirman que la funcionalidad opera, pero no puntuan calidad.
- La precision se mide sobre texto de Wikipedia en ingles a 512 tokens de contexto; matematicas y contexto largo no se midieron por separado.
- La incertidumbre de la medicion de perplejidad es de aproximadamente ±0,15, por lo que diferencias menores (por ejemplo Q6_K frente a BF16) son ruido estadistico.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- El modo thinking esta activado por defecto, lo que incrementa la latencia y el consumo de tokens; debe desactivarse explicitamente para respuestas rapidas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-8B.
- El repositorio tiene 0 likes y 1359 descargas en el momento de la consulta, lo que sugiere una validacion comunitaria limitada frente a cuantizaciones de organizaciones establecidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muhammed-afsal-p-m/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del pipeline de cuantizacion: https://github.com/muhammedafsalpm/qwen-gguf-quantization
- Script de comparacion de cuantizaciones: https://github.com/muhammedafsalpm/qwen-gguf-quantization/blob/main/tools/compare_quants.py
