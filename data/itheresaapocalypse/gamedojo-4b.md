# iTheresaApocalypse/GameDojo-4B

## Resumen

GameDojo-4B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-4B, desarrollado por iTheresaApocalypse a partir del trabajo del grupo THUSI-Lab (Tsinghua University, University of Chinese Academy of Sciences, NUS, HKU y University of Macau). El modelo está especializado en actuar como agente interactivo en videojuegos en tiempo real: recibe imágenes del estado del juego y texto, y produce acciones o respuestas dentro de un bucle de interacción. Se distribuye a través de Hugging Face con la librería transformers y el pipeline image-text-to-text.

El modelo resuelve el problema de dotar a un LLM pequeño (4.539 millones de parámetros) de capacidades de "computer use" y toma de decisiones secuencial en entornos de juego, un dominio donde los agentes deben interpretar frames visuales, mantener contexto de la partida y emitir comandos de forma consistente. Es relevante porque demuestra que un modelo de ~4B puede especializarse en tareas de agente visual sin necesidad de un modelo de frontera, lo que abarata el despliegue y el ciclo de iteración.

El modelo se apoya en el benchmark GameDojo, presentado en el paper arXiv 2611.30771, que evalúa agentes interactivos en videojuegos. La información pública disponible no detalla la composición exacta del dataset de entrenamiento ni los hiperparámetros del ajuste, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 9,1 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de referencia | THUSI-Lab/GameDojo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con capacidad de procesar entradas de imagen y texto. Sobre esa base se aplica un ajuste fino orientado a tareas de agente en videojuegos, según indica la model card con la etiqueta base_model_relation: finetune. No se especifica en la información disponible si el ajuste incluyó RLHF, DPO, SFT puro u otra combinación, ni el número de tokens de entrenamiento, la composición del dataset THUSI-Lab/GameDojo ni los hiperparámetros empleados.

La innovación principal declarada es la especialización en "computer use" y razonamiento multi-paso dentro de entornos de juego, apoyada por el benchmark GameDojo. No se documentan en la información proporcionada técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas SSM. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text), lo que permite interpretar frames de juego junto con instrucciones.
- Toma de decisiones secuencial en entornos interactivos: diseñado para bucles de agente donde cada acción depende del estado visual previo.
- Soporte de agentes y razonamiento multi-paso: orientado a tareas de "computer use" y game-agent según las etiquetas de la model card.
- Conversación multi-turno: etiqueta conversational en los tags del repositorio.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, lo que sugiere despliegue vía Inference Endpoints de Hugging Face.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible (no se documenta explícitamente).
- Modo thinking, visión o audio especiales: no disponible salvo la entrada de imagen implícita en el pipeline.

## Casos de uso

- Agentes de juego automatizados: el modelo puede integrarse en un bucle que recibe capturas de pantalla del juego y emite acciones (teclas, clics, comandos), usando su naturaleza image-text-to-text para interpretar el estado visual y decidir el siguiente paso.
- Evaluación de agentes interactivos: sirve como referencia o baseline en el benchmark GameDojo para medir la capacidad de un modelo de ~4B en tareas de juego en tiempo real, comparando frente a modelos mayores.
- Investigación en "computer use": permite estudiar cómo un LLM pequeño se comporta al operar interfaces gráficas, con un coste de inferencia bajo que facilita experimentos repetidos.
- Prototipado de asistentes de juego: para desarrolladores que quieren un copiloto que observe la pantalla y sugiera acciones o estrategias al jugador en tiempo real.
- Pruebas de QA de videojuegos: un agente basado en este modelo puede recorrer menús y escenarios de forma automatizada para detectar fallos de interfaz o bloqueos, aprovechando la entrada visual.
- Entrenamiento y destilación de agentes: al ser un modelo de 4B con pesos abiertos en safetensors, puede usarse como profesor o alumno en pipelines de destilación para agentes de juego más pequeños o especializados.
- Demos educativas de agentes multimodales: su tamaño permite ejecutarlo en hardware modesto para clases o talleres sobre agentes visuales, siempre que se confirme la licencia para uso docente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper GameDojo (arXiv 2611.30771) y otros trabajos (arXiv 2605.09965, 2610.28698, 2611.18397), pero no se incluyen tablas de resultados numéricos para este checkpoint concreto en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.539 millones de parámetros en safetensors (aproximadamente 9,1 GB en el repo), la inferencia en fp16 requiere del orden de 9-10 GB de VRAM para los pesos, más memoria para el procesador de visión y el KV cache; en cuantización de 8 bits bajaría a ~5 GB y en 4 bits a ~3 GB, aunque no se ofrecen pesos cuantizados oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue concurrente; RTX 4090 (24 GB) para inferencia en fp16 sin problemas de espacio.
- GPU de consumo: cabe en RTX 4090 y, previsiblemente, en GPUs de 12-16 GB si se aplica cuantización, aunque no hay pesos GGUF publicados que lo confirmen.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama o TGI no están confirmados para este checkpoint al no haber pesos GGUF ni configuraciones publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDojo-4B | 4.539 M | no disponible | imagen + texto | no disponible | Hugging Face (safetensors) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | imagen + texto | no disponible | Hugging Face |
| Alternativas de agente visual de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre GameDojo-4B y otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: al no indicarse licencia, no puede confirmarse el uso comercial; es imprescindible contactar con el autor antes de integrarlo en producción.
- Idiomas no declarados: se desconoce el soporte multilingüe real y el comportamiento fuera del inglés.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar conversaciones o partidas largas con garantías.
- Riesgo de alucinación: como todo LLM, puede generar acciones o descripciones incorrectas del estado del juego; en un bucle de agente esto puede provocar fallos en cascada.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset GameDojo puede introducir sesgos específicos del dominio de videojuegos.
- Especialización estrecha: el ajuste está orientado a tareas de juego y computer use; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin pesos cuantizados oficiales: el repo solo contiene safetensors, lo que limita el despliegue en hardware de gama baja sin trabajo adicional de cuantización.
- Advertencia de producción: al ser un finetune de un modelo base con fechas de paper recientes (arXiv 2611.30771), conviene validar el checkpoint con el benchmark GameDojo antes de confiar en él en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iTheresaApocalypse/GameDojo-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset y benchmark: https://huggingface.co/datasets/THUSI-Lab/GameDojo
- Paper GameDojo: https://arxiv.org/abs/2611.30771
- Paper en Hugging Face: https://huggingface.co/papers/2611.30771
- Página del proyecto: https://gamedojo-benchmark.github.io/
- Repositorio GitHub: https://github.com/THUSI-Lab/GameDojo
- Paper adicional citado: https://arxiv.org/abs/2605.09965
- Paper adicional citado: https://arxiv.org/abs/2610.28698
- Paper adicional citado: https://arxiv.org/abs/2611.18397
