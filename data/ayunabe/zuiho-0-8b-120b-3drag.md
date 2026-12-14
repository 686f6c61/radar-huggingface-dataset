# ayunabe/ZUIHO-0.8B-120B-3DRAG

## Resumen
ZUIHO-0.8B-120B-3DRAG es un modelo de lenguaje causal en japones publicado por el desarrollador independiente ayunabe bajo licencia Apache 2.0. Se presenta como la version con mayor puntuacion de la familia ZUIHO, con un 60,27 % de macro oficial en benchmarks japoneses y una perplejidad de 22,93 en un conjunto Wiki-40 no visto. El modelo combina un transformer pequeno de aproximadamente 949 millones de parametros con un sistema de recuperacion volumetrica denominado 3D-RAG que anade memoria externa de 120.000 millones de slots INT8 distribuidos en tres estratos verticales.

La propuesta tecnica es poco convencional: el autor describe el entrenamiento como "from-scratch" y "zero-backprop", es decir, sin retropropagacion clasica, apoyandose en mecanismos de lookup hash y calibracion PMI condicionada por dominio. El resultado se distribuye en formato estandar `safetensors` de 1.206,84 MB (606 tensores), con paridad casi exacta respecto al archivo original `.zuipo` (diferencia maxima de 0,01126099). Es relevante porque demuestra un enfoque alternativo para dotar a modelos pequenos de conocimiento factual mediante memoria externa masiva en lugar de escalar parametros.

El modelo esta orientado exclusivamente al japones, con contexto verificado hasta 8.192 tokens en una GTX 1080 de 8 GB, y una velocidad de decodificacion de 19,73 tokens por segundo mediante su kernel `enable_fast_inference()`. No se han publicado resultados en benchmarks estandar internacionales como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 3D-RAG volumetrico (lookup hash INT8 multi-estrato) y Math Micro-RAG |
| Parametros totales | 948.867.472 (aproximadamente 0,95B) |
| Parametros activos | no disponible (no es MoE; la memoria 3D-RAG son slots de lookup, no parametros densos) |
| Longitud de contexto | Verificado hasta 8.192 tokens (T = 4.096 con 3,26 GB; T = 8.192 con 4,89 GB en GTX 1080) |
| Tipos de cuantizacion | Pesos en 8-bit con super-celulas int64 (GaussBell-SH4 16-in-1); safetensors de 1.206,84 MB frente a 2.440 MB en FP16 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con `trust_remote_code=True`; origen `.zuipo` |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal de aproximadamente 0,95B parametros combinado con un modulo de recuperacion externa llamado 3D-RAG. Este modulo organiza 120.000 millones de slots INT8 en tres estratos Z independientes de 40.000 millones cada uno, ubicados en las capas L6, L12 y L18, con ocupaciones del 99,95 %, 99,99 % y 100,00 % respectivamente. La recuperacion se realiza mediante hashing de n-gramas y una suma normalizada por 1/Z para reducir colisiones. Adicionalmente incorpora un Math Micro-RAG de 4.096 slots en la capa L20 (2,53 MB) entrenado sobre 25.000 problemas matematicos japoneses.

El entrenamiento se describe como "from-scratch" y "zero-backprop", sin detallar el numero exacto de tokens ni la composicion completa del dataset. Los conjuntos de datos citados son `wikimedia/wikipedia`, `izumi-lab/wikipedia-ja-20230720` y `yamaTK/japanese-math-synthetic-108k`. La calibracion de salida emplea Domain-Conditional PMI (DC-PMI) con lambda = 0,72, que resta un termino de log-probabilidad condicionado por dominio para corregir sesgos de frecuencia. Los pesos se almacenan en super-celulas int64 con dequantizacion mediante tabla LUT SH4.

## Capacidades
- Generacion de texto en japones con modo conversacional y causal-LM.
- Razonamiento de sentido comun y resolucion de tareas tipo Winograd en japones (JCommonsenseQA, XWinograd-JA).
- Recuperacion factual mediante memoria externa 3D-RAG de 120.000 millones de slots.
- Razonamiento matematico basico apoyado en el Math Micro-RAG de 25.000 problemas japoneses.
- Contexto largo verificado hasta 8.192 tokens.
- Inferencia rapida mediante `enable_fast_inference()` con decodificacion a 19,73 tok/s en GTX 1080.
- Calibracion DC-PMI para ajuste de puntuaciones en dominios especificos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso
- Respuesta a preguntas de cultura general en japones: el modelo puede responder consultas factuales apoyandose en la memoria 3D-RAG de 120.000 millones de slots, adecuado para dominios donde el conocimiento enciclopedico japones es prioritario.
- Asistente conversacional en japones para entornos con GPU de gama baja: al caber en 3,26 GB a 4.096 tokens, puede desplegarse en una GTX 1080 de 8 GB para chatbots de atencion en japones.
- Resolucion de problemas matematicos escolares en japones: el Math Micro-RAG de 4.096 slots y 25.000 problemas permite abordar ejercicios de nivel basico-medio con vocabulario tecnico japones.
- Evaluacion de modelos japoneses en investigacion: su desglose transparente de metricas (closed-book, DC-PMI, hibrido) lo hace util como referencia reproducible en estudios de calibracion PMI.
- Procesamiento de documentos largos en japones: con contexto verificado de 8.192 tokens puede resumir o extraer informacion de articulos y transcripciones extensas.
- Experimentacion con arquitecturas de memoria externa: investigadores pueden estudiar el mecanismo 3D-RAG y la dequantizacion GaussBell-SH4 como alternativa a escalar parametros densos.
- Despliegue en entornos con restricciones de VRAM: su tamano de 1,2 GB en safetensors permite iterar rapido en portatiles con GPU consumer para prototipos en japones.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro oficial (hibrido 120B 3D-RAG + ExtRAG + DC-PMI) | 60,27 % | Metrica principal declarada por el autor |
| JCommonsenseQA (1.119) | 66,85 % | En configuracion hibrida |
| XWinograd-JA (959) | 53,70 % | En configuracion hibrida |
| Macro closed-book `byte_norm` | 52,59 % | JCSQA 51,47 % / XWinograd 53,70 % |
| Macro closed-book + DC-PMI | 58,98 % | Calibracion DC-PMI con lambda = 0,72 |
| Perplejidad Wiki-40 no visto | 22,93 | 22,15 en FP32 |
| Velocidad de decodificacion | 19,73 tok/s | GTX 1080 8 GB con `enable_fast_inference()` |

No se han publicado resultados de benchmarks internacionales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,2 GB para los pesos en 8-bit; 3,26 GB a 4.096 tokens y 4,89 GB a 8.192 tokens en GTX 1080.
- GPU recomendadas: GTX 1080 de 8 GB es suficiente segun el autor; cualquier GPU con al menos 6-8 GB de VRAM deberia poder ejecutarlo.
- Cabe en GPU consumer: si, verificado en GTX 1080 de 8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `enable_fast_inference()`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,73 tokens por segundo en decodificacion sobre GTX 1080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZUIHO-0.8B-120B-3DRAG | 0,95B + 120B slots 3D-RAG | 8.192 verificado | Transformer + memoria externa hash | Apache 2.0 | Hugging Face |
| Modelos japoneses densos de ~1B | no disponible | no disponible | Transformer denso | variable | Hugging Face |
| Modelos japoneses de ~7B | no disponible | no disponible | Transformer denso | variable | Hugging Face |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias
- Modelo exclusivamente en japones: no soporta castellano ni otros idiomas de forma fiable.
- Entrenamiento "zero-backprop" y metodologia no estandar: la reproducibilidad y la generalizacion fuera de los benchmarks declarados no estan verificadas de forma independiente.
- Riesgo de alucinacion: la recuperacion por hashing de n-gramas puede devolver slots irrelevantes ante entradas fuera de distribucion.
- Las metricas de 60,27 % corresponden a una configuracion hibrida con RAG externo de 100K entradas y DC-PMI; el rendimiento closed-book es notablemente inferior (52,59 %).
- No hay resultados publicados en benchmarks internacionales (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion con modelos mainstream.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; auditar antes de usar en produccion.
- Contexto maximo verificado de 8.192 tokens; no se garantiza comportamiento estable mas alla.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion independiente aconseja pruebas propias antes de desplegar.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de incidencias reportadas.

## Enlaces
- Hugging Face: https://huggingface.co/ayunabe/ZUIHO-0.8B-120B-3DRAG
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Wikipedia JA 2023: https://huggingface.co/datasets/izumi-lab/wikipedia-ja-20230720
- Dataset matematicas japonesas sinteticas: https://huggingface.co/datasets/yamaTK/japanese-math-synthetic-108k
