# andiiiii/llm-assignment1-gpt28m

## Resumen

`andiiiii/llm-assignment1-gpt28m` es un repositorio que contiene dos modelos GPT decoder-only de aproximadamente 27,8 millones de parametros, entrenados desde cero por el usuario andiiiii para la asignatura 1 de un curso universitario sobre fundamentos de los LLM (repositorio `ruggsea/fundamentals-of-llms-course`). No es un modelo de proposito general ni un lanzamiento de una organizacion: es un experimento academico controlado que compara dos funciones de perdida de entrenamiento manteniendo constantes datos, tokenizador, arquitectura, semilla y presupuesto de computo.

La arquitectura es un transformer causal clasico de 8 capas, 8 cabezas de atencion y ancho 512, con pre-RMSNorm, atencion causal con RoPE y feed-forward SwiGLU de dimension oculta 1.408. La ventana de contexto es de 512 tokens y el vocabulario de 4.096 tokens BPE entrenado sobre el split de entrenamiento. Los embeddings de entrada y salida estan atados, lo que da el total exacto de 27.795.968 parametros.

Su relevancia es pedagogica y de investigacion metodologica: aisla el efecto de sustituir la entropia cruzada media por token (p = 1) por una media de potencias con p = 2, que pondera mas los tokens con mayor perdida. El resultado medido en bits por byte de validacion es que la variante p = 2 empeora ligeramente (1,3872 frente a 1,3404), pero mejora en el 10 % de tokens mas dificiles y en su propio objetivo M2 (4,07 frente a 4,18). Los propios autores advierten de que son modelos de ensenanza que generan texto ingles tosco y no deben usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (pre-RMSNorm, atencion con RoPE, SwiGLU) |
| Parametros totales | 27.795.968 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | `.pt` de PyTorch (`best.pt` con pesos y config); no es formato `transformers` ni safetensors |
| Capas / cabezas / ancho | 8 / 8 / 512 |
| Dimension oculta del feed-forward | 1.408 (SwiGLU) |
| Vocabulario | 4.096 tokens (BPE entrenado sobre el split de entrenamiento) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con normalizacion RMS previa a cada subcapa, atencion causal multi-cabeza con embeddings rotatorios (RoPE) y feed-forward SwiGLU con dimension oculta 1.408. Tiene 8 capas, 8 cabezas y ancho 512, con embeddings de entrada y salida atados, lo que reduce el recuento a 27.795.968 parametros. El tokenizador es un BPE de 4.096 tokens entrenado especificamente sobre el split de entrenamiento.

Los datos provienen del dataset `idealab-cs2/fundamentals-of-llms-training-data` (revision `9624da9`), texto web en ingles seleccionado de FineWeb. Se reservo un 1,25 % de documentos para validacion mediante un split basado en hash, disjunto del entrenamiento. El presupuesto de entrenamiento fue de 500.006.912 tokens (30.518 pasos de 32 secuencias de 512 tokens), aproximadamente 18 tokens por parametro. Se uso AdamW con learning rate pico de 1e-3, 500 pasos de warmup, decaimiento coseno hasta el 10 % del pico, weight decay de 0,1 y recorte de gradiente de 1,0. El entrenamiento se hizo en float32 sobre una unica NVIDIA A40 durante unas 3,6 horas por modelo, con semilla 0. Los checkpoints publicados son el paso final y la perdida seguia bajando, por lo que los modelos no estan convergidos.

La innovacion tecnica del experimento es la funcion de perdida. La linea base minimiza la media de las perdidas por token (p = 1). La variante minimiza la media de potencias M_p = (media de L^p)^(1/p) con p = 2, de modo que el peso del gradiente de cada token crece con su perdida (proporcional a L^(p-1)) y el entrenamiento presta mas atencion a los tokens que el modelo falla mas. Los objetivos enmascarados (-100) se excluyen antes de calcular la media.

## Capacidades

- Generacion de texto en ingles a nivel basico: produce texto tosco y gramaticalmente imperfecto, segun la propia model card.
- Modelado de lenguaje causal: predice el siguiente token con un contexto maximo de 512 tokens.
- Dos variantes comparables con el mismo seed y presupuesto: `baseline/` (entropia cruzada media) y `variant/` (media de potencias p = 2).
- Evaluacion de bits por byte sobre texto de validacion mediante el script `evaluate` incluido en `source/tools.py`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No tiene capacidades multimodales (ni vision ni audio).
- No dispone de modo de razonamiento extendido ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia sobre fundamentos de LLM: el repositorio incluye el codigo exacto de entrenamiento, la configuracion, las curvas de metricas y los tests del alumno, lo que permite reproducir el experimento paso a paso en un curso.
- Investigacion metodologica sobre funciones de perdida: comparar entropia cruzada frente a media de potencias con un control experimental estricto (mismos datos, tokenizador, arquitectura, seed y presupuesto) para estudiar el efecto de reponderar tokens dificiles.
- Estudio de calibracion: la variante p = 2 es menos confiada en general, lo que sirve para analizar como la eleccion de la perdida afecta a la confianza del modelo en tokens faciles y dificiles.
- Referencia de entrenamiento a pequena escala: 500 millones de tokens en una sola A40 en 3,6 horas sirve como plantilla para montar pipelines de entrenamiento desde cero con PyTorch.
- Analisis de eficiencia por parametro: con 18 tokens por parametro y un modelo no convergido, es un caso de estudio de las curvas de perdida en regimen de infraentrenamiento.
- Pruebas de infraestructura de tokenizacion BPE: el tokenizador de 4.096 tokens entrenado sobre el split permite validar pipelines de tokenizacion y de calculo de bits por byte.
- Material de evaluacion: los tests incluidos en `tests/` y el `manifest.json` con SHA-256 de cada fichero permiten verificar la integridad de la entrega y evaluar reproducibilidad.

## Benchmarks y rendimiento

Los unicos datos publicados son de validacion en bits por byte (menor es mejor), medidos sobre el split reservado:

| Metrica | Baseline (p = 1) | Variante (p = 2) |
|---|---|---|
| Bits por byte en validacion | 1,3404 | 1,3872 |
| Bits por byte en validacion, segunda semilla | 1,3417 | 1,3897 |
| Objetivo M2 | 4,18 | 4,07 |

La diferencia de 0,047 bits por byte a favor de la linea base es entre 20 y 40 veces la variacion entre semillas. La variante gana en el 10 % de tokens mas dificiles y en su propio objetivo M2, pero pierde en los tokens mas faciles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27,8 millones de parametros en float32, lo que supone unos 111 MB de pesos; la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o mas, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se hizo en una NVIDIA A40, pero la inferencia funciona en RTX 3060, RTX 4090 o superiores sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas actuales y en muchas integradas.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama, porque no es un modelo `transformers` ni tiene pesos GGUF. El despliegue se hace ejecutando el codigo Python incluido en `source/tools.py` con el entorno del curso (PyTorch y dependencias del tokenizador, segun `environment.txt`).
- Latencia y throughput: no disponibles. El entrenamiento tardo unas 3,6 horas en una A40 para 500 millones de tokens, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| andiiiii/llm-assignment1-gpt28m | 27,8 M | 512 | no disponible | `.pt` PyTorch | Hugging Face, 0 descargas |
| GPT-2 small (referencia de la misma escala) | 124 M | 1.024 | MIT | safetensors, `transformers` | Ampliamente disponible |
| Modelos de curso tipo nanoGPT | variable (10-100 M) | 256-1.024 | variable | `.pt` PyTorch | Repositorios de codigo |

La comparacion con GPT-2 small es solo orientativa por escala: este modelo tiene menos de una cuarta parte de sus parametros y la mitad de contexto, y no se han publicado benchmarks comunes que permitan una comparacion de rendimiento directa. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de ensenanza: la propia model card indica que produce texto ingles tosco, no hechos fiables, y que no esta pensado para ningun uso real.
- No convergido: la perdida seguia bajando en el paso final (30.518), por lo que el rendimiento esta por debajo del alcanzable con el mismo presupuesto.
- Riesgo alto de alucinacion: al ser un modelo de 28 M entrenado con 500 M de tokens, no retiene conocimiento factual utilizable.
- Contexto muy limitado: 512 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo ingles: no hay capacidades multilingues.
- Licencia no especificada: la ausencia de licencia impide asumir derechos de uso comercial; hay que contactar con el autor.
- Formato no estandar: no es compatible con `transformers`, vLLM, llama.cpp ni Ollama; requiere ejecutar el codigo Python del repositorio, con el riesgo de seguridad que implica ejecutar codigo de terceros.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus FineWeb en ingles puede arrastrar sesgos de la web.
- Reproducibilidad: la version calificada es la revision `61453587c557d46674cc844d6c6bab886c87c43f`, y el `manifest.json` de esa revision apunta a un README distinto del actual; conviene verificar los checksums antes de confiar en los ficheros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andiiiii/llm-assignment1-gpt28m
- Dataset de entrenamiento: https://huggingface.co/datasets/idealab-cs2/fundamentals-of-llms-training-data
- Repositorio del curso: https://github.com/ruggsea/fundamentals-of-llms-course
