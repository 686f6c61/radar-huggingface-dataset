# Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda

## Resumen

Qwen4-35B-A3B-Trellis-5.2bit-Cuda es una cuantizacion de alta calidad del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Micrinf. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos, requantizado mediante la tecnica Trellis con una media de unos 5,2 bits por peso en las capas de expertos y INT8 en el resto de capas. El resultado es un artefacto de unos 49 GB de descarga que busca acercarse mas al modelo original en BF16 que la variante de 3,8 bits del mismo autor.

La relevancia de esta ficha radica en que no es un modelo nuevo sino una cuantizacion especializada y ligada a un motor propietario: solo se ejecuta con Micrinf v0.1.2 o superior en Linux con CUDA, y no es compatible con vLLM, llama.cpp ni otros runners habituales. El modelo es de solo texto y esta orientado a coreano e ingles, con bloqueo de tokens en chino y japones en la salida. La licencia del artefacto es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), cuantizacion Trellis en expertos + INT8 en capas densas |
| Parametros totales | 35.000 millones (35B, segun nombre del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (3B, segun nombre del modelo base) |
| Longitud de contexto | hasta 256K tokens (segun VRAM disponible; 64K/128K/256K configurables por el motor) |
| Tipos de cuantizacion | Trellis ~5,2 bits en expertos; INT8 en capas densas, lm_head y resto; tabla n-gram en FP8 |
| Idiomas soportados | coreano (ko), ingles (en); tokens de chino y japones bloqueados en salida |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Micrinf (no safetensors ni GGUF); descarga via `hf download` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta cuantizacion no modifica la arquitectura original: sustituye unicamente los pesos de los expertos por una representacion Trellis de unos 5,2 bits por peso (frente a los 3,8 bits de la variante hermana), mientras el resto de capas (densas, lm_head, tokenizador) se mantiene en INT8 o FP8. El almacen de expertos ocupa 22,17 GB y el modelo sin la tabla n-gram ni el modulo MTP ocupa 25,6 GB.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La cuantizacion incluye componentes adicionales como una tabla n-gram en FP8 y un modulo MTP (multi-token prediction) que el motor activa segun la VRAM disponible. El autor reporta que la calidad medida como divergencia KL respecto al BF16 original es de 0,035 en coreano, 0,018 en ingles, 0,007 en codigo y 0,032 en WikiText-2, lo que supone una mejora del 28-40 % frente a la variante de 3,8 bits.

## Capacidades

- Generacion de texto en coreano e ingles, con bloqueo de tokens en chino y japones.
- Razonamiento y generacion de codigo (evaluado indirectamente mediante KL en documentos de codigo).
- Soporte de API compatible con OpenAI y Anthropic a traves del servidor `micrinf serve`.
- Modulo MTP (multi-token prediction) para acelerar la generacion cuando la VRAM lo permite.
- Contexto extensible hasta 256K tokens en configuraciones con 32 GB o mas de VRAM.
- Capacidad de ejecucion con offload automatico de expertos a RAM para GPUs con poca VRAM.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano o ingles sobre hardware con 32-40 GB de VRAM: el modelo cabe residente con 256K de contexto y MTP activado, lo que permite conversaciones multi-turno largas con buena fidelidad al original.
- Despliegue en Jetson Thor (128 GB de memoria unificada): el autor indica que todas las variantes caben residentes con 256K de contexto y MTP, lo que lo hace adecuado para inferencia en el borde con modelos MoE grandes.
- Generacion de codigo en entornos con GPU de 24 GB o menos: mediante offload a RAM (32-48 GB necesarios), el modelo puede servir peticiones de codigo con una calidad cercana al BF16 original (KL de 0,007 en codigo).
- Sustitucion de APIs en la nube por un servidor local compatible con OpenAI/Anthropic: `micrinf serve` expone una API compatible, lo que facilita migrar clientes existentes sin cambiar el codigo de integracion.
- Procesamiento de documentos largos en coreano o ingles: la ventana de hasta 256K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: al compartir todos los archivos salvo los expertos con la variante de 3,8 bits, sirve para medir el impacto de la precision de expertos en tareas reales antes de fijar una configuracion de produccion.
- Inferencia en GPUs de consumo (RTX 3080 y similares) con 6-12 GB de VRAM: el motor gestiona automaticamente el offload y ajusta la longitud de contexto (64K o 128K) segun la memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (KMMLU-Pro, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que estos benchmarks aun no se han medido para la variante de 5,2 bits, y remite a la model card de la variante de 3,8 bits para resultados previos (donde todos los items quedaban dentro del margen de error del original).

La unica metrica de calidad publicada es la divergencia KL respecto al modelo BF16 original, medida en Jetson Thor:

| Metrica (KL, menor es mejor) | 3.8bit | 4bit | 5.2bit | 6bit |
|---|---|---|---|---|
| Coreano | 0,048 | 0,041 | 0,035 | 0,034 |
| Ingles | 0,028 | 0,027 | 0,018 | 0,018 |
| Codigo | 0,012 | 0,011 | 0,007 | 0,008 |
| WikiText-2 | 0,044 | 0,040 | 0,032 | 0,031 |

## Requisitos de hardware

- VRAM estimada para inferencia: 25,6 GB de modelo (sin tabla n-gram ni MTP); 22,17 GB solo de expertos. Con 32 GB o mas cabe residente; con 24 GB o menos requiere offload a RAM.
- GPU recomendadas: Jetson Thor (128 GB de memoria unificada, todas las variantes residentes con 256K y MTP), GPUs de 32-40 GB (residente con 256K), GPUs de 24 GB (offload con 128K y MTP, 32 GB de RAM).
- Cabe en GPU de consumo: si, con offload. En RTX 3080 (10 GB) el autor confirma 128K de contexto con 48 GB de RAM para la variante de 5,2 bits; en GPUs de 6-8 GB, contexto de 64K-128K y 48 GB de RAM.
- Opciones de despliegue: exclusivamente Micrinf v0.1.2 o superior en Linux con CUDA. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos. El autor advierte que la generacion puede ser algo mas lenta que la variante de 3,8 bits porque cada token lee expertos mas grandes, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 (KL coreano) | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-5.2bit-Cuda (este) | 35B totales / 3B activos | hasta 256K | 0,035 | Apache 2.0 | Micrinf (Linux, CUDA) |
| Qwen4-35B-A3B-Trellis-3.8bit-Cuda | 35B totales / 3B activos | hasta 256K | 0,048 | Apache 2.0 | Micrinf (Linux, CUDA) |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | referencia | Apache 2.0 (segun modelo base) | Ecosistema estandar |
| Qwen4-35B-A3B-Trellis-6bit | 35B totales / 3B activos | hasta 128K residente | 0,034 | Apache 2.0 | Micrinf (Linux, CUDA) |

La variante de 5,2 bits ofrece un equilibrio entre la de 3,8 bits (menos memoria, peor fidelidad) y la de 6 bits (mas memoria, fidelidad marginalmente mejor pero sin ganancia clara en codigo). Frente al BF16 original, la ventaja es el menor consumo de memoria a costa de un motor propietario y de la perdida de compatibilidad con el ecosistema estandar de inferencia.

## Limitaciones y advertencias

- Dependencia total de Micrinf: el formato de pesos no se abre en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a un motor mantenido por un unico autor.
- Solo texto: no hay capacidades de vision ni audio documentadas.
- Cobertura linguistica restringida: coreano e ingles unicamente; los tokens de chino y japones se bloquean en la salida, lo que impide usarlo en esos idiomas aunque el modelo base los soporte.
- Riesgo de alucinacion: no se han publicado benchmarks de tareas que permitan acotar el comportamiento en dominios factuales; las unicas metricas son de divergencia KL.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput, y el autor reconoce que la variante de 5,2 bits puede ser mas lenta que la de 3,8 bits.
- Requisitos de RAM elevados en modo offload: 32-48 GB de RAM del sistema cuando la GPU no puede mantener el modelo residente.
- Restricciones de licencia: el artefacto declara Apache 2.0, pero el uso comercial queda condicionado por los terminos del modelo base Qwen4-35B-A3B y por la licencia del motor Micrinf, que no se detalla en la informacion disponible.
- Madurez: el repositorio tiene 69 descargas y 0 likes, creado y actualizado en diciembre de 2026, sin senales de adopcion ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Cuda
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.8bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Cuda
- Variante 3.8bit para Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Repositorio del motor: https://github.com/Micrinf/micrinf
- Documentacion CUDA: https://github.com/Micrinf/micrinf/blob/main/docs/cuda.md
- Perfil del autor: https://github.com/guswns531
