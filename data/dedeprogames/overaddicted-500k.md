# DedeProGames/Overaddicted-500K

## Resumen

Overaddicted-500K es un modelo de lenguaje decoder-only de escala nano (492.192 parametros) entrenado desde cero por el usuario DedeProGames sobre el subconjunto educativo de FineWeb (fineweb-edu). Se trata de un artefacto de investigacion, no de un asistente util: su proposito es hacer tangible y observable el proceso de preentrenamiento de un transformer, desde la inicializacion de pesos hasta la convergencia de la funcion de perdida. El modelo se entreno integramente en el Space NanoDex Trainer de Hugging Science.

Arquitectonicamente es un `LlamaForCausalLM` estandar escalado a la baja: 3 capas, tamano oculto 96, 6 cabezas de atencion (2 de clave/valor), FFN de 256 y embeddings atados. El vocabulario es un BPE personalizado de 2.048 tokens entrenado sobre el propio corpus, y la longitud de contexto es de 512 tokens. Vio aproximadamente 1.500 millones de tokens en 11.444 pasos, con una perdida final de 3,5919 (perplejidad 36,3) en 33,9 minutos de entrenamiento.

Su relevancia es pedagogica y metodologica: demuestra que es posible reproducir un ciclo completo de preentrenamiento con recursos minimos y publicar los pesos resultantes en formato safetensors compatible con `transformers`. No compite con modelos de produccion ni pretende hacerlo; su valor esta en servir de referencia reproducible para cursos, talleres y experimentos de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (SiLU MLP, RMSNorm, RoPE, GQA, embeddings atados, sin biases) |
| Parametros totales | 492.192 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precision de entrenamiento) |
| Idiomas soportados | ingles (en) |
| Licencia | ODC-BY (Open Data Commons Attribution) |
| Formato de pesos | safetensors (libreria transformers) |

Parametros internos adicionales: tamano oculto 96, 3 capas, 6 cabezas de atencion con 2 cabezas KV (GQA), FFN de 256, vocabulario de 2.048 tokens con tokenizador BPE propio entrenado sobre fineweb-edu.

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de un transformer decoder-only con las decisiones de diseno de la familia Llama: normalizacion RMSNorm previa a cada subcapa, activacion SiLU en el MLP, embeddings posicionales rotatorios (RoPE), atencion con consultas agrupadas (grouped-query attention, 6 cabezas Q y 2 KV) y ataduras entre la matriz de embedding de entrada y la proyeccion de salida. No emplea biases en las capas lineales. La anchura (96) y la profundidad (3) se redujeron deliberadamente para ajustarse al presupuesto de parametros.

El entrenamiento se realizo sobre fineweb-edu con un total de 1.499.987.968 tokens vistos, en 11.444 pasos de 131.072 tokens por paso. Se uso AdamW con betas (0,9, 0,95), weight decay 0,1 y recorte de gradiente 1,0; el schedule de learning rate combina un calentamiento del 2% de los pasos y decaimiento coseno hasta el 10% del pico de 4e-03. La perdida final fue 3,5919 (perplejidad 36,3) y el tiempo de pared total, 33,9 minutos. No se documenta fase de ajuste supervisado, RLHF ni DPO; es un modelo estrictamente preentrenado. La innovacion destacable no es algoritmica sino de accesibilidad: todo el pipeline se ejecuto en el Space NanoDex Trainer, lo que permite replicar el experimento sin infraestructura propia.

## Capacidades

- Generacion de texto autoregresiva a nivel de caracteres y palabras frecuentes; produce formas de palabra y colocaciones comunes del corpus educativo en ingles.
- Modelado de lenguaje y calculo de perplejidad sobre texto en ingles, util como banco de pruebas de tokenizadores y schedules de entrenamiento.
- Aprendizaje de sintaxis superficial: el modelo captura parte de la estructura de oraciones simples, segun la propia model card.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue: no; unicamente ingles.
- No apto para seguir instrucciones ni para mantener conversaciones coherentes multi-turno.

## Casos de uso

- Docencia y talleres de preentrenamiento: sirve como ejemplo ejecutable de un ciclo completo (tokenizacion, entrenamiento, evaluacion de perdida) que los alumnos pueden reproducir en minutos y comparar con sus propias variantes.
- Experimentos de escalado controlado: al ser un modelo diminuto con hiperparametros documentados, permite estudiar el efecto de cambiar profundidad, anchura o vocabulario sobre la perplejidad final con un coste computacional trivial.
- Validacion de pipelines de entrenamiento: util para comprobar que un nuevo trainer, un sistema de checkpoints o una integracion con `transformers` funciona de extremo a extremo antes de lanzar runs costosos.
- Pruebas de tokenizadores BPE: su vocabulario de 2.048 tokens entrenado sobre fineweb-edu sirve para comparar estrategias de tokenizacion y su impacto en la perdida.
- Benchmarking de herramientas de inferencia: permite medir latencia y sobrecarga de frameworks (transformers, TGI, llama.cpp) en un modelo que cabe en cualquier dispositivo, aislando el coste fijo del runtime.
- Demostraciones educativas de generacion de texto: ejemplos como completar "The mitochondria is" ilustran de forma visible las limitaciones de un modelo nano y la diferencia entre fluidez local y conocimiento factual.
- Arte generativo y poesia experimental: la produccion de texto gramaticalmente parcial pero semanticamente difuso puede emplearse en instalaciones artisticas o estudios sobre percepcion de coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida final de entrenamiento (3,5919) y la perplejidad correspondiente (36,3).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision fp32 (492.192 parametros x 4 bytes), por lo que cabe holgadamente en cualquier GPU, iGPU o incluso en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU, Apple Silicon, NVIDIA T4, RTX 3060 o superiores sin cuantizacion.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos con memoria suficiente para el runtime de Python y PyTorch.
- Opciones de despliegue: `transformers` (via `AutoModelForCausalLM`), text-generation-inference (el repo declara compatibilidad con endpoints), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se distribuyen pesos en ese formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, la latencia estara dominada por el overhead del framework y no por el calculo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, otros modelos nano de la misma categoria (por ejemplo, variantes de nanoGPT o TinyStories) comparten el objetivo de investigacion, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Overaddicted-500K | 492.192 | 512 | ODC-BY | Hugging Face |
| Alternativas nano comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigacion a escala nano: el propio autor advierte que el modelo no es un asistente util y que su salida no es factual.
- Riesgo elevado de alucinacion y de texto incoherente mas alla de colocaciones y estructuras superficiales.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos o conversaciones multi-turno.
- Entrenado unicamente en ingles; no generaliza a otros idiomas.
- No ha pasado por ajuste de instrucciones, RLHF ni DPO, por lo que no sigue ordenes ni respeta formatos conversacionales.
- Sesgos: al derivar de fineweb-edu, puede reproducir sesgos presentes en el corpus educativo filtrado, aunque a esta escala el efecto es marginal frente a la incoherencia general.
- Licencia ODC-BY: permite uso comercial con atribucion, pero al no ser un modelo funcional para tareas productivas, su valor comercial es practicamente nulo.
- No debe desplegarse en produccion para atencion al cliente, generacion de codigo ni ninguna tarea que requiera fidelidad factual.
- El repositorio ocupa 0,0 GB segun Hugging Face, lo que sugiere que los pesos son extremadamente ligeros; verificar la integridad de los archivos antes de usarlos en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/Overaddicted-500K
- Perfil del autor: https://huggingface.co/DedeProGames
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Space del trainer: https://huggingface.co/spaces/hugging-science/nanodex-trainer
