# HumanjavaEnterprises/Qwen3.8-27B-Bilingual-Canadian-GGUF

## Resumen

Qwen3.8-27B Bilingual Canadian es una cuantizacion GGUF del modelo Qwen/Qwen3.8-27B, publicada por HumanjavaEnterprises. No se trata de un modelo entrenado desde cero, sino de una compilacion no oficial (el propio autor lo califica como *unofficial build*) que adapta los pesos del modelo base de Qwen al formato GGUF para su ejecucion en llama.cpp sin modificaciones, con una calibracion especifica orientada al bilinguismo ingles-frances y, en particular, al frances de Quebec.

El modelo resuelve un problema concreto de despliegue: el modelo original en BF16 requiere hardware de gama alta, mientras que estas cuantizaciones permiten ejecutarlo en una unica GPU de consumo. La version por defecto Q4_K_M ocupa 15,69 GiB y, segun el autor, consume unos 16,4 GB de VRAM en Ollama con un contexto de 8k. El repositorio incluye ademas una variante Q3_K_M de 12,61 GiB para GPUs de 16 GB y un fichero v1 de 9,15 GiB para GPUs de 12 GB.

La relevancia actual reside en su enfoque de evaluacion: el autor publica comparaciones contra el original en BF16 usando el protocolo oficial COLE para benchmarks de frances quebequense, ademas de GSM8K, MGSM e IFEval en ambos idiomas, con divergencia KL por idioma. El modelo tiene 27.320.697.856 parametros totales y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.8; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 24k tokens de contexto en frances y 8k en ingles segun el autor; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (por defecto, 15,69 GiB), Q3_K_M (12,61 GiB), Q2_K_mix (solo v1, 9,15 GiB) |
| Idiomas soportados | Ingles (en), frances (fr), con calibracion adicional en frances de Quebec |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (K-quant mixes estandar de llama.cpp con importance matrix) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.8-27B original. No hay reentrenamiento de los pesos base: el proceso consiste en generar ficheros GGUF mediante mezclas K-quant estandar de llama.cpp, calibradas con una importance matrix construida a partir de texto en ingles, frances y frances de Quebec. Todos los tipos de bytes son GGUF estandar, de modo que cualquier build de llama.cpp compatible con la arquitectura Qwen3.8 puede cargar estos ficheros sin fork ni parche.

La innovacion tecnica destacable es el proceso de calibracion bilingue y la verificacion contra el modelo original en cada etapa. El autor reporta divergencia KL frente al BF16 de 0,0093 (EN), 0,0097 (FR) y 0,0093 (QC) para el fichero de 4 bits, y de 0,036-0,039 para el de 3 bits. Se descarto publicar un fichero de 2 bits de la v2 porque empezaba a repetirse en respuestas largas (2,3 % de frases repetidas frente al 0,3 % del original); el fichero v1 de 9,15 GiB es la opcion de 2 bits ajustada para mitigar ese problema. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y frances, respondiendo en el idioma del usuario.
- Razonamiento matematico: GSM8K y MGSM evaluados en ambos idiomas con resultados cercanos al original.
- Seguimiento de instrucciones: evaluado con IFEval en ingles y frances.
- Capacidades linguisticas especificas de frances de Quebec: evaluado con el protocolo COLE (QFrCoLA, QFrBLiMP, QFrCoRE, QFrCoRT).
- Respuestas largas en frances que conservan acentos y se mantienen en frances, con hasta 24k tokens de contexto en ese idioma.
- Modo thinking desactivable: la plantilla incluida arranca el turno del asistente con un bloque think vacio y el ejemplo de llama-server usa `--reasoning-budget 0`.
- Compatibilidad con el formato de chat Qwen3 (ChatML) y tokens de parada `<|im_end|>`, `<|im_start|>`, `<|endoftext|>`.
- Vision: no incluida en esta compilacion GGUF; el modelo original en BF16 si la incorpora segun la model card.
- Tool calling / function calling: no se documenta como capacidad de esta cuantizacion; las evaluaciones COLE usan el formato de respuesta de tool-call de los autores de COLE, pero no se confirma soporte general de function calling.

## Casos de uso

- Atencion al cliente bilingue en Canada: el modelo gestiona conversaciones multi-turno en ingles y frances con hasta 24k tokens de contexto en frances, lo que permite mantener historiales largos y documentacion de referencia sin perder el idioma de respuesta.
- Generacion de contenido en frances de Quebec: redaccion de textos comerciales o institucionales que requieren registro y ortografia quebequenses, respaldada por la evaluacion en QFrCoLA y QFrBLiMP.
- Asistencia matematica y educativa: resolucion de problemas aritmeticos y de razonamiento paso a paso, con GSM8K en 0,967 para el fichero de 4 bits, adecuado para tutoria automatizada en ambos idiomas.
- Despliegue en una unica GPU de 24 GB: el fichero Q4_K_M (15,69 GiB) permite servir el modelo en estaciones de trabajo con RTX 4090 o similares, sin infraestructura multi-GPU.
- Procesamiento de documentos largos en frances: resumen o extraccion de informacion de contratos y expedientes de hasta 24k tokens, manteniendo acentos y consistencia linguistica en la salida.
- Evaluacion y comparacion de cuantizaciones: el repositorio y el conjunto de evaluacion bilingual-canadian-eval permiten reproducir las metricas por fichero y comparar el impacto de la cuantizacion en tareas bilingues.
- Integracion en pipelines locales con Ollama o llama.cpp: el modelo se ejecuta con `ollama run` o `llama-server` sin parches, lo que facilita prototipos y entornos con requisitos de privacidad que impiden usar APIs en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las filas COLE usan el protocolo oficial de los autores de COLE; MGSM, GSM8K e IFEval se midieron con lm-evaluation-harness a traves de llama-server.

| Metrica | Original BF16 | v2 4-bit | v2 3-bit | v1 (2-bit) |
|---|---|---|---|---|
| COLE QFrCoLA, test (protocolo oficial) | 0,802 | 0,803 | 0,803 | 0,780 |
| COLE QFrBLiMP, dev (protocolo oficial) | 0,895 | 0,895 | 0,879 | 0,855 |
| COLE QFrCoRE, test (protocolo oficial) | 0,895 | 0,894 | 0,885 | 0,864 |
| COLE QFrCoRT, test (protocolo oficial) | 0,912 | 0,901 | 0,895 | 0,865 |
| GSM8K (5-shot, flexible) | 0,964 | 0,967 | 0,964 | 0,954 |
| MGSM EN / FR | 0,956 / 0,884 | 0,960 / 0,872 | 0,960 / 0,876 | 0,964 / 0,892 |
| IFEval EN / FR (prompt, strict) | 0,821 / 0,738 | 0,813 / 0,754 | 0,808 / 0,736 | 0,806 / 0,726 |
| KL divergence vs original, EN / FR / QC (menor es mejor) | 0 | 0,0093 / 0,0097 / 0,0093 | 0,036 / 0,039 / 0,038 | 0,091 / 0,093 / 0,091 |

## Requisitos de hardware

- VRAM estimada: 16,4 GB para Q4_K_M en Ollama con contexto de 8k (medido por el autor); 13,6 GB para Q3_K_M en las mismas condiciones; el fichero v1 de 9,15 GiB esta pensado para GPUs de 12 GB.
- GPUs recomendadas: RTX 4090 (24 GB) o superior para Q4_K_M con margen de contexto; GPUs de 16 GB para Q3_K_M; GPUs de 12 GB para el fichero v1.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas para el fichero por defecto; en GPUs de 16 GB y 12 GB con las variantes inferiores.
- Opciones de despliegue: llama.cpp (`llama-server`) y Ollama. Ollama requiere una version reciente (probado en 0.40.16); versiones anteriores no cargan la arquitectura Qwen3.8. No se mencionan vLLM ni TGI para este formato.
- Ejemplo de arranque: `llama-server -hf HumanjavaEnterprises/Qwen3.8-27B-Bilingual-Canadian-GGUF:Q4_K_M -ngl 99 -c 8192 -fa on --reasoning-budget 0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B Bilingual Canadian (este) | 27,3B | 24k FR / 8k EN | Apache 2.0 | GGUF (Q4_K_M, Q3_K_M, Q2_K_mix v1) | Cuantizacion bilingue EN/FR con calibracion en frances de Quebec |
| Qwen/Qwen3.8-27B (original) | 27,3B | no disponible | Apache 2.0 | safetensors BF16 | Referencia de calidad; incluye vision; requiere hardware de gama alta |
| Otras cuantizaciones GGUF del mismo modelo base | 27,3B | depende del build | Apache 2.0 | GGUF | Sin calibracion bilingue especifica documentada; sin datos comparativos disponibles |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una compilacion no oficial: no esta hecha ni respaldada por el equipo de Qwen, tal como indica el propio autor.
- La cuantizacion introduce degradacion: incluso el fichero de 4 bits presenta divergencia KL de 0,0093-0,0097 frente al BF16, y el de 3 bits de 0,036-0,039.
- El fichero de 2 bits de la v2 se descarto por repeticiones en respuestas largas (2,3 % de frases repetidas frente al 0,3 % del original); el v1 de 2 bits es un ajuste posterior y sus metricas COLE son inferiores.
- La ventana de contexto practica es asimetrica segun el autor: 24k en frances y 8k en ingles; no se detalla el mecanismo que explica esa diferencia.
- Solo se declaran ingles y frances; no hay informacion sobre otros idiomas.
- No se documenta soporte de vision ni de tool calling en esta cuantizacion, aunque el modelo base incluye vision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican los riesgos habituales del modelo base.
- Sesgos: no se documentan sesgos especificos en la model card.
- Requiere una version reciente de Ollama (probado en 0.40.16); versiones antiguas no cargan la arquitectura.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base y citar la procedencia no oficial.

## Enlaces

- Hugging Face: https://huggingface.co/HumanjavaEnterprises/Qwen3.8-27B-Bilingual-Canadian-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia y resultados completos: https://github.com/HumanjavaEnterprises/qwen3.8-27b-bilingual-canadian
- Resultados detallados (EVALS.md): https://github.com/HumanjavaEnterprises/qwen3.8-27b-bilingual-canadian/blob/main/EVALS.md
- Conjunto de evaluacion: https://huggingface.co/datasets/HumanjavaEnterprises/bilingual-canadian-eval
- Ollama: `ollama run vveerrgg/qwen3.8-27b-bilingual-canadian`
- Papers referenciados en los tags (arxiv): 2510.05046, 2508.16867, 2509.25664, 2510.22747
