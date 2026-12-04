# bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF es la cuantizacion en formato GGUF, realizada por bartowski, del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de un modelo de lenguaje y vision (image-text-to-text) derivado de Qwen4 35B A3B, una arquitectura de mezcla de expertos (MoE) con 3B de parametros activos, al que se le han eliminado los rechazos mediante edicion de pesos (abliteration). El resultado es un modelo que responde a peticiones que el modelo base declina.

El checkpoint de origen declara 57B de parametros, mientras que los pesos en safetensors del repositorio suman 56.376.690.560 parametros. El repositorio GGUF ocupa 965 GB e incluye un amplio abanico de cuantizaciones, desde bf16 (112,81 GB) hasta IQ3_M (31,46 GB), generadas con llama.cpp b12969 y calibradas con imatrix.

La relevancia de esta ficha es doble: por un lado, documenta una familia de cuantizaciones lista para inferencia local; por otro, advierte de que se trata de un modelo sin filtros de seguridad, con implicaciones legales y eticas que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), vision-language (image-text-to-text) |
| Parametros totales | 56.376.690.560 (57B segun el autor) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_1, IQ4_NL, IQ4_XS, Q4_0, IQ3_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen4 35B A3B, un transformer de mezcla de expertos con 57B de parametros totales y 3B activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. Sobre esa base, OpenUncensored aplico una edicion de pesos orientada a eliminar los comportamientos de rechazo (abliteration), de forma que el modelo responde a solicitudes que el original rechazaria. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La variante aqui documentada es una cuantizacion GGUF generada con llama.cpp b12969 empleando calibracion imatrix, lo que mejora la calidad de las cuantizaciones de baja precision. El modelo soporta decodificacion especulativa mediante MTP (multi-token prediction) y entrada multimodal de texto e imagen, esta ultima a traves del fichero mmproj. No se dispone de informacion sobre innovaciones adicionales de atencion o arquitectura mas alla de lo indicado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en formato image-text-to-text (requiere fichero mmproj).
- Razonamiento y respuesta a peticiones sin los rechazos del modelo base (abliterated).
- Decodificacion especulativa con MTP para acelerar la generacion.
- Cuantizaciones calibradas con imatrix para preservar calidad a baja precision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el base, en entornos controlados y con supervision humana.
- Generacion creativa sin restricciones tematicas: util para escritura de ficcion, guiones o narrativa que el modelo base filtraria, siempre que el contenido cumpla la legalidad vigente.
- Procesamiento local de documentos con imagenes: al soportar entrada de imagen y texto, puede extraer y comentar informacion de capturas, diagramas o figuras en un equipo propio.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (32,23 GB) y Q4_K_M (37,31 GB) permiten ejecucion local en GPUs con 24-48 GB de VRAM o en configuraciones con memoria unificada.
- Prototipado de asistentes conversacionales en ingles: gracias a su naturaleza MoE con 3B activos, ofrece latencia baja para chatbots de demo en una sola GPU.
- Evaluacion de robustez y red teaming: sirve como sujeto de pruebas para medir la eficacia de los filtros de seguridad de otros sistemas y disenar contramedidas.
- Analisis de imagenes en pipelines offline: con el fichero mmproj puede integrarse en flujos que requieran describir o clasificar imagenes sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: bf16 ~113 GB; Q8_0 ~60 GB; Q6_K ~53 GB; Q5_K_M ~43 GB; Q4_K_M ~37 GB; IQ4_XS ~32 GB; IQ3_M ~31 GB. Anadir aproximadamente 1-3 GB para el fichero mmproj y el contexto KV.
- GPU recomendadas: A100 80 GB o H100 para bf16 y Q8_0; A6000 48 GB, L40S o RTX 6000 Ada para Q5/Q6; RTX 4090 24 GB no basta para las cuantizaciones de 4 bits completas en una sola GPU, pero puede ejecutar el modelo repartiendo capas entre GPU y CPU (offloading) o con dos GPUs.
- Cabe en GPU de consumo: parcialmente, mediante offloading en llama.cpp con 24 GB de VRAM y RAM del sistema; el modelo completo a 4 bits requiere ~37 GB, por lo que se recomienda 64 GB de RAM o mas.
- Opciones de despliegue: llama.cpp (version b12969 o superior), Ollama, LM Studio, y servidores compatibles con la API de OpenAI mediante llama-server. vLLM y TGI no soportan GGUF de forma nativa para este modelo segun la informacion disponible.
- Latencia y throughput: no disponibles. La naturaleza MoE con 3B activos y el soporte de decodificacion especulativa MTP sugieren un throughput superior al de un modelo denso de 57B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| OpenUncensored_Qwen4-35B-A3B-Uncensored (este) | 57B | 3B | no disponible | apache-2.0 | GGUF, safetensors |
| Qwen4 35B A3B (base) | 57B | 3B | no disponible | apache-2.0 | safetensors |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparacion con el modelo base es directa en arquitectura y difiere en el comportamiento de rechazo; las alternativas abliterated de otros autores no estan documentadas aqui.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: la abliteration elimina los rechazos, por lo que puede generar contenido danino, ilegal o inexacto. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad; el comportamiento del modelo base en este aspecto no se traslada necesariamente tras la edicion de pesos.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Contexto: no se especifica la longitud maxima de contexto, lo que impide planificar cargas de trabajo con documentos largos.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Formato GGUF: requiere llama.cpp u otro runtime compatible; no es directamente cargable en frameworks como PyTorch o vLLM sin conversion.
- Multimodalidad: la entrada de imagen exige el fichero mmproj correspondiente, no incluido por defecto en todos los ficheros GGUF.
- Repositorio de 965 GB: el almacenamiento y la descarga selectiva de cuantizaciones deben planificarse; no conviene clonar el repositorio completo.
- Sin datos de benchmarks ni de evaluaciones de seguridad: cualquier decision de produccion debe acompanarse de pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
