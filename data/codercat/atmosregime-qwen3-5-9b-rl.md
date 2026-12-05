# codercat/AtmosRegime-Qwen3.5-9B-RL

## Resumen

AtmosRegime-Qwen3.5-9B-RL es un ajuste fino del modelo Qwen3.5-9B desarrollado por el autor codercat, entrenado mediante aprendizaje por refuerzo con recompensas verificables (RLVR) sobre problemas de cálculo atmosférico y ambiental. El modelo nace del articulo *Physical regime changes expose formula misuse in large language models* (arXiv:2611.28669), cuyo hallazgo central es que los modelos de lenguaje fallan al aplicar formulas fisicas cuando cambian de regimen (por ejemplo, al pasar de un regimen fisico a otro con condiciones distintas), aplicando la formula estandar aunque no corresponda.

La relevancia del modelo reside en su metodo de entrenamiento: en lugar de ajuste supervisado clasico, emplea DAPO (una variante de optimizacion de politica proximal) en el framework verl, con una recompensa binaria que solo se concede si el programa Python generado por el modelo se ejecuta y devuelve la respuesta certificada. Segun el articulo, este entrenamiento permite a Qwen3.5-9B igualar a DeepSeek V4 Flash en los problemas de regimen del benchmark, ambos sin modo de razonamiento activado.

El modelo tiene 9.409.813.744 parametros, un repositorio de 18,8 GB en safetensors y se distribuye con licencia Apache 2.0. Es un modelo especializado, no un asistente general: fue entrenado y evaluado exclusivamente sobre las plantillas y el benchmark del estudio, y responde generando codigo Python que define una funcion `solve()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); el tag de Hugging Face indica qwen3_5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B con el modo de razonamiento desactivado (thinking off). El entrenamiento se realiza con DAPO en el framework verl. La funcion de recompensa es binaria: vale 1 cuando el programa Python escrito por el modelo se ejecuta correctamente y devuelve la respuesta certificada, y 0 en caso contrario. No se aplica ajuste supervisado sobre respuestas de referencia en esta fase, sino optimizacion directa contra la verificacion de la salida.

Los datos de entrenamiento se generan a partir de las plantillas del fold 1 (29 de los 70 mecanismos, divididos por cluster), cada uno en sus versiones "inside", "outside" y "given". La configuracion reportada es: tasa de aprendizaje 1e-6, 128 problemas por 8 muestras por paso, hasta 120 pasos y semilla 42. La innovacion tecnica destacable es el uso de recompensas verificables por ejecucion de codigo en un dominio cientifico con cambios de regimen fisico, lo que penaliza explicitamente el uso de la formula estandar cuando el regimen no la admite.

## Capacidades

- Generacion de codigo Python: el modelo responde con un programa que define una funcion `solve()` que resuelve el problema planteado.
- Calculo atmosferico y ambiental: aplicacion de formulas fisicas en distintos regimenes, incluyendo casos donde la formula estandar no es valida.
- Razonamiento sin modo thinking: funciona con el razonamiento desactivado, lo que reduce la latencia frente a modelos que requieren cadena de pensamiento extendida.
- Formato de prompt fijo: requiere el system prompt y la plantilla de usuario proporcionados por `atmoscoder_rl.prompts.chat(problem)` del repositorio de codigo.
- Verificabilidad: la salida es ejecutable y evaluable automaticamente mediante `atmoscoder_rl/evaluation/`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el flujo se limita a generar un programa que resuelve un problema concreto.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: vision (el tag image-text-to-text aparece en Hugging Face, pero la model card no describe uso de imagen); no se documenta audio ni otras modalidades.

## Casos de uso

- Evaluacion de modelos cientificos en regimenes fisicos: usar el modelo como referencia para medir si un LLM aplica correctamente formulas atmosfericas cuando cambian las condiciones de regimen, comparando su salida con la respuesta certificada.
- Generacion de codigo de calculo atmosferico verificable: el modelo produce funciones `solve()` ejecutables que pueden integrarse en pipelines de validacion automatica, ya que la recompensa de entrenamiento garantiza que el codigo se ejecuta y devuelve un resultado comprobable.
- Investigacion en RLVR: servir como checkpoint de partida o comparacion en estudios sobre aprendizaje por refuerzo con recompensas verificables aplicado a dominios cientificos con reglas fisicas estrictas.
- Docencia y formacion en fisica atmosferica: generar programas que resuelven problemas de mecanismos concretos del benchmark, utiles para ilustrar cuando una formula estandar deja de ser valida.
- Benchmarking de robustez ante cambios de regimen: emplear el modelo para construir conjuntos de prueba que detecten el uso indebido de formulas en otros modelos, usando las plantillas inside/outside/given del estudio.
- Reproduccion parcial de resultados del articulo: dado que este checkpoint es un solo fold y una sola semilla, sirve para explorar el comportamiento del entrenamiento DAPO en este dominio, aunque no reproduce exactamente las cifras medias del paper.
- Automatizacion de calculos ambientales acotados: para problemas que encajen en las plantillas del estudio, el modelo puede generar el codigo de calculo y el pipeline de evaluacion puede validar la respuesta sin intervencion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica cualitativamente que, en el articulo, este entrenamiento permite a Qwen3.5-9B igualar a DeepSeek V4 Flash en los problemas de regimen del benchmark, ambos sin thinking, pero no se proporcionan cifras numericas en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parametros, en fp16 se requieren aproximadamente 18,8 GB solo para los pesos; en cuantizacion de 8 bits, unos 9,4 GB; en 4 bits, unos 4,7 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 (40 GB o 80 GB) o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 justo o cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion de 8 bits o inferior; en GPUs de 16 GB requiere cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtmosRegime-Qwen3.5-9B-RL | 9.409.813.744 | no disponible | RLVR sobre calculo atmosferico | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | no disponible en la informacion | no disponible | Modelo general | Apache 2.0 (segun la model card) | Hugging Face |
| DeepSeek V4 Flash | no disponible en la informacion | no disponible | Modelo general | no disponible | no disponible |

La model card menciona a DeepSeek V4 Flash como referencia de rendimiento en el benchmark del articulo, pero no aporta especificaciones tecnicas de ese modelo ni de otros comparables dentro de la misma categoria de calculo atmosferico.

## Limitaciones y advertencias

- Checkpoint unico: corresponde a un solo fold y una sola semilla; las cifras del articulo promedian dos folds y dos semillas, por lo que este modelo por si solo no reproduce exactamente esos resultados.
- Cobertura incompleta de mecanismos: el RL rara vez ensena al modelo una formula que su base casi nunca producia; donde el entrenamiento no reparo un mecanismo, el modelo puede seguir devolviendo el valor de la formula estandar.
- Dominio restringido: fue entrenado y probado solo con las plantillas y el benchmark del estudio; no es un asistente general de ciencia atmosferica.
- Formato de prompt obligatorio: debe usarse el mismo formato de entrenamiento (`atmoscoder_rl.prompts.chat(problem)`); otros formatos pueden degradar la calidad de la salida.
- Idioma: solo ingles.
- Riesgo de alucinacion: el modelo puede generar programas que se ejecutan pero aplican la formula incorrecta en regimenes no cubiertos por el entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero la especializacion del modelo limita su utilidad fuera del dominio de calculo atmosferico del estudio.
- Caveat de produccion: la salida debe validarse ejecutando el programa y comprobando el resultado con el pipeline de evaluacion; no se debe confiar en el codigo generado sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codercat/AtmosRegime-Qwen3.5-9B-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Articulo: https://arxiv.org/abs/2611.28669
- Codigo y datos: https://github.com/acodercat/AtmosRegime
- Coleccion AtmosRegime: https://huggingface.co/collections/codercat/atmosregime
