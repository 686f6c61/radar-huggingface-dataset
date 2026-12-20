# DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_M-GGUF

## Resumen
DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_M-GGUF es una cuantizacion experimental del modelo de razonamiento DeepSeek-R1-Distill-Llama-8B, publicada por DuoNeural Research Lab. Se trata de un checkpoint GGUF de aproximadamente 2,70 bits por peso (2,75 GiB) que comprime el modelo base de 8.030.261.312 parametros hasta un tamano de repositorio de 2,9 GB, manteniendo la capacidad de generar cadenas de razonamiento internas mediante etiquetas think.

El modelo hereda la arquitectura Llama de 32 capas con atencion GQA 32:8, FFN SwiGLU y RoPE con ventana de 128k del modelo base, y aplica una metodologia propietaria denominada Generalized Thouless-Anderson-Palmer (G-TAP v3) basada en mecanica estadistica de vidrios de spin. El objetivo declarado es reducir el ruido de discretizacion que se acumula de forma multiplicativa a lo largo de las trazas de razonamiento extensas, preservando las cuencas de atraccion del razonamiento en modelos de test-time compute.

Es relevante ahora porque propone una via para ejecutar modelos de razonamiento de 8B en GPUs de consumo con un presupuesto de VRAM muy reducido (del orden de 3 GB de pesos), aunque el propio autor lo marca como un artefacto de investigacion pendiente de verificacion empirica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama (32 capas, GQA 32:8, FFN SwiGLU, RoPE 128k) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k en el modelo base (ejemplos de uso con -c 8192) |
| Tipos de cuantizacion | GGUF IQ2_M (~2,70 bpw, 2,75 GiB) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo deepseek-ai/DeepSeek-R1-Distill-Llama-8B, que a su vez es un destilado de DeepSeek-R1 sobre la arquitectura Llama-3.1-8B. La arquitectura conserva 32 capas transformer con atencion con query grouping 32:8, FFN SwiGLU y embeddings rotatorios RoPE con soporte de hasta 128k tokens de contexto.

La innovacion declarada por el autor es el marco G-TAP v3 (Generalized Thouless-Anderson-Palmer), que modela los pesos como vidrios de spin inmersos en campos de cavidad de activacion. El metodo resta el termino de reaccion de Onsager, definido como Omega_i = (1/d)(||H~_i,:||_2^2 - H~_ii^2), y proyecta las actualizaciones de parametros en el semiespacio contractivo de Lyapunov (Re(lambda(S)) <= -delta). El autor afirma que este tratamiento amortigua el ruido de retroaccion y preserva los atractores de razonamiento durante secuencias de pensamiento largas. No se documentan en la informacion disponible detalles sobre el dataset de calibracion, el numero de tokens de entrenamiento ni si se empleo RLHF o DPO en esta etapa (el destilado del modelo base ya incorpora el entrenamiento de razonamiento de DeepSeek-R1).

## Capacidades
- Generacion de texto conversacional con formato nativo de prompt de DeepSeek-R1 (begin of sentence, User, Assistant y etiqueta think de apertura).
- Razonamiento en cadena de pensamiento (chain-of-thought) con trazas de pensamiento internas; el autor reporta una longitud media de traza de 412,6 tokens y una tasa de cierre de la etiqueta think del 84,0%.
- Resolucion de problemas matematicos de nivel escolar (GSM8K con CoT nativo) y de competicion tipo olimpiada.
- Generacion de codigo Python, evaluada por ejecucion AST en el conjunto de pruebas del autor.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por el modo de pensamiento, sin documentacion especifica de integracion con frameworks de agentes.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Razonamiento matematico asistido en entornos educativos o de investigacion: el modelo puede generar derivaciones paso a paso con la etiqueta think activada, util para explicar soluciones de problemas algebraicos o de competicion en un entorno local con poca VRAM.
- Generacion de codigo en pipelines de desarrollo local: al ser un GGUF de ~2,75 GiB, puede servirse con llama-server en una estacion de trabajo y usarse como asistente de autocompletado o generacion de scripts Python con contexto de 8k tokens.
- Prototipado de agentes de razonamiento en hardware de consumo: permite experimentar con cadenas de pensamiento largas y decodificacion especulativa o test-time compute en una RTX 4080 Super o similar, sin depender de APIs externas.
- Evaluacion de metodos de cuantizacion extrema: sirve como banco de pruebas para comparar tecnicas PTQ sub-3 bits (G-TAP frente a IQ2 estandar) midiendo perplejidad, tasa de cierre de la etiqueta think y precision en GSM8K.
- Despliegue en entornos con restricciones de memoria: aplicaciones embebidas o contenedores con GPU de 4-8 GB donde un modelo de 8B en FP16 no cabe, pero una cuantizacion IQ2_M si.
- Analisis de trazas de razonamiento: el modelo permite estudiar el fenomeno de deriva de pruebas y bucles repetitivos en cadenas de pensamiento, documentado por el autor como motivacion del metodo.
- Servicio de chat local con llama-server: el autor proporciona comandos de despliegue con llama-server en el puerto 8080, contexto de 8192 y offload completo a GPU (-ngl 99), adecuado para demos y pruebas internas.

## Benchmarks y rendimiento
Los datos siguientes provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; el propio autor los etiqueta como pendientes de validacion empirica.

| Metrica | Resultado | Notas |
|---|---|---|
| Perplejidad en holdout continuo (131k tokens) | 3,7402 | Metrica del autor |
| GSM8K con CoT nativo | 18/25 (72,0%) | Muestra pequena (25 items) |
| Matematicas de olimpiada | 4/10 (40,0%) | Muestra pequena (10 items) |
| Ejecucion AST de codigo Python | 1/10 (10,0%) | Muestra pequena (10 items) |
| Longitud media de traza de pensamiento | 412,6 tokens | Tasa de cierre de etiqueta think: 84,0% |
| Throughput de decodificacion | 171,5 t/s | NVIDIA GeForce RTX 4080 Super 32 GB |

No se han publicado resultados de benchmarks comparativos con MMLU, HumanEval u otros estandares en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,75 GiB de pesos en IQ2_M; con overhead de contexto (8k-32k tokens) y buffers de atencion, el consumo tipico se situa en el rango de 3,5-5 GB.
- GPU recomendadas: el autor valida el modelo en una NVIDIA GeForce RTX 4080 Super de 32 GB (nota: la RTX 4080 Super comercial tiene 16 GB; la cifra de 32 GB figura tal cual en la model card). Cualquier GPU con 6-8 GB de VRAM o mas deberia poder ejecutarlo con offload completo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (llama-cli y llama-server documentados por el autor), y por compatibilidad de formato GGUF, teoricamente Ollama o LM Studio; no se documenta soporte especifico para vLLM o TGI.
- Latencia y throughput: 171,5 tokens/s de decodificacion en RTX 4080 Super segun el autor; no se reporta latencia de primer token ni throughput con contexto largo.
- Parametros de muestreo sugeridos por el autor: temperatura 0,6, top-p 0,95, -n 2048, -c 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| DuoNeural DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_M | 8,03B | 128k (base) | IQ2_M (~2,70 bpw) | GSM8K 72,0% (n=25), 171,5 t/s en RTX 4080 Super | other |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8,03B | 128k | BF16 original | no disponible en esta ficha | MIT (segun el modelo base, no verificada aqui) |
| Cuantizaciones GGUF IQ2_M estandar de Llama-3.1-8B | 8,03B | 128k | IQ2_M | no disponible | Llama 3.1 Community License |
| DeepSeek-R1-Distill-Qwen-7B | ~7,6B | 128k | BF16 / GGUF | no disponible en esta ficha | MIT (segun el modelo base, no verificada aqui) |

La comparativa se limita a datos estructurales; no hay cifras de benchmarks homogeneas publicadas en la informacion disponible para establecer una comparacion cuantitativa fiable frente a las cuantizaciones estandar.

## Limitaciones y advertencias
- Estado experimental: el autor marca explicitamente el checkpoint como "Pending Further Verification / Empirical Validation"; no debe tratarse como un modelo validado para produccion.
- Muestras de evaluacion muy pequenas: GSM8K con 25 items, olimpiada con 10 y codigo con 10; los porcentajes tienen una incertidumbre estadistica muy alta.
- Tasa de cierre de la etiqueta think del 84,0%: aproximadamente uno de cada seis trazados no cierra la etiqueta, lo que puede provocar generaciones truncadas o bucles en aplicaciones que dependan del formato.
- Cuantizacion sub-3 bits: la precision en tareas de codigo (10,0% en AST) y matematicas de olimpiada (40,0%) es baja, coherente con la perdida esperada a ~2,70 bpw; el modelo puede degradarse en tareas que no sean GSM8K.
- Riesgo de alucinacion: inherente a los modelos de razonamiento destilados y agravado por la cuantizacion agresiva; las derivaciones matematicas o de codigo deben verificarse.
- Licencia "other": las condiciones exactas no estan documentadas en la informacion disponible; es imprescindible revisar los terminos del modelo base DeepSeek-R1-Distill-Llama-8B antes de cualquier uso comercial.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera del ingles y el chino del modelo base.
- Dependencia del formato de prompt nativo: sin la plantilla exacta (begin of sentence, User, Assistant y etiqueta think de apertura) el modo de razonamiento no se activa correctamente.
- Metodologia G-TAP no replicada: las afirmaciones teoricas sobre vidrios de spin y espacios de Lyapunov no cuentan con validacion independiente en la informacion disponible.
- Inconsistencia en la model card: se cita una "RTX 4080 Super 32GB", cuando la RTX 4080 Super comercial tiene 16 GB; conviene tratar las cifras de throughput con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DuoNeural/DeepSeek-R1-Distill-Llama-8B-GTAP-v3-IQ2_M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Perfil del autor: https://huggingface.co/DuoNeural
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Blog o documentacion tecnica de G-TAP v3: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
