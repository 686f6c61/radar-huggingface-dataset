# KKartikos/NEXORA-Next-80B

## Resumen

NEXORA Next 80B es un modelo de lenguaje de tipo mixture-of-experts (MoE) empaquetado y distribuido por KKartikos AI (Kartik Kamboj) en formato GGUF cuantizado Q3_K_M. No es un modelo entrenado desde cero por el autor: se presenta como un derivado construido sobre la arquitectura Qwen3-Next, con 79.674.391.296 parámetros totales almacenados y una ventana de contexto declarada de 262.144 tokens leída directamente de la cabecera del GGUF.

El modelo se distribuye como un único fichero de 39,80 GB (`NEXORA-Coder-Q3_K_M.gguf`) pensado para ejecutarse con llama.cpp y llama-cpp-python, con soporte declarado para la arquitectura `qwen3next`. La relevancia actual del modelo es limitada: se trata de un empaquetado de inferencia más que de un desarrollo de investigación, y su utilidad depende de la verificación de la licencia upstream, que el autor deja explícitamente pendiente.

La ficha refleja únicamente los datos verificables de la model card y de la cabecera del repositorio. Cualquier dato no publicado (idiomas, número de parámetros activos, benchmarks, dataset de entrenamiento) se marca como no disponible en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3next` (transformer con mezcla de expertos, segun cabecera GGUF) |
| Parametros totales | 79.674.391.296 (79,67 B) |
| Parametros activos | no disponible (la model card indica "una fraccion del total" sin cifra) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | `other` / `pending-upstream-verification` (pendiente de verificacion upstream) |
| Formato de pesos | GGUF (`NEXORA-Coder-Q3_K_M.gguf`, 39,80 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada en la cabecera del GGUF es `qwen3next`, lo que sitúa al modelo en la familia Qwen3-Next. Se trata de un transformer con mezcla de expertos: el modelo almacena 79,67 B de parámetros totales, pero solo activa una fracción de ellos por token mediante enrutamiento MoE. La model card insiste explícitamente en que los parámetros totales y los activos "no son intercambiables" y que la cifra de 80B del nombre corresponde únicamente a los parámetros almacenados.

No se dispone de información sobre el proceso de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se documentan innovaciones técnicas propias del empaquetado más allá de la cuantización Q3_K_M y del soporte de contexto largo. El autor no publica pesos en safetensors ni el modelo base original, solo el GGUF cuantizado, lo que impide auditar el proceso de conversión.

## Capacidades

- Generación de texto conversacional en formato chat (`create_chat_completion` en llama-cpp-python).
- Procesamiento de contexto largo: la cabecera declara 262.144 tokens, aunque el uso práctico depende de la memoria disponible y de la configuración de `n_ctx`.
- Orientación a código: el nombre del fichero (`NEXORA-Coder`) sugiere especialización en programación, aunque no se documenta ningún benchmark que lo respalde.
- Inferencia local vía llama.cpp y llama-cpp-python, con offload parcial o total a GPU (`-ngl`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local: el fichero GGUF único de 39,80 GB puede cargarse con llama.cpp en una máquina con suficiente memoria y usarse como asistente de programación sin depender de APIs externas, lo que encaja en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: la ventana declarada de 262.144 tokens permite ingerir repositorios completos o expedientes extensos en una sola pasada, siempre que la memoria y la configuración de `n_ctx` lo permitan.
- Despliegue en estaciones de trabajo con GPU única: con offload completo (`-ngl 99`) y cuantización Q3_K_M, el modelo puede ejecutarse en un servidor con ~50 GB de memoria de planificación según la guía del autor.
- Prototipado de chatbots conversacionales: el formato chat nativo de llama.cpp permite montar una interfaz conversacional multi-turno con el notebook incluido en el repositorio.
- Evaluación de arquitecturas MoE: útil para investigadores que quieran experimentar con un modelo `qwen3next` cuantizado sin descargar los pesos originales en precisión completa.
- Pruebas de contexto largo en local: permite medir degradación de calidad y consumo de memoria al aumentar `n_ctx` en un MoE de ~80 B, un escenario poco accesible con modelos densos equivalentes.
- Integración en pipelines offline: al ser un GGUF autocontenido, puede empaquetarse en imágenes de contenedor para tareas batch de generación de texto sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor propone una regla de planificación de tamaño de fichero + ~25 %, es decir, ≈ 49,8 GB para el Q3_K_M de 39,80 GB. No son cifras medidas.
- GPU recomendadas: no especificadas por el autor. Por tamaño, requiere GPU con 48 GB o más (A6000, A100 80 GB, H100) para offload completo; con GPUs de 24 GB (RTX 4090) solo cabe offload parcial y el resto debe residir en RAM del sistema.
- Cabe en consumer GPU: no de forma completa con una sola RTX 4090; sí con offload parcial combinando VRAM y RAM, a costa de latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp-python, y el notebook incluido (Colab/Kaggle/local). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NEXORA Next 80B (Q3_K_M) | 79,67 B (MoE) | 262.144 | GGUF | pendiente de verificacion upstream | Empaquetado por KKartikos AI sobre `qwen3next` |
| Qwen3-Next (upstream) | no disponible en esta ficha | no disponible en esta ficha | safetensors (upstream) | licencia upstream de Qwen | Modelo base sobre el que se declara construir NEXORA |
| Alternativas MoE cuantizadas de ~80 B | no disponible | no disponible | GGUF | variable | No se dispone de datos verificables para comparar en la informacion proporcionada |

La comparativa con alternativas concretas se marca como no disponible: la información proporcionada no incluye métricas ni fichas de modelos competidores que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia sin verificar: el autor declara `pending-upstream-verification`, por lo que el uso comercial no está garantizado y depende de la licencia del modelo Qwen3-Next subyacente.
- Solo existe una cuantización Q3_K_M: la pérdida de calidad frente a los pesos originales en precisión completa no está documentada ni medida.
- No se publican parámetros activos, dataset de entrenamiento ni proceso de alineamiento, lo que impide evaluar sesgos y calidad de forma rigurosa.
- Riesgo de alucinación: no cuantificado por el autor; sin benchmarks no puede estimarse.
- Idiomas soportados no declarados: no hay garantía de comportamiento correcto fuera de los idiomas del modelo upstream.
- El contexto de 262.144 tokens es una cifra de cabecera; en la práctica la memoria necesaria para aprovecharla supera con creces la guía de ~50 GB, y la calidad en contextos muy largos no está verificada.
- Dependencia de que la build de llama.cpp soporte la arquitectura `qwen3next`; versiones antiguas pueden fallar al cargar el fichero.
- El repositorio tiene un volumen de descargas muy bajo (255) y un solo like, sin comunidad que valide el empaquetado.
- No hay soporte de Hosted Inference API: el repositorio es solo GGUF y requiere ejecución local o notebook.
- La model card incluye material promocional (banner, logo, identidad "JUPITER runtime") que no aporta información técnica verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKartikos/NEXORA-Next-80B
- Fichero GGUF: https://huggingface.co/KKartikos/NEXORA-Next-80B/blob/main/NEXORA-Coder-Q3_K_M.gguf
- Notebook: https://huggingface.co/KKartikos/NEXORA-Next-80B/blob/main/notebook.ipynb
- Guía de hardware: https://huggingface.co/KKartikos/NEXORA-Next-80B/blob/main/docs/HARDWARE.md
- Perfil del autor: https://huggingface.co/KKartikos
- Paper referenciado en los tags (arXiv:2310.06825): https://arxiv.org/abs/2310.06825
