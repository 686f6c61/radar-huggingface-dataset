# Dineth2001/reuters-gpt2

## Resumen

Reuters GPT-2 es un modelo de lenguaje autorregresivo de tipo GPT-2 entrenado desde cero (sin cargar pesos preentrenados) por el desarrollador Dineth2001 sobre un corpus de articulos de la agencia Reuters en ingles. Se trata de un experimento de modelado de lenguaje causal a pequena escala: 18,1 millones de parametros, 6 capas, 8 cabezas de atencion y una dimension de embedding de 256, con un vocabulario de 52.000 tokens. El modelo fue inicializado con `GPT2Config` y `GPT2LMHeadModel` de Hugging Face Transformers y entrenado durante 5 epocas en apenas 7 minutos y 40 segundos, lo que lo situa en la categoria de modelos educativos y de prototipado rapido.

El objetivo del modelo no es competir con LLMs de gran escala, sino servir como banco de pruebas para estudiar el entrenamiento de modelos autorregresivos, la tokenizacion de texto periodistico y la generacion de texto en el dominio financiero y de noticias. Su ventana de contexto efectiva es de 256 tokens, derivada del block size usado durante el entrenamiento, y su tokenizer es especifico del corpus Reuters (`ingeniumacademy/gpt2-reuters-tokenizer`).

Es relevante ahora como ejemplo reproducible de un pipeline completo de entrenamiento CLM desde cero: dataset publico, tokenizer propio, hiperparametros documentados y notebook de entrenamiento en Colab. Su licencia MIT permite reutilizacion y modificacion sin restricciones, lo que facilita su uso como base para experimentos academicos o como punto de partida para fine-tuning en dominios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal language modeling) |
| Parametros totales | 18.116.608 (aproximadamente 18,12 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (block size de entrenamiento) |
| Tipos de cuantizacion | no disponible (no se documentan pesos GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica de tipo decoder-only: 6 capas de transformer, 8 cabezas de atencion, dimension de embedding de 256, dropout de 0,1 y un vocabulario de 52.000 tokens definido por el tokenizer especifico del corpus Reuters. Los pesos se inicializaron aleatoriamente, sin reutilizar el checkpoint oficial de GPT-2, y se entrenaron con el objetivo de modelado de lenguaje causal (prediccion del siguiente token). La ventana de contexto esta fijada en 256 tokens por el block size empleado en el preprocesamiento.

El entrenamiento se realizo sobre el dataset `ingeniumacademy/reuters_articles`, compuesto por articulos periodisticos en ingles divididos en 17.262 articulos de entrenamiento, 2.158 de validacion y 2.158 de test. Los titulos y cuerpos de los articulos se concatenaron y se separaron con un token de fin de secuencia. Se usaron 5 epocas, batch size de 16, learning rate de 5e-4, weight decay de 0,01, optimizador AdamW, semilla 23 y regimen FP16. El tiempo total de entrenamiento fue de aproximadamente 459,63 segundos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; tampoco se especifica el numero total de tokens vistos durante el entrenamiento mas alla de los derivados del dataset y las epocas.

## Capacidades

- Generacion de texto autorregresiva en ingles, orientada a estilo periodistico y financiero.
- Prediccion del siguiente token y modelado de lenguaje causal (uso educativo y experimental).
- Generacion condicionada por titulares o fragmentos de noticias (por ejemplo, prompts como "AMEX SAYS SHORT INTEREST").
- Capacidad limitada de imitar el registro y la estructura de articulos de Reuters (titular + cuerpo).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking), vision, audio ni multimodalidad.
- Capacidades multilingues practicamente inexistentes: solo ingles.
- No tiene acceso a informacion en tiempo real ni a conocimiento actualizado.

## Casos de uso

- Experimentacion educativa con modelado de lenguaje causal: sirve para estudiar el ciclo completo de entrenamiento (tokenizacion, block size, perdida, perplexity) en un entorno de recursos minimos y tiempos de entrenamiento de minutos.
- Generacion de texto sintetico de estilo periodistico para pruebas de pipelines: util para generar datos de relleno en entornos de desarrollo de sistemas de NLP que necesiten texto con formato de noticia sin usar datos reales.
- Fine-tuning en dominios especificos de noticias: al ser un modelo pequeno y con licencia MIT, se puede reentrenar rapidamente sobre subconjuntos tematicos (finanzas, energia, tecnologia) para estudiar el efecto del dominio en la perplejidad.
- Comparacion de configuraciones de entrenamiento: su notebook publico y sus hiperparametros documentados permiten reproducir y comparar variaciones (capas, cabezas, learning rate) en estudios de ablation.
- Prototipado de tokenizers para texto financiero: el tokenizer asociado (`gpt2-reuters-tokenizer`) puede evaluarse de forma independiente en tareas de segmentacion de vocabulario especializado.
- Demostraciones docentes de generacion de texto y de sus limitaciones: sirve para ilustrar en clase como un modelo pequeno produce repeticiones, incoherencias y cifras financieras inventadas, y por que la verificacion humana es imprescindible.
- Base para experimentos de decodificacion (temperature, top-k, top-p): su bajo coste computacional permite barrer hiperparametros de muestreo rapidamente.

## Benchmarks y rendimiento

La model card reporta metricas de entrenamiento y evaluacion sobre el corpus Reuters, pero la tabla de resultados aparece truncada en la informacion disponible (solo se muestra "Final training loss | 3"). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Perdida final de entrenamiento | no disponible (dato truncado en la model card) |
| Perdida de validacion | no disponible |
| Perdida de test | no disponible |
| Perplexity | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (18,1 M de parametros, aproximadamente 36 MB de pesos) y menos de 100 MB en FP32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una GTX 1650, RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU con latencia aceptable.
- Opciones de despliegue: transformers (biblioteca nativa), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y conversion a GGUF para llama.cpp u Ollama si se genera el archivo correspondiente (no publicado).
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por token en GPU y throughput muy alto en batch, aunque no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reuters GPT-2 (Dineth2001) | 18,1 M | 256 tokens | Desde cero, corpus Reuters | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | Preentrenado en WebText | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1.024 tokens | Destilado de GPT-2 | MIT | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1.024 tokens | Preentrenado en WebText | MIT | Hugging Face |

Frente a GPT-2 small, el modelo de Reuters tiene aproximadamente 7 veces menos parametros y una ventana de contexto 4 veces menor, pero esta especializado en el dominio periodistico y financiero y fue entrenado con un tokenizer adaptado al corpus. DistilGPT-2 ofrece un equilibrio entre tamano y calidad general, mientras que Reuters GPT-2 prioriza la reproducibilidad y el bajo coste de entrenamiento sobre el rendimiento absoluto.

## Limitaciones y advertencias

- Entrenado sobre un dataset relativamente pequeno (17.262 articulos), lo que limita la cobertura linguistica y el conocimiento del mundo.
- Genera con frecuencia errores gramaticales, repeticiones y afirmaciones incoherentes.
- Puede inventar cifras financieras o informacion misleading; no debe usarse como fuente de datos verificados.
- No tiene acceso a noticias actuales ni a informacion en tiempo real.
- Una perplexity baja no garantiza coherencia ni correccion factual del texto generado.
- Fuera de alcance: aplicaciones en produccion, toma de decisiones financieras y generacion de informes factuales.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto muy corta (256 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Licencia MIT: permite uso comercial, pero el autor recomienda revisar el texto generado y verificar cualquier dato financiero de forma independiente.
- No se han publicado pesos cuantizados ni conversiones a GGUF, por lo que el despliegue en llama.cpp u Ollama requeriria conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dineth2001/reuters-gpt2
- Notebook de entrenamiento: https://colab.research.google.com/drive/1LNzR0giRNQ--AMB5WyzoAklEzay-baQr?usp=sharing
- Dataset Reuters Articles: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizer GPT-2 Reuters: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
