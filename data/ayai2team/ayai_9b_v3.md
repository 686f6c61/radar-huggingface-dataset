# AyAI2Team/AyAI_9B_v3

## Resumen

AyAI 9B v3 es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por AyAI2Team y publicado bajo licencia MIT. El modelo está orientado explícitamente al razonamiento paso a paso mediante cadenas de pensamiento visibles (etiquetas think) y a las matemáticas, con soporte declarado para más de 43 idiomas. Se distribuye principalmente como cuantización GGUF Q4_K_M de aproximadamente 5,83 GB, pensada para ejecución local en GPUs de consumo.

El problema que aborda es el de obtener razonamiento de calidad "clase 70B" en hardware modesto: según la model card, el modelo se entrenó en una única NVIDIA T4 de 16 GB en unos tres días y aspira a ejecutarse en una GPU de 8 GB. La propuesta de valor es por tanto la deliberación estructurada y la aritmética multilingüe en local, sin latencia de nube ni dependencia de APIs.

Arquitectura transformer heredada del backbone Qwen 3.5 de 9B (9.197.093.888 parámetros totales según safetensors), con una ventana de contexto recomendada de 8192 tokens. El repositorio ocupa 5,8 GB y acumula 531 descargas y 1 like en el momento de la consulta, lo que lo sitúa como un proyecto de nicho en fase de evolución activa (v3, con una v4 anunciada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen 3.5 9B), ajuste fino SFT orientado a razonamiento |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor recomendado en la model card; longitud nativa maxima no disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado, ~5,83 GB) |
| Idiomas soportados | 43+ (en, tr, de, fr, es, it, pt, ru, ar, zh, ja, ko, hi, nl, pl, sv, da, no, fi, cs, el, he, id, ms, th, vi, uk, ro, hu, bg, hr, sr, sk, sl, lt, lv, et, ca, eu, gl, fa, ur, bn) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf); safetensors disponible solo como referencia de parametros del modelo base |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen 3.5 9B y se somete a un proceso de ajuste supervisado (SFT) en tres fases documentadas: una fase v1 que desbloquea cadenas de pensamiento multilingues, una v2 de expansion de datos SFT de alta senal para reforzar la logica y la estabilidad en 43+ idiomas, y la v3 actual centrada en razonamiento matematico estricto y seguimiento de variables. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo menciona SFT.

La innovacion tecnica destacable es el enfasis en la deliberacion estructurada mediante etiquetas think: el modelo genera un monologo interno antes de la respuesta final, con autoverificacion. El entrenamiento se realizo en una unica NVIDIA T4 de 16 GB durante aproximadamente tres dias, lo que condiciona fuertemente el alcance del ajuste. No se documentan innovaciones de atencion (linear attention, decodificacion especulativa) propias de este ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno en mas de 43 idiomas.
- Razonamiento paso a paso con monologo interno visible mediante etiquetas think y autoverificacion antes de responder.
- Razonamiento matematico de varios pasos, con seguimiento explicito de variables.
- Capacidades multilingues nativas, incluyendo razonamiento completo en el idioma del usuario (es, ca, eu, gl, entre otros).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita mas alla del razonamiento interno.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).
- Modo thinking: si, es la caracteristica central del modelo.

## Casos de uso

- Tutoria matematica local: el modelo resuelve problemas aritmeticos de varios pasos mostrando el razonamiento en etiquetas think, util para plataformas educativas que quieran desplegar en hardware propio sin enviar datos de alumnos a la nube.
- Asistente de escritorio soberano: al caber en una GPU de 8 GB, puede integrarse en aplicaciones de escritorio que requieran privacidad total y funcionamiento offline, con contexto de 8192 tokens para conversaciones largas.
- Razonamiento multilingue en atencion al cliente: su soporte declarado de 43+ idiomas permite gestionar consultas en espanol, catalan, euskera, gallego y otros sin modelos separados por idioma.
- Generacion de explicaciones paso a paso para documentacion tecnica: el monologo interno puede exponerse o filtrarse segun el caso, util para generar tutoriales con justificacion de cada paso.
- Prototipado rapido en entornos con GPU de gama baja (GTX 1060 6 GB, RTX 5060 8 GB): permite validar pipelines de razonamiento antes de escalar a modelos mayores.
- Investigacion sobre cadenas de pensamiento: al ser un ajuste SFT pequeno con licencia MIT, sirve como base para estudiar como el SFT afecta a la estructura y calidad del razonamiento en modelos de 9B.
- Evaluacion comparativa de cuantizaciones: el unico GGUF publicado (Q4_K_M) facilita experimentos controlados sobre el impacto de la cuantizacion en tareas de matematicas.

## Benchmarks y rendimiento

Los datos publicados por el autor proceden de lm-evaluation-harness sobre GSM8K con 5-shot y max_length=8192. Existe una inconsistencia en la model card: la cabecera anuncia 94,95% (flexible-extract) y 87,21% (strict-match), mientras que la nota de evaluacion final indica 93,0% (flexible-extract) y 84,0% (strict-match) sobre una muestra de 100 preguntas con --limit 100. Se reproducen ambos valores tal como aparecen.

| Modelo | Parametros | Formato | GSM8K (Q4) | VRAM | Diferencia vs AyAI 9B v3 |
|---|---|---|---|---|---|
| AyAI 9B v3 | 9B | GGUF Q4_K_M | 94,95% (flexible) / 87,21% (strict) | ~5,8 GB | Baseline |
| Llama 3.3 70B Instruct | 70B | GGUF Q4 | 93,00% | ~40,0 GB | +1,95% |
| Qwen 2.5 14B Instruct | 14B | GGUF Q4 | 92,80% | ~9,5 GB | +2,15% |
| Qwen 3.8 27B | 27B | GGUF Q4 | 91,00% | ~16,5 GB | +3,95% |
| Llama 3.1 8B Instruct | 8B | GGUF Q4 | 82,50% | ~5,5 GB | +12,45% |
| DeepSeek-R1-Distill-Qwen-7B | 7B | GGUF Q4 | 77,50% | ~4,8 GB | +17,45% |
| Gemma 2 9B Instruct | 9B | GGUF Q4 | 72,50% | ~6,2 GB | +22,45% |
| GPT-OSS-120B (OpenAI) | 120B MoE | MXFP4 | ~83,00% | ~65,0 GB | +11,95% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, MATH-500) en la informacion disponible; la model card menciona MATH-500 solo como verificacion futura en la fase v4.

## Requisitos de hardware

- VRAM estimada: ~5,8 GB con la cuantizacion Q4_K_M publicada; ~6 GB segun el autor, suficiente para una GTX 1060 de 6 GB.
- GPU recomendadas por el autor: GTX 1060 6 GB, RTX 5060 8 GB; cualquier GPU con 8 GB o mas permite offload completo.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB de VRAM.
- Opciones de despliegue: LM Studio (documentado en la model card), llama.cpp y cualquier runtime compatible con GGUF; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.
- Entrenamiento: una unica NVIDIA T4 de 16 GB durante aproximadamente 3 dias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K Q4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AyAI 9B v3 | 9,2B | 8192 (recomendado) | 94,95% (flexible) | MIT | GGUF en Hugging Face |
| Llama 3.1 8B Instruct | 8B | No disponible en la informacion | 82,50% | Licencia Llama | Amplia, multiples formatos |
| Qwen 2.5 14B Instruct | 14B | No disponible en la informacion | 92,80% | Apache 2.0 (segun el modelo original) | Amplia, multiples formatos |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible en la informacion | 77,50% | MIT (segun el modelo original) | Amplia, multiples formatos |

La comparativa se limita a los datos que el propio autor publica; no se dispone de evaluaciones independientes de AyAI 9B v3. Los modelos alternativos tienen ecosistemas de cuantizacion y herramientas mucho mas maduros.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor y presentan inconsistencias internas (94,95% frente a 93,0% en flexible-extract; 87,21% frente a 84,0% en strict-match), ademas de basarse en una muestra de 100 preguntas de GSM8K. No hay validacion independiente.
- Riesgo de alucinacion: como todo modelo de 9B ajustado por SFT, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera de dominios matematicos.
- El ajuste se realizo en una sola T4 durante tres dias, lo que limita la profundidad del SFT y puede reducir la robustez frente al modelo base en tareas generales.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones FP16 ni otros tamanos de cuantizacion, lo que limita la evaluacion del impacto de la cuantizacion.
- El contexto recomendado es de 8192 tokens; problemas que requieran ventanas mayores pueden truncar las cadenas de pensamiento.
- El soporte de tool calling y de agentes no esta documentado, por lo que no deberia asumirse en produccion.
- El soporte multilingue de 43+ idiomas es una declaracion del autor sin evaluacion publicada por idioma.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen 3.5 9B, ya que el ajuste hereda sus obligaciones.
- El proyecto esta en fase v3 con una v4 anunciada; la API, los pesos y el comportamiento pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AyAI2Team/AyAI_9B_v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- lm-evaluation-harness (herramienta de evaluacion citada): https://github.com/EleutherAI/lm-evaluation-harness
- LM Studio (runtime documentado): https://lmstudio.ai/
- No se han encontrado en la informacion disponible papers, blogs, repositorios propios ni demos adicionales del autor.
