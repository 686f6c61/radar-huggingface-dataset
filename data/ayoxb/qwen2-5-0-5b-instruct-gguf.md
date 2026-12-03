# Ayoxb/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es una redistribución en formato GGUF del modelo Qwen/Qwen2.5-0.5B-Instruct, publicada por el desarrollador Ayoxb (Ayoub Atidi Belbaz) como parte de un módulo de Fundamentos de la IA Generativa. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta versión se limita a convertir y cuantizar los pesos oficiales mediante llama.cpp para permitir inferencia local en CPU y en sistemas con memoria muy limitada. No introduce ningún cambio en los pesos ni en el entrenamiento: es una conversión de formato.

El modelo base es un transformer decoder-only de tipo denso con 494.032.768 parámetros (aproximadamente 0,5 mil millones), diseñado por Qwen para instrucciones conversacionales y tareas ligeras de generación de texto. Con ese tamaño, el interés práctico no está en el rendimiento bruto sino en la posibilidad de ejecutarlo en portátiles, VPS de bajo coste o entornos sin GPU, con huellas de memoria de entre 370 y 500 MiB según cuantización.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones GGUF publicadas para Qwen2.5-0.5B-Instruct con métricas de velocidad medidas en hardware concreto (Intel Core i5-12400); por otro, sirve como referencia para quienes necesitan un modelo mínimo desplegable con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 494.032.768 (0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta contexto largo, pero la cifra concreta no se detalla en la model card de esta conversion) |
| Tipos de cuantizacion | Q8_0 (8,5 bits/peso) y Q4_K_M (K-quant medium, con fallback parcial a Q5_0 y Q8_0 en 144 de 290 tensores) |
| Idiomas soportados | Espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 0,5B parametros, con atencion causal estandar y sin mezcla de expertos. Esta publicacion no reentrena ni ajusta el modelo; unicamente ejecuta la conversion `convert_hf_to_gguf.py` con `--outtype f16` y posteriormente cuantiza con `llama-quantize` a Q8_0 y Q4_K_M. Durante la conversion se incrusta automaticamente la plantilla de chat oficial ChatML (`tokenizer.chat_template`) en el fichero GGUF, de modo que el modelo conserva el formato de dialogo del original.

El proceso se realizo en un entorno Windows 11 con un Intel Core i5-12400 (6C/12T, 16 GB RAM), usando llama.cpp build `b12864` (commit `2924a0e26`), Python 3.11.9, `torch 2.15.0+cpu`, `transformers 5.24.1`, `gguf 0.19.0` y LM Studio CLI `lms` 1.3.3. Un detalle tecnico relevante es que en la cuantizacion Q4_K_M, 144 de los 290 tensores requirieron *fallback quantization* a Q5_0 y Q8_0 porque sus dimensiones no eran multiplos del super-bloque estandar de 256 pesos. No se documenta en esta publicacion informacion sobre el dataset de entrenamiento, numero de tokens, RLHF o DPO del modelo base; esos datos corresponden a la model card original de Qwen, no incluida aqui.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con plantilla ChatML.
- Respuesta a instrucciones sencillas: clasificacion, resumenes breves y asistencia puntual.
- Redaccion de textos cortos (correos, respuestas, parrafos descriptivos).
- Soporte de conversaciones multi-turno mediante el formato de chat ChatML.
- Compatibilidad con el ecosistema llama.cpp, LM Studio y servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Inferencia en CPU sin GPU, gracias a las cuantizaciones Q8_0 y Q4_K_M.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en portatiles sin GPU: con Q4_K_M (379 MB en disco, 374 MiB en carga) el modelo cabe en cualquier equipo moderno y responde a unas 25,75 t/s en CPU, suficiente para chat interactivo.
- Clasificacion y etiquetado de textos cortos: el modelo puede asignar categorias o etiquetas a mensajes, resenas o tickets en espanol e ingles dentro de un pipeline por lotes, con coste de infraestructura minimo.
- Resumenes breves de documentos: util para condensar parrafos o correos en entornos donde no se puede enviar datos a la nube, ya que la inferencia es completamente local.
- Generacion de respuestas en formularios y correos de bienvenida: la model card incluye un ejemplo explicito de redaccion de un correo profesional de bienvenida con temperatura 0.0, lo que indica su idoneidad para tareas de redaccion guiada y determinista.
- Despliegue en VPS de bajo coste: con 374-500 MiB de RAM en carga, el modelo puede convivir con otros servicios en un servidor modesto y servir una API compatible con OpenAI mediante LM Studio u otro servidor llama.cpp.
- Prototipado y docencia: al ser una conversion reproducible con versiones de software documentadas, sirve como ejemplo practico de conversion y cuantizacion GGUF en cursos y talleres de IA generativa.
- Filtrado o preprocesado en pipelines de datos: por su bajo coste, puede usarse como primer paso para normalizar, reformatear o descartar textos antes de pasarlos a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye mediciones de velocidad de inferencia en CPU sobre un Intel Core i5-12400:

| Fichero | Cuantizacion | Tamano en disco | RAM en carga | Velocidad media CPU |
|---|---|---|---|---|
| `qwen2.5-0.5b-instruct-q8_0.gguf` | Q8_0 (8,5 bits/peso) | 506,47 MB | 500,52 MiB | 23,22 t/s |
| `qwen2.5-0.5b-instruct-q4_k_m.gguf` | Q4_K_M | 379,38 MB | 373,71 MiB | 25,75 t/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU consume entre 374 MiB (Q4_K_M) y 501 MiB (Q8_0) de RAM en carga. En GPU, la huella seria del mismo orden (menos de 1 GB de VRAM).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre es suficiente; no se requiere A100, H100 ni RTX 4090. El modelo esta pensado para CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4060, etc.) e incluso en sistemas integrados sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio (CLI `lms` y servidor local en `http://localhost:1234/v1`), y cualquier servidor compatible con la API de OpenAI. La model card no menciona vLLM, Ollama ni TGI para esta conversion concreta.
- Latencia y throughput: 23,22 t/s con Q8_0 y 25,75 t/s con Q4_K_M en un Intel Core i5-12400 (6C/12T, 16 GB RAM). No se documentan mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ayoxb/Qwen2.5-0.5B-Instruct-GGUF | 494 M | No disponible | Apache 2.0 | GGUF (Q8_0, Q4_K_M) | Hugging Face, 465 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | No disponible en esta ficha | Apache 2.0 | safetensors | Hugging Face (oficial) |
| Otros modelos de ~0,5B (p. ej. familias Llama, Gemma o Phi en ese rango) | ~0,5B | No disponible | Varía segun familia | safetensors, GGUF | Hugging Face |

La comparativa se limita al modelo base y a la categoria de tamano, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas concretas. No se dispone de benchmarks que permitan una comparacion cuantitativa con otros modelos de 0,5B.

## Limitaciones y advertencias

- Capacidad de razonamiento limitada: con 0,5B parametros, el modelo es idoneo para tareas sencillas, pero no para razonamiento matematico avanzado ni generacion de bases de codigo complejas sin validacion humana (advertencia explicita del autor).
- Riesgo de alucinacion: puede inventar datos especificos o bibliografia aunque responda con fluidez en espanol.
- Cobertura idiomatica: rendimiento optimo en espanol e ingles; otros idiomas no estan garantizados.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero se debe conservar la atribucion correspondiente.
- Es una conversion de terceros, no una publicacion oficial de Qwen; para produccion conviene validar la integridad de los pesos frente al repo base.
- La cuantizacion Q4_K_M usa fallback parcial a Q5_0 y Q8_0 en 144 de 290 tensores, lo que puede introducir ligeras diferencias numericas respecto a una cuantizacion Q4_K_M pura.
- No se documentan en la informacion disponible sesgos especificos, soporte de tool calling ni garantias de contexto largo para esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ayoxb/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
