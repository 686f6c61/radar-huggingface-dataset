# ggufvault/Nanbeige4.3-3B-i1-GGUF

## Resumen

Nanbeige4.3-3B-i1-GGUF es la cuantizacion en formato GGUF de Nanbeige4.3-3B, un modelo de lenguaje causal de 4,17 mil millones de parametros publicado por Nanbeige y cuantizado por ggufvault mediante el metodo iMatrix. El modelo base emplea la arquitectura NanbeigeForCausalLM con una ventana de contexto maxima declarada de 524.288 tokens, lo que lo situa entre las opciones de contexto largo dentro de la categoria de modelos de unos 3-4B parametros.

Esta variante i1-GGUF se distribuye en tres niveles de cuantizacion compactos y no lineales (IQ4_NL, IQ4_XS e IQ3_M), generados con llama.cpp y calibrados con un corpus mixto de chat, tool calling, codigo y razonamiento (bartowski_v6), con proteccion en Q8_0 de las tensores de salida y de embeddings. El repositorio ocupa 8,2 GB e incluye la plantilla de chat ChatML compatible con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia practica reside en que permite ejecutar un modelo de 4,17B con contexto muy largo en hardware de consumo, manteniendo soporte de tool calling y de modo conversacional en ingles y chino, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (metodo iMatrix, proteccion Q8_0 en salida/embeddings) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors, no disponible en detalle) |

## Arquitectura y entrenamiento

El modelo base, Nanbeige4.3-3B, es un transformer causal decoder-only de 4,17B parametros de tipo denso (no se indica que sea MoE), identificado en los metadatos con la arquitectura NanbeigeForCausalLM y que hereda linaje de Nanbeige4.2-3B. La ventana de contexto declarada es de 524.288 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion.

Las innovaciones documentadas corresponden a la cuantizacion, no al modelo base: ggufvault aplica cuantizacion iMatrix no lineal con corpus de calibracion bartowski_v6 (composicion: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca), programado con 40 chunks de 512 tokens (aprox. 20.480 tokens de calibracion), y proteccion de los tensores de salida y de embeddings en Q8_0. Se indica tambien que el modelo base soporta un modo de razonamiento compatible con la plantilla ChatML ("thinking-ready"), con los tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento encadenado y resolucion de problemas matematicos (se menciona gsm8k en el corpus de calibracion).
- Generacion de codigo, con datos de codigo Python en el corpus de calibracion.
- Tool calling / function calling con formato XML `<tool_call>` y variante JSON, segun la plantilla Jinja2 incrustada.
- Uso agente y multi-paso mediante la plantilla con seccion `# Tools` y llamadas encadenadas.
- Instrucciones de sistema con prompt ChatML.
- Modo de razonamiento ("thinking-ready") indicado en la cabecera de la model card.
- No multimodal: la plantilla muestra un recordatorio explicito de que el modelo no puede procesar imagen, video ni audio.
- Contexto largo de hasta 524.288 tokens declarados.

## Casos de uso

- Atencion al cliente automatizada: con 524.288 tokens de contexto, el modelo puede mantener conversaciones largas o ingerir historiales y documentacion extensa en el prompt sin trocear, al ser desplegable en Ollama o llama.cpp.
- Asistentes de codigo locales: el modelo puede integrarse en editores o pipelines porque tolera prompts de proyecto completos y soporta llamadas a funciones via `<tool_call>`.
- Agentes de automatizacion de tareas: la plantilla ChatML con `# Tools` permite encadenar llamadas a funciones (busqueda, APIs internas) en flujos multi-paso.
- Resumen y analisis de documentos extensos: la ventana de 512K permite procesar informes, manuales tecnicos o logs de gran tamano sin recuperacion por chunks.
- Procesamiento de documentacion en chino e ingles: para equipos que trabajan con contenido bilingue, el modelo cubre ambos idiomas en un unico binario GGUF.
- Despliegue en portatiles y equipos sin GPU dedicada: las cuantizaciones IQ3_M e IQ4_XS reducen la huella para inferencia en CPU mediante llama.cpp.
- Prototipado y evaluacion offline: el repo incluye etiquetas eval-results y la plantilla compilada en el GGUF, lo que facilita pruebas locales en LM Studio o Jan sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `eval-results`, pero no se aportan cifras de MMLU, HumanEval, GSM8K u otras pruebas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: para un modelo de 4,17B, un GGUF IQ4 (~2,3-2,5 GB) e IQ3_M (~2,0 GB) caben en GPU de consumo; IQ4_XS ronda tambien unos 2,3 GB. El repo completo ocupa 8,2 GB, pero corresponde a todas las cuantizaciones, no a una sola.
- GPU recomendadas: cualquiera con al menos 4-6 GB de VRAM para las cuantizaciones IQ3_M/IQ4_NL con contexto reducido; para contexto largo se requiere ampliar la memoria segun la ventana KV (no disponible el coste KV por token).
- Compatibilidad con GPU de consumo: si, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores; en equipos con 6-8 GB puede requerir reducir la ventana de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); libreria `transformers` indicada en el Hub, aunque los pesos GGUF se usan tipicamente con llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Nanbeige4.3-3B (esta variante) | Nanbeige4.2-3B | Modelos ~3-4B generales |
|---|---|---|---|
| Parametros | 4,17B | no disponible | no disponible |
| Contexto | 524.288 tokens | no disponible | no disponible |
| Idiomas | en, zh | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Cuantizacion iMatrix | IQ4_NL, IQ4_XS, IQ3_M | no disponible | no disponible |
| Rendimiento (benchmarks) | no disponible | no disponible | no disponible |

No se detalla en la informacion proporcionada el rendimiento numerico ni las caracteristicas de otros modelos comparables; la unica referencia directa es Nanbeige4.2-3B como predecesor.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible sobre sesgos; se recomienda asumir sesgos tipicos de datos web en ingles y chino.
- Riesgo de alucinacion: no se aporta evaluacion; como cualquier modelo de 4B, puede inventar hechos y funciones inexistentes en tool calling.
- Limitacion de idiomas: solo se declaran inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Multimodalidad: explicitamente no soporta imagen, video ni audio; la plantilla emite un recordatorio en ese caso.
- Cuantizacion: IQ3_M e IQ4_XS introducen perdida adicional frente al modelo base; las tareas sensibles (matematicas, codigo) pueden degradarse mas que con Q4_K_M o superiores (disponibles en ggufvault/Nanbeige4.3-3B-GGUF).
- Contexto largo: no se documenta el coste de memoria KV por token ni degradacion por la longitud efectiva; el limite de 524.288 tokens debe verificarse en practica.
- Licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del linaje conviene revisarlas en el repositorio original.
- Tool calling: el formato depende de la plantilla ChatML y del uso de `--jinja`; sin ese flag puede degradarse el comportamiento de llamadas a herramientas.

## Enlaces

- Repositorio GGUF (esta variante): https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo previo en la linea: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
