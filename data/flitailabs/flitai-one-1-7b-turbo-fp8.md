# flitailabs/flitai-one-1.7b-turbo-fp8

## Resumen

Flitai One 1.7B-Turbo (FP8) es un modelo de decision de un solo paso desarrollado por Flitai Labs, destilado del modelo insignia Flitai One 30B-A3B. Su proposito no es la generacion de texto libre, sino la evaluacion de decisiones estructuradas en una sola pasada de inferencia: clasificacion de intenciones, moderacion de contenido, enrutamiento y puntuacion ordinal. El modelo produce una unica etiqueta con probabilidades calibradas, eliminando el coste de generar cadenas de razonamiento (Chain-of-Thought) que otros modelos emplean para tareas equivalentes.

Tecnicamente se apoya en la arquitectura Qwen3 con 2.031.739.904 parametros (aproximadamente 1.7B, de ahi el nombre comercial) y una ventana de contexto de 40K tokens. Se distribuye en formato FP8 E4M3 con cuantizacion por bloques de 128x128, lo que reduce el peso en disco a 2.5 GB y el consumo de VRAM a unos 2.3 GiB, permitiendo su despliegue en GPUs de consumo. Esta optimizado para vLLM y SGLang en CUDA.

Su relevancia actual radica en el patron de cascada dual: al desplegarse junto al modelo de 30B en una sola GPU de 48 GB, resuelve aproximadamente el 90% del trafico de alta frecuencia en dominio, reservando el modelo grande para consultas inciertas o fuera de distribucion. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3, destilada |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40K tokens |
| Tipos de cuantizacion | FP8 E4M3 con bloques 128x128; existe variante MLX 8-bit |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3 y se obtiene mediante destilacion Soft-KL con compuerta de correccion (correctness-gated) a temperatura T=1.5 desde el modelo Flitai One 30B-A3B. El conjunto de entrenamiento consta de 18.957 muestras de decision multitarea, comercialmente limpias y anonimizadas. La cuantizacion FP8 E4M3 por bloques de 128x128 reduce la huella de memoria sin requerir recalibracion adicional en los motores de inferencia soportados.

La innovacion principal es el diseno como motor de decision de "System-1": en lugar de generar tokens de razonamiento, el modelo evalua con max_tokens=1 y extrae las probabilidades normalizadas directamente de los logits de las opciones candidatas (letras A-Z, digitos 0-9 o los caracteres chinos de si/no). Esto permite cuatro primitivas unificadas: clasificacion multiclase y binaria, guardia de seguridad de contenido, predicados de negocio arbitrarios y puntuacion ordinal de dificultad o calidad sobre una escala 0..K-1.

## Capacidades

- Clasificacion multiclase y binaria en una sola pasada: enrutamiento de intenciones, analisis de sentimiento, clasificacion tematica y atributos de sesion.
- Guardia de seguridad de contenido bilingue (chino e ingles) con baja tasa de falsos positivos en contenido benigno.
- Evaluacion de predicados de negocio arbitrarios del tipo si/no para cumplimiento y enrutamiento.
- Puntuacion ordinal de dificultad y calidad con probabilidades por nivel sobre una escala 0..K-1.
- Salida de distribucion de probabilidad calibrada, apta para umbrales y decisiones automatizadas.
- Capacidad de operar en cascada con el modelo Flitai One 30B-A3B para escalado de consultas inciertas.
- Soporte de despliegue en vLLM y SGLang sobre CUDA.
- No orientado a generacion de texto libre ni a razonamiento multi-paso.

## Casos de uso

- Enrutamiento de intenciones en pasarelas de IA: el modelo clasifica la consulta entrante en una categoria predefinida con una sola pasada, con latencias de 3.9 a 5.2 ms por peticion en lote sobre una RTX 4090, lo que permite decidir que modelo o flujo atiende cada solicitud.
- Moderacion de contenido en produccion: actua como guardia bilingue que evalua si un texto es seguro mediante la primitiva de predicado, con una tasa controlada de falsos positivos en contenido benigno y sin coste de generacion autoregresiva.
- Puntuacion de dificultad de consultas: asigna una dificultad ordinal sobre una escala 0..K-1 para decidir si una peticion debe resolverse en el modelo pequeno o escalarse al de 30B en una cascada dual.
- Verificacion de cumplimiento normativo: evalua predicados de negocio del tipo si/no (por ejemplo, si un texto cumple una politica interna) con distribucion de probabilidad calibrada para fijar umbrales auditables.
- Clasificacion de atributos de sesion: etiqueta metadatos de conversacion (tipo de usuario, canal, dominio) en una sola pasada, integrándose en pipelines de analitica en tiempo real.
- Filtro previo en agentes: como router de bajo coste que descarta o redirige pasos de un agente antes de invocar modelos mayores, reduciendo el coste total de tokens por tarea.
- Clasificacion de sentimiento y tematica a escala: con contexto de 40K tokens puede procesar lotes de documentos largos y emitir etiquetas calibradas para paneles de monitorizacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), sobre subconjuntos de 200 muestras y en modo zero-shot:

| Tarea | Dataset | Accuracy (%) | ECE |
|---|---|---|---|
| Clasificacion de sentimiento zero-shot | SST-2 (subconjunto de 200) | 90.5 | 0.0713 |
| Clasificacion tematica zero-shot | AG News (subconjunto de 200) | 80.5 | 0.12 |
| Inferencia de lenguaje natural zero-shot | MNLI (subconjunto de 200) | 72.0 | 0.0966 |
| QA booleana zero-shot | BoolQ (subconjunto de 200) | 78.5 | 0.1408 |

El autor indica ademas una evaluacion nativa con vLLM 0.34.0 sobre una RTX 4090 con max_tokens=1 y temperatura 0.0, comparada contra la variante MLX Q8, aunque los resultados completos de esa comparacion no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2.3 GiB en FP8, con un peso en disco de 2.5 GB.
- GPU objetivo: NVIDIA CUDA con soporte de FP8; probado en RTX 4090 (48 GB) y desplegable en A100 y H100.
- Cabe en GPUs de consumo: si, con una huella de unos 2.3 GiB es viable en RTX 4090 y tarjetas con suficiente soporte FP8.
- Despliegue: vLLM y SGLang son los motores soportados; existe una variante MLX 8-bit para Apple Silicon con 1.71 GiB.
- Latencia: 3.9 a 5.2 ms por peticion en modo batched sobre una RTX 4090, segun el autor.
- Cascada: puede convivir con Flitai One 30B-A3B (FP8, ~29.9 GiB) en una unica GPU de 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Enfoque |
|---|---|---|---|---|---|
| Flitai One 1.7B-Turbo (FP8) | 2.03B | 40K | FP8 E4M3 | Apache 2.0 | Decision de un token |
| Flitai One 30B-A3B (FP8) | 30.5B (3.3B activos) | 256K | FP8 MoE | Apache 2.0 | Decision zero-shot y escalado |
| Flitai One 1.7B-Turbo (MLX) | 2.03B | 40K | 8-bit MLX | Apache 2.0 | Decision en Apple Silicon |

La comparacion con modelos de proposito general de tamano similar no esta disponible en la informacion proporcionada, ya que este modelo esta especializado en clasificacion y decision en una sola pasada, no en generacion de texto.

## Limitaciones y advertencias

- Modelo especializado: no esta disenado para generacion de texto libre ni para razonamiento multi-paso; su salida es una etiqueta con distribucion de probabilidad.
- Idiomas limitados a chino e ingles; no se declara soporte de castellano ni de otros idiomas.
- Los benchmarks proceden de subconjuntos de solo 200 muestras y estan declarados por el autor sin verificacion independiente, por lo que su robustez estadistica es limitada.
- La calibracion (ECE) varia por tarea, con valores de hasta 0.1408 en BoolQ, lo que exige ajuste de umbrales por caso de uso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en dominios fuera de distribucion; el autor recomienda escalar esas consultas al modelo de 30B.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de destilacion en produccion.
- Requiere GPU NVIDIA con soporte FP8 para la version CUDA; en otros entornos debe usarse la variante MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-fp8
- Modelo insignia 30B-A3B (FP8): https://huggingface.co/flitailabs/flitai-one-30b-a3b-fp8
- Variante MLX 1.7B-Turbo: https://huggingface.co/flitailabs/flitai-one-1.7b-turbo-mlx
- Variante MLX 30B-A3B: https://huggingface.co/flitailabs/flitai-one-30b-a3b-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
