# Mateenkhan1122/alif-code-01-100m

## Resumen

alif-code-01-100m (denominado MSSE-100M-Code-1 en su model card) es un modelo de generacion de texto especializado en codigo, de tipo causal language model con arquitectura Mixture-of-Experts dispersa. Lo desarrolla Abdul Mateen (usuario Mateenkhan1122) dentro de la familia MSSE (Multi-scale Sparse Expert) y se distribuye en Hugging Face bajo licencia CC-BY-4.0. Cuenta con 98.550.272 parametros totales, de los cuales unos 61 millones se activan por token, un vocabulario de 48.000 tokens y una longitud de entrenamiento de 2048 tokens.

Es un modelo base preentrenado desde cero, sin etapa de instruction tuning ni de alineamiento de seguridad, con un objetivo de entrenamiento de 500 millones de tokens sobre el dataset MSSE-Dataset-Code. Su relevancia es principalmente academica y experimental: sirve como banco de pruebas para investigacion sobre MoE pequenos con atencion multi-escala (combinacion de capas de atencion local con ventana deslizante y capas de atencion global) y como punto de partida para fine-tuning en tareas de generacion de codigo.

El modelo no es directamente comparable en calidad a modelos de codigo de produccion: su perdida reportada es aproximadamente 2 (cifra aproximada del autor) y no publica resultados de benchmarks. Su utilidad practica se limita a experimentacion, educacion y pipelines de investigacion con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa y atencion multi-escala (sliding window local + global) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenado con 2048 tokens; maximo configurado 8192 (sin entrenar mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16); requiere codigo propio (model.py), no carga con AutoModelForCausalLM |

Detalles adicionales de la arquitectura:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (tied) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con tamano oculto de 512. La atencion usa GQA (grouped-query attention) con 8 cabezas de consulta y 2 cabezas de clave-valor. La atencion es multi-escala: las capas locales usan una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (indexadas desde 0) son de atencion global. Dado que el entrenamiento se hizo con secuencias de 2048 tokens, la ventana deslizante nunca se supero durante el entrenamiento. Cada capa incluye un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se seleccionan los 2 mejores por token, con bloque experto SwiGLU de tamano intermedio 512. El enrutador se entrena con una perdida auxiliar de balanceo de carga con coeficiente 0.01. Otros detalles: RMSNorm (pre-norm), embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos (tied) y capas lineales sin sesgo.

El entrenamiento se realizo desde cero con AdamW (betas 0.9 y 0.95), tasa de aprendizaje maxima de 6e-4, 200 pasos de warmup seguidos de decaimiento coseno hasta el 10% del pico, weight decay 0.1, gradient clipping 1.0 y 131.072 tokens por paso de optimizador, con un plan de unos 3.815 pasos (objetivo de 500 millones de tokens) en precision mixta (bfloat16 o float16). La semilla de inicializacion es 1234, compartida en toda la familia. El procesamiento de datos toma el texto de cada registro y une campos como instruction y answer con saltos de linea; cada documento se tokeniza, termina con el token `</s>` y se empaqueta en secuencias de longitud fija. El tokenizador es MSSE-Tokenizer. No hubo RLHF, DPO ni instruction tuning.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada a contenido de codigo.
- Generacion y continuation de codigo a partir de prompts o prefijos (por ejemplo, iniciar una funcion y dejar que el modelo continue).
- Capacidad de modelado de lenguaje general limitada por su tamano (98,6 millones de parametros) y por un entrenamiento de 500 millones de tokens.
- No soporta tool calling ni function calling de forma nativa: es un modelo base sin formatos de chat ni plantillas de herramientas.
- No capacidades de agente ni razonamiento multi-paso entrenado.
- No capacidades de vision ni audio.
- No hay modo de pensamiento (thinking) ni etiquetas think documentadas.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre arquitecturas MoE pequenas: util para experimentar con enrutadores, balanceo de carga, numero de expertos y atencion multi-escala a escala reducida (menos de 100 millones de parametros) con coste de entrenamiento bajo.
- Educacion y formacion: permite a estudiantes inspeccionar, modificar y reentrenar un MoE causal completo implementado en codigo propio (model.py), con todos los hiperparametros documentados.
- Punto de partida para fine-tuning en tareas de codigo: al ser base, se puede ajustar con datos especificos de un dominio de programacion concreto antes de evaluar su utilidad en produccion.
- Experimentacion con cuantizacion y despliegue en entornos limitados: los 98,6 millones de parametros en FP16 ocupan aproximadamente 0,2 GB, lo que permite prototipado local en CPU o GPU modesta.
- Generacion de completado de codigo en entornos de investigacion: con prompts de prefijo (como "def fibonacci(n):") se pueden estudiar patrones de generacion y comparar contra otros modelos pequenos.
- Estudio de longitud de contexto: la configuracion de ventana deslizante de 4096 con capas globales y contexto configurado a 8192 permite investigar extrapolacion de contexto, aunque el modelo no fue entrenado por encima de 2048 tokens.
- Base para evaluacion comparativa de familias: al compartir semilla y receta con la familia MSSE (variantes Urdu), sirve para estudios controlados sobre el efecto del dominio de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta una perdida aproximada de 2, sin detallar metodologia. No hay datos de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 0,2 GB; el pico de memoria depende del contexto (hasta 2048 tokens) y de las activaciones, pero cabe holgadamente en cualquier GPU con mas de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o incluso CPU; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en todas, y en modo CPU.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el autor indica que AutoModelForCausalLM no carga el modelo y que es necesario usar su codigo propio (model.py) con torch, safetensors, tokenizers y huggingface_hub. Para usar frameworks estandar seria necesario escribir adaptaciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay resultados de benchmarks que permitan una comparativa cuantitativa rigurosa. Comparativa estructural con modelos conocidos de tamano similar (datos publicos estandar; contextos y licencias segun sus model cards):

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento en benchmarks |
|---|---|---|---|---|---|
| MSSE-100M-Code-1 (este modelo) | 98.550.272 totales, ~61M activos | Entrenado 2048; configurado 8192 | MoE dispersa, atencion multi-escala | CC-BY-4.0 | No disponible |
| SmolLM2-135M | 135 millones | 2048 | Transformer denso | Apache-2.0 | No comparable (este modelo no publica metricas) |
| Qwen2.5-Coder-0.5B | 0,49 mil millones | 32.768 | Transformer denso | Apache-2.0 | No comparable (este modelo no publica metricas) |

La comparativa se incluye solo a nivel arquitectonico y de disponibilidad; cualquier afirmacion sobre calidad relativa requiriria evaluar el modelo en los mismos benchmarks.

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente.
- Puede no seguir instrucciones, al no tener instruction tuning ni alineamiento.
- Riesgo de alucinacion: amplio, derivado de un entrenamiento de solo 500 millones de tokens y de su tamano.
- Sesgos: puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Solo ingles y solo categoria Code: se esperan resultados debiles fuera del dominio.
- Contexto: entrenado con 2048 tokens; el maximo configurado de 8192 no tiene garantia de funcionamiento fuera de distribucion.
- Licencia CC-BY-4.0: permite uso comercial y modificaciones con atribucion; no impone restricciones adicionales, pero el autor publica recomendaciones de uso responsable (no usar para malware, fraude, acoso, desinformacion, etc.) que no anaden condiciones a la licencia.
- Integracion: no es compatible con AutoModelForCausalLM ni con los pipelines estandar de transformers; requiere el codigo del autor.
- No apto para decisiones medicas, legales, financieras o de seguridad.
- Repositorio con pocas senales de adopcion (147 descargas, 0 likes) y fecha de creacion muy reciente; ecosistema y soporte limitados.
- Debe informarse a los usuarios cuando esten leyendo texto generado por maquina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-code-01-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Code: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Code
- Familia MSSE (ejemplo, variante Urdu): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
