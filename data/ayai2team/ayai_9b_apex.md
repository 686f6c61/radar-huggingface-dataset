# AyAI2Team/AyAI_9B_Apex

## Resumen

AyAI 9B Apex es un modelo de lenguaje de 9.653.104.368 parametros desarrollado por AyAI2Team como un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B. Esta orientado especificamente a razonamiento matematico y deliberacion paso a paso, con un modo de "pensamiento" visible (etiquetas think) que expone el razonamiento interno antes de la respuesta final. Se distribuye en licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

El modelo se publica en tres formatos: FP16 completo (~18 GB), GGUF Q8_0 (~9,6 GB) y GGUF Q4_K_M (~5,83 GB), lo que permite desplegarlo desde GPUs de consumo de 6-8 GB hasta estaciones de trabajo con 24 GB. Declara soporte nativo para 43 idiomas, incluyendo castellano, catalan, euskera y gallego, ademas de ingles, turco, aleman, frances, arabe, chino, japones y una larga lista de lenguas europeas y asiaticas.

Su relevancia actual radica en la relacion entre rendimiento y eficiencia: segun la model card, con cuantizacion Q4_K_M alcanza un 98,97% en GSM8K y un 86,74% en MATH-30, cifras que el autor compara favorablemente con modelos de hasta 405B parametros y con arquitecturas MoE de un billon de parametros. Estas cifras proceden exclusivamente de la documentacion del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen 3.5 9B (fine-tune) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la evaluacion usa max_length=8192) |
| Tipos de cuantizacion | FP16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | 43 idiomas: en, tr, de, fr, es, it, pt, ru, ar, zh, ja, ko, hi, nl, pl, sv, da, no, fi, cs, el, he, id, ms, th, vi, uk, ro, hu, bg, hr, sr, sk, sl, lt, lv, et, ca, eu, gl, fa, ur, bn |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) y GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte del backbone denso Qwen 3.5 9B y se presenta como un fine-tune orientado a razonamiento, entrenado mediante SFT (supervised fine-tuning) segun describe el autor en la model card ("forged through SFT expansion and precision mastery"). No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal declarada es el modo de deliberacion estructurado con etiquetas think, que hace visible el razonamiento interno antes de emitir la respuesta final, junto con un enfasis en precision aritmetica y resolucion de problemas de competicion.

El modelo se distribuye en tres niveles de precision (FP16, Q8_0 y Q4_K_M) y el autor afirma que el rendimiento se mantiene estable en las versiones cuantizadas, presentando los resultados de benchmarks directamente sobre la variante Q4_K_M. No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional multi-turno en 43 idiomas.
- Razonamiento matematico paso a paso con modo de pensamiento visible (etiquetas think).
- Resolucion de problemas aritmeticos y de competicion (GSM8K, MATH niveles 1-5).
- Razonamiento de multiples pasos con deliberacion explicita antes de responder.
- Soporte multilingue amplio, incluyendo castellano, catalan, euskera y gallego.
- Capacidad de ajuste fino posterior (formato FP16 disponible para research y fine-tuning).
- Etiquetado como endpoints_compatible, lo que sugiere compatibilidad con APIs de inferencia tipo chat completions.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes autonomos en la informacion disponible.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede descomponer problemas de aritmetica y algebra en pasos intermedios visibles gracias a las etiquetas think, lo que permite al estudiante seguir el razonamiento y detectar donde se produce un error.
- Generacion de soluciones verificables en plataformas educativas: con un 98,97% declarado en GSM8K, es adecuado para corregir ejercicios de primaria y secundaria con explicacion del procedimiento.
- Asistente de razonamiento en local para entornos con requisitos de privacidad: la variante Q4_K_M (~5,83 GB) cabe en una GTX 1060 de 6 GB o una RTX 5060 de 8 GB, permitiendo desplegar el modelo sin conexion a la nube y sin enviar datos a terceros.
- Procesamiento multilingue de documentacion tecnica: al cubrir 43 idiomas, puede resumir, traducir o reformular textos en castellano, catalan, euskera, gallego y otras lenguas europeas dentro de un mismo pipeline.
- Prototipado rapido de aplicaciones de razonamiento: la licencia MIT y los formatos GGUF permiten integrar el modelo en entornos de investigacion y productos comerciales sin negociacion de licencia.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar FP16, Q8_0 y Q4_K_M del mismo modelo, sirve como caso de estudio para medir la degradacion de rendimiento entre precisiones en tareas de matematicas.
- Generacion de explicaciones didacticas paso a paso: el modo de pensamiento visible facilita producir material formativo donde se muestra el proceso, no solo el resultado.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. La evaluacion se realizo con lm-evaluation-harness (local-chat-completions, 5-shot, max_length=8192) sobre la variante Q4_K_M.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| GSM8K | 98,97% (97/98 validos) | 2 preguntas descalificadas por errores en el ground-truth segun el autor |
| MATH-30 | 86,74% | 100% en niveles 1-3; 1 error en nivel 4; 3 errores en nivel 5 |

Comparativa declarada por el autor en GSM8K (todas las variantes en Q4):

| Modelo | Parametros | GSM8K (Q4) | VRAM |
|---|---|---|---|
| AyAI 9B Apex | 9B | 98,97% | ~5,8 GB |
| Llama 3.1 405B Instruct | 405B | ~95,20% | ~250 GB |
| Kimi-K2-Thinking | 1T (32B activos) | 94,84% / 94,92% | ~628,7 GB |
| Llama 3.3 70B Instruct | 70B | 93,00% | ~40 GB |
| Qwen 2.5 14B Instruct | 14B | 92,80% | ~9,5 GB |
| Llama 3.1 8B Instruct | 8B | 82,50% | ~5,5 GB |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 77,50% | ~4,8 GB |
| Gemma 2 9B Instruct | 9B | 72,50% | ~6,2 GB |

No se han publicado resultados independientes que verifiquen estas cifras. La descalificacion de 2 preguntas del conjunto GSM8K y el tamano reducido del conjunto MATH-30 (30 preguntas) limitan la comparabilidad con evaluaciones estandar de la comunidad.

## Requisitos de hardware

- VRAM estimada: ~18 GB en FP16 (recomendado 20-24 GB), ~9,6 GB en Q8_0 (recomendado 12-16 GB), ~5,83 GB en Q4_K_M (recomendado 6-8 GB).
- GPU de consumo compatibles: GTX 1060 6GB y RTX 5060 8GB para Q4_K_M; RTX 4090 o similar para FP16.
- GPU profesionales: A100, H100 o L40S para FP16 con margen de contexto amplio.
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0; FP16 requiere 20-24 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors FP16; el modelo esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (Q4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyAI 9B Apex | 9,65B | no disponible | 98,97% (declarado) | MIT | Hugging Face (GGUF + safetensors) |
| Qwen 2.5 14B Instruct | 14B | 32K (estandar del base) | 92,80% (declarado) | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | 82,50% (declarado) | Llama 3.1 Community | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 32K | 77,50% (declarado) | MIT | Hugging Face |

La comparativa se basa en las cifras que el propio autor de AyAI 9B Apex atribuye a los modelos alternativos; no se han contrastado con las model cards originales. La ventaja principal declarada es la relacion rendimiento/VRAM en tareas de matematicas, con licencia MIT y pesos GGUF listos para uso local.

## Limitaciones y advertencias

- Los benchmarks (GSM8K y MATH-30) proceden unicamente del autor y no han sido verificados de forma independiente; la descalificacion de 2 preguntas de GSM8K y el tamano de 30 preguntas en MATH-30 reducen la robustez estadistica.
- No se documenta la longitud de contexto nativa; la evaluacion usa max_length=8192, pero el limite real del modelo no se especifica.
- No se detallan los datos de entrenamiento, el volumen de tokens ni el proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinacion.
- El modo de pensamiento visible puede incrementar la latencia y el consumo de tokens en produccion si no se controla la longitud de la deliberacion.
- No se documenta soporte de tool calling, function calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad.
- El rendimiento multilingue se declara por lista de idiomas, pero no se aportan benchmarks por idioma; el rendimiento en lenguas distintas del ingles y el chino puede ser inferior.
- Aunque la licencia es MIT, el modelo deriva de Qwen 3.5 9B; conviene revisar las condiciones del modelo base antes de un despliegue comercial a gran escala.
- Modelo con pocas descargas (60) y sin likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_Apex
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
