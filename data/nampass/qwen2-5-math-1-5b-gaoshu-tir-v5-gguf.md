# nampass/Qwen2.5-Math-1.5B-Gaoshu-TIR-v5-GGUF

## Resumen
El repositorio nampass/Qwen2.5-Math-1.5B-Gaoshu-TIR-v5-GGUF es una version cuantizada en GGUF (Q4_K_M) del modelo Qwen2.5-Math-1.5B-Instruct de Alibaba, ajustado en fine-tuning por el usuario nampass para resolver problemas de calculo universitario en chino (conocido como gaoshu, 高等数学) mediante razonamiento con integracion de herramientas (Tool-Integrated Reasoning, TIR) usando SymPy. El objetivo concreto es proporcionar un modelo matematico ligero capaz de ejecutar llamadas a una herramienta de calculo simbolico durante la generacion, de modo que el modelo pueda apoyarse en SymPy para derivadas, integrales, limites y simplificaciones en lugar de depender unicamente de su capacidad de calculo en pesos.

El modelo base tiene aproximadamente 1.540 millones de parametros en el checkpoint original (1.543.714.304 segun los metadatos del Hub) y el archivo GGUF Q4_K_M ocupa unos 940 MB, lo que permite ejecucion en dispositivo en Android ARM64 (el autor indica haberlo probado en Snapdragon 888) a traves de llama.cpp. La licencia es Apache 2.0 y los idiomas declarados son chino e ingles. Dada su difusion practicamente nula (0 descargas y 0 likes en el momento de la consulta) y la ausencia de benchmarks publicados, debe considerarse un fine-tune experimental orientado a pruebas locales, no un modelo validado para produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia del base Qwen2.5-Math-1.5B-Instruct; no se detalla la configuracion exacta) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens configurados en el ejemplo de llama-server de la model card (contexto nativo del base no disponible) |
| Tipos de cuantizacion | Q4_K_M GGUF (unica variante publicada en el repo) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base upstream del que deriva se distribuye en safetensors |

## Arquitectura y entrenamiento
La arquitectura corresponde a un transformer denso de la familia Qwen2.5-Math, con 1.543.714.304 parametros. El checkpoint base, Qwen2.5-Math-1.5B-Instruct, es un modelo especializado en matematicas e instruido; el fine-tune del autor lo adapta al dominio del calculo universitario chino (gaoshu) incorporando entrenamiento para Tool-Integrated Reasoning (TIR), es decir, el modelo intercala en su respuesta llamadas a una herramienta externa de calculo simbolico (SymPy) y consume el resultado. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO o SFT puro, ni detalles del esquema de prompts TIR o del rango de datos usado. Tampoco se especifica si hubo entrenamiento adicional con datos en chino especificos de calculo o solo traduccion/sintesis a partir del base. La cuantizacion aplicada es Q4_K_M mediante llama.cpp.

## Capacidades
- Generacion de texto en chino e ingles con foco en dominio matematico.
- Razonamiento matematico de calculo universitario: derivadas, integrales, limites, series, ecuaciones diferenciales en el contexto de gaoshu.
- Tool-Integrated Reasoning (TIR): el modelo fue entrenado para invocar una herramienta de calculo simbolico (SymPy) y consumir su salida en la respuesta, aunque la integracion concreta del harness queda a cargo del usuario.
- Generacion conversacional (tag "conversational").
- No se declaran capacidades de vision, audio, funcion calling generico (fuera del esquema TIR) ni agentes multi-paso fuera del esquema de herramientas matematicas.
- No se declara modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Asistente de deberes de calculo en chino: el modelo puede resolver ejercicios de gaoshu (高等数学) integrando SymPy para verificar derivadas e integrales, adecuado por su tamano de 1,5 B y el idioma zh principal de entrenamiento.
- Ejecucion en dispositivo (Android ARM64): el GGUF Q4_K_M de ~940 MB cabe en memoria de moviles de gama media-alta (Snapdragon 888 probado por el autor) y permite uso offline sin conexion.
- Sistema de tutoria paso a paso con verificacion simbolica: el esquema TIR permite que cada paso intermedio sea comprobado por la herramienta antes de continuar, reduciendo errores aritmeticos en ejercicios largos.
- Generacion de expresiones y resultados para notebooks de docencia: util para producir derivaciones simbolicas que se importan en SymPy o Python en asignaturas de calculo.
- Prototipado rapido de pipelines con llama.cpp: el repo incluye comando de llama-server con `-c 2048 -t 4 -fa on`, util como plantilla para despliegues locales ligeros.
- Evaluacion comparativa de fine-tunes matematicos de bajo coste: al ser un modelo de 1 Q4_K_M y licencia Apache 2.0, sirve como baseline para comparar tecnicas TIR frente a modelos sin herramientas.
- Uso en entornos con restricciones de VRAM: al caber en menos de 1 GB de pesos, se puede ejecutar en GPUs integradas o incluso en CPU, lo que permite pruebas academicas sin hardware dedicado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen evaluaciones de MMLU, GSM8K, MATH o similares.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M: aproximadamente 1,1-1,4 GB incluyendo overhead de contexto de 2048 tokens; el archivo de pesos ocupa ~940 MB.
- Cabe en cualquier GPU consumer reciente: RTX 4090, 3090, 3060, 2060 con margen amplio; tambien en integrated GPUs y en CPU mediante llama.cpp.
- GPUs recomendadas por el autor: ejecucion verificada en smartphone Android ARM64 con Snapdragon 888 (CPU/GPU del dispositivo, no CUDA).
- Opciones de despliegue: llama.cpp y llama-server (ejemplo oficial en la model card); tambien Owen/Ollama con importacion manual del GGUF, y otras herramientas compatibles con GGUF. Driver vLLM, TGI y TensorRT-LLM: no disponible en la informacion.
- Latencia y throughput: no se publican datos. El autor menciona `-t 4` y `-fa on` (flash attention) como configuracion usada en movil, pero sin cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B-Gaoshu-TIR-v5 (este) | 1,54 B | 2048 en ejemplo (base no disponible) | Apache 2.0 | GGUF Q4_K_M | Fine-tune TIR + gaoshu, sin benchmarks |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,54 B | no disponible en la informacion | Apache 2.0 (segun base) | Safetensors y GGUF oficiales | Modelo base; no especializado en gaoshu ni TIR |
| Qwen/Qwen2.5-Math-7B-Instruct | ~7 B | no disponible en la informacion | Apache 2.0 (segun base) | Safetensors y GGUF oficiales | Misma familia, mayor tamano, sin fine-tune TIR |

## Limitaciones y advertencias
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base; el fine-tune debe validarse en el caso de uso concreto antes de adoptarlo.
- El esquema TIR requiere que el entorno de ejecucion implemente un harness capaz de interpretar las llamadas a la herramienta (SymPy) y devolver los resultados; el modelo no llama a SymPy por si mismo y sin ese harness el rendimiento caera.
- Ventana de contexto configurada de 2048 tokens en el ejemplo del autor: insuficiente para problemas muy largos o conversaciones multi-turno extensas en calculo.
- Idiomas declarados zh/en: no hay evidencia de buen rendimiento en castellano ni otros idiomas, ni sobre variantes discursivas no matematicas.
- Riesgo de alucinacion: al ser un modelo de 1,5 B, tiende a producir pasos plausibles pero incorrectos cuando no utiliza la herramienta o cuando la salida de la herramienta se interpreta mal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-29: no ha recibido revision de la comunidad, por lo que la calidad del fine-tune no esta contrastada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la composicion del dataset de fine-tune no se detalla; el usuario debe verificar sus propias obligaciones sobre datos de entrenamiento del adaptador si distribuye el modelo modificado.
- No se publica la configuracion exacta del fine-tune (epochs, hiperparametros, datos), lo que complica reproducibilidad y auditoria.
- El modelo base Qwen2.5-Math-1.5B-Instruct es propiedad de Alibaba; este checkpoint añade un adaptador de terceros sin garantia de soporte oficial.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/nampass/Qwen2.5-Math-1.5B-Gaoshu-TIR-v5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Paper de Qwen2.5-Math (referencia del base): no disponible en la informacion proporcionada
- Ejemplo de ejecucion en la model card: llama-server con `-m Qwen2.5-Math-1.5B-Gaoshu-TIR-v5-Q4_K_M.gguf --host 127.0.0.1 --port 18920 -c 2048 -t 4 -fa on`
- Otros enlaces (repos, demos, papers) no disponibles en la informacion proporcionada
