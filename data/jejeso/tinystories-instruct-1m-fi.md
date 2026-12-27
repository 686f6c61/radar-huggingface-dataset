# jejeso/TinyStories-Instruct-1M-FI

## Resumen

TinyStories-Instruct-1M-FI es un modelo de generacion de texto experimental en finlandes desarrollado por el usuario jejeso. Consiste en un ajuste mediante LoRA del modelo base roneneldan/TinyStories-Instruct-1M, un GPT-Neo de 8 capas y 1 millon de parametros originalmente entrenado en ingles con historias sinteticas de vocabulario muy reducido. El autorentrenamiento se realizo integramente con NumPy, sin PyTorch, sobre un conjunto de datos propio 100 % sintetico generado con scripts de Python.

El modelo ocupa un espacio deliberadamente marginal: es una prueba de concepto tecnica para demostrar que es posible aplicar LoRA y exportar pesos de un transformer en NumPy puro sobre una CPU de telefono movil. Los pesos finales se publican en formato safetensors con la arquitectura GPTNeoForCausalLM y un vocabulario de 50 257 tokens, con lm_head atado a la matriz de embeddings. No esta pensado para produccion ni para tareas reales de lenguaje.

Su relevancia es documental y didactica mas que practica: ilustra el flujo completo de un ajuste LoRA desde un entorno minimo y sirve como referencia para entender los limites de los modelos de menos de 10 millones de parametros en idiomas distintos del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (GPTNeoForCausalLM), 8 capas, causal LM |
| Parametros totales | 1 millon (dato declarado en la model card; el recuento de parametros de HF figura sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana de entrenamiento; no se han entrenado secuencias superiores) |
| Tipos de cuantizacion | no disponible; pesos exportados en float32 |
| Idiomas soportados | finlandes (fi); base original en ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32); LoRA adapters en repositorio separado |
| Vocabulario | 50 257 tokens, lm_head atado a embeddings |
| Configuracion LoRA | r=16, alpha=32, modulos q/k/v/out_proj y c_fc/c_proj |
| Parametros entrenables | 147 456 |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Framework de exportacion | NumPy puro (sin PyTorch) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un GPT-Neo causal de 8 capas con 1 millon de parametros y un vocabulario de 50 257 tokens. El ajuste fino se realizo con LoRA de rango 16 y alpha 32 sobre los modulos de atencion (q_proj, k_proj, v_proj, out_proj) y las capas feed-forward (c_fc, c_proj), lo que supone 147 456 parametros entrenables. El proceso de entrenamiento y la exportacion de pesos se implementaron integramente en NumPy, sin usar PyTorch. Los pesos LoRA se fusionaron en el modelo y se exportaron como un safetensors float32 en formato nativo de Hugging Face.

El dataset de entrenamiento, jejeso/suomi-synth-instruct-250k, es 100 % sintetico y fue generado con scripts de Python, sin texto humano ni copia de corpus existentes. Se selecciono una submuestra estratificada de 24 500 ejemplos repartidos en 13 categorias (instruction, math, translation, text, code, smalltalk, conversation, howto, knowledge, roleplay, safety, lists y writing). Se excluyo el prompt de sistema para que las secuencias cupieran en la ventana de 256 tokens. El formato conversacional es "Käyttäjä: <mensaje>\nAvustaja: <respuesta><|endoftext|>", y la perdida se calculo unicamente sobre los tokens del asistente. Se realizo una epoca con 3063 pasos, lr=0.002, weight decay 0.01, acumulacion de 8, max_len 256 y semilla 42. El entrenamiento completo duro 103.3 minutos en la CPU de un telefono y proceso 573 322 tokens objetivo.

## Capacidades

- Generacion de texto autoregresiva en finlandes sobre prompts muy cortos (maximo 256 tokens).
- Formato conversacional con plantilla de chat incluida en tokenizer_config.json (aplicable via apply_chat_template).
- Cobertura nominal de tareas instructivas: matematicas, traduccion, generacion de codigo, listas, conocimiento, roleplay, smalltalk y escritura, segun las 13 categorias sinteticas del dataset.
- No dispone de tool calling, function calling ni modo de razonamiento extendido.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No soporta agentes ni razonamiento multi-paso real; la salida es de 40 tokens tipicamente incoherente.

## Casos de uso

- Docencia y estudio de LoRA: el repositorio incluye scripts en NumPy puro y logs de entrenamiento (training_summary.json, train_log.jsonl, eval_best.json, eval_test.json) que sirven como ejemplo reproducible de un ajuste LoRA minimo sin PyTorch en clase o talleres.
- Investigacion de la brecha multilingue en modelos pequenos: permite comparar el comportamiento de un modelo de 1M de parametros entrenado con datos sinteticos frente a sus equivalentes en ingles, ilustrando por que el ajuste superficial no compensa la falta de capacidad.
- Experimentos de tokenizacion sobre finlandes: el vocabulario GPT-Neo de 50 257 tokens se puede analizar con el modelo para estudiar la fragmentacion del finlandes (agglutinante) frente al ingles.
- Pruebas de pipelines de exportacion: el flujo NumPy -> safetensors -> transformers es un caso de uso tecnico para validar herramientas de conversion de pesos entre entornos.
- Generacion de texto sintetico de baja calidad como dato negativo de control: util para construir conjuntos donde se necesita contraste entre generacion coherente e incoherente.
- Estudio de convergencia con datos 100 % sinteticos: la curva de perdida (11.55 -> 3.78) sobre el dataset propio permite analizar como se comporta un modelo minusculo con datos generados por reglas.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, resolucion de matematicas reales ni traduccion, como confirman los propios ejemplos del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos reportados son de perdida durante el ajuste:

| Metrica | Valor |
|---|---|
| Perdida de validacion (134 ejemplos, asistente) | 11.5522 -> 3.7831 |
| Perdida en test (130 ejemplos, 4204 tokens objetivo) | 3.8231 |
| Mejor paso | 3063 (ultimo) |
| Tokens objetivo vistos | 573 322 |

El autor publica cuatro generaciones de ejemplo en modo greedy con 40 tokens, todas incoherentes (por ejemplo, a la pregunta "Paljonko on 17 + 25?" responde "Cups + 5 = 5BL."; a "Mikä on Suomen pääkaupunki?" responde "Ay againa on lu."). No existen comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB con los pesos en float32 (1 millon de parametros, ~4 MB de pesos + overhead del tokenizador y del vocabulario de 50 257 tokens).
- GPU recomendadas: ninguna en particular; ejecuta en cualquier GPU consumer (RTX 3090, RTX 4090, GTX 1660) y esta sobredimensionado para cualquier hardware actual.
- Cabe en CPU y en ordenadores de placa reducida; el autor lo entrena en la CPU de un telefono.
- Opciones de despliegue: transformers (AutoModelForCausalLM) con accelerate, y potentialmente llama.cpp u Ollama mediante conversion, aunque no hay convertidores publicados para GPT-Neo en el repositorio. El tokenizer es estandar de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera generacion a decenas o cientos de tokens por segundo en CPU, pero no hay mediciones oficiales.
- La model card no publica comandos de despliegue en vLLM ni TGI; el codigo de ejemplo usa solo transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| TinyStories-Instruct-1M-FI | 1M | 256 tokens | finlandes (con base en ingles) | no disponible | Modelo base del ajuste, GPT-Neo |
| roneneldan/TinyStories-Instruct-1M | 1M | 256 tokens (entrenamiento) | ingles | no disponible en la informacion proporcionada | Modelo base original, entrenado en historias sinteticas infantiles en ingles |
| jejeso/TinyStories-Instruct-1M-FI-LoRA | 147 456 entrenables | 256 tokens | finlandes | no disponible | Adaptador LoRA separado, no fusionado |

Los alternativas comparables son, en la practica, el propio modelo base (TinyStories en ingles) y el adaptador LoRA del mismo autor. No hay modelos finlandeses de 1 millon de parametros con los que establecer una comparativa de rendimiento significativa en la informacion disponible.

## Limitaciones y advertencias

- El modelo base es minusculo (1M de parametros) y fue preentrenado exclusivamente en ingles. La calidad del finlandes es muy baja.
- Las salidas son habitualmente repetitivas, agramaticales y factualmente incorrectas. Los ejemplos del autor muestran respuestas sin sentido incluso a preguntas triviales (suma de dos enteros, capital de Finlandia).
- El dataset de entrenamiento es 100 % sintetico, generado por reglas de Python. El modelo no ha visto finlandes humano real.
- El contexto esta limitado a 256 tokens; no se han entrenado secuencias mas largas. El prompt de sistema queda excluido para no superar este limite.
- No se ha realizado evaluacion de seguridad; el autor lo desaconseja explicitamente para toma de decisiones.
- La licencia no esta especificada en la model card ni en los metadatos de Hugging Face. Cualquier uso comercial o redistribucion queda por tanto en zona gris y requiere contactar con el autor.
- La cifra de 1 millon de parametros procede de la model card; el recuento de parametros de Hugging Face figura sin verificar. El tamano del repositorio se reporta como 0.0 GB.
- No dispone de cuantizaciones publicadas ni convertidores a GGUF/Ollama.
- El sesgo derivado del dataset sintetico no esta estudiado; las categorias estan desbalanceadas (instruction con 7000 y math con 6500 frente a writing con 400).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-1M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Adaptador LoRA separado: https://huggingface.co/jejeso/TinyStories-Instruct-1M-FI-LoRA
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
