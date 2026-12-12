# hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-8bit es una cuantizacion nativa en 8 bits del modelo hletrd/Ling-3.0-tiny-Uncensored, publicada por el usuario hletrd. Se trata de una version "abliterated" (es decir, con las direcciones de rechazo eliminadas del espacio de activaciones) del modelo Ling-3.0-tiny, orientada a generacion de texto y conversacion sin los filtros de seguridad habituales del modelo original. El repositorio contiene unicamente los pesos cuantizados en formato MLX, sin codigo de inferencia adicional.

El modelo emplea una arquitectura hibrida denominada bailing_hybrid con componentes de mezcla de expertos (MoE), segun las etiquetas del repositorio, y cuenta con 7.893.355.648 parametros totales almacenados en safetensors. La cuantizacion se ha realizado con el esquema affine estandar de mlx-lm, con group_size=64 y 8 bits por peso, lo que produce un artefacto de 8,40 GB que se ejecuta sin sobrecarga de runtime personalizada.

Su relevancia es doble: por un lado, demuestra un flujo de cuantizacion reproducible para modelos MoE hibridos en el ecosistema MLX (Apple Silicon); por otro, la model card publica mediciones de divergencia KL frente al modelo BF16 original en tres conjuntos de evaluacion, lo que permite valorar la perdida de calidad de forma cuantitativa antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid con mezcla de expertos (MoE) |
| Parametros totales | 7.893.355.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits affine, group_size=64 (esta build); el autor publica tambien builds de 6, 4 y 3 bits con OBS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX affine, group_size=64) |

## Arquitectura y entrenamiento

La arquitectura se etiqueta como bailing_hybrid, un diseno hibrido con capas de mezcla de expertos, aunque la model card no detalla la distribucion de capas, el numero de expertos ni el mecanismo de enrutamiento. El modelo base es hletrd/Ling-3.0-tiny-Uncensored, a su vez una variante abliterated de Ling-3.0-tiny; la model card no documenta el proceso de abliteration ni el dataset de calibracion empleado.

El unico proceso documentado es la cuantizacion: se aplico cuantizacion affine de 8 bits con group_size=64 sobre todos los pesos cuantizables, usando mlx-lm 0.32.2. El autor realizo tambien builds alternativos con cuantizacion OBS (Optimal Brain Surgeon) a 6, 4 y 3 bits, y midio la divergencia KL frente al modelo BF16 en tres conjuntos de evaluacion (WikiText-2, Chat y Held-out), lo que constituye una validacion tecnica poco habitual en cuantizaciones comunitarias. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en el ecosistema mlx-lm.
- Modo "uncensored": el proceso de abliteration elimina los mecanismos de rechazo, por lo que responde a peticiones que el modelo original declinaria.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Ling-3.0-tiny, aunque no se documentan evaluaciones especificas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre abliteration y seguridad: permite estudiar como la eliminacion de direcciones de rechazo afecta a la distribucion de salidas, comparando el modelo con su base no modificada.
- Evaluacion de cuantizacion en MoE hibridos: los datos de KL publicados (0,008450 de media a 8 bits) sirven como referencia para decidir entre builds de 3, 4, 6 u 8 bits en funcion del presupuesto de memoria.
- Prototipado local en Apple Silicon: con 8,40 GB cabe en Macs con 16 GB de memoria unificada y permite iterar sobre prompts y flujos conversacionales sin GPU dedicada.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros del modelo base resultan limitantes, siempre con revision humana.
- Desarrollo de asistentes conversacionales internos: al ser un MoE de ~7,9 mil millones de parametros, ofrece un equilibrio razonable entre calidad y latencia para entornos de desarrollo controlados.
- Base para fine-tuning posterior: al estar en formato MLX affine estandar, puede adaptarse con LoRA sobre mlx-lm y recuantizarse despues.

## Benchmarks y rendimiento

La model card publica unicamente metricas de divergencia KL frente al modelo BF16 (control self-KL de 0,000071), no benchmarks de tareas estandar:

| Build | Tamano | KL WikiText-2 (top-1) | KL Chat (top-1) | KL Held-out (top-1) | KL media | Answers |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit (OBS) | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit (OBS) | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit (OBS) | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,40 GB de pesos; con overhead de runtime de mlx-lm, prever al menos 10-12 GB de memoria disponible.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que MLX no soporta CUDA ni ROCm.
- Cabe en consumer hardware: si, en cualquier Mac con 16 GB o mas de memoria unificada; en equipos de 8 GB no es viable.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate`, API Python), mlx-lm.server para servidor compatible con OpenAI; no es compatible con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX affine.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon y del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-8bit | 7,89 B (MoE hibrido) | no disponible | MLX safetensors 8-bit | MIT | Hugging Face |
| Ling-3.0-tiny-Uncensored (BF16) | 7,89 B | no disponible | safetensors BF16 | MIT | Hugging Face |
| Builds OBS del mismo autor (3/4/6 bits) | 7,89 B | no disponible | MLX safetensors | MIT | Hugging Face |

No se dispone de informacion sobre modelos alternativos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": el proceso de abliteration elimina los rechazos, por lo que puede generar contenido danino, ilegal o sesgado sin advertirlo; no es apto para exposicion directa al publico sin moderacion externa.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion a 8 bits anade una divergencia KL media de 0,008450, pequena pero no nula.
- Perdida de calidad medible: el check de respuestas reales arroja 6/7 aciertos, frente al 7/7 esperable del BF16; en builds de 4 y 3 bits la degradacion es sustancial (KL media 0,050874 y 0,144959).
- Idiomas no declarados: no hay garantia de calidad fuera del ingles, idioma probable del modelo base.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar flujos de contexto largo.
- Dependencia de plataforma: solo funciona en Apple Silicon; no desplegable en infraestructura NVIDIA o AMD.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre reclamaciones derivadas de contenido generado.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
