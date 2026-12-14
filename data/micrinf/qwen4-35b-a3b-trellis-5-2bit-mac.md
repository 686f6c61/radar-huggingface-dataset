# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-5.2bit-Mac es una cuantización de 5,2 bits del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicada por Micrinf y optimizada para ejecutarse en Apple Silicon mediante el motor Metal del runtime Micrinf. El modelo emplea pesos Trellis por niveles y decodificación especulativa con árboles de borrador DFlash 2, lo que permite ejecutar un MoE de 35B en equipos Mac con memoria unificada de 48 GB o más.

La relevancia de esta ficha radica en que Micrinf publica una evaluación comparativa de calidad de cuantización (KLD-11) frente a 13 modelos cuantizados de la misma base, incluyendo las series GGUF de Unsloth e ISTA-DASLab. Con 25,8 GB de pesos base, esta edición de 5,2 bits obtiene un KLD de 0,0645 y una coincidencia top-1 del 92,55 % frente a la referencia BF16 en vLLM, superando a UD-Q5_K_S (0,0731 / 91,66 %) con un tamaño ligeramente inferior.

El repo ocupa 97,8 GB e incluye, además de los pesos cuantizados, el modelo borrador DFlash 2 (Apache-2.0, sin modificar) y una tabla n-gram para decodificación especulativa. La licencia es Apache-2.0, heredada del modelo base Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantización Trellis por niveles |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 64K en las ediciones 2.5bit y 3.8bit; la evaluación de 5.2bit usó 36K con búfer de prefill de 256 filas |
| Tipos de cuantizacion | Trellis 5,2 bits (pesos base de 25,8 GB, sin n-gram ni MTP) |
| Idiomas soportados | Coreano (ko) e inglés (en); el modo `korean` cubre coreano, inglés y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (runtime Trellis / Micrinf Mac Metal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Micrinf aplica sobre él una cuantización Trellis por niveles de 5,2 bits, que reduce los pesos base a 25,8 GB (excluyendo la tabla n-gram y el módulo MTP). El paquete incluye además un modelo borrador DFlash 2 de Inco AI, distribuido sin modificar, y una tabla n-gram para la decodificación especulativa.

La verificación de árboles de borrador sigue el trabajo publicado de SpecInfer, EAGLE-2 y DDTree. El runtime Micrinf (v0.3.1 en la evaluación) ejecuta el motor Metal sobre Apple Silicon y expone una API local compatible con OpenAI y Anthropic, además de una app de chat para Mac. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en coreano e inglés, con modo `global` para el vocabulario completo y modo `korean` optimizado para coreano, inglés y código.
- Razonamiento con modo de pensamiento (thinking) desactivable; la evaluación se realizó con thinking off.
- Generación de código, con velocidades medidas superiores al texto en inglés y coreano.
- Decodificación especulativa con árboles de borrador DFlash 2 y verificación tree-based (SpecInfer, EAGLE-2, DDTree).
- API local compatible con OpenAI y Anthropic para conectar herramientas de programación.
- Ejecución local en Apple Silicon (Metal) con presupuesto de memoria configurable.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Asistente de programación local en Mac: el modelo se conecta mediante la API local compatible con OpenAI/Anthropic a editores y herramientas de código; con 63,6 tok/s en generación de código (DFlash 2 greedy) y 25,8 GB de pesos es viable en MacBook con 48 GB o más.
- Chat multilingüe coreano-inglés en local: el modo `korean` cubre coreano, inglés y código con un head de salida reducido, útil para atención al usuario en coreano sin salir del equipo.
- Evaluación de calidad de cuantización: el paquete incluye tablas KLD-11 y precisión en KMMLU-Pro/MMLU-Pro que permiten comparar el impacto de la cuantización frente a BF16 antes de desplegar.
- Procesamiento de documentos largos en local: con contexto de hasta 64K en las ediciones 2.5bit/3.8bit (36K en la evaluación de 5.2bit) se pueden resumir o analizar documentos extensos en un Mac con memoria unificada.
- Investigación en decodificación especulativa: el repo incluye el borrador DFlash 2 y la tabla n-gram, lo que permite reproducir y experimentar con verificación de árboles (SpecInfer, EAGLE-2, DDTree).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con Metal y licencia Apache-2.0, es adecuado para datos sensibles que no pueden salir del dispositivo.
- Comparación de runtimes: sirve como referencia para medir throughput de prefill (1.119 tok/s con 2.048 tokens de entrada; 1.002 tok/s con 20.480) en Apple Silicon frente a alternativas GGUF.

## Benchmarks y rendimiento

Calidad de cuantización (KLD-11, 349 documentos, vocabulario completo, referencia vLLM BF16):

| Modelo | Pesos base | KLD-11 `global` ↓ | Coincidencia top-1 ↑ |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4039 | 77,91 % |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3514 | 79,95 % |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2809 | 81,88 % |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1906 | 85,36 % |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2773 | 81,66 % |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2388 | 83,51 % |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1842 | 85,70 % |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1459 | 87,04 % |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0898 | 90,96 % |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0967 | 89,90 % |
| **Micrinf 5.2bit-Mac** | **25,8 GB** | **0,0645** | **92,55 %** |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0731 | 91,66 % |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0579 | 92,77 % |

Precisión en tareas (500 preguntas por benchmark, Micrinf v0.3.1, modo `korean`, thinking off):

| Modelo | KMMLU-Pro ↑ | MMLU-Pro ↑ |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8 %) | 406/500 (81,2 %) |
| Micrinf 2.5bit-Mac | 324/500 (64,8 %) | 407/500 (81,4 %) |
| Micrinf 3.8bit-Mac | 329/500 (65,8 %) | 409/500 (81,8 %) |
| **Micrinf 5.2bit-Mac** | **343/500 (68,6 %)** | **405/500 (81,0 %)** |

Velocidad (MacBook Air M5 de 32 GB, una petición, thinking off, 512 tokens generados, contexto de 8K):

| Generación (tok/s) | Inglés | Coreano | Código |
|---|---:|---:|---:|
| DFlash 2 greedy | 53,6 | 51,2 | 63,6 |
| DFlash 2 sampling | 56,0 | 50,3 | 63,7 |

Prefill: 1.119 tok/s con 2.048 tokens de entrada y 1.002 tok/s con 20.480 tokens. Muestreo con temperature 0,7, top-p 0,8 y top-k 20. En el Mac de 32 GB el módulo MTP superó el presupuesto de memoria por defecto.

## Requisitos de hardware

- Memoria del sistema: se recomienda un mínimo de 48 GB de memoria unificada en Apple Silicon; el repo ocupa 97,8 GB en disco y los pesos base 25,8 GB (más n-gram, MTP y borrador DFlash 2).
- GPU: el runtime Micrinf Mac Metal está diseñado para Apple Silicon; no se documenta soporte para GPU NVIDIA en esta información.
- Pruebas de velocidad: realizadas en un MacBook Air M5 de 32 GB con contexto de 8K, donde MTP no cupo en el presupuesto de memoria por defecto.
- Despliegue: runtime Micrinf (Mac Metal), con app de chat y API local compatible con OpenAI y Anthropic. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos Trellis.
- Rendimiento estimado: 53,6–63,7 tok/s de generación y 1.002–1.119 tok/s de prefill en el hardware de prueba citado.

## Comparativa con modelos similares

| Modelo | Pesos base | KLD-11 | Top-1 | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Micrinf 5.2bit-Mac (este) | 25,8 GB | 0,0645 | 92,55 % | Apache-2.0 | Runtime Trellis/Metal para Apple Silicon |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0731 | 91,66 % | Apache-2.0 (base) | GGUF, ecosistema llama.cpp |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0898 | 90,96 % | Apache-2.0 | Misma familia, menor tamaño y menor calidad |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1842 | 85,70 % | Apache-2.0 (base) | GGUF, mayor compresión |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0579 | 92,77 % | Apache-2.0 | Techo de calidad de la familia |

## Limitaciones y advertencias

- La cuantización a 5,2 bits introduce degradación medible frente a BF16: KLD-11 de 0,0645 y coincidencia top-1 del 92,55 %, frente a 0,0579 y 92,77 % del all-INT8 de referencia.
- La evaluación de tareas usó 36K de contexto y un búfer de prefill de 256 filas en la edición 5.2bit, inferior a los 64K de las ediciones 2.5bit y 3.8bit; el rendimiento con contextos más largos no está documentado.
- El muestreo no usó semilla fija y el modo de pensamiento estaba desactivado; los resultados pueden variar con otras configuraciones.
- Idiomas limitados a coreano e inglés (más código); no se documenta soporte multilingüe amplio.
- Dependencia del runtime Micrinf y de Apple Silicon (Metal); no hay formatos GGUF ni soporte documentado para GPU NVIDIA.
- El módulo MTP superó el presupuesto de memoria por defecto en el Mac de 32 GB usado en las pruebas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen y el borrador DFlash 2 tienen sus propias condiciones que deben revisarse.
- No se documentan sesgos específicos ni tasas de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Runtime Micrinf: https://github.com/Micrinf/micrinf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash 2 (Inco AI): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Edición 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edición 3.8bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
