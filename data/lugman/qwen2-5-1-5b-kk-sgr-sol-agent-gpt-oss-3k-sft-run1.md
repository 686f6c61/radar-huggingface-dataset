# lugman/Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1

## Resumen

Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo esta especializado en la resolucion de acertijos logicos de tipo "caballeros y escuderos" (Knights and Knaves, KK), un problema clasico de razonamiento deductivo en el que cada personaje declara algo y hay que determinar quien miente y quien dice la verdad. El entrenamiento se realizo sobre 3.000 de estos acertijos con entre 3 y 5 personas, cuyas soluciones fueron reescritas por gpt-oss-120b bajo una instruccion afinada y una tecnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que el propio modelo estudiante generaria.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros totales, una ventana de contexto de 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) y licencia Apache 2.0. Su interes es acotado pero claro: sirve como banco de pruebas de como el SFT con datos reescritos por un profesor grande puede mejorar el razonamiento logico de un modelo pequeno, sin aumentar el numero de parametros. Es un artefacto de investigacion mas que un modelo de proposito general.

La relevancia actual radica en que documenta una mejora medible en tareas de razonamiento estructurado (67,6 % de acierto en KK de 3 a 5 personas) en un modelo de solo 1.500 millones de parametros, con datos sinteticos generados por un modelo mayor. No obstante, el rendimiento cae drasticamente fuera de su dominio de entrenamiento (26,3 % en KK de 6 a 8 personas, 23,8 % en MATH), lo que ilustra los limites de la especializacion estrecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estandar de transformers (por ejemplo, bitsandbytes, GGUF via conversion) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites (config `sgr-sol-run1`) |
| Semilla de entrenamiento | 3407 |
| Epocas | 3 (ramas `epoch-1` y `epoch-2` con los pesos intermedios) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). No hay innovaciones arquitectonicas propias; el cambio respecto al base es exclusivamente de pesos, fruto de un ajuste fino supervisado.

El entrenamiento consistio en SFT sobre 3.000 acertijos Knights and Knaves de 3 a 5 personas. Las soluciones objetivo no son las originales, sino reescrituras producidas por gpt-oss-120b bajo una instruccion afinada y la tecnica Surprisal-Guided Rewriting (SGR), que sesga la generacion del profesor hacia formas que el modelo estudiante encontraria mas probables, reduciendo la discrepancia de estilo entre profesor y alumno. Se entrenaron tres epocas con semilla 3407; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos intermedios. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento deductivo especializado en acertijos Knights and Knaves de 3 a 5 personas.
- Resolucion de problemas matematicos basicos (rendimiento limitado: 23,8 % en MATH).
- Generacion de codigo Python sencillo (37,8 % de pass rate en MBPP).
- Seguimiento de instrucciones de complejidad moderada (36,9 % en IFEval).
- Razonamiento de sentido comun y preguntas de opcion multiple (66,0 % en ARC-Challenge).
- Soporte de tool calling y function calling: no documentado en la model card; se desconoce si el ajuste fino preserva esta capacidad del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- **Investigacion sobre destilacion de razonamiento**: el modelo sirve como caso de estudio reproducible de como un profesor grande (gpt-oss-120b) con reescritura SGR mejora el razonamiento logico de un alumno de 1.500 millones de parametros. Util para comparar tecnicas de destilacion en entornos academicos.
- **Generacion de datos sinteticos de logica**: se puede usar para producir variantes de acertijos Knights and Knaves y ampliar datasets de entrenamiento de razonamiento deductivo, dado que el modelo ha interiorizado el formato y las convenciones del dominio.
- **Evaluacion de robustez en dominios estrechos**: util como sujeto de prueba para medir cuanto generaliza un SFT especializado fuera de su distribucion (por ejemplo, acertijos con mas personajes), comparando el 67,6 % en 3-5 personas con el 26,3 % en 6-8.
- **Tutoria educativa de logica proposicional**: en un entorno controlado, el modelo puede explicar paso a paso la resolucion de acertijos de caballeros y escuderos, siempre con supervision humana por el riesgo de alucinacion.
- **Prototipado rapido en entornos con poca VRAM**: al ser un modelo de 1.500 millones de parametros, cabe en GPUs de consumo y permite iterar sobre pipelines de razonamiento sin infraestructura dedicada.
- **Benchmark interno de tecnicas de reescritura**: equipos que investiguen Surprisal-Guided Rewriting pueden usar este modelo como linea base frente a otras variantes del mismo autor (por ejemplo, `Run1` frente a futuras ejecuciones).

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluacion, en porcentaje):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Knights and Knaves, 3-5 personas | accuracy | 67,6 |
| Knights and Knaves, 6-8 personas | accuracy | 26,3 |
| MATH | accuracy | 23,8 |
| IFEval | accuracy | 36,9 |
| ARC-Challenge | accuracy | 66,0 |
| MBPP | pass rate | 37,8 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuracion de evaluacion, por lo que no es posible cuantificar la mejora atribuible al SFT a partir de la informacion disponible.

## Requisitos de hardware

- **VRAM en fp16/bf16**: aproximadamente 3,1 GB solo para pesos; en la practica, 4-6 GB contando cache KV y overhead de runtime.
- **VRAM en cuantizacion 8 bits**: alrededor de 1,6 GB de pesos; 3-4 GB en total.
- **VRAM en cuantizacion 4 bits**: alrededor de 0,8 GB de pesos; 2-3 GB en total.
- **GPU de consumo**: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 y superiores; incluso en GPUs de 4-6 GB con cuantizacion 4 bits.
- **GPU de datacenter**: A100, H100 y L40S sobredimensionadas para este tamano; utiles solo para servir muchas replicas en paralelo.
- **Opciones de despliegue**: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1 | 1,54 B | 32.768 (heredado) | Knights and Knaves 3-5 personas | Apache 2.0 | Hugging Face (162 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Proposito general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1,54 B | 32.768 | Proposito general, base | Apache 2.0 | Hugging Face |
| Meta-Llama-3.2-1B-Instruct | 1,24 B | 131.072 | Proposito general, instrucciones | Llama 3.2 Community License | Hugging Face |

La comparativa directa con el base Qwen2.5-1.5B-Instruct es la mas relevante: mismo tamano y licencia, pero el modelo ajustado sacrifica generalidad por especializacion en un dominio logico concreto. Frente a Llama-3.2-1B-Instruct, este modelo ofrece menor contexto declarado y menor cobertura multilingue, a cambio de un rendimiento superior en acertijos KK de 3 a 5 personas (segun los datos del autor, sin comparacion directa publicada).

## Limitaciones y advertencias

- **Especializacion estrecha**: el rendimiento cae del 67,6 % al 26,3 % al pasar de 3-5 a 6-8 personas en Knights and Knaves, lo que indica poca generalizacion dentro del propio dominio.
- **Rendimiento general bajo**: 23,8 % en MATH, 36,9 % en IFEval y 37,8 % en MBPP son cifras modestas para un modelo de proposito general; no es adecuado como asistente generalista.
- **Solo ingles**: la model card declara unicamente el idioma `en`; no hay soporte multilingue documentado.
- **Riesgo de alucinacion**: en tareas fuera de su distribucion de entrenamiento (acertijos con mas personajes, matematicas, instrucciones complejas) el modelo puede producir razonamientos plausibles pero incorrectos.
- **Sesgos**: no documentados por el autor; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del base, no evaluados en esta ficha.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas; conviene verificar los terminos del dataset de entrenamiento.
- **Trazabilidad limitada**: el autor no publica comparacion con el base, numero de tokens de entrenamiento ni detalles del dataset mas alla de su identificador; la reproducibilidad es parcial.
- **Tool calling y agentes**: no documentados; no se debe asumir que el ajuste fino preserva las capacidades de function calling del base.
- **Fecha de creacion futura**: el repositorio figura creado el 2026-12-04, lo que sugiere metadatos anomalos o un error de registro; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Sol-Agent-GPT-OSS-3K-SFT-Run1
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
