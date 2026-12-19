# Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-2.5bit-Mac es una cuantizacion de 2,5 bits del modelo Qwen4-35B-A3B, un transformer MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Micrinf. El modelo esta disenado para ejecutarse en Mac con Apple Silicon mediante el runtime Micrinf y su motor Metal, que interpreta pesos Trellis por niveles y verifica arboles de borrador DFlash 2 para decodificacion especulativa.

La relevancia de esta edicion radica en que reduce los pesos base a 12,6 GB (38,7 GB en disco incluyendo vision y otros componentes), lo que permite ejecutar un modelo MoE de 35B en un MacBook Air de 32 GB de memoria unificada con velocidades de entre 55 y 92 tokens por segundo. Segun la evaluacion KLD-11 del autor, la cuantizacion a 2,5 bits obtiene un KLD de 0,1991 y un 85,1% de acuerdo top-1 frente a la referencia BF16 en vLLM, superando a cuantizaciones GGUF de tamano similar como Unsloth UD-IQ2_XS (0,2410) o ISTA GSQ-RCO IQ2_S (0,2837).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 64K en las evaluaciones del autor (2.5bit-Mac y 3.8bit-Mac); no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | Trellis 2,5 bits (pesos base de 12,6 GB); vision en fp16 (0,9 GB); variantes hermanas 1.9bit, 3.8bit y 5.2bit |
| Idiomas soportados | Coreano (ko) e ingles (en); el autor indica que la cabeza `korean` cubre coreano, ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizacion Trellis), libreria `trellis`; tamano del repo 78,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta edicion no reentrena el modelo: es una cuantizacion post-entrenamiento realizada con el esquema Trellis, que almacena los pesos en niveles de 2,5 bits y se ejecuta en el runtime Micrinf sobre Metal para Apple Silicon. El runtime verifica arboles de borrador DFlash 2 (decodificacion especulativa) y soporta MTP (multi-token prediction), segun los datos de velocidad publicados por el autor.

La model card no detalla el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO). La informacion disponible se centra en la metodologia de evaluacion de la cuantizacion: KLD-11 usa 382 documentos de 11 dominios y el vocabulario completo, comparando la distribucion del siguiente token frente a vLLM BF16 con los 63 tokens mas probables y un cubo para el resto de la probabilidad. La cuantizacion de vision se mantiene en fp16 en la carpeta `vision/` (0,9 GB) y solo se carga cuando hay una imagen.

## Capacidades

- Generacion de texto en coreano e ingles, con una cabeza de salida `korean` optimizada para coreano, ingles y codigo, y una cabeza `global` con el vocabulario completo.
- Razonamiento y conocimiento general: el autor reporta 407/500 en MMLU-Pro y 324/500 en KMMLU-Pro para la edicion 2.5bit-Mac.
- Generacion de codigo: la model card incluye mediciones especificas de velocidad en tareas de codigo (92,5 tok/s en modo greedy con DFlash 2).
- Vision: lectura de imagenes PNG y JPEG desde Micrinf v0.4.0, tanto en la app de Mac como en la API; la parte visual del modelo original se carga en fp16 bajo demanda.
- Modo de razonamiento con etiquetas think, desactivable (las evaluaciones del autor se hicieron con thinking off).
- API local compatible con OpenAI y Anthropic para conectar herramientas de programacion.
- Decodificacion especulativa mediante arboles DFlash 2 y soporte de MTP en el runtime.
- No se menciona soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Mac: el runtime expone una API compatible con OpenAI y Anthropic, por lo que herramientas como editores o asistentes de terminal pueden conectarse sin salir del equipo; con 64K de contexto y 92,5 tok/s en codigo (greedy, DFlash 2) es adecuado para autocompletado y refactorizacion en un MacBook Air de 32 GB.
- Atencion al cliente en coreano e ingles: la cabeza `korean` cubre ambos idiomas y codigo, y la ventana de 64K permite conversaciones multi-turno con historial extenso; el modelo cabe en memoria unificada de 32 GB, lo que facilita despliegues locales sin GPU dedicada.
- Procesamiento de documentos con imagenes: la carpeta `vision/` en fp16 permite adjuntar PNG o JPEG en la app o via API, de modo que el modelo puede extraer informacion de capturas, diagramas o formularios escaneados en un flujo local.
- Analisis de conocimiento en coreano: con 324/500 en KMMLU-Pro (64,8%) y 407/500 en MMLU-Pro (81,4%), es util para preguntas y respuestas sobre dominio coreano en entornos donde no se quiere enviar datos a la nube.
- Evaluacion de cuantizaciones para investigadores: el autor publica KLD-11 y acuerdo top-1 frente a BF16, lo que permite usar esta edicion como referencia de 2,5 bits al comparar esquemas de cuantizacion en modelos MoE.
- Prototipado de agentes con decodificacion especulativa: el soporte de arboles DFlash 2 y MTP en Micrinf permite medir el impacto de la decodificacion especulativa en tareas de generacion larga (512 tokens a 55-69 tok/s en ingles y coreano).
- Uso offline en portatiles Apple Silicon: con 38,7 GB en disco y pesos base de 12,6 GB, el modelo se ejecuta sin conexion en un MacBook Air de 32 GB, adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Calidad de cuantizacion (KLD-11, vocabulario completo, referencia vLLM BF16):

| Modelo | Pesos base | KLD-11 `global` (menor mejor) | Acuerdo top-1 (mayor mejor) |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8% |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5% |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4% |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6% |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0% |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8% |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9% |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5% |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6% |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7% |

Precision en tareas (500 preguntas por benchmark, Micrinf v0.3.1, modo `korean`, thinking off):

| Modelo | KMMLU-Pro | MMLU-Pro |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8%) | 406/500 (81,2%) |
| 2.5bit-Mac | 324/500 (64,8%) | 407/500 (81,4%) |
| 3.8bit-Mac | 329/500 (65,8%) | 409/500 (81,8%) |
| 5.2bit-Mac | 343/500 (68,6%) | 405/500 (81,0%) |

Velocidad de generacion en un MacBook Air M5 de 32 GB (una peticion, thinking off, 512 tokens generados):

| Metodo | Ingles (tok/s) | Coreano (tok/s) | Codigo (tok/s) |
|---|---:|---:|---:|
| DFlash 2 greedy | 69,4 | 65,8 | 92,5 |
| DFlash 2 sampling | 64,5 | 55,9 | 77,2 |
| MTP | 66,4 | 64,5 | 68,5 |

El prefill medido fue de 1.110 tokens/s en la informacion disponible (la cifra aparece truncada en la model card).

## Requisitos de hardware

- VRAM/memoria estimada: pesos base de 12,6 GB en cuantizacion 2,5 bits; el repo completo ocupa 78,4 GB en disco (con vision y componentes adicionales) y la model card indica 38,7 GB en disco para esta edicion.
- GPU recomendadas: Apple Silicon con Metal; las mediciones se hicieron en un MacBook Air M5 de 32 GB de memoria unificada.
- Cabe en GPU de consumo: si, en Mac con 32 GB de memoria unificada; no se proporcionan datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime Micrinf (app de Mac y CLI, con API local compatible con OpenAI y Anthropic); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato Trellis.
- Latencia y throughput: 55,9-69,4 tok/s en ingles y coreano y 68,5-92,5 tok/s en codigo segun el metodo de decodificacion; prefill de 1.110 tokens/s (dato parcial en la fuente).
- Contexto de evaluacion: 64K en 2.5bit-Mac y 3.8bit-Mac; 36K con buffer de prefill de 256 filas en la evaluacion de 5.2bit-Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD-11 | Acuerdo top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Micrinf 2.5bit-Mac (este) | 35B MoE (3B activos) | 64K evaluado | 0,1991 | 85,1% | Apache 2.0 | Hugging Face, runtime Micrinf |
| Unsloth UD-IQ2_XS | 35B MoE (3B activos) | no disponible | 0,2410 | 83,4% | Apache 2.0 (heredada) | GGUF en Hugging Face |
| ISTA GSQ-RCO IQ2_S | 35B MoE (3B activos) | no disponible | 0,2837 | 81,5% | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Micrinf 1.9bit-Mac | 35B MoE (3B activos) | no disponible | 0,3421 | 79,8% | Apache 2.0 | Hugging Face, runtime Micrinf |

Frente a cuantizaciones GGUF de tamano comparable, la edicion 2.5bit-Mac obtiene mejor KLD (0,1991 frente a 0,2410 de UD-IQ2_XS y 0,2837 de IQ2_S) con un tamano de pesos base similar (12,6 GB frente a 13,0 y 12,90 GB). La contrapartida es que requiere el runtime Micrinf y no es directamente compatible con llama.cpp.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits introduce perdida de calidad frente a BF16: KLD de 0,1991 y 85,1% de acuerdo top-1, con una caida de 3 puntos en KMMLU-Pro (324/500 frente a 339/500 en BF16).
- Tres respuestas de la evaluacion 2.5bit-Mac alcanzaron el limite de generacion, lo que sugiere posibles truncamientos en respuestas largas.
- El modelo esta orientado a coreano e ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- La evaluacion de tareas se realizo con thinking off y sin semilla fija, por lo que los numeros tienen variabilidad no cuantificada.
- Dependencia del runtime Micrinf y del formato Trellis: no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI para estos pesos.
- La carpeta de vision (0,9 GB en fp16) se carga bajo demanda; sin descargarla no hay capacidades de imagen.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes con herramientas.
- Licencia Apache 2.0, permisiva para uso comercial, pero heredada del modelo base Qwen/Qwen4-35B-A3B; conviene verificar las condiciones del modelo original.
- La model card no detalla sesgos conocidos ni datos de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Micrinf (GitHub): https://github.com/Micrinf/micrinf
- Variante 1.9bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Variante 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Variante 5.2bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
