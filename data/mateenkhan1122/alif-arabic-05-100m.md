# Mateenkhan1122/alif-arabic-05-100m

## Resumen

MSSE-100M-Arabic-5 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado por Abdul Mateen (publicado en el Hub bajo el usuario Mateenkhan1122). Se trata de un modelo de lenguaje causal de tipo Mixture-of-Experts disperso con 98.550.272 parametros totales, de los cuales unos 61 millones estan activos por token, entrenado desde cero sobre el dataset MSSE-Dataset-Arabic.

El modelo combina atencion con ventana deslizante local (4096 tokens) en la mayoria de capas con atencion global en las capas 3, 7 y 11, y emplea expertos dispersos con un experto compartido y 6 expertos enrutados por capa (top-2 por token). Fue entrenado con secuencias de 2048 tokens y un objetivo de 625 millones de tokens, y se distribuye como modelo base preentrenado, sin ajuste por instrucciones ni alineacion de seguridad.

Su relevancia es fundamentalmente experimental: es un modelo muy pequeno (menos de 0,2 GB en FP16) pensado para investigacion sobre arquitecturas MoE de bajo coste y como punto de partida para fine-tuning en arabe, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE disperso (Multi-scale Sparse Expert), atencion GQA y atencion local/global mixta |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; maximo configurado 8192 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16); requiere codigo propio (`model.py`) |
| Vocabulario | 48.000 tokens (tokenizer MSSE-Tokenizer) |
| Profundidad / dimension | 12 capas, hidden size 512 |
| Cabezas de atencion | 8 query heads, 2 key-value heads (GQA) |
| Embeddings | Input/output atados (24.576.000 parametros) |
| Peso del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con hidden size 512, atencion GQA (8 cabezas de consulta y 2 de clave/valor) y RMSNorm pre-norm. Las capas usan atencion local con ventana deslizante de 4096 tokens, salvo las capas 3, 7 y 11 (indice desde 0), que aplican atencion global. Cada capa contiene un experto compartido que siempre se ejecuta y 6 expertos enrutados de los que se activan los 2 mejores por token; el bloque de experto es SwiGLU con tamano intermedio 512. El router se entrena con una perdida auxiliar de balanceo de carga con coeficiente 0,01. Los embeddings de entrada y salida estan atados, no hay sesgos en las capas lineales y se usan embeddings posicionales rotatorios con theta 500.000.

El desglose de parametros es: 66.060.288 en expertos, 24.576.000 en el embedding atado, 7.864.320 en atencion, 36.864 en routers y 12.800 en normalizacion. El entrenamiento se realizo desde cero (sin modelo base) con AdamW (betas 0,9 y 0,95), tasa de aprendizaje pico de 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay 0,1, gradient clipping 1,0, 131.072 tokens por paso del optimizador y unas 4.769 pasos planificados (objetivo de 625 millones de tokens) en precision mixta (bfloat16 o float16). Los datos se tomaron del dataset MSSE-Dataset-Arabic: el texto de cada registro se concatena (los campos de instruccion y respuesta se unen con saltos de linea), cada documento se tokeniza y termina con `</s>`, y se empaqueta en secuencias de longitud fija. No hay etapa de ajuste por instrucciones ni de alineacion.

## Capacidades

- Generacion de texto autoregresiva en arabe (modelo causal base).
- Modelado de lenguaje y continuacion de texto con prompts en arabe.
- Aprendizaje en contexto limitado a 2048 tokens entrenados.
- No soporta tool calling ni function calling de forma nativa.
- No soporta uso como agente ni razonamiento multi-paso (no hay ajuste por instrucciones).
- No dispone de modo de pensamiento (thinking mode), vision ni audio.
- Capacidades multilingues muy limitadas: solo se entreno en arabe.

## Casos de uso

- Investigacion sobre arquitecturas MoE de bajo coste: permite experimentar con routing top-2, expertos compartidos y balanceo de carga en un modelo de 98,6 millones de parametros que cabe en una GPU de consumo.
- Punto de partida para fine-tuning en arabe: se puede continuar el preentrenamiento o aplicar SFT sobre el modelo base para tareas especificas, dado que la licencia CC-BY-4.0 lo permite con atribucion.
- Pruebas de inferencia con atencion local/global: util para estudiar el efecto de ventanas deslizantes de 4096 tokens frente a capas globales en un presupuesto de memoria minimo.
- Experimentos academicos de tokenizacion en arabe: con un vocabulario de 48.000 tokens y el tokenizer MSSE-Tokenizer, sirve para medir la eficiencia de tokenizacion y la fragmentacion de palabras arabes.
- Prototipado de generacion de texto en entornos con recursos muy reducidos (menos de 0,2 GB de pesos en FP16), por ejemplo en notebooks o GPUs de gama baja.
- Evaluacion comparativa dentro de la familia MSSE: al compartir semilla de inicializacion (1234) y configuracion con las variantes en urdu, facilita estudios controlados de escalado y datos por idioma.
- Docencia sobre modelos de lenguaje: por su tamano y codigo propio, es adecuado para explicar el funcionamiento interno de un MoE con sufijo de codigo `model.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una loss de preentrenamiento aproximada de entre 2 y 3, cifra estimada por el autor, que no mide la calidad de las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 0,2 GB; con el estado de inferencia y el contexto de 2048 tokens, la huella es inferior a 1 GB en GPU.
- GPU recomendadas: cabe holgadamente en cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4090), en placas integradas con suficiente memoria compartida y en A100/H100 sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI; el modelo requiere cargarlo con su propio `model.py` y las dependencias `torch`, `safetensors`, `tokenizers` y `huggingface_hub`. No usa `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables con especificaciones verificables en la misma categoria (MoE en arabe de alrededor de 100 millones de parametros). Las unicas alternativas documentadas son otras variantes de la misma familia MSSE (MSSE-100M-Urdu-1 a MSSE-100M-Urdu-8), con la misma arquitectura y objetivo de 625 millones de tokens, pero en urdu.

## Limitaciones y advertencias

- Es un modelo base pequeno: puede generar texto falso, repetitivo o incoherente.
- No sigue instrucciones; las respuestas a prompts conversacionales pueden ser pobres.
- Puede reproducir sesgos, errores o contenido ofensivo presente en los datos de entrenamiento.
- Entrenado solo en arabe: se esperan resultados debiles fuera de ese idioma.
- La longitud configurada de 8192 tokens no esta respaldada por entrenamiento; el modelo solo vio 2048 tokens durante el preentrenamiento.
- Sin alineacion de seguridad: no debe usarse en decisiones medicas, legales, financieras o de seguridad, ni en escenarios donde un error pueda causar dano.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no exime de las responsabilidades legales sobre el uso.
- No es compatible con `AutoModelForCausalLM`; la integracion requiere el codigo del repositorio.
- No se documentan cuantizaciones, por lo que el despliegue en entornos sin PyTorch no es directo.
- La loss reportada (2-3) es aproximada y no es indicativa de utilidad real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-05-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Variantes en urdu de la familia MSSE: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1 (y MSSE-100M-Urdu-2 a MSSE-100M-Urdu-8)
