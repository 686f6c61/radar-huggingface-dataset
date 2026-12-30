# flintglass/PrismPyTorch-4B-GGUF

## Resumen

PrismPyTorch-4B-GGUF es la distribucion cuantizada en formato GGUF de PrismPyTorch-4B, un modelo de 4.205.751.296 parametros (aproximadamente 4B) afinado por el usuario flintglass a partir de Qwen/Qwen3.5-4B. Su especializacion es el codigo de sistemas de deep learning en PyTorch 2.x: modulos en memoria, autograd, formas de tensores, preservacion de dtype y dispositivo, estabilidad numerica y gradientes finitos no NaN. El modelo resuelve un nicho concreto: generar soluciones de PyTorch verificables mediante ejecucion real (forward en CPU y backward) frente a tests visibles y ocultos de caracter adversarial.

El ajuste se realizo sobre el corpus sintetico flintglass/PrismPyTorch-Hard-Corpus (100 % Apache-2.0, sintetizado con google/gemma-4-26b-a4b-it) mediante un adaptador LoRA PEFT publicado aparte como flintglass/PrismPyTorch-4B. La version GGUF que aqui se describe ofrece un unico archivo de 2,55 GB en cuantizacion Q4_K_M, pensado para ejecutarse con llama.cpp u Ollama en hardware de consumo. El resultado publicado pasa de un 4,60 % a un 28,20 % de Pass@1 en la suite hard_test (n=500) respecto al mismo modelo base sin entrenar.

Su relevancia actual es doble: por un lado, demuestra que un modelo de ~4B puede aproximarse a modelos de decenas o cientos de miles de millones de parametros en una tarea de codigo tan especifica como PyTorch de bajo nivel; por otro, lo hace con licencia Apache-2.0 y en un formato que cabe en una GPU de consumo o incluso en CPU, lo que facilita el despliegue local de asistentes de generacion y depuracion de codigo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (arquitectura exacta no disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 2,55 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismPyTorch-4B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, a la que se superpone un afinado con LoRA PEFT entrenado por flintglass. La model card no detalla el numero de capas, cabezas de atencion, dimension del modelo ni si el modelo base emplea tecnicas como atencion lineal o mezcla de expertos; esos datos no estan disponibles en la informacion proporcionada. El checkpoint del adaptador se selecciono exclusivamente sobre el conjunto de validacion (`best_epoch=1`), sin tunear contra el conjunto de test.

El entrenamiento se realizo sobre flintglass/PrismPyTorch-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (licencia Apache-2.0) y filtrado verificando cada solucion con un arnes de PyTorch 2.x en CPU: forward, backward con autograd, comprobaciones de formas exactas de tensor, preservacion de dtype y dispositivo, estabilidad numerica, `torch.allclose` frente a implementaciones de referencia ingenuas y gradientes finitos no NaN, tanto en tests visibles como en conjuntos ocultos adversariales. La model card declara que el entrenamiento se hizo unicamente sobre ese corpus, sin mencionar RLHF ni DPO. La distribucion publicada en GGUF es la cuantizacion Q4_K_M del modelo ajustado.

## Capacidades

- Generacion de codigo Python especializado en PyTorch 2.x: modulos `nn.Module` en memoria, funciones de perdida, capas, operaciones tensoriales y algoritmos de autograd.
- Verificabilidad por ejecucion: las soluciones generadas siguen el formato de problemas con harnesses de test, pensado para ejercer el codigo en forward y backward.
- Razonamiento tecnico de paso multiple orientado a depurar formas, dtypes y dispositivos en tensores.
- Reduccion de verbosidad respecto al base: el modelo afinado genera un 17,7 % menos de tokens de salida en la suite de evaluacion (959,1 frente a 1165,8 de media).
- Conversacional (tag `conversational` en el Hub), apto para chat multi-turno con preguntas tecnicas.
- Compatible con llama.cpp y Ollama mediante GGUF, con endpoints compatibles (`endpoints_compatible` en las etiquetas).
- No hay evidencia en la informacion proporcionada de soporte de vision, audio, tool calling estructurado ni modo de razonamiento explicito (etiquetas think). Estos extremos deben considerarse no disponibles.

## Casos de uso

- Asistente local de generacion de modulos PyTorch: un desarrollador describe una capa, una funcion de perdida o un bloque de entrenamiento y el modelo produce codigo `nn.Module` que se puede validar inmediatamente con un test de forward/backward en CPU.
- Autocompletado y revision de codigo en IDE: por su tamano de 2,55 GB en Q4_K_M cabe junto al editor en un portatil con GPU de consumo o incluso CPU, permitiendo sugerencias de codigo PyTorch sin conexion externa.
- Generacion de tests de autograd: dados un modulo y una funcion, el modelo puede redactar comprobaciones de formas, dtypes, `torch.allclose` y gradientes finitos, utiles para pipelines de CI.
- Educacion y documentacion tecnica: explicar y ejemplificar como construir capas o algoritmos desde cero en PyTorch 2.x, con codigo ejecutable y no solo pseudocodigo.
- Automatizacion en pipelines de integracion continua: integrado tras llama-server, puede procesar problemas encolados para proponer parches o implementaciones que luego se ejecutan contra la suite del proyecto.
- Prototipado rapido en investigacion: para investigadores que necesitan esbozos de algoritmos tensoriales (atencion, normalizaciones, kernels logicos en Python) antes de llevarlos a extensiones C++/Triton.
- Despliegue en entornos con privacidad estricta: al ser Apache-2.0 y ejecutable localmente con Ollama, es adecuado para entornos donde el codigo no puede salir a servicios en la nube.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la suite hard_test (n=500), evaluada sobre el modelo completo PrismPyTorch-4B y no sobre la cuantizacion GGUF concreta:

| Modelo | All-PyTorch Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 59,40 % | 98,0 % | 81,4 % | 59,4 % | 1181,4 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 53,00 % | 99,0 % | 79,0 % | 53,0 % | 1046,8 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 39,80 % | 59,4 % | 51,8 % | 39,8 % | 1784,3 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 39,20 % | 76,2 % | 58,8 % | 39,2 % | 1436,8 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 29,80 % | 67,2 % | 46,6 % | 29,8 % | 1530,1 |
| flintglass/PrismPyTorch-4B | 28,20 % | 73,0 % | 42,8 % | 28,2 % | 959,1 |
| Qwen/Qwen3.5-4B (mismo base sin entrenar) | 4,60 % | 60,6 % | 11,4 % | 4,6 % | 1165,8 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de la tabla anterior proceden de la evaluacion propia del autor del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: alrededor de 2,55 GB solo para los pesos, mas overhead de contexto KV; con 8192 tokens de contexto el uso total tipico queda en el rango de 3 a 5 GB, dependiendo de la implementacion y de la precision de la cache KV.
- GTX 1650 4 GB o superior y RTX 3060 6 GB/12 GB en el rango consumer son suficientes; tambien cabe con holgura en RTX 4060, RTX 4070 y RTX 4090 (donde las limitaciones son de latencia, no de memoria).
- En gama profesional, A100, H100, L40S o GPUs equivalentes no son necesarias para este modelo, aunque pueden usarse para servir muchas peticiones concurrentes.
- Funciona en CPU: al ser un GGUF Q4_K_M de 2,55 GB, llama.cpp puede ejecutarlo en CPU con RAM suficiente (4-6 GB recomendados), con throughput notablemente menor que en GPU.
- Opciones de despliegue: `llama-server -hf flintglass/PrismPyTorch-4B-GGUF:Q4_K_M --port 8080 -c 8192` o `ollama run hf.co/flintglass/PrismPyTorch-4B-GGUF:Q4_K_M`. El tag de transformers indica compatibilidad con la libreria, pero para este archivo GGUF las rutas documentadas son llama.cpp y Ollama. No se documentan integraciones con vLLM o TGI en la informacion disponible.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada (el autor no publica mediciones de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en hard_test | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| flintglass/PrismPyTorch-4B (GGUF Q4_K_M) | 4,2B | no disponible | 28,20 % | Apache-2.0 | Hugging Face, llama.cpp, Ollama |
| Qwen/Qwen3.5-4B (base sin entrenar) | ~4B | no disponible | 4,60 % | Apache-2.0 (segun el proyecto base) | Hugging Face |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | ~35B | no disponible | 29,80 % | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | ~27B | no disponible | 39,20 % | no disponible en la informacion | Hugging Face |

En la misma categoria de modelos dedicados a codigo PyTorch y con estos benchmarks, PrismPyTorch-4B se acerca al rendimiento de Qwen3.6-35B-A3B (28,20 % frente a 29,80 %) con un modelo diez veces menor en parametros, y queda por debajo de modelos de 27B-120B. Frente a su propio base gana 23,6 puntos de Pass@1. No se dispone en la informacion recibida de otros modelos comparables con la misma especializacion PyTorch, por lo que esta seccion se limita a la tabla anterior.

## Limitaciones y advertencias

- Riesgo de alucinacion en APIs de PyTorch: el modelo puede inventar argumentos, nombres de funciones o semantica de operaciones; se recomienda ejecutar siempre el codigo generado con forward y backward antes de usarlo.
- El entrenamiento se hizo sobre un corpus sintetico y enfocado: el modelo esta optimizado para modulos PyTorch en memoria y algoritmos tensoriales; explicitamente se excluyen extensiones CUDA/Triton C++ y operaciones de E/S en disco.
- Pass@1 global de 28,20 % en la suite de evaluacion: aun con la mejora sobre el base, 7 de cada 10 intentos siguen fallando en el conjunto completo, por lo que requiere validacion automatica.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivarse de Qwen/Qwen3.5-4B hereda el comportamiento de ese modelo base en idiomas y dominios no especificos.
- Idiomas: no se publica lista de idiomas soportados. La model card esta en ingles y no hay evidencia de calidad en castellano.
- Longitud de contexto: no documentada para este modelo; el ejemplo de quickstart usa `-c 8192`, por lo que conviene limitar las entradas a ese valor salvo verificacion propia.
- Licencia: Apache-2.0, con uso comercial permitido. El corpus sintetico tambien se declara Apache-2.0, sintetizado con google/gemma-4-26b-a4b-it. No se documentan restricciones adicionales.
- Los benchmarks publicados corresponden al modelo con adaptador, no a la cuantizacion GGUF Q4_K_M; el autor no reporta el impacto especifico de la cuantizacion en la tasa de Pass@1.
- Modelo sin historial de descargas (0 descargas en el Hub) y creado y actualizado el mismo dia (2026-12-29): madurez y comunidad minimas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismPyTorch-4B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismPyTorch-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPyTorch-Hard-Corpus
- Modelo sintetizador del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
