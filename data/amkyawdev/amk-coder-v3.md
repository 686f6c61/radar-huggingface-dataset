# amkyawdev/amk-coder-v3

## Resumen
amk-coder-v3 es un ajuste fino del modelo Qwen2.5-Coder-1.5B orientado a asistencia de programacion y razonamiento conversacional en birmano (myanmar) e ingles. Lo desarrolla el usuario amkyawdev y se distribuye con licencia MIT bajo el formato de pesos safetensors, listo para cargar con `transformers`.

El modelo parte de la arquitectura Qwen2 con 1.56 mil millones de parametros en fp16 y se ha entrenado mediante QLoRA en 4 bits (nf4) con DoRA sobre un conjunto curado de 5.108 filas que combina trazas de razonamiento, problemas de programacion resueltos e instrucciones en birmano. Su rasgo diferencial es un flujo de "pensamiento" en formato de etiquetas think breve seguido de la respuesta final, inspirado en el patron de DeepSeek, junto con una capsula de sistema estilo Claude que impone honestidad y estilo de respuesta.

Es relevante porque cubre un nicho poco atendido: modelos pequenos, desplegables en hardware de consumo, con soporte de instrucciones en birmano y un potente comportamiento conversacional de programacion. Aun asi, el entrenamiento es muy corto (62 pasos, ~0,2 epocas), por lo que debe considerarse un prototipo experimental mas que una herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1,56B (base Qwen2.5-Coder-1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (secuencia de entrenamiento; contexto de Qwen2.5-Coder-1.5B no especificado en la nota) |
| Tipos de cuantizacion | QLoRA 4-bit (nf4) en entrenamiento; pesos publicados en fp16; no se indican pesos cuantizados para inferencia |
| Idiomas soportados | Ingles (en) y birmano (my) |
| Licencia | MIT |
| Formato de pesos | Safetensors (fp16, pesos fusionados base + adaptador) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only heredada de Qwen2.5-Coder-1.5B. El ajuste fino usa QLoRA de 4 bits con cuantizacion nf4 y DoRA, con rango r=16, alpha=32 y dropout 0,05 aplicado a las proyecciones q, k, v, o, gate, up y down. Los parametros entrenables son 19.109.888, el 1,22 % de los 1,56B totales. El entrenamiento se hizo con batch efectivo 2 x 8 acumulacion de gradientes, secuencia de 1024 tokens con perdida solo en la completacion (prompt enmascarado), planificador coseno, tasa de aprendizaje 2e-4 con 3 % de warmup y un presupuesto de 2,5 horas en una unica Tesla T4 en Kaggle. Se completaron 62 pasos (se agoto el presupuesto del ciclo 1 de una cadencia prevista de 10 horas). La perdida bajo de 0,814 a 0,625, con media de 0,666.

Los datos (5.108 filas tras filtrado y deduplicacion) proceden de OpenThoughts-114k (40 %, 2.400 filas, trazas de razonamiento y respuestas verificables), Magicoder-OSS-Instruct-75K (25 %, 1.500 filas, pares problema-codigo), un dataset de instrucciones en birmano (20 %, 1.200 filas) y un dataset de dominio propio de Q&A (15 %, solo 8 filas supervivientes de 36.000 escaneadas por su alta plantillez). Los filtros descartaron stubs `// Code`, textos genericos, negativas y respuestas cortas. No se especifica RLHF ni DPO. El modo "pensamiento" es un habito de formato aprendido, no un razonamiento reforzado por RL.

## Capacidades
- Generacion de texto y respuestas conversacionales en ingles y birmano, adaptandose al idioma del usuario.
- Generacion de codigo con comentarios y estilo limpio; el autor reporta que el 83 % del codigo emitido supera `ast.parse`.
- Traza de razonamiento breve en etiquetas think antes de la respuesta final.
- Instrucciones generales en birmano a nivel de consigna.
- Tendencia a admitir incertidumbre ("�သေချာဘူး") en lugar de inventar.
- Compatible con streaming seguro a nivel de grafema birmano mediante la implementacion de referencia (no fragmenta clusters mid-stream).
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso
- Asistente de programacion para desarrolladores birmano-parlantes: explica y escribe fragmentos de codigo en birmano o ingles manteniendo el idioma del usuario, util porque pocos modelos pequenos cubren consignas en birmano.
- Prototipado de chatbots educativos en birmano: la respuesta con traza breve y honestidad declarada encaja en tutoriales de programacion; conviene acompanar la salida con un verificador de codigo.
- Generacion de codigo de bajo riesgo en pipelines ligeros: dado que el 83 % del codigo emitido es parseable, puede servir como primera pasada que luego se valida con tests automaticos.
- Correccion y comentado de snippets en ingles: el ajuste sobre Magicoder orienta a pares problema-solucion con comentarios, adecuado para sugerencias de estilo en entornos de desarrollo.
- Resolucion de dudas de programacion acotadas: con 1024 tokens de secuencia de entrenamiento rinde mejor en preguntas cortas y directas que en problemas largos.
- Evaluacion de tecnicas de razonamiento estructurado: sirve como banco de pruebas para flujos de etiquetas think, capsulas de sistema y capas de streaming en birmano.

## Benchmarks y rendimiento
El autor publica una puerta de promocion con 20 prompts fijos:

| Metrica | Modelo base | Este modelo |
|---|---:|---:|
| Cumplimiento de formato (etiquetas think + respuesta) | 0,75 | 0,75 |
| Palabra clave esperada presente | 0,45 | 0,90 |
| Codigo emitido parseable (`ast.parse`) | – | 0,83 |
| Respuestas vacias | 0,00 | 0,00 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~3,1 GB en fp16 para los pesos (tamano del repo); aproximadamente 2-3 GB adicionales por contexto y activaciones durante inferencia, en funcion de la longitud de generacion.
- GPU recomendadas: Tesla T4 (fue el hardware de entrenamiento, 16 GB) o superior; RTX 3060/4060 en 12-16 GB sobran para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas en fp16; en cuantizacion 4/8 bits (no publicada, generada por el usuario) cabria en 6 GB o menos.
- Opciones de despliegue: `transformers` (soporte directo), text-generation-inference (el repo incluye tag de compatibilidad con endpoints), y tecnicamente llama.cpp/Ollama si se convierte a GGUF (no se proporcionan GGUF oficiales).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amk-coder-v3 | 1,56B | 1024 (secuencia de entrenamiento) | 0,90 keyword, 0,83 codigo parseable en suite propia de 20 prompts | MIT | Hugging Face, pesos safetensors fp16 |
| Qwen2.5-Coder-1.5B (base) | 1,56B | segun base | 0,45 keyword, formato 0,75 en la misma suite | Segun Qwen | Hugging Face |
| Qwen2.5-Coder-3B | ~3B | segun base | No disponible para esta comparacion | Segun Qwen | Hugging Face |

Las alternativas son el propio modelo base (del que hereda capacidades de codigo sin especializacion en birmano ni habitos de formato think) y versiones superiores de la familia Qwen2.5-Coder con mas parametros y contexto, a costa de mayor huella de memoria. No hay otros modelos pequenos con soporte birmano y ajuste QLoRA + DoRA comparable publicados en la informacion disponible.

## Limitaciones y advertencias
- Tamano de 1,5B: los problemas largos o novedosos siguen fallando; el codigo generado debe verificarse siempre.
- Entrenamiento de un solo ciclo corto (62 pasos, ~0,2 epocas); la calidad depende de ciclos adicionales.
- El "pensamiento" es un habito de formato, no un razonamiento reforzado con RL; las trazas son cortas por diseno.
- La cobertura birmana es de nivel de consigna; las peticiones birmanas con mucho codigo siguen siendo escasas en el corpus.
- No es un ejecutor de codigo; no realiza acciones de fichero, red o sistema (por diseno, segun la capsula de sistema).
- Licencia MIT heredada del base y de los terminos de los datasets; revisar las condiciones de los datasets upstream antes de uso comercial.
- Riesgo de alucinacion: el modelo esta entrenado para admitir incertidumbre, pero con 1,5B de parametros la probabilidad de respuestas erroneas en problemas complejos es alta.
- Cero descargas y cero likes en el momento de crear la ficha; comunidad practicamente nula, sin validacion independiente publicada.
- Si se usa la etiqueta think, el parseo de la salida debe contemplar que pueden aparecer variantes de formato.

## Enlaces
- Hugging Face: https://huggingface.co/amkyawdev/amk-coder-v3
- Adaptador LoRA: https://huggingface.co/amkyawdev/amk-coder-v3-lora
- Repositorio GitHub: https://github.com/amkyawdev/amk-coder-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
