# davidheineman/nanogpt-ladder-v3-code-heavy-16m-100tpp-seed-1337

## Resumen

NanoGPT 16M — Code heavy — 100 tokens per parameter es un modelo de lenguaje de pequeno tamano (16 millones de parametros) desarrollado por el usuario davidheineman dentro de una linea de trabajo centrada en la ciencia de los datos para aprendizaje por refuerzo (etiqueta `science-of-rl-data`). Se trata de un checkpoint de preentrenamiento de NanoGPT, la implementacion minimalista de GPT-2 en PyTorch creada por Andrej Karpathy, entrenado sobre una mezcla de datos con alta proporcion de codigo ("code-heavy") durante 100 tokens por parametro.

El modelo no esta pensado como un asistente de proposito general ni como un producto final, sino como una pieza experimental dentro de una familia de variantes (la nomenclatura "ladder-v3", "16m", "100tpp" y "seed-1337" sugiere una escalera de experimentos con distintos tamanos, presupuestos de tokens y semillas). Su relevancia es, por tanto, metodologica: permite estudiar como afecta la composicion del corpus (sesgo hacia codigo) y el presupuesto de entrenamiento al comportamiento de un transformer pequeno, con un coste de computo minimo y total reproducibilidad.

El repositorio es muy ligero (0,1 GB) e incluye los pesos finales en formato nativo de PyTorch (`model.pt`) junto con el codigo de arquitectura (`model.py`). No se han publicado datos sobre licencia, idiomas soportados ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (NanoGPT) |
| Parametros totales | 16 millones (16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` nativo; no se distribuyen GGUF ni safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`model.pt`) |
| Tokens de entrenamiento | 100 tokens por parametro (aprox. 1.600 millones de tokens) |
| Mezcla de datos | "code-heavy" (proporcion exacta no disponible) |
| Semilla | 1337 |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

La arquitectura es la de NanoGPT: un transformer decoder-only con atencion causal multi-cabeza, embeddings posicionales aprendidos, normalizacion previa a cada subcapa y capas feed-forward con activacion GELU, siguiendo de cerca el diseno de GPT-2. El codigo exacto de la arquitectura se distribuye en `model.py` dentro del repositorio, por lo que la configuracion precisa (numero de capas, dimension del modelo, numero de cabezas, tamano de vocabulario y longitud de contexto) debe consultarse en ese fichero; la model card no la detalla.

El entrenamiento consistio en un preentrenamiento autoregresivo estandar (prediccion del siguiente token con entropia cruzada) sobre una mezcla de datos con alta presencia de codigo, durante un presupuesto de 100 tokens por parametro, es decir, aproximadamente 1.600 millones de tokens para 16M de parametros. No se menciona en la informacion disponible el uso de RLHF, DPO, instruccion-tuning ni ninguna innovacion de decodificacion. La semilla 1337 indica que forma parte de una comparativa controlada de semillas, y la etiqueta `science-of-rl-data` sugiere que el modelo se usa como base o referencia en estudios sobre seleccion y mezcla de datos para RL.

## Capacidades

- Modelado de lenguaje autoregresivo basico: continuacion de texto y prediccion del siguiente token.
- Exposicion a codigo durante el preentrenamiento, lo que puede reflejarse en una mayor familiaridad con sintaxis y patrones de lenguajes de programacion, aunque sin garantia de correccion funcional a esta escala.
- No dispone de instruccion-tuning documentado: no cabe esperar seguimiento fiable de instrucciones en formato chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre mezclas de datos: servir como punto de comparacion controlado frente a otras variantes de la "ladder" (por ejemplo, mezclas balanceadas o centradas en texto natural) para medir el efecto del sesgo hacia codigo en la perdida de validacion.
- Estudios de escalado y presupuesto de tokens: al fijar 100 tokens por parametro y una semilla concreta, permite analizar la variabilidad entre semillas y la relacion entre tokens por parametro y calidad del modelo en regimenes de bajo computo.
- Reproduccion de experimentos de ciencia de RL: la etiqueta `science-of-rl-data` y la nomenclatura sugieren su uso como modelo base o referencia en pipelines que estudian que datos merecen incluirse en el entrenamiento.
- Prototipado educativo: con 16M de parametros y 0,1 GB de pesos, es adecuado para docencia y para experimentar con el codigo de NanoGPT en una sola GPU o incluso en CPU.
- Generacion de texto a pequena escala y pruebas de infraestructura: validar pipelines de entrenamiento, tokenizacion y evaluacion antes de escalar a modelos mayores.
- Analisis de completado de codigo en modelos diminutos: medir hasta que punto un corpus code-heavy mejora la perplejidad sobre codigo frente a texto general en un modelo de 16M, como estudio de caso academico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (16M de parametros en FP32 ocupan unos 64 MB; el repositorio completo pesa 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y similares; el cuello de botella no es la memoria sino la velocidad, irrelevante a este tamano.
- Opciones de despliegue: al distribuirse solo como `model.pt` con `model.py`, el despliegue requiere cargar los pesos con PyTorch y el codigo de arquitectura incluido. No se proporcionan pesos en GGUF, safetensors ni integraciones con vLLM, llama.cpp, Ollama o TGI; seria necesario convertirlos.
- Latencia y throughput: no disponibles; a 16M de parametros se espera un throughput muy alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de datos | Licencia | Formato |
|---|---|---|---|---|---|
| NanoGPT 16M code-heavy (este modelo) | 16M | no disponible | Mezcla code-heavy, 100 tpp, semilla 1337 | no disponible | PyTorch (`model.pt`) |
| NanoGPT 16M (variantes de la misma ladder) | 16M | no disponible | Otras mezclas y semillas | no disponible | PyTorch (`model.pt`) |
| GPT-2 small (referencia historica) | 124M | 1.024 tokens | WebText | MIT (segun publicacion original) | safetensors / PyTorch |
| Modelos tipo TinyStories (referencia) | 1M-30M | variable | Corpus sintetico de cuentos | variable | variable |

La comparacion con GPT-2 small y con modelos tipo TinyStories es orientativa: este checkpoint es un experimento de investigacion sin evaluacion publicada, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia total de datos de evaluacion: no hay benchmarks, por lo que no se puede afirmar nada sobre su calidad real mas alla de que fue entrenado con el procedimiento descrito.
- Escala muy reducida: 16M de parametros implican capacidad limitada de razonamiento, coherencia a largo plazo y conocimiento factual; es esperable una alta tasa de alucinacion y de incoherencias.
- Sin instruccion-tuning ni alineacion: no es adecuado como asistente conversacional ni para produccion orientada a usuario final.
- Sesgos: al no documentarse la composicion del corpus, se desconocen los sesgos presentes; un sesgo hacia codigo puede infrarrepresentar registro natural y otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier uso fuera de investigacion.
- Idiomas no documentados: no hay garantia de comportamiento multilingue.
- Formato unico `model.pt`: requiere el `model.py` del repositorio y no es directamente compatible con runtimes de inferencia estandar sin conversion.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-ladder-v3-code-heavy-16m-100tpp-seed-1337
- Repositorio NanoGPT de referencia (Andrej Karpathy): https://github.com/karpathy/nanoGPT
- Perfil del autor en Hugging Face: https://huggingface.co/davidheineman
