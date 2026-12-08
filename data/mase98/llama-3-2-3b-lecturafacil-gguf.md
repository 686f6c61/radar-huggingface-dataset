# MASE98/Llama-3.2-3B-LecturaFacil-GGUF

## Resumen

Llama-3.2-3B-LecturaFacil-GGUF es la distribucion cuantizada en formato GGUF del modelo MASE98/Llama-3.2-3B-LecturaFacil, un ajuste fino de Llama 3.2 3B orientado a la adaptacion de textos en castellano al estandar de Lectura Facil (UNE 153101 EX). Lo publica el usuario MASE98 y su proposito concreto es reescribir fragmentos de texto para reducir su complejidad sintactica y lexica, de modo que resulten accesibles a personas con dificultades de comprension lectora. La version GGUF anade valor practico al permitir ejecutar el modelo en CPU o en GPUs de consumo mediante llama.cpp, Ollama o LM Studio, sin necesidad de infraestructura dedicada.

El modelo parte de la arquitectura transformer densa de Llama 3.2 3B, con 3.212.749.888 parametros totales, y hereda la licencia Llama 3.2 Community License. El repositorio incluye dos cuantizaciones: Q4_K_M (aproximadamente 4,8 bits por peso, 1,9 GB) y Q8_0 (8 bits, 3,2 GB). El autor ha medido el rendimiento de la version cuantizada sobre dos conjuntos de evaluacion en castellano (CLEARS y MER-TRANS del iDEM), reportando que la cuantizacion a 4 bits apenas degrada las metricas SARI y BERTScore respecto al modelo en bf16.

La relevancia actual del modelo reside en su especializacion: frente a modelos genericos que pueden simplificar texto de forma inconsistente, este ajuste fino esta orientado explicitamente a las convenciones de Lectura Facil y se distribuye en un formato ligero que facilita su integracion en herramientas editoriales, administraciones publicas o pipelines de accesibilidad documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea n_ctx=6144) |
| Tipos de cuantizacion | Q4_K_M (~4,8 bits por peso) y Q8_0 (8 bits) |
| Idiomas soportados | es (castellano) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B, un transformer denso decoder-only con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, aunque la model card del repositorio GGUF no detalla estos componentes. El proceso de cuantizacion se realizo con llama.cpp a partir del modelo fusionado en bf16, convertido previamente a F16, sin datos de calibracion. Esta ausencia de calibracion es relevante: el autor indica que la cuantizacion se hizo "sin datos de calibracion", lo que en la practica significa que las escalas de cuantizacion se derivaron de los propios pesos y no de un conjunto representativo de activaciones.

Respecto al entrenamiento del modelo original (MASE98/Llama-3.2-3B-LecturaFacil), la model card remite a la ficha del modelo base y no aporta en este repositorio datos sobre numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la evaluacion de la version cuantizada, que el autor midio sobre una NVIDIA L4 cargando el archivo Q4_K_M en transformers mediante `gguf_file`, lo que descuantiza los pesos para generar: la calidad corresponde al modelo cuantizado, pero no se midio la velocidad real de llama.cpp.

## Capacidades

- Generacion de texto en castellano orientada a la simplificacion y reescritura de fragmentos.
- Adaptacion de textos al estandar de Lectura Facil (UNE 153101 EX): reduccion de longitud de frase, simplificacion lexica y sintactica.
- Generacion conversacional mediante plantilla de chat (el ejemplo de uso emplea `create_chat_completion` con mensajes de sistema y usuario).
- Ejecucion local en CPU y GPU de consumo gracias al formato GGUF y a llama.cpp.
- Integracion con Ollama, LM Studio y llama-cpp-python.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Adaptacion de documentos administrativos: el modelo reescribe comunicaciones oficiales, notificaciones o formularios en Lectura Facil, reduciendo la longitud media de frase (el autor reporta 8,1 palabras por frase en CLEARS) para cumplir con los requisitos de accesibilidad cognitiva.
- Accesibilidad editorial: editoriales y medios pueden integrar el modelo en su pipeline de publicacion para generar versiones en Lectura Facil de articulos o notas de prensa, revisando posteriormente la salida con un editor humano.
- Material educativo adaptado: docentes y creadores de contenido pueden simplificar apuntes, guias o examenes para alumnado con dificultades de comprension lectora, aprovechando la baja latencia esperada de un modelo de 3B en cuantizacion Q4_K_M.
- Despliegue en entornos con recursos limitados: al ocupar 1,9 GB en Q4_K_M, el modelo puede ejecutarse en portatiles sin GPU dedicada mediante Ollama o llama-cpp-python, lo que permite ofrecer el servicio de simplificacion sin depender de la nube.
- Prototipado e investigacion en PLN clinico o educativo: investigadores pueden evaluar la calidad de la simplificacion en castellano sobre corpus propios sin incurrir en costes de inferencia elevados, usando la version Q8_0 como referencia casi sin perdida.
- Herramientas de lectura asistida: integracion en aplicaciones de lectura para personas con discapacidad intelectual o dificultades cognitivas, donde el modelo transforma el texto seleccionado por el usuario en una version simplificada al vuelo.
- Generacion de subtitulos o resumenes simplificados: el modelo puede condensar y simplificar transcripciones o textos largos, aunque requiere supervision por el riesgo de invencion de contenido documentado por el autor.

## Benchmarks y rendimiento

El autor publica evaluaciones de la version cuantizada sobre dos conjuntos en castellano. Las metricas se midieron cargando el archivo Q4_K_M en transformers con `gguf_file` sobre una NVIDIA L4.

| Conjunto | Version | SARI | BLEU ref. | BERTScore | Fernandez-Huerta | Palabras/frase |
|---|---|---|---|---|---|---|
| Test interno CLEARS (230) | bf16 (original) | 48,57 | 13,25 | 0,897 | 83,31 | 8,1 |
| Test interno CLEARS (230) | Q4_K_M | 48,78 | 12,24 | 0,897 | 84,08 | 8,1 |
| MER-TRANS (iDEM, 346) | bf16 (original) | 42,53 | 4,09 | 0,889 | 81,93 | 8,2 |
| MER-TRANS (iDEM, 346) | Q4_K_M | 42,32 | 4,61 | 0,892 | 80,54 | 8,2 |

La cuantizacion a 4 bits mantiene practicamente identicos SARI y BERTScore en ambos conjuntos; BLEU de referencia baja 1 punto en CLEARS y sube en MER-TRANS. No se publican resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos similares de simplificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (archivo de 1,9 GB mas overhead de contexto) y en torno a 4-5 GB con Q8_0 (archivo de 3,2 GB).
- GPU recomendadas: NVIDIA L4 (empleada por el autor para la evaluacion), asi como cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M o Q8_0 respectivamente.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas; la version Q4_K_M funciona incluso en iGPU con memoria compartida suficiente.
- Ejecucion en CPU: viable con llama.cpp, Ollama o LM Studio; el autor recomienda Q4_K_M "para portatil o CPU".
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama, LM Studio; el formato GGUF es compatible con estos entornos. No se documenta compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no midio la velocidad de llama.cpp y que la evaluacion se hizo descuantizando los pesos en transformers.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de simplificacion de texto en castellano en la informacion proporcionada. Como referencia estructural, se puede situar frente a su modelo base y a otras alternativas de la familia Llama 3.2, aunque sin datos de rendimiento comparables:

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Llama-3.2-3B-LecturaFacil-GGUF | 3.212.749.888 | no disponible | GGUF (Q4_K_M, Q8_0) | Llama 3.2 Community License | Simplificacion a Lectura Facil en castellano |
| MASE98/Llama-3.2-3B-LecturaFacil | 3.212.749.888 | no disponible | safetensors (bf16) | Llama 3.2 Community License | Modelo original sin cuantizar |
| Llama 3.2 3B Instruct (Meta) | 3.212.749.888 | 128.000 tokens (segun especificacion de Meta) | safetensors, GGUF | Llama 3.2 Community License | Generico multilingue |

No se identifican en la informacion disponible otros modelos especializados en Lectura Facil para castellano con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Riesgo de invencion de contenido: el autor advierte explicitamente que el modelo "inventa contenido si recibe frases sueltas muy cortas", por lo que no debe usarse sin supervision sobre entradas fragmentarias.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Llama 3.2, puede heredar sesgos del modelo base, pero no se aportan analisis especificos.
- Limitaciones de contexto: la longitud de contexto no se especifica en la ficha; el ejemplo de uso fija `n_ctx=6144`, lo que sugiere que el autor trabaja con ventanas de ese orden, pero no se confirma el maximo soportado.
- Limitaciones de idioma: el modelo esta orientado exclusivamente al castellano (tag `es`); no se garantiza un comportamiento adecuado en otras lenguas.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial, incluidas obligaciones de atribucion y restricciones para entidades con mas de 700 millones de usuarios mensuales; debe revisarse antes de un despliegue en produccion.
- Cuantizacion sin calibracion: el proceso se realizo sin datos de calibracion, lo que puede afectar de forma desigual a distintos tipos de entrada; el autor solo valida Q4_K_M y Q8_0 sobre dos conjuntos concretos.
- Ausencia de benchmarks estandar: no hay resultados de MMLU, HumanEval u otras pruebas generales que permitan situar el modelo frente a alternativas fuera del dominio de simplificacion.
- Madurez del repositorio: cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026; no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MASE98/Llama-3.2-3B-LecturaFacil-GGUF
- Modelo base: https://huggingface.co/MASE98/Llama-3.2-3B-LecturaFacil
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Estandar UNE 153101 EX (Lectura Facil): no disponible enlace directo en la informacion proporcionada
- Conjunto MER-TRANS (iDEM): no disponible enlace directo en la informacion proporcionada
- Conjunto CLEARS: no disponible enlace directo en la informacion proporcionada
