# GamerQuant/Qwen3.5_0.8b_10kbalanced_k2_lora16

## Resumen

StyleJudge es un adaptador LoRA sobre el modelo base Qwen3.5-0.8B, desarrollado por el StyleJudge Research Team del Indian Institute of Technology Mandi, y publicado en Hugging Face por el usuario GamerQuant. Se trata de un evaluador vision-language compacto especializado en valorar la calidad de transferencias de estilo artistico sobre imagenes. A diferencia de las metricas de similitud de imagen convencionales, el modelo emplea aprendizaje en contexto: recibe dos pares de referencia (imagen original y su version estilizada) junto con un par de consulta que debe evaluar.

El modelo genera tres puntuaciones estructuradas: fidelidad de estilo (SF), preservacion de contenido (CP) y calidad de renderizado (RQ), ademas de una puntuacion final derivada de las tres. Se entrena mediante ajuste fino supervisado (SFT) con perdida ponderada por puntuacion y destilacion de conocimiento desde un modelo profesor mayor, Qwen2.5-VL-72B.

Con solo 0.8B parametros en el modelo base y un adaptador LoRA de rango 16, el checkpoint esta pensado para entornos con recursos limitados donde se necesita evaluacion automatizada de pipelines de generacion de imagenes artisticas, comparacion de adaptadores LoRA de estilo o deteccion de fallos en la preservacion de contenido. Su relevancia actual radica en la creciente necesidad de evaluadores automaticos fiables para sistemas generativos de imagen, un area donde las metricas tradicionales (SSIM, LPIPS) no capturan la nocion artistica de estilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-0.8B con adaptadores LoRA (rango 16) |
| Parametros totales | 0.8B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible (la model card remite a la licencia de los pesos del repositorio) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre el modelo vision-language Qwen3.5-0.8B. La arquitectura subyacente combina un encoder visual con un transformer de lenguaje de 0.8B parametros, lo que permite procesar pares de imagenes junto con descripciones textuales del estilo objetivo. El adaptador modifica los pesos del modelo base para especializarlo en la tarea de evaluacion comparativa de transferencia de estilo.

El entrenamiento se realizo mediante ajuste fino supervisado (SFT) con una funcion de perdida ponderada por puntuacion, sobre un conjunto de 10.000 ejemplos balanceados (segun el nombre del checkpoint) con K=2 pares de referencia por muestra. Se aplico destilacion de conocimiento desde Qwen2.5-VL-72B como modelo profesor, que genero las anotaciones de las tres dimensiones de evaluacion. El pipeline utilizo Unsloth, Transformers, PEFT y TRL. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las 12 categorias de estilo artistico evaluadas en el paper asociado.

## Capacidades

- Evaluacion de transferencia de estilo artistico en imagenes: genera puntuaciones de fidelidad de estilo (SF), preservacion de contenido (CP) y calidad de renderizado (RQ).
- Aprendizaje en contexto multimodal: acepta dos pares de referencia (original y estilizado) mas un par de consulta para calibrar la evaluacion.
- Razonamiento estructurado: produce una seccion de analisis (etiquetas think), una seccion de metricas cuantitativas y una salida final en formato XML.
- Procesamiento de entrada imagen-texto: combina imagenes con descripciones textuales del estilo objetivo.
- Capacidad de comparacion de pipelines: permite contrastar distintas salidas generativas frente a un mismo criterio.
- Deteccion de fallos: identifica problemas de preservacion de contenido y de coherencia en el renderizado.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Evaluacion automatizada de pipelines de style transfer: integrar el modelo como etapa final de un pipeline de generacion de imagenes artisticas para puntuar automaticamente cada salida frente a ejemplos de referencia, reduciendo la necesidad de revision humana masiva.
- Benchmarking de adaptadores LoRA de estilo: comparar distintos adaptadores de estilo midiendo SF, CP y RQ sobre un conjunto fijo de pares de referencia, permitiendo seleccionar el adaptador con mejor equilibrio entre fidelidad y preservacion.
- Control de calidad en produccion generativa: desplegar el modelo como filtro que descarte imagenes con RQ bajo o CP deficiente antes de publicarlas en una plataforma, evitando artefactos visuales o perdida de estructura.
- Evaluacion de modelos de difusion image-to-image: usar las tres dimensiones como metricas complementarias a SSIM o LPIPS en la comparacion de checkpoints de difusion, capturando aspectos artisticos que las metricas tradicionales no miden.
- Deteccion de fallos en preservacion de contenido: analizar lotes de imagenes estilizadas para identificar casos donde el estilo domina en exceso y se pierden objetos o composicion de la imagen original.
- Investigacion en evaluacion automatica de arte generativo: emplear el modelo como baseline reproducible en estudios sobre percepcion artistica automatizada, con la ventaja de su bajo coste computacional (0.8B parametros).
- Construccion de pipelines de evaluacion para sistemas generativos: encadenar el modelo con orquestadores de agentes para generar informes de calidad estructurados en XML que alimenten dashboards o sistemas de alerta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona el uso de metricas de correlacion de Pearson y Spearman en el paper asociado (arxiv:2611.19475) para validar el modelo frente a evaluacion humana, pero no se proporcionan los valores concretos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0.8B parametros mas un adaptador LoRA de rango 16, la inferencia en precision completa (fp16) requiere aproximadamente 2 GB para los pesos del modelo base, mas el coste del encoder visual y las activaciones. Con cuantizacion de 4 bits podria reducirse por debajo de 1 GB, aunque no se especifican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) pueden ejecutar el modelo con holgura. Para despliegue en servidor, una A100 o H100 no aportarian ventaja significativa dado el reducido tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3.5-0.8B, requiere cargar el modelo base con Transformers y aplicar el adaptador mediante PEFT. No se dispone de versiones GGUF ni de integracion directa con llama.cpp u Ollama en la informacion proporcionada. Para servir el modelo con vLLM o TGI seria necesario fusionar el adaptador con el modelo base previamente.
- Latencia y throughput: no disponibles. Dado el tamano reducido, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StyleJudge (Qwen3.5-0.8B + LoRA-16) | 0.8B + adaptador | no disponible | Evaluador VLM de style transfer | no disponible | Hugging Face (15 descargas) |
| Qwen2.5-VL-72B (profesor) | 72B | no disponible en esta ficha | VLM generalista | no disponible | Hugging Face |
| Qwen3.5-0.8B (base) | 0.8B | no disponible en esta ficha | VLM generalista | no disponible | Hugging Face |

No se dispone de informacion sobre otros evaluadores especializados de transferencia de estilo con los que comparar directamente. La comparativa con el modelo profesor (Qwen2.5-VL-72B) es relevante porque StyleJudge se destila a partir de el: el estudiante de 0.8B busca aproximar el comportamiento del profesor de 72B con un coste computacional dos ordenes de magnitud menor, a cambio de una capacidad de generalizacion presumiblemente inferior.

## Limitaciones y advertencias

- Dependencia de los ejemplos de referencia: la calidad de la evaluacion depende directamente de la relevancia y calidad de los dos pares de referencia proporcionados.
- Cobertura limitada de estilos: el paper evalua 12 estilos artisticos; el rendimiento en dominios artisticos nuevos no esta garantizado.
- Subjetividad intrinseca: la calidad artistica es subjetiva y los evaluadores humanos pueden discrepar de las puntuaciones del modelo.
- Dependencia del profesor: al entrenarse por destilacion desde Qwen2.5-VL-72B, el modelo puede heredar los sesgos del profesor.
- Calibracion inconsistente entre estilos: las puntuaciones pueden no ser comparables entre distintos estilos artisticos aunque la calidad real sea similar.
- Dependencia del prompt: tanto la descripcion textual del estilo como los ejemplos de referencia influyen en el resultado, por lo que se recomienda mantener descripciones consistentes.
- Fuera de alcance: no es adecuado para evaluacion general de calidad de imagen, clasificacion de imagenes naturales, evaluacion de text-to-image sin imagen fuente, ni ambitos medicos, legales o de seguridad critica.
- Licencia: no disponible en la informacion proporcionada; es imprescindible verificar la licencia del repositorio antes de un uso comercial.
- Idioma: solo soporta ingles, lo que limita su uso en entornos en castellano sin traduccion previa.
- Madurez: con 15 descargas y 0 likes, es un checkpoint de investigacion con validacion externa limitada; no se recomienda como unico criterio de evaluacion en produccion sin acompanamiento de revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GamerQuant/Qwen3.5_0.8b_10kbalanced_k2_lora16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper: https://arxiv.org/abs/2611.19475
- Codigo de investigacion: no disponible (la model card indica "[Add repository URL]")
- Pesos del modelo: no disponible (la model card indica "[Add model repository URL]")
