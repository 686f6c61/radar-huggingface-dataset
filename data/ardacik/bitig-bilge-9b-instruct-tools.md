# ardacik/Bitig-Bilge-9B-Instruct-Tools

## Resumen

Bitig-Bilge-9B-Instruct-Tools es un modelo de lenguaje de 9.031.693.312 parametros (denso, no MoE) construido sobre la arquitectura Qwen3 y afinado por el usuario ardacik a partir del modelo base BILGEM-AI/Bilge-9B-base, desarrollado desde cero por TUBITAK BILGEM con enfoque prioritario en turco. El modelo esta especializado en llamada a herramientas (tool calling / function calling), conversacion en turco, modo de razonamiento opcional con etiquetas think y tratamiento de lenguas turquicas historicas (chagatai, otomano y turco antiguo en escritura orkhon).

Resuelve un problema concreto: disponer de un modelo de 9B con soporte fiable de function calling en turco, incluyendo llamadas paralelas y cadenas multi-paso de tipo llamada, resultado de herramienta y nueva llamada. La model card documenta un uso disciplinado de herramientas: no invoca herramientas cuando la pregunta no las necesita, pregunta cuando falta informacion obligatoria y rechaza cuando no existe una herramienta adecuada.

Es relevante ahora porque el ecosistema de modelos abiertos con buen soporte de tool calling en turco es escaso, y este modelo se publica con pesos en safetensors y cuantizaciones GGUF (Q8_0, Q5_K_M), lo que facilita su despliegue tanto en transformers como en llama.cpp, LM Studio o inferencia compatible con OpenAI. La version es v1.2 (diciembre de 2026) y la licencia es bilge-community-1.0, de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (etiqueta qwen3) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | ~8K tokens de forma efectiva (segun la model card) |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF Q8_0 y Q5_K_M en el repo GGUF |
| Idiomas soportados | Turco (principal) e ingles; capacidades adicionales en chagatai, otomano y turco antiguo |
| Licencia | bilge-community-1.0 (licencia "other", enlace en bilge.gov.tr/license) |
| Formato de pesos | safetensors (repo principal) y GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros con arquitectura Qwen3, afinado sobre BILGEM-AI/Bilge-9B-base. El modelo base fue entrenado desde cero por TUBITAK BILGEM con prioridad en turco. El afinado se ha orientado a tres frentes: llamada a herramientas en formato Hermes/Qwen (`<tool_call>{"name": ..., "arguments": {...}}</tool_call>`), conversacion e instrucciones en turco, y lenguas turquicas historicas.

Los conjuntos de datos declarados en la model card cubren function calling multilingue y turco (NousResearch/hermes-function-calling-v1, Tuguberk/turkish-hermes-function-calling, atasoglu/turkish-tool-calling-10k, bilalabic/turkish-tool-calling, nvidia/When2Call), instruccion y conversacion en turco (OpenAssistant/oasst_top1_2023-08-25, turkish-nlp-suite/InstrucTurca, AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR), razonamiento en cadena (AlicanKiraz0/Turkish-CoT-Instruct-Dataset) y matematicas en turco (malhajar/gsm8k-tr). No se indica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

Como innovaciones destacables, la model card menciona un modo de pensamiento opcional (`enable_thinking=True`) que produce razonamiento en turco dentro de un bloque de etiquetas think antes de la respuesta final, compatible con el uso de herramientas. Tambien documenta un comportamiento especifico para calculo: el modelo emite la operacion completa como una unica expresion dirigida a una calculadora (por ejemplo, `185*37.5*4*(1-20/100)`) y copia el resultado tal cual en la respuesta. Para preguntas temporales ("este ano", edad, "cuantos anos han pasado") consulta primero la fecha u hora mediante una herramienta antes de calcular. La model card advierte de que los datos de lenguas turquicas historicas se generaron con un motor basado en diccionario y no han pasado revision experta.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Llamada a herramientas y function calling en formato Hermes/Qwen, con soporte de llamadas paralelas y cadenas multi-paso (llamada, resultado de herramienta, nueva llamada, respuesta).
- Comportamiento disciplinado de herramientas: no invoca herramientas innecesariamente, solicita informacion faltante y rechaza cuando no hay herramienta adecuada.
- Modo de razonamiento opcional con etiquetas think, en turco, activable mediante `enable_thinking=True`; por defecto desactivado. El texto de pensamiento de turnos previos no se reinyecta en el contexto.
- Uso de herramientas combinado con el modo de razonamiento.
- Uso de calculadora mediante expresiones unicas y copia literal del resultado.
- Consulta de fecha y hora mediante herramienta para calculos temporales.
- Seguimiento de instrucciones y conversacion en turco.
- Tratamiento de lenguas turquicas historicas: chagatai, otomano (escritura arabe) y turco antiguo (escritura orkhon, rango Unicode U+10C00-U+10C4F), con explicacion de palabras, traduccion y transcripcion.
- Capacidades multilingues limitadas a turco e ingles como idiomas principales.

## Casos de uso

- Asistentes de atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con una ventana efectiva de ~8K tokens y puede invocar herramientas de consulta de pedidos o estado de cuenta, manteniendo el formato de llamada a herramientas en cada turno.
- Integracion en pipelines de agentes con function calling: al soportar llamadas paralelas y cadenas multi-paso, encaja en orquestadores que ejecutan herramientas externas y devuelven resultados con el rol `tool` en formato OpenAI.
- Automatizacion de calculos financieros o de precios en turco: el modelo emite la expresion completa a una calculadora (por ejemplo, descuentos e IVA en una sola operacion) y reproduce el resultado, reduciendo errores aritmeticos frente a la generacion directa de cifras.
- Despliegue local en estaciones de trabajo con llama.cpp o LM Studio: con cuantizaciones GGUF Q5_K_M o Q8_0 y soporte del pre-tokenizer `bilge` (llama.cpp a partir de #34408), se puede servir un endpoint compatible con OpenAI en hardware de consumo.
- Procesamiento de textos en turco otomano o chagatai: util para transcripcion, explicacion de palabras y traduccion aproximada en proyectos de digitalizacion documental, con la advertencia de que los datos de entrenamiento proceden de un motor de diccionario sin revision experta.
- Razonamiento asistido en turco con modo de pensamiento: para tareas que requieren pasos intermedios (matematicas, planificacion), activando `enable_thinking=True` se obtiene un bloque de razonamiento en turco antes de la respuesta, y puede combinarse con herramientas.
- Chatbot de soporte tecnico con acceso a herramientas de calendario o reloj: el modelo consulta la fecha u hora antes de responder a preguntas relativas al tiempo, lo que resulta adecuado para asistentes que calculan plazos o edades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una prueba interna de aritmetica: con temperature 1.0 y repeat penalty 1.25, la pregunta "20+18" fallaba en la mayoria de intentos, mientras que con los ajustes recomendados (temperature 0.6-0.7, top_p 0.8, top_k 20, repeat penalty desactivado en 1.0) se obtuvo 9/9 aciertos. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible de forma explicita; el repositorio principal ocupa 18,1 GB, lo que orienta a un requisito de memoria en torno a esa cifra mas el margen de contexto para pesos en bf16.
- Cuantizaciones GGUF disponibles: Q8_0 y Q5_K_M en el repositorio ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF; la model card incluye una tabla de memoria por archivo, pero el contenido de esa tabla no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no se afirma explicitamente; la disponibilidad de GGUF Q5_K_M y Q8_0 y el soporte en LM Studio sugieren viabilidad en GPU de consumo con memoria suficiente, pero no hay cifras confirmadas.
- Opciones de despliegue: transformers (requiere `transformers>=5`), llama.cpp (`llama-server` con `--jinja` y soporte del pre-tokenizer `bilge`, llama.cpp #34408 del 11-12-2026 o posterior), LM Studio (runtime llama.cpp 2.87.0 o superior) y endpoints compatibles con OpenAI (`/v1/chat/completions` con campo `tools`). El tag `text-generation-inference` y `endpoints_compatible` aparece en los metadatos de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, el modelo comparte categoria (9B denso, arquitectura Qwen3) con otros derivados de Qwen3 de tamano similar, pero no se aportan cifras de parametros, contexto, benchmarks ni licencia de esos modelos para establecer una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bitig-Bilge-9B-Instruct-Tools | 9.031.693.312 (denso) | ~8K efectivos | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ventana de contexto efectiva es de ~8K tokens segun la model card; no se debe asumir un contexto mayor aunque la arquitectura base lo permita.
- El modelo no es una version oficial de TUBITAK BILGEM ni esta aprobado, probado o respaldado por TUBITAK o TUBITAK BILGEM; es un afinado de terceros sobre Bilge-9B-base.
- La licencia bilge-community-1.0 es de tipo "other"; las condiciones de uso comercial deben consultarse en https://bilge.gov.tr/license y no estan detalladas en la informacion disponible.
- Los datos de lenguas turquicas historicas (chagatai, otomano, turco antiguo) proceden de un motor basado en diccionario y no han pasado revision experta, por lo que pueden contener errores de transcripcion o traduccion.
- El repeat penalty debe permanecer desactivado (1.0): la model card advierte de que penaliza la repeticion de numeros y simbolos y degrada calculos simples. En LM Studio puede venir activado por defecto en 1.1 y debe desactivarse manualmente.
- En llama-server el modo de pensamiento puede enviarse activado por defecto; para desactivarlo hay que anadir `"chat_template_kwargs": {"enable_thinking": false}` en la peticion.
- El soporte en llama.cpp y LM Studio depende de versiones concretas (llama.cpp #34408 o posterior; LM Studio con runtime llama.cpp 2.87.0 o superior) que reconocen el pre-tokenizer `bilge`; versiones anteriores no lo soportan.
- No se han publicado evaluaciones de sesgo, alucinacion ni benchmarks estandar; el riesgo de alucinacion en dominios no cubiertos por los datos de entrenamiento no esta cuantificado.
- El soporte multilingue se limita a turco e ingles como idiomas principales; no hay datos sobre otros idiomas.
- El repositorio tiene 98 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools
- Repositorio GGUF: https://huggingface.co/ardacik/Bitig-Bilge-9B-Instruct-Tools-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ardacik/Bitig-Bilge-9B-Instruct-Tools
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Pull request de llama.cpp con soporte del pre-tokenizer `bilge`: #34408 (11-12-2026)
