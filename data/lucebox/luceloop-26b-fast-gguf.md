# Lucebox/LuceLoop-26B-Fast-GGUF

## Resumen

LuceLoop 26B Fast es un derivado de razonamiento conciso del modelo Inkling 2 Mini de Thinking Machines Lab, publicado por Lucebox como checkpoints GGUF listos para usar. Se trata de un modelo de arquitectura MoE con bucles (looped MoE) de 26.070.385.152 parametros totales, ajustado a partir de la base Apache 2.0 y orientado a reducir la longitud de las cadenas de razonamiento sin sacrificar exactitud. Su propuesta de valor es concreta: respuestas entre un 49% y un 51% mas cortas en tokens de pensamiento, con una mejora agregada de +3,8% en exactitud sobre 130 preguntas oficiales de Hugging Face.

El modelo se distribuye exclusivamente en formato GGUF, con cuatro artefactos que cubren desde 14,0 GiB (IQ4_NL completo, cabe en GPU de 16 GB) hasta 21,3 GiB (Q8 dinamico, para GPU de 24-32 GB y Strix Halo). Incluye el especulador DSpark `mtp.safetensors` de 607 MiB, que habilita decodificacion especulativa automatica en el motor `luce_server` del autor. El objetivo declarado es el despliegue local en hardware AMD ROCm (Radeon AI PRO R9700 y Ryzen AI MAX+), aunque los GGUF son compatibles con `llama.cpp`.

Es relevante ahora porque combina tres tendencias simultaneas: modelos MoE con parametros recurrentes, optimizacion de la fase de razonamiento (concise reasoning) y decodificacion especulativa empaquetada junto a los pesos. La licencia Apache 2.0 y la compatibilidad directa con `luce_server` y `llama.cpp` sin cambios de prompt ni plantilla lo hacen evaluable en produccion con friccion minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (transformer con capas recurrentes en bucle) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (262K) en configuracion de referencia; 65.536 en el ejemplo de arranque |
| Tipos de cuantizacion | UD-Q8_K_XL (Q8 dinamico), IQ4_NL MoE + Q8_0 en attn/coda/head, IQ4_NL completo |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + `mtp.safetensors` (especulador DSpark) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 56,2 GB |
| Artefactos publicados | `LuceLoop-26B-Fast-UD-Q8_K_XL.gguf` (21,3 GiB), `LuceLoop-26B-Fast-IQ4_NL.gguf` (16,4 GiB), `LuceLoop-26B-Fast-IQ4_NL-16GB.gguf` (14,0 GiB), `mtp.safetensors` (607 MiB) |

## Arquitectura y entrenamiento

La arquitectura es un MoE con capas en bucle (looped MoE), heredada del Inkling 2 Mini de Thinking Machines Lab. El ajuste de Lucebox no reentrena desde cero: parte de los pesos Apache 2.0 del modelo base y aplica un ajuste de pesos orientado a razonamiento conciso, es decir, a comprimir la fase de pensamiento manteniendo la distribucion general del modelo. La model card reporta una divergencia KL de 0,023 nats sobre prosa generica retenida, con un 93,4% de acuerdo Top-1, lo que indica que el ajuste preserva el comportamiento fuera del dominio de razonamiento.

El dato mas relevante del entrenamiento es la reduccion de tokens de pensamiento: un 74% menos en HumanEval y un 50,2% agregado en las 130 preguntas de evaluacion, con caida de truncamientos en MATH-500 de 5/40 a 0/40. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el empaquetado del especulador DSpark (`mtp.safetensors`), que se coloca junto al GGUF y activa decodificacion especulativa automatica en `luce_server`, elevando el throughput de 126,0 a 141,9 tok/s en HumanEval.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo de pensamiento (thinking) de longitud reducida.
- Razonamiento matematico: 82,5% en MATH-500 (niveles 1-5) con el build IQ4_NL.
- Generacion de codigo: 95,0% en HumanEval con ejecucion real de los tests.
- Conocimiento general y preguntas de opcion multiple de 10 vias: 86,0% en MMLU-Pro.
- Decodificacion especulativa nativa mediante el especulador DSpark incluido.
- Compatibilidad con `llama.cpp` y con `luce_server` sin cambios de prompt, plantilla o runtime.
- Soporte de contexto largo: hasta 262K tokens en configuracion de referencia.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion: el modelo resuelve problemas de MATH-500 niveles 1-5 con 82,5% de exactitud y sin truncamientos, lo que lo hace adecuado para pipelines de verificacion de calculo donde el corte de la cadena de pensamiento era el fallo principal del modelo base.
- Generacion de codigo con ejecucion de tests: con 95,0% en HumanEval y tool calling no documentado, encaja en tareas de sintesis de funciones y parcheo de codigo donde la latencia importa; el speedup de 2,21x en esta tarea reduce el coste por generacion.
- Asistentes de conocimiento general: 86,0% en MMLU-Pro con cadenas de razonamiento un 51,3% mas cortas permite servir preguntas de opcion multiple y consultas factuales con menor coste de tokens de salida.
- Despliegue en estaciones de trabajo locales: el build IQ4_NL-16GB de 14,0 GiB cabe en GPU consumer de 16 GB, lo que habilita inferencia privada en equipos de desarrollo sin depender de la nube.
- Servicio de chat con contexto largo: la ventana de hasta 262K tokens permite mantener conversaciones multi-turno o procesar documentos extensos en una sola pasada, con el ejemplo de arranque a 65.536 tokens.
- Evaluacion comparativa de tecnicas de razonamiento conciso: la preservacion de distribucion (KL 0,023 nats, 93,4% Top-1) lo convierte en una referencia util para medir el impacto de la compresion de pensamiento frente al modelo base.
- Inferencia acelerada en hardware AMD: con `luce_server` sobre Radeon AI PRO R9700 o Ryzen AI MAX+, el especulador DSpark y los kernels especificos ofrecen una alternativa ROCm nativa a los stacks CUDA.

## Benchmarks y rendimiento

Resultados oficiales medidos sobre 130 preguntas de Hugging Face, en una AMD Radeon AI PRO R9700 con `luce_server`, DSpark activado, esfuerzo de razonamiento por defecto y `temp=0.0`, sin cambios de prompt:

| Benchmark (split test) | Base Inkling 2 Mini (IQ4_NL) | LuceLoop 26B Fast (IQ4_NL) | Delta exactitud | Delta tokens | Speedup |
|---|---:|---:|---:|---:|---:|
| HuggingFaceH4/MATH-500 (0:40, L1-5) | 31/40 (77,5%) · 210,1 s | 33/40 (82,5%) · 106,3 s | +5,0% | -50,0% | 1,98x |
| openai/openai_humaneval (0:40, exec) | 38/40 (95,0%) · 186,5 s | 38/40 (95,0%) · 84,5 s | 0,0% | -49,0% | 2,21x |
| TIGER-Lab/MMLU-Pro (0:50, 10 vias) | 40/50 (80,0%) · 271,1 s | 43/50 (86,0%) · 141,9 s | +6,0% | -51,3% | 1,91x |
| Combinado (130 problemas) | 109/130 (83,8%) · 667,7 s | 114/130 (87,7%) · 332,8 s | +3,8% | -50,2% | 2,01x |

Datos adicionales reportados: throughput en HumanEval con DSpark de 126,0 a 141,9 tok/s, truncamientos en MATH-500 de 5/40 a 0/40, y divergencia KL de 0,023 nats sobre prosa generica retenida con 93,4% de acuerdo Top-1.

## Requisitos de hardware

- VRAM estimada: 14,0 GiB para el build IQ4_NL-16GB, 16,4 GiB para IQ4_NL con attn/coda/head en Q8_0, y 21,3 GiB para UD-Q8_K_XL.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) como referencia de los benchmarks; configuracion dual con R9700 + Ryzen AI MAX+ mediante `--target-device hip:0 --expert-device hip:1`.
- GPU consumer: el build IQ4_NL-16GB esta disenado explicitamente para caber en GPU de 16 GB; el UD-Q8_K_XL requiere 24-32 GB.
- Despliegue: `luce_server` (motor propio, ROCm, con decodificacion especulativa DSpark) y `llama.cpp`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Contexto en despliegue: el ejemplo de arranque usa `--max-ctx 65536` en una sola R9700; con configuracion dual se indica `--max-ctx auto` y hasta 262K.
- Throughput medido: 141,9 tok/s en HumanEval con DSpark sobre R9700; el resto de escenarios no tiene cifras publicadas.
- Requisito de disco: 56,2 GB para el repositorio completo; conviene descargar solo los artefactos necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LuceLoop 26B Fast (IQ4_NL) | 26,07B | hasta 262K | 87,7% combinado en 130 problemas; 2,01x mas rapido que su base | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini (base, IQ4_NL) | 26,4B | no disponible | 83,8% combinado en 130 problemas | Apache 2.0 | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos verificables es contra el modelo base. No se dispone de informacion sobre otros modelos de 26B con arquitectura looped MoE o con tecnicas equivalentes de razonamiento conciso para establecer una comparativa adicional.

## Limitaciones y advertencias

- Solo ingles: los metadatos declaran `en` como unico idioma, por lo que el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de calibracion; los benchmarks cubren matematicas, codigo y conocimiento de opcion multiple, no generacion abierta.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Rendimiento dependiente del hardware: todos los benchmarks se midieron en una AMD Radeon AI PRO R9700 con `luce_server` y DSpark; en `llama.cpp` sobre otras GPU los speedups pueden no reproducirse.
- El especulador `mtp.safetensors` debe colocarse junto al GGUF para obtener la decodificacion especulativa; sin el, se pierde parte de la ventaja de velocidad.
- Es un derivado de terceros no afiliado a Thinking Machines Lab; la calidad del ajuste de pesos es responsabilidad de Lucebox.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y la atribucion requerida.
- El repositorio ocupa 56,2 GB; el despliegue en produccion debe seleccionar el artefacto adecuado al hardware para evitar descargas innecesarias.
- No hay informacion publicada sobre soporte de tool calling, agentes o multimodalidad, lo que limita su uso en pipelines que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor de inferencia: https://github.com/Luce-Org/lucebox
- Organizacion en GitHub: https://github.com/Luce-Org
- Sitio web de Lucebox: https://www.lucebox.com/
- Plataforma y aprendizaje continuo: https://www.lucebox.com/platform
- Tienda y configuraciones de hardware: https://shop.lucebox.com/
