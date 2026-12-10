# DF1024/mona-smolvlm-256m-mix665k-5pct

## Resumen

MONA SmolVLM-256M Mix665K 5% es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) publicado por el usuario DF1024 sobre el modelo base HuggingFaceTB/SmolVLM-256M-Base. Forma parte del trabajo de investigacion *MONA: Model-Oriented iNstruction Data Curation via Latent Capability Analysis*, aceptado en AAAI 2027, cuyo objetivo es curar subconjuntos de datos de instruccion de alta calidad mediante analisis de capacidad latente en lugar de usar el dataset completo.

El adaptador se ha entrenado sobre un subconjunto del 5% de Mix665K seleccionado por el metodo MONA. No es un modelo autonomo: requiere cargar el base SmolVLM-256M y superponer el adaptador mediante PEFT. El modelo base es un VLM compacto de la familia SmolVLM de Hugging Face, con arquitectura Idefics3, orientado a tareas image-text-to-text en entornos con recursos limitados.

La relevancia de esta ficha es doble: por un lado documenta un adaptador experimental de investigacion sobre curacion de datos; por otro, sirve como referencia practica de como evaluar adaptadores PEFT sobre modelos multimodales pequenos, un caso cada vez mas frecuente en pipelines de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA sobre SmolVLM-256M-Base (Idefics3, transformer multimodal) |
| Parametros totales | 256M en el modelo base (el adaptador anade un numero no especificado de parametros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el base se distribuye por separado por Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolVLM-256M-Base, un modelo de la familia Idefics3 que combina un encoder visual con un decoder de lenguaje de 256M de parametros. La tecnica de adaptacion es DoRA, una variante de LoRA que descompone los pesos en magnitud y direccion para mejorar la estabilidad y la calidad del ajuste fino con pocos parametros entrenables.

El entrenamiento se realizo sobre el 5% de Mix665K seleccionado por MONA, un metodo de curacion de datos de instruccion basado en analisis de capacidad latente. La model card no especifica el numero de tokens, la composicion exacta del subconjunto, ni si hubo etapas de RLHF o DPO. Tampoco detalla hiperparametros de entrenamiento (rango DoRA, alpha, learning rate, epocas). La version recomendada de las librerias es Transformers 4.52.4 y PEFT 0.15.2, con una revision fija del base (`40ead2527dc2a7272c81fa8bc0d3eea81d59ebc1`).

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos multimodales.
- Comprension de instrucciones multimodales sobre el modelo base SmolVLM-256M.
- Ajuste orientado a instrucciones mediante el subconjunto curado de Mix665K.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano de 256M limita el razonamiento complejo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio, vision extendida): solo vision, heredada del base; no se documentan modos adicionales.

## Casos de uso

- Prototipado rapido de asistentes visuales: cargar el base y el adaptador con PEFT permite disponer de un VLM funcional en minutos para validar ideas antes de invertir en modelos mayores.
- Investigacion en curacion de datos: comparar el adaptador entrenado con el 5% de Mix665K frente a entrenamientos con el dataset completo permite medir el impacto del metodo MONA en calidad y coste.
- Descripcion automatica de imagenes en entornos con VRAM limitada: los 256M de parametros del base permiten ejecucion en GPUs de consumo y en CPU con cuantizacion, util para catalogacion de imagenes a pequena escala.
- Educacion y demos: servir como ejemplo didactico de como se aplica un adaptador DoRA sobre un modelo multimodal y como se carga con Transformers y PEFT.
- Pipelines de bajo coste para clasificacion o captioning: el modelo puede generar etiquetas o descripciones breves en lotes pequenos donde un VLM grande seria economicamente inviable.
- Evaluacion de tecnicas de adaptacion: usar este adaptador como baseline DoRA en estudios comparativos frente a LoRA, QLoRA o ajuste completo sobre el mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 256M en fp16 ocupa aproximadamente 0,5 GB de pesos; con overhead de activaciones y procesador visual, se estima entre 1 y 2 GB en fp16 y menos de 1 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, T4); tambien cabe en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de escritorio o portatil.
- Opciones de despliegue: Transformers 4.52.4 + PEFT 0.15.2 (ruta oficial documentada); llama.cpp, Ollama, vLLM o TGI requeririan conversion del adaptador y no estan documentados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MONA SmolVLM-256M Mix665K 5% (este) | 256M + adaptador DoRA | no disponible | no disponible | Hugging Face, 0 descargas |
| SmolVLM-256M-Base (Hugging Face) | 256M | no disponible | no disponible en esta ficha | Hugging Face, ampliamente usado |
| SmolVLM-500M | 500M | no disponible | no disponible en esta ficha | Hugging Face |
| SmolVLM2-2.2B | 2,2B | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa se limita al mismo base y a variantes de la familia SmolVLM; no se dispone de datos de rendimiento para comparar con alternativas como Qwen2-VL o PaliGemma en esta ficha.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el base SmolVLM-256M-Base en la revision exacta indicada; cargarlo con otra revision puede romper el adaptador.
- Licencia no especificada: el adaptador no declara licencia propia y el base se distribuye por separado; antes de uso comercial hay que verificar la licencia del base y del adaptador.
- Idiomas no declarados: no se documenta que idiomas cubre el ajuste; el rendimiento fuera del ingles puede ser pobre.
- Riesgo de alucinacion: con 256M de parametros, la fidelidad factual y la grounding visual son limitadas; adecuado para prototipos, no para produccion critica.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base ni frente a entrenar con el dataset completo.
- Dataset reducido: el 5% de Mix665K puede no cubrir dominios especializados; el adaptador hereda los sesgos de ese subconjunto y del base.
- Repositorio sin descargas ni likes: modelo experimental de investigacion, sin validacion por la comunidad.
- Sin soporte documentado de tool calling ni agentes: no asumir capacidades que el base no tenga.

## Enlaces

- Hugging Face: https://huggingface.co/DF1024/mona-smolvlm-256m-mix665k-5pct
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Base
- Paper MONA (AAAI 2027): no disponible en la informacion proporcionada.
