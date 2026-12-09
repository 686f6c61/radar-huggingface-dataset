# benzeng/tritfold-1.7b-feature-ptq1_0

## Resumen

Tritfold 1.7B feature-ptq1_0 es un modelo de lenguaje derivado de Qwen/Qwen3-1.7B mediante cuantizacion ternaria con entrenamiento consciente de cuantizacion (QAT) y destilacion de caracteristicas. Lo publica el autor independiente benzeng dentro del proyecto de investigacion Tritfold, cuyo objetivo es demostrar que un modelo ternario de 1,75 bits por peso puede conservar capacidad de discriminacion (seleccionar la respuesta correcta entre opciones) y, ademas, recuperar generacion de texto coherente. El artefacto pesa 424 MB, es decir, 9,1 veces mas pequeno que el modelo base en bf16.

La relevancia del modelo es fundamentalmente metodologica: la model card documenta un experimento controlado que separa dos dimensiones independientes, la coincidencia de distribucion (saber como hablar) y la internalizacion de conocimiento (saber que responder). El autor corrige publicamente una atribucion erronea de su version anterior y demuestra que la mayor parte de la mejora en sciq proviene de un fallo en el pipeline de datos, no del emparejamiento por coseno de estados ocultos. Es, por tanto, una ficha de interes para investigadores en cuantizacion extrema y destilacion, no tanto para despliegues de produccion convencionales.

El modelo tiene 2.031.739.904 parametros totales (heredados de Qwen3-1.7B), se distribuye en formato GGUF y requiere un fork especifico de llama.cpp para cargarse. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-1.7B) con pesos ternarios {-1, 0, +1} a 1,75 bpw |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits por peso); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); tamano del repo 0,5 GB, artefacto 424 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y aplica un esquema de cuantizacion ternaria post-entrenamiento combinada con QAT y destilacion desde el profesor original. El proceso se articula en tres fases segun la model card: una fase inicial de destilacion por KL sobre la salida (v0.3), una fase de destilacion de caracteristicas que anade coincidencia por coseno de estados ocultos, y una fase final de recuperacion de fluidez con datos de instrucciones (ultrachat). El entrenamiento completo requirio aproximadamente tres sesiones de A100.

La innovacion principal no es arquitectonica sino experimental. El autor descubre que la coincidencia de distribucion a nivel de salida (KL) transfiere la forma de la distribucion, es decir, el estilo de generacion, mientras que el corpus dirigido dentro de la distribucion del profesor transfiere capacidad de discriminacion. Un experimento de control posterior (brazo 1a, solo KL con la misma mezcla de datos) atribuye +0,060 de acc_norm en sciq a la correccion del pipeline de datos, frente a un +0,027 (dentro del ruido) atribuible al emparejamiento por coseno, que si aporta +0,065 de precision bruta (2,7 sigma) por afinar la seleccion argmax. El autor retira explicitamente la afirmacion de que la saturacion de conocimiento es insensible al corpus.

## Capacidades

- Generacion de texto coherente: la version v0.6 recupera fluidez tras las primeras versiones, que entraban en bucles y confabulaban.
- Discriminacion de opciones multiples: selecciona la respuesta correcta entre alternativas con mayor fiabilidad que la generacion libre (sciq acc_norm 0,485).
- Razonamiento basico de preguntas cientificas y de sentido comun (evaluado en sciq y ARC-Challenge).
- Capacidad de generacion libre limitada: el propio autor senala que el modelo puede seleccionar "Marte" entre opciones pero solo a veces lo genera en texto libre.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion en cuantizacion extrema: reproducir el experimento de destilacion ternaria y comparar el efecto de KL frente a la coincidencia por coseno de estados ocultos, usando el repositorio del autor como referencia metodologica.
- Despliegue en dispositivos con memoria muy restringida: con 424 MB, el modelo cabe en entornos embebidos o moviles donde un transformer de 1,7B en bf16 (unos 3,4 GB) no es viable, siempre que se acepte la perdida de calidad.
- Clasificacion y seleccion entre opciones: tareas de multiple choice, filtrado de respuestas candidatas o ranking de hipotesis donde la discriminacion del modelo (acc_norm 0,485 en sciq) es mas fiable que su generacion.
- Complemento de pipelines RAG: el autor recomienda explicitamente RAG para compensar la limitacion de recuperacion factual, de modo que el modelo genere a partir de contexto recuperado en lugar de memoria parametrica.
- Evaluacion de recetas de muestreo en modelos ternarios: el modelo exige una receta concreta (temperatura 0,5, top-p 0,85, top-k 20, repeat-penalty 1,1), lo que lo convierte en un banco de pruebas para estudiar estabilidad de decodificacion en cuantizacion de 1,75 bpw.
- Docencia y divulgacion: ilustrar de forma practica la diferencia entre "saber" y "decir" en modelos de lenguaje, con numeros medidos y un erratum documentado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| sciq val (descontaminado, n=845) | acc | 0,536 |
| sciq val (descontaminado, n=845) | acc_norm | 0,485 |
| ARC-Challenge | acc | 0,246 |
| ARC-Challenge | acc_norm | 0,279 |
| Wiki perplexity (protocolo bf16) | ppl | 26,52 (1,03x del 1.7B FP) |

Comparativa interna de ablacion publicada por el autor:

| Variante | sciq acc | sciq acc_norm |
|---|---|---|
| v0.3 baseline (KL, corpus generico) | 0,376 | 0,398 |
| 1a control (KL + stream completo de sciq) | 0,471 | 0,458 |
| 1b = este modelo (+ coseno) | 0,536 | 0,485 |

Nota: la comparacion entre v0.3 y las variantes 1a/1b no es estrictamente homogenea, ya que v0.3 se midio sobre n=1000 y las variantes sobre el subconjunto descontaminado n=845, que es mas dificil; el autor califica el +0,060 como conservador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para los pesos (424 MB) mas overhead de contexto y buffers de llama.cpp; en la practica, menos de 2 GB en total para contextos moderados.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en iGPU con memoria unificada.
- Opciones de despliegue: exclusivamente el fork PrismML de llama.cpp (rama `prism`); la version mainline de llama.cpp no puede cargar el formato PTQ1_0. No se documenta soporte en vLLM, Ollama ni TGI.
- Receta de muestreo obligatoria: `--temp 0.5 --top-p 0.85 --top-k 20 --repeat-penalty 1.1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tritfold 1.7B feature-ptq1_0 | 2,03B (ternario, 1,75 bpw) | no disponible | GGUF (PTQ1_0) | Apache-2.0 | Requiere fork de llama.cpp; 424 MB |
| Qwen/Qwen3-1.7B (modelo base) | 2,03B | no disponible en esta ficha | safetensors y GGUF estandar | Apache-2.0 | Referencia de calidad completa; ~3,4 GB en bf16 |
| BitNet b1.58 (referencia conceptual) | no disponible | no disponible | no disponible | no disponible | Arquitectura nativamente ternaria; no es un derivado de Qwen3 |

No se dispone de datos de benchmarks de terceros para establecer una comparacion numerica directa con alternativas ternarias de tamano similar.

## Limitaciones y advertencias

- Recuperacion factual limitada por capacidad: con 1,58-1,75 bits por peso no se pueden almacenar todos los hechos del profesor; el autor lo reconoce y recomienda RAG.
- Brecha entre saber y decir: el modelo discrimina mejor de lo que genera; en texto libre puede confabular o no recuperar el dato correcto aunque lo tenga disponible en la seleccion.
- Dependencia de un fork no estandar: sin el fork PrismML de llama.cpp el modelo no se puede cargar, lo que complica el despliegue en produccion y la integracion con herramientas estandar.
- Sensibilidad a la receta de muestreo: fuera de los parametros indicados la calidad puede degradarse notablemente; no es un modelo robusto a configuraciones arbitrarias.
- Idiomas y contexto no documentados: no hay informacion sobre cobertura multilingue ni longitud de contexto efectiva tras la cuantizacion.
- Sesgos: no documentados por el autor; al derivar de Qwen3-1.7B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Madurez: se trata de un artefacto de investigacion (v0.6) con 104 descargas y sin validacion independiente; el propio autor publica erratas y correcciones retroactivas.
- Licencia: Apache-2.0 permite uso comercial, pero la atribucion a Qwen3-1.7B (Alibaba Qwen) y el aviso de que no esta afiliado a PrismML ni a Caltech deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benzeng/tritfold-1.7b-feature-ptq1_0
- Repositorio del proyecto (codigo, notebooks y registro de experimentos): https://github.com/benzeng/tritfold
- Fork de llama.cpp requerido (rama `prism`): https://github.com/PrismML-Eng/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
