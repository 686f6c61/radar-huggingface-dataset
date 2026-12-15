# AyAI2Team/AyAI_9B_Apex

## Resumen

AyAI_9B_Apex es un ajuste fino (fine-tune) orientado a razonamiento y matematicas del modelo base Qwen/Qwen3.5-9B, desarrollado por AyAI2Team y publicado bajo licencia MIT. Se distribuye principalmente en formato GGUF (con variantes FP16, Q8_0 y Q4_K_M) y esta disenado para deliberacion explicita mediante etiquetas think, lo que permite al modelo exponer su cadena de razonamiento antes de emitir la respuesta final.

El modelo apunta a un nicho concreto: razonamiento simbolico y matematico de competicion en hardware de consumo. Segun la model card, alcanza un 98,97 % en GSM8K (97/98 items validos tras descartar dos preguntas defectuosas) y un 86,74 % en MATH-30, con soporte declarado para mas de 43 idiomas. Su relevancia actual radica en que ofrece un rendimiento declarado de nivel competicion en un peso de 9B cuantizable a unos 5,83 GB en Q4_K_M, lo que lo hace desplegable en GPUs de gama media y baja.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor. Los datos de rendimiento son declaraciones del propio autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de 9B ajustado para razonamiento, derivado de Qwen/Qwen3.5-9B (transformer; detalles internos no disponibles) |
| Parametros totales | 9B (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la evaluacion GSM8K uso max_length=8192, pero no se especifica la ventana nativa) |
| Tipos de cuantizacion | FP16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | 43+ idiomas, entre ellos en, es, tr, de, fr, it, pt, ru, ar, zh, ja, ko, hi, nl, pl, sv, da, no, fi, cs, el, he, id, ms, th, vi, uk, ro, hu, bg, hr, sr, sk, sl, lt, lv, et, ca, eu, gl, fa, ur, bn |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se presenta como un ajuste fino "thinking-centric" entrenado mediante expansion de SFT (supervised fine-tuning) y optimizacion de precision. La model card menciona una "fase 4" denominada Apex Release, con enfasis en razonamiento visible mediante etiquetas think y matematica de competicion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovacion destacable, el autor reporta que el modelo resolvio el Problema 6 de la Olimpiada Internacional de Matematicas de 1988 (conocido por la tecnica de Vieta Jumping) mediante unos 30 minutos de deliberacion continua, aproximadamente 1.300 pasos de razonamiento, descomponiendo la prueba en cuatro lemas auxiliares. Esta prueba se ejecuto en GGUF Q8_0 con unos 10 GB de VRAM. Se trata de una evaluacion cualitativa del autor, no de un benchmark estandarizado.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso con modo thinking visible (etiquetas think).
- Razonamiento matematico avanzado, incluyendo aritmetica (GSM8K) y problemas de nivel competicion (MATH-30, IMO).
- Capacidades multilingues nativas en mas de 43 idiomas.
- Soporte de generacion de codigo: no se detalla explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo thinking y la deliberacion extendida sugieren capacidad para cadenas de razonamiento largas, aunque no se documenta integracion con frameworks de agentes.
- Compatibilidad con endpoints (tag endpoints_compatible) y evaluacion mediante lm-evaluation-harness.
- Modo de razonamiento extendido con estabilidad reportada en cadenas de mas de 1.000 pasos sin colapso de contexto ni bucles repetitivos.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo puede abordar problemas de nivel olimpiada mediante deliberacion extendida, descomponiendo la demostracion en lemas intermedios, como se reporta con el Problema 6 de la IMO de 1988.
- Tutoria matematica paso a paso: gracias al modo thinking visible, el modelo expone su razonamiento intermedio, lo que permite usarlo como tutor que muestra el proceso de resolucion y no solo la respuesta final.
- Inferencia local en hardware de consumo: con Q4_K_M (~5,83 GB) puede ejecutarse en GPUs de 6-8 GB como GTX 1060 6GB o RTX 5060 8GB, habilitando asistentes de razonamiento sin dependencia de la nube.
- Procesamiento multilingue: con soporte declarado para 43+ idiomas, es adecuado para tareas de generacion de texto y razonamiento en entornos internacionales o multilinguales.
- Evaluacion y benchmarking reproducible: al estar disponible en formatos GGUF y safetensors y ser compatible con lm-evaluation-harness, puede integrarse en pipelines de evaluacion comparativa de modelos.
- Investigacion en tecnicas de razonamiento: el modelo sirve como objeto de estudio para analizar el comportamiento de cadenas de pensamiento largas, la estabilidad numerica en cuantizacion y la descomposicion de pruebas simbolicas.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia MIT facilita su uso comercial e integracion en productos propietarios sin obligaciones de copyleft.

## Benchmarks y rendimiento

Los datos siguientes son declaraciones del autor en la model card, obtenidos con lm-evaluation-harness (local-chat-completions, 5-shot, max_length=8192 para GSM8K). No han sido verificados de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 98,97 % (97/98) | Dos preguntas descartadas por errores en el ground-truth segun el autor |
| MATH-30 | 86,74 % | 100 % en niveles 1-3; 1 error en nivel 4; 3 errores en nivel 5 |
| IMO 1988 Problema 6 | Resuelto (cualitativo) | ~30 min, ~1.300 pasos de razonamiento, 4 lemas auxiliares, en Q8_0 |

Comparativa de GSM8K en cuantizacion Q4 segun el autor:

| Modelo | Parametros | Formato | GSM8K (Q4) | VRAM |
|---|---|---|---|---|
| AyAI 9B Apex | 9B | GGUF Q4_K_M | 98,97 % | ~5,8 GB |
| Llama 3.1 405B Instruct | 405B | GGUF Q4_K_M | ~95,20 % | ~250 GB |
| Kimi-K2-Thinking | 1T (32B activos) | INT4 | 94,84 % / 94,92 % | ~628,7 GB |
| Llama 3.3 70B Instruct | 70B | GGUF Q4 | 93,00 % | ~40 GB |
| Qwen 2.5 14B Instruct | 14B | GGUF Q4 | 92,80 % | ~9,5 GB |
| Qwen 3.8 27B | 27B | GGUF Q4 | 91,00 % | ~16,5 GB |
| GPT-OSS-120B | 120B MoE | MXFP4 | ~83,00 % | ~65 GB |
| Llama 3.1 8B Instruct | 8B | GGUF Q4 | 82,50 % | ~5,5 GB |
| DeepSeek-R1-Distill-Qwen-7B | 7B | GGUF Q4 | 77,50 % | ~4,8 GB |
| Gemma 2 9B Instruct | 9B | GGUF Q4 | 72,50 % | ~6,2 GB |

Advertencia: estas cifras proceden integramente del autor del modelo y no se acompanan de logs de evaluacion reproducibles en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la model card):
  - FP16 (~18,0 GB): 20-24 GB de VRAM recomendados.
  - GGUF Q8_0 (~9,6 GB): 12-16 GB de VRAM recomendados.
  - GGUF Q4_K_M (~5,83 GB): 6-8 GB de VRAM recomendados.
- GPUs recomendadas: el autor menciona GTX 1060 6GB y RTX 5060 8GB como aptas para Q4_K_M. Para FP16 se requieren GPUs de 20-24 GB (por ejemplo, RTX 3090, RTX 4090, A5000 o superiores).
- Cabe en GPU de consumo: si, en Q4_K_M en GPUs de 6-8 GB y en Q8_0 en GPUs de 12-16 GB.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp, Ollama y otros runners GGUF; el formato safetensors permite despliegue con vLLM o TGI, aunque no se documenta explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles. El autor reporta ejecucion de cadenas de razonamiento de ~1.300 pasos en Q8_0 con ~10 GB de VRAM, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyAI 9B Apex | 9B | No disponible | 98,97 % (autor) | MIT | Hugging Face (GGUF + safetensors) |
| Qwen 2.5 14B Instruct | 14B | No disponible | 92,80 % (autor) | No disponible en la info | Hugging Face |
| Llama 3.1 8B Instruct | 8B | No disponible | 82,50 % (autor) | No disponible en la info | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible | 77,50 % (autor) | No disponible en la info | Hugging Face |
| Gemma 2 9B Instruct | 9B | No disponible | 72,50 % (autor) | No disponible en la info | Hugging Face |

Los modelos comparables de la misma clase (8B-14B) son Qwen 2.5 14B, Llama 3.1 8B, DeepSeek-R1-Distill-Qwen-7B y Gemma 2 9B. Las cifras de GSM8K de esos modelos provienen de la tabla del propio autor de AyAI 9B Apex y no de fuentes independientes. No se dispone de datos de contexto ni de licencia de los comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks (GSM8K, MATH-30) son declaraciones del autor sin verificacion independiente ni logs reproducibles en la informacion disponible.
- El resultado de GSM8K se calcula sobre 97 de 100 preguntas tras descartar dos items por errores en el ground-truth segun el autor; la metodologia de descarte no esta documentada.
- La prueba del Problema 6 de la IMO de 1988 es cualitativa y no constituye un benchmark estandarizado.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de razonamiento generativo, es esperable en tareas fuera de su dominio de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto nativa no se especifica; la evaluacion uso max_length=8192.
- El modelo esta especializado en matematicas y razonamiento; su rendimiento en otras tareas (codigo, vision, tool calling) no esta documentado.
- Licencia MIT: permisiva para uso comercial, con las obligaciones habituales de atribucion y sin garantia.
- El modelo base Qwen/Qwen3.5-9B puede tener sus propios terminos de uso; conviene revisar la licencia del modelo base antes de produccion.
- El tamano del repositorio (49,4 GB) incluye multiples formatos de pesos; no debe inferirse el tamano de un unico archivo a partir de esa cifra.

## Enlaces

- Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_Apex
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B (referenciado en la model card; enlace no verificado en la busqueda)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
