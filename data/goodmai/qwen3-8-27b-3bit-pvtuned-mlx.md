# goodmai/Qwen3.8-27B-3bit-PVTuned-MLX

## Resumen

Qwen3.8-27B-3bit-PVTuned-MLX es un checkpoint cuantizado en 3 bits del modelo Qwen/Qwen3.5-27B, publicado por el usuario goodmai y orientado exclusivamente a inferencia sobre Apple Silicon mediante la libreria MLX. El autor aplica una tecnica propia denominada PV-Tuning (implementada en su herramienta Basalt) para refinar los pesos cuantizados contra las log-probabilidades de un profesor de mayor precision, con un mecanismo de rollback basado en KL sobre un conjunto de validacion. El resultado es un modelo de 27.356.728.560 parametros (27,36 mil millones) que ocupa 11,77 GB en disco y cabe en Macs con 24 GB de memoria unificada.

La relevancia de esta ficha es doble. Por un lado, demuestra que la cuantizacion afin de 3 bits con post-entrenamiento dirigido puede acercarse a la calidad de un 4-bit GPTQ, con una perplejidad en WikiText-2 de 4,652 frente a 4,702 del 3-bit RTN y 4,130 del profesor 4-bit. Por otro, ejemplifica un flujo de trabajo de cuantizacion reproducible en hardware de consumo, algo poco habitual en modelos de casi 30.000 millones de parametros.

No obstante, conviene subrayar que se trata de un artefacto de cuantizacion, no de un modelo nuevo: la arquitectura subyacente, los datos de entrenamiento y las capacidades heredadas son las de Qwen3.5-27B, y el autor no documenta en la model card ningun dato adicional sobre el modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-27B; detalles no disponibles) |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits MLX affine con group size 64 (unica variante publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), repositorio de 12,7 GB; huella de pesos 11,77 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-27B, un transformer denso de 27,36 mil millones de parametros. La model card no aporta informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset original, por lo que esos datos deben consultarse en la ficha del modelo base. Tampoco se documenta si Qwen3.5-27B incorpora modos de razonamiento extendido, vision u otras capacidades especiales.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. El autor parte de un checkpoint GPTQ de 4 bits (mlx-community/Qwen3.8-27B-GPTQ-4bit) y aplica cuantizacion afin de 3 bits con grupos de 64 elementos, seguida de PV-Tuning: un ajuste de los parametros de cuantizacion contra las log-probabilidades top-64 de un profesor de mayor precision. El proceso incorpora un rollback monotono basado en divergencia KL sobre un conjunto de validacion retenido, de modo que cualquier paso de optimizacion que empeore la KL se descarta. El comando de reproduccion documentado es `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --quantize affine:3:64 --experimental-pv-tune --out ./out`. No se especifica el volumen de datos de calibracion ni el coste computacional del proceso.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-27B; el autor no detalla capacidades especificas.
- La model card reporta una precision del 97,7% (293/300) en una prueba interna denominada "System One Accuracy", sin especificar el conjunto de evaluacion ni la tarea concreta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Macs de 24 GB: el checkpoint ocupa 11,77 GB de pesos, por lo que un MacBook Pro con M4 Pro y 24 GB de memoria unificada puede cargarlo y dejar margen para el contexto y el sistema. Es el escenario principal para el que se publico el modelo.
- Prototipado de asistentes conversacionales sin conexion: al ejecutarse con MLX sobre Apple Silicon, permite desplegar un chatbot de 27.000 millones de parametros en un portatil sin GPU dedicada ni servicios en la nube, util para demos y entornos con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigadores que quieran comparar 3-bit afin con PV-Tuning frente a 3-bit RTN o 4-bit GPTQ, ya que el autor publica el comando exacto de conversion y las metricas de perplejidad.
- Generacion de codigo y texto tecnico en local: si el modelo base conserva sus capacidades de programacion, el checkpoint permite autocompletado y generacion de scripts dentro del editor en un Mac, sin enviar codigo a terceros.
- Fine-tuning ligero sobre el checkpoint cuantizado: aunque la cuantizacion de 3 bits limita el ajuste completo, el ecosistema MLX permite adaptadores LoRA sobre modelos cuantizados, lo que habilita especializaciones por dominio en hardware de consumo.
- Educacion e investigacion: el bajo coste de despliegue facilita su uso en aulas y laboratorios con equipos Apple, donde montar un servidor con A100 no es viable.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Metodo | 3-bit MLX Affine + Basalt PV-Tuning (#410 / #486) |
| Huella de pesos | 11,77 GB |
| WikiText-2 16k PPL (4x4096) | 4,652 |
| 3-bit RTN (referencia) | 4,702 |
| Profesor 4-bit GPTQ | 4,130 |
| System One Accuracy (N=300) | 293/300 (97,7%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son la perplejidad en WikiText-2 y una prueba interna de precision cuyo conjunto de evaluacion no se describe.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,77 GB solo para pesos; con contexto de 4.096 tokens y overhead de MLX, un Mac con 16 GB queda muy justo y se recomienda 24 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (M4 Pro, M4 Max, M3 Max, M2 Ultra). No es compatible con CUDA ni con ROCm.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas; no en GPUs NVIDIA de 8-12 GB por incompatibilidad de formato.
- Opciones de despliegue: MLX (libreria oficial), Basalt v0.11.0 (servidor con API REST mediante `basalt serve --model ... --rest`), y la aplicacion Basalt para macOS 27+ con Swift 6.4. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-3bit-PVTuned-MLX | 27,36 B | No disponible | 3-bit affine | 4,652 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-GPTQ-4bit (profesor) | 27,36 B | No disponible | 4-bit GPTQ | 4,130 | Apache 2.0 | GPU NVIDIA / MLX |
| Qwen3.8-27B 3-bit RTN (referencia) | 27,36 B | No disponible | 3-bit RTN | 4,702 | Apache 2.0 | Apple Silicon (MLX) |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card. No se dispone de datos de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion: la perdida de calidad frente al modelo original en 16 bits no esta cuantificada mas alla de la perplejidad, y tareas sensibles como matematicas o codigo pueden degradarse mas que el texto general.
- La diferencia de perplejidad frente al profesor 4-bit GPTQ (4,652 frente a 4,130) es apreciable, alrededor de un 12,6% peor; conviene tenerlo en cuenta si la precision es critica.
- La metrica "System One Accuracy" no es verificable: no se describe el conjunto de 300 ejemplos ni la tarea, por lo que no debe usarse como garantia de calidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva a 3 bits puede incrementarlo en dominios especializados.
- Sesgos conocidos: no documentados en la model card; deben asumirse los del modelo base Qwen3.5-27B.
- Limitaciones de contexto e idioma: no disponibles; el autor no especifica la ventana de contexto efectiva tras la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el modelo base recae en sus terminos originales.
- Dependencia de un unico ecosistema: solo funciona con MLX y Basalt, lo que excluye su uso en infraestructura CUDA estandar y limita la portabilidad a produccion.
- Madurez: 96 descargas y 0 likes en el momento de la consulta, con una unica revision y sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-3bit-PVTuned-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Checkpoint profesor 4-bit GPTQ: https://huggingface.co/mlx-community/Qwen3.8-27B-GPTQ-4bit
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion en el navegador: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-3bit-PVTuned-MLX&role=chat
