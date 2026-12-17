# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-5.2bit-Mac es una cuantizacion de 5,2 bits del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Micrinf y orientada a ejecucion local en Apple Silicon mediante el runtime propio Micrinf y su motor Metal. El modelo base es un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token, lo que permite inferencia con un coste computacional muy inferior al de un modelo denso de ese tamano.

La ficha destaca por su esquema de cuantizacion "Trellis" por niveles, que segun el autor obtiene el KLD mas bajo de las cuatro ediciones Mac de Micrinf (0,0653 en KLD-11 con modo `global` y 92,5 % de acuerdo top-1 frente a la referencia BF16 en vLLM). Incluye un modelo borrador DFlash 2 para decodificacion especulativa con verificacion en arbol, y expone cabeceras de salida `korean` (coreano, ingles y codigo) o `global` (vocabulario completo).

Es relevante porque demuestra que una cuantizacion agresiva (5,2 bits, 25,8 GB de pesos base) puede igualar o superar en precision a cuantizaciones GGUF de tamano comparable (UD-Q5_K_S, 25,9 GB, KLD 0,0742) en hardware de consumo Apple con 48 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); pesos cuantizados a 5,2 bits con esquema Trellis por niveles |
| Parametros activos | 3B (A3B del modelo base) |
| Longitud de contexto | No disponible de forma oficial; en evaluacion se uso contexto de 36K (5.2bit-Mac) y 64K (2.5bit y 3.8bit) |
| Tipos de cuantizacion | Trellis 5,2 bits (esta edicion); la familia Micrinf Mac incluye 1,9, 2,5, 3,8 y 5,2 bits, mas una referencia all-INT8 experts |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`), con cabecera `korean` optimizada tambien para codigo |
| Licencia | Apache-2.0 (pesos cuantizados y modelo base) |
| Formato de pesos | safetensors (libreria `trellis`); 50,5 GB en disco, 97,8 GB de tamano total del repositorio |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del MoE Qwen4-35B-A3B, no un entrenamiento nuevo. La arquitectura subyacente es un transformer con capas de mezcla de expertos: 35B parametros totales con 3B activos por token. La cuantizacion emplea un esquema propietario denominado Trellis, con pesos organizados en niveles y un formato de pesos safetensors gestionado por la libreria `trellis`.

El paquete incorpora un modelo borrador DFlash 2 (de Inco AI, Apache-2.0, distribuido sin modificar) para decodificacion especulativa, con verificacion de arboles de borradores inspirada en SpecInfer, EAGLE-2 y DDTree. El autor menciona tambien MTP (multi-token prediction) en las notas de evaluacion, aunque los tamanos reportados lo excluyen. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en coreano e ingles, con cabecera `korean` optimizada para coreano, ingles y codigo, y cabecera `global` para el vocabulario completo.
- Razonamiento y conocimiento general evaluados en KMMLU-Pro (68,6 %) y MMLU-Pro (81,0 %) en la edicion 5.2bit-Mac.
- Generacion de codigo: el benchmark de velocidad reporta hasta 63,6 tok/s en tareas de codigo con decodificacion especulativa greedy.
- Decodificacion especulativa con DFlash 2 y verificacion en arbol, que acelera la generacion respecto a decodificacion autoregresiva estandar.
- Modo de pensamiento (thinking) configurable; las evaluaciones publicadas se realizaron con thinking desactivado.
- API local compatible con OpenAI y Anthropic para conectar herramientas de programacion.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se integra mediante la API local compatible con OpenAI y Anthropic del runtime Micrinf, de modo que herramientas tipo IDE o CLI pueden conectarse sin salir del equipo; la cabecera `korean` cubre codigo y comentarios en ingles y coreano.
- Chat multilingue coreano-ingles en escritorio: con 48 GB o mas de memoria unificada, el modelo gestiona conversaciones multi-turno en una MacBook o Mac Studio sin depender de la nube, usando la cabecera `korean` para calidad optimizada en esos idiomas.
- Evaluacion de cuantizaciones y reproducibilidad de investigacion: el autor publica KLD-11 y acuerdos top-1 frente a BF16, lo que permite usar esta edicion como referencia para estudiar el impacto de la cuantizacion Trellis en modelos MoE.
- Generacion de codigo en local con baja latencia: con 53,6-63,6 tok/s en generacion y 1.119 tok/s de prefill en un M5 de 32 GB, es adecuado para autocompletado y generacion de fragmentos cortos en un flujo de desarrollo interactivo.
- Prototipado de decodificacion especulativa: al incluir el borrador DFlash 2 y verificacion en arbol, sirve para experimentar con tecnicas de aceleracion de inferencia en Metal sobre Apple Silicon.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con pesos Apache-2.0, encaja en escenarios donde los datos no pueden salir del dispositivo, como analisis de documentos internos en coreano o ingles.
- Inferencia por lotes en Mac Studio: con 50,5 GB en disco y 48 GB de RAM recomendados, se puede mantener el modelo residente para tareas de resumen o clasificacion de texto en un flujo continuo.

## Benchmarks y rendimiento

Calidad de cuantizacion (KLD-11, 382 documentos en 11 dominios, vocabulario completo, comparado con vLLM BF16):

| Modelo | Pesos base | KLD-11 `global` (menor es mejor) | Acuerdo top-1 |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8 % |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0 % |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8 % |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9 % |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5 % |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6 % |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7 % |

Precision en tareas (500 preguntas por benchmark, modo `korean`, thinking desactivado):

| Modelo | KMMLU-Pro | MMLU-Pro |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8 %) | 406/500 (81,2 %) |
| Micrinf 2.5bit-Mac | 324/500 (64,8 %) | 407/500 (81,4 %) |
| Micrinf 3.8bit-Mac | 329/500 (65,8 %) | 409/500 (81,8 %) |
| Micrinf 5.2bit-Mac | 343/500 (68,6 %) | 405/500 (81,0 %) |

Velocidad (MacBook Air M5 de 32 GB, una peticion, thinking desactivado, 512 tokens generados, contexto de 8K):

| Metrica | Ingles | Coreano | Codigo |
|---|---:|---:|---:|
| DFlash 2 greedy (tok/s) | 53,6 | 51,2 | 63,6 |
| DFlash 2 sampling (tok/s) | 56,0 | 50,3 | 63,7 |

Prefill: 1.119 tok/s con 2.048 tokens de entrada y 1.002 tok/s con 20.480 tokens. Muestreo con temperature 0,7, top-p 0,8 y top-k 20.

## Requisitos de hardware

- Memoria: al menos 48 GB de memoria unificada recomendados por el autor; 50,5 GB en disco.
- GPU: disenado para Apple Silicon con Metal (M-series). No se documenta soporte en GPU NVIDIA ni AMD.
- Inferencia en GPU de consumo: no aplica en el sentido habitual; el objetivo son Mac con memoria unificada de 48 GB o superior, como Mac Studio o MacBook Pro de gama alta. En un M5 de 32 GB se pudo medir con contexto de 8K, aunque MTP excedio el presupuesto de memoria por defecto.
- Despliegue: runtime Micrinf (motor Metal), con app de chat y API local compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos Trellis.
- Latencia y throughput: 53,6-63,7 tok/s de generacion y 1.002-1.119 tok/s de prefill segun las mediciones del autor en M5 de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD-11) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Micrinf 5.2bit-Mac | 35B totales / 3B activos | 36K en evaluacion | 0,0653 | Apache-2.0 | Hugging Face, runtime Micrinf |
| Unsloth UD-Q5_K_S (GGUF) | 35B totales / 3B activos | No disponible | 0,0742 | Apache-2.0 | Hugging Face, llama.cpp y derivados |
| Micrinf 3.8bit-Mac | 35B totales / 3B activos | 64K en evaluacion | 0,0915 | Apache-2.0 | Hugging Face, runtime Micrinf |
| ISTA GSQ-RCO IQ3_XXS | 35B totales / 3B activos | No disponible | 0,1883 | Apache-2.0 | Hugging Face, GGUF |

Frente a UD-Q5_K_S, la edicion 5.2bit-Mac obtiene mejor KLD (0,0653 frente a 0,0742) y mejor acuerdo top-1 (92,5 % frente a 91,6 %) con un tamano de pesos practicamente identico (25,8 frente a 25,9 GB), aunque esta restringida al runtime Micrinf y a Apple Silicon, mientras que el GGUF es portable a multiples backends.

## Limitaciones y advertencias

- Restriccion de plataforma: los pesos Trellis estan pensados para el motor Metal de Micrinf en Apple Silicon; no hay soporte documentado en CUDA ni en backends GGUF estandar.
- Idiomas: solo coreano e ingles; el rendimiento en castellano no esta evaluado ni se garantiza.
- Contexto: el contexto maximo oficial no esta documentado; las evaluaciones usaron 36K y 64K, por lo que no debe asumirse una ventana mayor sin verificacion.
- Alucinacion: no se publican tasas de alucinacion; como todo LLM, el riesgo existe y no hay datos especificos para esta cuantizacion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Dependencia de un runtime propietario: la libreria `trellis` y el runtime Micrinf son de un unico autor, lo que limita la portabilidad y el soporte a largo plazo.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el borrador DFlash 2 tambien son Apache-2.0; conviene revisar las condiciones del modelo base original.
- Evaluacion no determinista: las pruebas de precision usaron muestreo por defecto sin semilla fija, por lo que las cifras tienen variabilidad no cuantificada.
- MTP: en el Mac de 32 GB de prueba excedio el presupuesto de memoria por defecto, por lo que su uso en equipos con menos de 48 GB puede no ser viable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2 de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Edicion 1.9bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Edicion 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edicion 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
