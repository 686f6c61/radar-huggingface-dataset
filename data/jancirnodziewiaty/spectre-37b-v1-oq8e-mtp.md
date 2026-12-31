# jancirnodziewiaty/Spectre-37B-v1-oQ8e-mtp

## Resumen
Spectre-37B-v1-oQ8e-mtp es una version cuantizada en formato MLX del modelo TheDrummer/Spectre-37B-v1, una familia de 37,6 mil millones de parametros etiquetada como gemma4 en los metadatos. La publica el usuario jancirnodziewiaty, que aplica cuantizacion de precision mixta con el conjunto de herramientas oQ (oMLX v0.8.5.dev1) para reducir el peso del checkpoint a 8,708 bits por peso de media.

Es relevante porque demuestra el flujo actual de cuantizacion de modelos grandes para Apple Silicon con decodificacion especulativa integrada: el paquete incluye una cabecera MTP (multi-token prediction) extraida del drafter TheDrummer/Artemis-31B-v1.2-MTP, que permite predecir varios tokens por paso en lugar de uno solo. El checkpoint final ocupa 40,926 GB (38,115 GiB) en disco y combina pesos de 36,561B en el modelo de lenguaje, 0,570B de vision y 0,470B de cabecera MTP. No hay informacion sobre licencia, idiomas ni resultados de benchmark en la ficha disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabecera MTP y componente de vision, etiquetada como gemma4 en los metadatos; detalles de atencion no disponibles |
| Parametros totales | 37,600B logicos (36,561B en el modelo de lenguaje, 0,570B en vision, 0,470B en la cabecera MTP) |
| Parametros activos | no disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: 8-bit afino con grupo 64 (8,50 bits/peso) para 97,232% de los pesos y BF16 para el 2,768% restante; media efectiva de 8,708 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX con safetensors; almacenamiento total de 40,926 GB (38,115 GiB) |

## Arquitectura y entrenamiento
El modelo subyacente es TheDrummer/Spectre-37B-v1, clasificado en los metadatos como gemma4, lo que apunta a una familia de transformers con capas densas y, segun los archivos del paquete, un modulo de vision de 0,570B de parametros junto al modelo de lenguaje de 36,561B. Este repositorio no entrena los pesos: aplica cuantizacion de precision mixta con oQ sobre el checkpoint base en formato MLX. La distribucion de bits prioriza el almacenamiento de 8 bits afino en grupos de 64 para el 97,232% de los pesos (36,560B logicos, 36,177 GiB de almacenamiento) y mantiene en BF16 el 2,768% (1,041B logicos, 1,938 GiB), lo que suele reservar los tensores mas sensibles a la precision reducida para no degradar la calidad.

El segundo elemento tecnico diferencial es la inclusion de un drafter MTP extraido de TheDrummer/Artemis-31B-v1.2-MTP, almacenado en BF16 y de 0,470B de parametros. La cabecera MTP habilita decodificacion especulativa multi-token: el modelo propone varios tokens por paso de decodificacion y estos se verifican contra el modelo principal, un esquema que reduce el numero de pasos autoregresivos necesarios para generar texto. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni el detalle de las etapas de alineamiento (RLHF, DPO) del modelo base.

## Capacidades
- Generacion de texto autoregresiva con un modelo de 37,6B de parametros.
- Capacidades de vision derivadas del componente de vision de 0,570B de parametros; el alcance exacto (imagenes, extraccion de texto, grounded QA) no consta.
- Decodificacion especulativa multi-token mediante cabecera MTP, orientada a reducir la latencia en inferencia local.
- Ejecucion nativa en el framework MLX, con soporte para Apple Silicon y memoria unificada.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y soporte de agentes: no disponible en la informacion publicada.
- Modo de razonamiento con etiquetas think, audio y otras modalidades: no disponible.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el checkpoint esta en formato MLX nativo y cabe en un Mac Studio de memoria unificada alta (38,115 GiB de pesos), lo que permite ejecutar un modelo de 37,6B sin GPU dedicada.
- Prototipado de decodificacion especulativa: la cabecera MTP incluida permite medir el beneficio de multi-token prediction frente a la decodificacion autoregresiva simple en el mismo hardware.
- Uso de vision en local: el componente de vision de 0,570B integrado permite procesar imagenes sin enviar datos a terceros, siempre que el pipeline de MLX-VLM del repositorio lo exponga.
- Evaluacion de recetas de cuantizacion de precision mixta: los datos de distribucion de bits (8,50 bits/peso en 97,232% de los pesos, 16 bits en el 2,768% restante) permiten comparar la receta oQ frente a cuantizaciones uniformes de 8 bits en terminos de calidad por bit.
- Base para ajuste fino con LoRA o QLoRA: al estar los pesos en safetensors y a 8 bits, sirve como base para adaptaciones ligeras de dominio en memoria limitada, si la licencia del modelo base lo permite.
- Investigacion sobre arquitecturas gemma4: el checkpoint permite analizar el comportamiento de una familia de 37,6B en contextos de vision y MTP sin necesita de cluster.
- Integracion en pipelines de inferencia MLX: la libreria declarada es mlx, lo que facilita su carga con mlx-lm y su empaquetado en servicios locales de generacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada para inferencia: en torno a 38,1 GiB solo para los pesos; con cache KV, buffers de activacion y la cabecera MTP, prever al menos 44-48 GiB de memoria.
- Cabe en consumer GPU: en GPUs x86 convencionales no es viable por tamano (las de 24 GB como la RTX 4090 no cargan el checkpoint). En Apple Silicon, requiere equipos con 48 GiB o 64 GiB o mas de memoria unificada (Mac Studio, MacBook Pro de gama alta); el formato es MLX, no GGUF.
- GPU recomendadas: no disponible para despliegue con CUDA, ya que el repositorio es MLX exclusivamente. No hay versiones GGUF, AWQ ni GPTQ publicadas.
- Opciones de despliegue: mlx-lm y mlx-vlm para Apple Silicon; vLLM, llama.cpp, Ollama y TGI no soportan este checkpoint tal como esta publicado.
- Latencia y throughput estimados: no disponibles. La cabecera MTP puede mejorar el throughput frente a decodificacion estandar, pero no hay cifras publicadas.
- Tamano en disco: 40,926 GB (38,115 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Spectre-37B-v1-oQ8e-mtp (este) | 37,600B | no disponible | 8-bit oQ + BF16, 8,708 bits/peso | no disponible | MLX safetensors | 74 descargas, 0 likes |
| TheDrummer/Spectre-37B-v1 (base) | ~37B | no disponible | no cuantizado (presuntamente BF16) | no disponible | safetensors | modelo original del autor |
| TheDrummer/Artemis-31B-v1.2-MTP | ~31B | no disponible | no disponible como cuantizada | no disponible | safetensors | drafter MTP usado en este paquete |

No se dispone de datos de nicho suficiente para comparar rendimiento (benchmarks, contexto, calidad) con alternativas de la misma franja de 30-40B.

## Limitaciones y advertencias
- El modelo es una cuantizacion: la perdida de calidad respecto al checkpoint BF16 original no esta cuantificada en la ficha, y la receta oQ reserva 1,041B de parametros en BF16 precisamente para preservar sensibilidad.
- No hay licencia declarada en la informacion disponible; antes de cualquier uso comercial hay que verificar la licencia del modelo base TheDrummer/Spectre-37B-v1 y del drafter Artemis-31B-v1.2-MTP.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano ni en lenguas cooficiales.
- Longitud de contexto no disponible: es un riesgo para casos de uso con documentos largos.
- Los datos de vision son minimos (0,570B de parametros) y sin benchmarks; conviene validar la calidad de la modalidad visual antes de usarla en produccion.
- El repositorio es MLX exclusivo: no hay versiones GGUF, CUDA ni ONNX, lo que limita el despliegue a Apple Silicon.
- El recuento de descargas (74) y de likes (0) indica un modelo muy poco validado por la comunidad; no hay informes independientes de calidad.
- No hay informacion sobre sesgos, alucinacion ni comportamiento en tool calling; estos deben evaluarse internamente antes de exponerlo a usuarios finales.
- La arquitectura etiquetada como gemma4 no viene documentada con detalle en la ficha; cualquier afirmacion sobre capas de atencion, ventana deslizante o mecanismos de mezcla de expertos seria una inferencia no verificable.

## Enlaces
- Repositorio de Hugging Face: https://huggingface.co/jancirnodziewiaty/Spectre-37B-v1-oQ8e-mtp
- Modelo base: https://huggingface.co/TheDrummer/Spectre-37B-v1
- Drafter MTP: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
