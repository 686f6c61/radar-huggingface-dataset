# kstrouseUCF/runyon-qwen3-8b-gguf

## Resumen

Runyon Qwen3-8B es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba Qwen, especializado en la generación de relatos breves imitando el estilo del escritor estadounidense Damon Runyon: Broadway de los años treinta, narración en presente por un narrador testigo, personajes con apodos, cortesía fingida y ausencia de contracciones. Lo desarrolla kstrouseUCF como proyecto de clase y lo publica en formato GGUF para su uso con Ollama y LM Studio.

El modelo no es un asistente generalista, sino una herramienta de escritura creativa con un dominio muy acotado: recibe una premisa y una longitud y produce un relato completo en la voz de Runyon. Se entrenó con QLoRA sobre 47 relatos del autor convertidos en 302 ejemplos de chat. Su interés radica en ser un caso práctico de especialización estilística con recursos mínimos (una sola GPU T4 de Kaggle, unas 1,5 horas de entrenamiento) y en documentar con honestidad sus carencias.

La arquitectura subyacente es la de Qwen3-8B (transformer denso de 8.190.735.360 parámetros). El autor declara explícitamente que el modelo capta la voz pero no las tramas, y que no alcanza el objetivo de calidad que se había fijado el proyecto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA fusionado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | GGUF Q5_K_M (recomendada, unos 5,9 GB) y Q8_0 (unos 8,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 29,1 GB con las distintas cuantizaciones) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso con atención estándar y modo de razonamiento configurable. El ajuste se realizó con QLoRA mediante Unsloth: base cuantizada a 4 bits, rango LoRA 32, alpha 32, aplicado a todas las proyecciones de atención y MLP, tasa de aprendizaje 1,5e-4, 2 épocas y secuencias de hasta 10.240 tokens. El entrenamiento completo cupo en una GPU T4 de Kaggle en aproximadamente 1,5 horas. Se conservó la época con menor pérdida de validación (época 2, 2,036).

Los datos de entrenamiento consisten en 47 relatos de Damon Runyon transformados en 302 ejemplos de chat: cada relato completo generado a partir de una premisa de una línea, más escenas y continuaciones. La pérdida se calcula únicamente sobre el texto del relato, no sobre el prompt. Se entrenó con el modo de razonamiento desactivado (cada prompt termina con un bloque think vacío). Se probó una segunda versión con relatos completos repetidos y sin continuaciones, comparada a ciegas, y no resultó mejor, por lo que el repositorio mantiene la primera. El texto de entrenamiento no se distribuye por posibles restricciones de copyright en Estados Unidos.

## Capacidades

- Generación de relatos breves en inglés con la voz de Damon Runyon: presente narrativo, narrador testigo, apodos, cortesía burlona y ausencia de contracciones.
- Escritura de relatos completos a partir de una premisa y una longitud solicitada (el autor recomienda pedir unas 3.500 palabras y permite hasta 9.000 tokens nuevos).
- Generación de escenas y continuaciones dentro del mismo estilo.
- Ambientación consistente en el Broadway de los años treinta, con jerga de época.
- No soporta tool calling ni function calling de forma documentada.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No tiene visión, audio ni otras modalidades.
- El modo de razonamiento (thinking) debe permanecer desactivado; no es una capacidad útil en este ajuste.

## Casos de uso

- Generación de ficción de estilo histórico: el modelo produce relatos completos de varios miles de palabras con una voz de época consistente, útil para talleres literarios o ejercicios de pastiche estilístico.
- Prototipado de personajes y escenas: dado que acepta premisas de una línea y devuelve escenas o continuaciones, sirve para explorar variantes de una misma idea narrativa antes de escribir una versión definitiva.
- Docencia y estudio de estilo literario: permite analizar de forma tangible cómo se traduce un corpus de autor en un ajuste LoRA y qué rasgos se capturan (voz) y cuáles no (trama), con una evaluación publicada.
- Demostración de fine-tuning con recursos mínimos: el repositorio documenta el pipeline completo (Unsloth, QLoRA, conversión a GGUF, evaluación por rúbrica) reutilizable para otros corpus con derechos gestionados.
- Generación de contenido de ambientación retro para juegos de rol o narrativa interactiva: la jerga y las actitudes de los años treinta encajan en módulos de ambientación histórica.
- Pruebas de inferencia local en hardware de consumo: con la cuantización Q5_K_M (unos 5,9 GB) se ejecuta en portátiles con GPU integrada, lo que lo hace adecuado para experimentar con Ollama o LM Studio sin infraestructura dedicada.
- Evaluación comparativa de cuantizaciones: al ofrecer Q5_K_M y Q8_0, permite medir la degradación de calidad estilística entre ambas en un dominio muy sensible al registro.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre seis premisas reservadas, de unas 3.500 palabras cada una, puntuadas por script y por rúbrica. No son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas de estilo.

| Comprobacion (6 relatos) | Runyon Qwen3-8B | Qwen3-8B base |
|---|---|---|
| Sin contracciones | 4/6 (una en cada uno de los otros dos) | 0/6 (entre 42 y 123 por relato) |
| Narración en presente, como Runyon (99,6 %) | 6/6 | 1/6 |
| Sin pasajes de 12+ palabras copiados de los relatos de entrenamiento | 6/6 | 6/6 |
| Sin jerga moderna | 6/6 | 2/6 |
| Longitud dentro del 20 % de lo solicitado | 2/6 (la mayoría se alarga) | 0/6 (la mayoría se queda corta) |
| Rúbrica (narrador testigo, cortesía, giro, verosimilitud; 1 a 5) | 2,4 | ~1,5 |

El objetivo del proyecto era una media de rúbrica de 3,5; el modelo no lo alcanza. Estas cifras se obtuvieron con una penalización por repetición de 1,1 y un bloqueo de repetición de secuencias de 16 tokens; Ollama no incluye ese bloqueo, por lo que los ajustes publicados (1,05) no se puntuaron con el mismo protocolo. El autor indica una velocidad de unos 12 tokens por segundo en un portátil con Radeon 890M, lo que supone entre 6 y 7 minutos para un relato de 3.500 palabras.

## Requisitos de hardware

- VRAM estimada: unos 5,9 GB para Q5_K_M y unos 8,7 GB para Q8_0, más el espacio de contexto (12.288 tokens configurados).
- Cabe en GPU de consumo: el autor lo ejecuta en un portátil con Radeon 890M (GPU integrada) a unos 12 tokens por segundo. Una RTX 4090 o similar lo ejecutaría con holgura y bastante más rápido.
- Para Q8_0 se recomienda una GPU con al menos 10-12 GB de VRAM (RTX 3080/4070 o superior) para mantener el contexto completo.
- GPU de centro de datos (A100, H100) no son necesarias para este tamaño; aportarían throughput alto pero no son requisito.
- Opciones de despliegue: Ollama (`ollama run hf.co/kstrouseUCF/runyon-qwen3-8b-gguf:Q5_K_M`) y LM Studio son las vías documentadas. llama.cpp es compatible por el formato GGUF. vLLM y TGI no están documentados para este repo.
- En Ollama hay que desactivar el modo thinking (`/set nothink`, `--think=false` o `"think": false` en la API) y usar `/clear` entre prompts para no arrastrar el relato anterior en el contexto.
- Ajustes recomendados: temperatura 0,8, top_p 0,95, penalización por repetición 1,05 sobre los últimos 256 tokens, máximo 9.000 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Runyon Qwen3-8B | 8,19 B | 12.288 (recomendado) | Escritura creativa estilo Runyon | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-8B (base) | 8,19 B | hasta 32.768 en la familia Qwen3 (según configuración) | Asistente generalista y razonamiento | Apache 2.0 | Pesos completos y GGUF |
| Fine-tunes LoRA de escritura creativa sobre Qwen/Llama | variable (7-8 B típicamente) | variable | Estilo o género concreto | variable | GGUF y adaptadores en Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros fine-tunes de estilo publicadas en la información proporcionada. La comparación más directa y documentada es contra Qwen3-8B base, cuyos resultados en la evaluación de estilo aparecen en la sección anterior. Frente a un asistente generalista, este modelo pierde versatilidad (solo inglés, sin tool calling, sin razonamiento) a cambio de una voz de autor muy marcada.

## Limitaciones y advertencias

- La voz está conseguida, pero las tramas no: los relatos presentan personajes y subtramas que a menudo se abandonan, el giro irónico suele faltar o ser débil y algunos relatos simplemente se cortan.
- Los nombres de los personajes pueden derivar en relatos largos (por ejemplo, "Nothing-Doing Ned" pasa a "Nobody-Doing Ned").
- Puede desviarse de la premisa y alargarse: es habitual que produzca entre 5.000 y 7.000 palabras cuando se piden 3.500.
- A veces empieza a mitad de relato o termina tras unos cientos de palabras; hay que relanzar el prompt.
- Puede entrar en bucles de repetición; se mitiga relanzando o subiendo la penalización por repetición a 1,1.
- Ignora premisas modernas y recurre a material de los años treinta: una premisa sobre criptomonedas se convirtió en una historia de póker sin criptomonedas.
- En ocasiones menciona a "Damon Runyon" como personaje, probablemente porque el prompt de sistema lo nombra; el narrador original de Runyon nunca se nombra a sí mismo.
- Escribe Broadway de los años treinta, con la jerga y las actitudes de la época, que pueden resultar ofensivas en contextos actuales.
- Riesgo de alucinación y de reproducción de pasajes: se comprobó la ausencia de copias de 12 o más palabras, pero el autor advierte que la comprobación reduce el riesgo sin eliminarlo. No debe presentarse la salida como obra de Runyon.
- El texto de entrenamiento no se distribuye por posibles derechos de autor vigentes en Estados Unidos.
- Licencia Apache 2.0 para el modelo, pero el uso comercial de las salidas generadas debe evaluarse con cautela por la posible similitud con obras protegidas.
- Solo inglés; no hay soporte multilingüe documentado.
- No alcanza el objetivo de calidad del propio proyecto (rúbrica 2,4 frente a 3,5), por lo que no es apto para producción sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kstrouseUCF/runyon-qwen3-8b-gguf
- Repositorio del proyecto (código, notebooks y evaluación): https://github.com/KGSUCF/DamonRunyonBot
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
