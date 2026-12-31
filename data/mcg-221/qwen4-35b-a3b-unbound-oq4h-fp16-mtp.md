# McG-221/Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp es una version cuantizada para Apple Silicon del modelo Qwen4-35B-A3B-Unbound, publicada por el usuario McG-221 en Hugging Face. Se trata de una conversion al formato MLX con cuantizacion `oQ4h` (4 bits) y pesos en fp16 para el modulo de prediccion multi-token (MTP), pensada para ejecutarse en hardware de Apple mediante la libreria MLX y el runtime oMLX.

El modelo deriva de nokeepai/Qwen4-35B-A3B-Unbound, una variante de la familia Qwen4 de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. La cuantizacion a 4 bits reduce el espacio en disco y la memoria necesaria para inferencia en equipos con memoria unificada limitada.

Es relevante para desarrolladores que trabajan en Mac con chip Apple Silicon (serie M) y necesitan ejecutar localmente un modelo MoE de gran tamano con contexto y capacidades de razonamiento, sin depender de GPUs dedicadas. La ficha se basa exclusivamente en los metadatos disponibles; el autor no ha publicado model card detallada, benchmarks ni especificaciones completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 35.000 millones (segun identificador; no verificado) |
| Parametros activos | aproximadamente 3.000 millones (segun identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (`oQ4h`), pesos fp16 para MTP |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion `oQ4h` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La variante publicada por McG-221 mantiene la arquitectura del modelo original pero convierte los pesos al formato MLX de Apple y aplica cuantizacion `oQ4h` de 4 bits, con una capa adicional en fp16 para el modulo MTP (multi-token prediction), que permite decodificacion especulativa o prediccion de varios tokens por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. La model card del autor es minima y solo indica que se trata de la version 2.0, convertida a MLX para Apple Silicon, y que requiere el runtime oMLX.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de gran escala.
- Razonamiento y generacion de codigo, por herencia del modelo base Qwen4 (no verificado en esta ficha).
- Prediccion multi-token (MTP) en fp16, que puede acelerar la decodificacion.
- Ejecucion local en Apple Silicon mediante MLX y oMLX.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia local en Mac con chip Apple Silicon: el modelo se ejecuta con MLX y oMLX sobre memoria unificada, lo que permite usar un MoE de 35B en equipos con 32-64 GB de RAM sin GPU dedicada.
- Prototipado de aplicaciones de razonamiento en local: para desarrolladores que quieren evaluar un MoE grande sin coste de API en la nube, usando el modulo MTP para reducir la latencia de decodificacion.
- Generacion de codigo en entornos sin conexion: al ejecutarse localmente, el modelo puede integrarse en editores o scripts de desarrollo sin enviar datos a servicios externos.
- Experimentacion con decodificacion especulativa: el modulo MTP en fp16 permite probar tecnicas de prediccion multi-token y medir su impacto en throughput.
- Investigacion sobre cuantizacion `oQ4h`: util para estudiar el compromiso entre calidad y memoria en modelos MoE cuantizados a 4 bits en hardware Apple.
- Despliegue en estaciones de trabajo de desarrollo: para equipos que necesitan un asistente de codigo o chat local con privacidad de datos, siempre que el hardware tenga memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 36,1 GB; con cuantizacion de 4 bits y pesos fp16 para MTP, se necesita al menos 40-48 GB de memoria unificada para cargar el modelo completo, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: chips Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max con 64 GB o mas). No aplica a GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU consumer: si, en Mac con chip Apple Silicon de gama alta y 64 GB o mas de memoria unificada; no cabe en GPUs consumer con 24 GB o menos.
- Opciones de despliegue: MLX y oMLX (requerido segun el autor). No se indica soporte para llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp (este) | 35B totales / ~3B activos | no disponible | no disponible | MLX, Apple Silicon |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / ~3B activos | no disponible | no disponible | formato original del modelo base |
| Otros MoE cuantizados para Apple Silicon | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no hay informacion sobre licencia, idiomas, contexto ni datos de entrenamiento.
- La licencia no esta especificada, por lo que el uso comercial no puede confirmarse; hay que consultar la licencia del modelo base nokeepai/Qwen4-35B-A3B-Unbound.
- Requiere el runtime oMLX y la libreria MLX; no es compatible con stacks de inferencia habituales como vLLM, llama.cpp o TGI.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento o codigo; no hay benchmarks que lo cuantifiquen.
- El recuento de parametros no esta verificado y el tamano del repo (36,1 GB) no debe usarse para inferir VRAM exacta.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Solo se ha probado, segun el autor, en Apple Silicon; el soporte en otras plataformas no esta indicado.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/Qwen4-35B-A3B-Unbound-oQ4h-fp16-mtp
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
