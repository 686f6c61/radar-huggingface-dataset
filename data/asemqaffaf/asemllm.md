# asemqaffaf/AsemLLM

## Resumen

AsemLLM-97M es un modelo de lenguaje de tipo transformer decoder-only de 97,6 millones de parametros, desarrollado por Asem Qaffaf y publicado bajo licencia Apache-2.0. Su singularidad no reside en el rendimiento, sino en el proceso de construccion: el transformer, la retropropagacion, el optimizador Adam, el tokenizador BPE y el pipeline de datos se escribieron a mano en Common Lisp sobre SBCL, sin utilizar ningun framework de aprendizaje profundo, y el entrenamiento se ejecuto en la CPU de un unico portatil (Apple Silicon, con Accelerate unicamente para los productos matriciales).

El modelo es un experimento de investigacion sobre modelos de lenguaje pequenos, no un asistente. Cuenta con 12 capas, anchura 768, 12 cabezas de atencion de dimension 64 y una longitud de contexto de solo 128 tokens. Se entreno desde cero sobre texto educativo en ingles de FineWeb-Edu, con un total de 182,8 millones de tokens de entrenamiento, lo que supone aproximadamente 1,77 tokens por parametro, muy por debajo del regimen compute-optimal (unas 20 veces por parametro).

Su relevancia actual es fundamentalmente didactica y metodologica: ofrece una implementacion completa y legible de un transformer sin dependencias de PyTorch o TensorFlow, con pesos en safetensors y una implementacion de referencia en NumPy que permite ejecutarlo sin Lisp. Es util como linea base para trabajos de entrenamiento desde cero o en CPU, y como material de estudio de decisiones de arquitectura poco habituales (sesgos de posicion relativa aprendidos, cabeza de salida con camino de copia ligado a los embeddings).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), pre-RMSNorm |
| Parametros totales | 97.636.225 (85.053.313 sin embedding de tokens y matriz de salida) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32; la implementacion de referencia calcula en FP64) |
| Idiomas soportados | ingles (entrenado solo en ingles; otros idiomas tokenizan correctamente pero apenas vistos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json`, `tokenizer.bpe` y `asemllm.py` |

## Arquitectura y entrenamiento

El bloque sigue un esquema pre-RMSNorm (epsilon 1e-5) hacia autoatencion causal con conexion residual, seguido de otro pre-RMSNorm hacia un MLP 768 → 3.072 → 768 con activacion ReLU y residual. Las capas lineales no tienen sesgos. Las posiciones se modelan con embeddings absolutos aprendidos mas sesgos de atencion relativos aprendidos para distancias de 0 a 7, uno por distancia, cabeza y capa. La cabeza de salida aplica una RMSNorm final y calcula `logits = h·W_head + g·h·E_tokᵀ`, es decir, una matriz de salida no ligada mas un camino de copia ligado a los embeddings de tokens escalado por un unico escalar aprendido `g`. El tokenizador es un BPE a nivel de byte con 8.192 tokens (id 0 = fin de texto, ids 1-256 bytes crudos, 257-8.191 merges), aprendido sobre el corpus del proyecto y capaz de reconstruir exactamente cualquier texto UTF-8.

El entrenamiento uso FineWeb-Edu filtrado con un pipeline propio en Lisp: puntuacion educativa ≥ 4,0, puntuacion de idioma ≥ 0,95 y eliminacion de duplicados exactos y casi duplicados. De 189.886 documentos leidos se conservaron 149.724 (se descartaron 32.422 duplicados exactos, 7.198 casi duplicados y 542 por otros motivos), resultando en 182.797.952 tokens de entrenamiento y 968.651 tokens de validacion reservados. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo base sin alineamiento de seguridad.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 128 tokens.
- Modelado de lenguaje y calculo de perplexity y entropia cruzada sobre texto.
- Tokenizacion BPE a nivel de byte con ida y vuelta exacta para cualquier UTF-8.
- Acceso a logits por token mediante la API de NumPy (`m.logits(ids)`), util para analisis e investigacion.
- Generacion con muestreo configurable (temperatura, top-k, semilla).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta instrucciones ni conversacion multi-turno.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo ingles en la practica.

## Casos de uso

- Estudio de arquitecturas transformer: el codigo en Common Lisp y la implementacion en NumPy permiten leer de principio a fin como se construye, entrena e infiere un transformer sin capas de abstraccion de frameworks.
- Docencia de aprendizaje profundo: sirve para ilustrar retropropagacion, Adam, RMSNorm, atencion causal y BPE con un modelo que cabe en un portatil y se entrena en CPU.
- Linea base para experimentos de entrenamiento desde cero: sus 26,94 de perplexity en validacion ofrecen una referencia reproducible para comparar cambios de arquitectura, tokenizador o datos en modelos de menos de 100M de parametros.
- Investigacion sobre eficiencia en CPU: documenta que rendimiento se obtiene entrenando 97M de parametros en un solo portatil con Accelerate para algebra matricial, util para estudiar alternativas de bajo coste.
- Pruebas de pipelines de tokenizacion: el BPE de 8.192 tokens con reconstruccion exacta de UTF-8 sirve para validar herramientas de preprocesado y analisis de tokens.
- Analisis de sesgos y calidad en corpus educativos: al estar entrenado exclusivamente en FineWeb-Edu filtrado, permite estudiar que topicos, estilos y sesgos introduce ese corpus en un modelo pequeno.
- Evaluacion de tecnicas de decodificacion: la API expone logits y permite experimentar con temperatura, top-k y otras estrategias sobre un modelo rapido de ejecutar en CPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplexity de validacion | FineWeb-Edu filtrado, split de validacion, 269.696 tokens | 26,94 |
| Entropia cruzada de validacion | mismo split | 3,2936 nats por token |
| Precision en test de 90 preguntas con cuatro opciones | no especificado en la model card | 38,89 % (azar: 25 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (97,6M de parametros ≈ 390 MB de pesos, mas activaciones minimas por el contexto de 128 tokens); el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: no requiere GPU; el autor lo entreno y ejecuta en CPU de Apple Silicon. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) lo ejecuta con holgura, pero no aporta ventajas significativas frente a CPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada; tambien en Raspberry Pi y equipos similares por su tamano.
- Opciones de despliegue: unicamente la implementacion de referencia `asemllm.py` con NumPy (mas `huggingface_hub` para la descarga). No carga en transformers, llama.cpp, Ollama, LM Studio ni vLLM debido a que la arquitectura es personalizada.
- Latencia y throughput: no disponibles de forma medida; por el tamano y el contexto de 128 tokens, la generacion en CPU es del orden de decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema | Notas |
|---|---|---|---|---|---|
| AsemLLM-97M | 97,6M | 128 | Apache-2.0 | safetensors + NumPy propio; no compatible con transformers | Entrenado desde cero en Common Lisp sobre CPU; solo ingles; sin ajuste por instrucciones |
| GPT-2 small | 124M | 1.024 | MIT | Compatible con transformers, llama.cpp y ecosistema estandar | Referencia clasica de modelo pequeno; mucho mas contexto y soporte de herramientas |
| Pythia-70M | 70M | 2.048 | Apache-2.0 | Compatible con transformers | Suite de investigacion con checkpoints intermedios y datos de entrenamiento publicos |
| AsemLLM-27M (version anterior) | ~27M | 128 | Apache-2.0 | Mismo formato propio | Version previa del mismo proyecto, incluida en `previous/AsemLLM-27M/` |

La comparacion con GPT-2 small y Pythia-70M es orientativa por tamano; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo pequeno e insuficientemente entrenado: 1,77 tokens por parametro frente a los aproximadamente 20 del regimen compute-optimal, lo que limita la calidad del modelado.
- Texto a menudo incoherente o falso: el propio autor advierte que genera ingles con apariencia fluida pero frecuentemente sin sentido o incorrecto. En un test de 90 preguntas con cuatro opciones acierta el 38,89 %, por encima del azar pero lejos de ser fiable.
- Datos estrechos: solo texto web educativo en ingles filtrado por un clasificador de calidad, por lo que hereda los topicos, el estilo y los sesgos de esa fuente. Otros idiomas se tokenizan pero apenas se vieron durante el entrenamiento.
- Sin ajuste de seguridad ni de instrucciones: puede producir contenido ofensivo o danino presente en los datos web y no sigue instrucciones ni mantiene conversaciones.
- Contexto muy corto: 128 tokens, insuficiente para la mayoria de tareas practicas de generacion condicionada.
- Incompatibilidad de ecosistema: al no cargar en transformers, llama.cpp, Ollama ni LM Studio, requiere usar la implementacion propia en NumPy, lo que limita su integracion en produccion.
- Licencia Apache-2.0: permite uso comercial, pero las limitaciones tecnicas y de calidad hacen desaconsejable cualquier uso en productos orientados al usuario.
- Benchmarks no verificados: los resultados del model-index estan marcados como no verificados y proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asemqaffaf/AsemLLM
- Artefactos y registros de experimentos: https://huggingface.co/asemqaffaf/AsemLLM-runs
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
