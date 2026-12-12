# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

Llama-3.3-70B-Instruct-abliterated-8bit-mlx es una cuantizacion en 8 bits, en formato MLX, del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez es una version "abliterated" (con las direcciones de rechazo eliminadas del espacio de activaciones) del Llama 3.3 70B Instruct de Meta. Lo publica el usuario divinetribe y esta pensado especificamente para ejecucion local sobre Apple Silicon mediante la libreria mlx-lm, no para servidores con GPU NVIDIA.

El interes practico esta en dos frentes. Por un lado, empaqueta un modelo denso de 70.553 millones de parametros en 8 bits para que quepa en un Mac con memoria unificada grande, algo que con pesos en bf16 resultaria inviable en la mayoria de equipos de consumo. Por otro, elimina el comportamiento de rechazo del modelo original, lo que lo hace util para investigacion sobre alineamiento, red teaming y generacion de contenido sin filtros, pero tambien lo convierte en un artefacto con riesgos claros si se despliega sin supervision.

Conviene subrayar que no es un modelo nuevo: hereda arquitectura, tokenizador, ventana de contexto y capacidades del Llama 3.3 70B Instruct de Meta. Esta ficha describe, por tanto, una variante cuantizada y modificada, no un entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Llama 3.3), pesos en formato MLX |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Llama 3.3 base soporta 128.000 tokens; la model card no lo declara) |
| Tipos de cuantizacion | 8 bits (unica variante publicada en este repo) |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License Agreement) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

Datos adicionales: tamano del repositorio de 75,0 GB, pipeline text-generation, 3.941 descargas y 5 likes en el momento de la consulta. Fechas de creacion y actualizacion del repo: 2026-04-06 y 2026-12-12.

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.3 70B Instruct: un transformer denso decoder-only con atencion por grupos (GQA), RoPE y las innovaciones habituales de la familia Llama 3, entrenado por Meta sobre del orden de 15 billones de tokens segun la documentacion publica del modelo original, seguido de fases de ajuste supervisado y optimizacion de preferencias. Esta ficha no puede confirmar esos detalles de entrenamiento a partir de la informacion disponible del repo, que no incluye datos de pretraining ni de alineamiento.

La modificacion respecto al original es la "abliteracion": en lugar de un fine-tuning con datos, se identifican las direcciones de activacion asociadas al rechazo y se proyectan fuera del espacio residual, de modo que el modelo pierde el sesgo aprendido a negarse ante ciertas peticiones. El paso posterior es la cuantizacion a 8 bits y la conversion a formato MLX, que reorganiza los tensores para aprovechar los kernels Metal y la memoria unificada de los chips Apple. No se documenta en la model card ni el metodo exacto de abliteracion ni la receta de cuantizacion (grupo de cuantizacion, calibracion, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno, con el estilo instructivo del Llama 3.3.
- Razonamiento de proposito general y resolucion de problemas en varios pasos.
- Generacion y explicacion de codigo en lenguajes habituales.
- Matematicas y calculo simbolico basico a nivel de modelo de 70B.
- Capacidades multilingues en ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman.
- Respuesta sin rechazo ante peticiones que el modelo original declinaria (comportamiento abliterated).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion proporcionada.
- No se documenta vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: comparar las respuestas de esta variante abliterated con las del Llama 3.3 Instruct original permite medir cuanto del comportamiento de rechazo reside en unas pocas direcciones de activacion y como afecta a la utilidad general.
- Red teaming y evaluacion de filtros: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderacion antes de desplegarlos en produccion.
- Inferencia local en Mac: con 8 bits y memoria unificada, permite ejecutar un 70B en un MacBook o Mac Studio de gama alta sin GPU dedicada, util para prototipado offline y entornos sin conectividad.
- Generacion creativa sin restricciones de tono: escritura de ficcion, guiones o dialogos con tematicas adultas o controvertidas donde los filtros del modelo base resultan un estorbo, siempre con revision humana.
- Asistencia de codigo en local: autocompletado y explicacion de fragmentos en un portatil Apple, sin enviar codigo propietario a servicios en la nube.
- Traduccion y redaccion multilingue entre los ocho idiomas declarados, aprovechando el tamano del modelo para matices que modelos de 7B-8B pierden.
- Base para fine-tuning ligero (LoRA) sobre MLX en dominios especializados, partiendo de un checkpoint ya cuantizado y listo para Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones con el modelo base, y la cuantizacion a 8 bits introduce una degradacion que no esta medida en el repo.

## Requisitos de hardware

- VRAM/memoria: al ser 8 bits, los pesos ocupan del orden de 70 GB; el repo completo pesa 75 GB. Hay que sumar KV cache, que crece con la longitud de contexto y el numero de secuencias concurrentes.
- Memoria unificada recomendada: 96 GB o mas para contexto corto con holgura; 128 GB o mas si se quiere contexto largo o varias peticiones simultaneas. Un Mac de 64 GB no es suficiente para cargar los pesos completos.
- Equipos objetivo: Mac Studio con M2 Ultra o M3 Ultra, MacBook Pro con M4 Max de 128 GB o superiores. No esta pensado para GPU NVIDIA: el formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo: no en el sentido habitual; una RTX 4090 con 24 GB no puede alojar los pesos. Para GPUs NVIDIA habria que recurrir a otras cuantizaciones (GGUF Q4, AWQ) del modelo base.
- Despliegue: mlx-lm es la via natural (carga y generacion desde Python o servidor compatible), y tambien herramientas que envuelven MLX en macOS. vLLM, TGI y llama.cpp no consumen pesos MLX directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip, del ancho de banda de memoria y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70,5B densos | no disponible | 8 bits MLX | llama3.3 | Solo Apple Silicon, sin rechazo |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70,5B densos | no disponible | bf16/fp16 | llama3.3 | Modelo base de esta variante, requiere mucha mas memoria |
| meta-llama/Llama-3.3-70B-Instruct | 70,5B densos | 128.000 tokens | bf16 y otras | llama3.3 | Version oficial con alineamiento intacto |
| Variantes GGUF del Llama 3.3 70B (Q4_K_M, etc.) | 70,5B densos | 128.000 tokens | 4-8 bits GGUF | llama3.3 | Compatibles con llama.cpp y GPUs NVIDIA/AMD |

La comparativa de rendimiento frente a estas alternativas no esta disponible: no hay benchmarks publicados en el repo.

## Limitaciones y advertencias

- La abliteracion elimina el rechazo de forma no selectiva: puede degradar la coherencia en tareas que dependian de ese comportamiento y aumentar la probabilidad de contenido danino, ilegal o inseguro.
- Riesgo de alucinacion propio de un modelo de 70B sin verificado externo; la cuantizacion a 8 bits puede agravarlo ligeramente en tareas de razonamiento fino.
- La model card no documenta el metodo de abliteracion ni la receta de cuantizacion, lo que dificulta reproducir o auditar el artefacto.
- Licencia Llama 3.3 Community: uso comercial permitido con obligaciones de atribucion ("Built with Llama"), inclusion del acuerdo y solicitud de licencia a Meta si se superan 700 millones de usuarios activos mensuales. El uso debe respetar la politica de uso aceptable de Meta.
- La modificacion abliterated no esta avalada por Meta; el cumplimiento de la politica de uso recae en quien despliega el modelo.
- Solo funciona en el ecosistema MLX/Apple Silicon: no es portable a CUDA sin reconvertir pesos.
- Idiomas limitados a los ocho declarados; el rendimiento fuera de ellos no esta medido.
- No se documenta soporte de tool calling ni de agentes, por lo que integrarlo en pipelines automatizados exige validacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Documentacion de Llama: https://llama.com/docs/overview
- Descarga de Llama: https://llama.com/llama-downloads
- Politica de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
