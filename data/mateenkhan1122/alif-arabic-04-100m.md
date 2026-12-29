# Mateenkhan1122/alif-arabic-04-100m

## Resumen

MSSE-100M-Arabic-4 es un modelo de generacion de texto en arabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (usuario Mateenkhan1122) y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un modelo base de tipo causal con arquitectura Mixture-of-Experts dispersa, con 12 capas, dimension oculta de 512 y un total de 98.550.272 parametros, de los cuales aproximadamente 61 millones se activan por token. El vocabulario es de 48.000 entradas y usa un tokenizador propio denominado MSSE-Tokenizer.

El modelo esta entrenado unicamente en arabe, con una longitud de secuencia de entrenamiento de 2048 tokens, aunque su configuracion maxima permite 8192. No dispone de fases de instruccion, RLHF ni alineacion de seguridad, por lo que se trata estrictamente de un modelo base. Su relevancia actual reside en el interes por arquitecturas MoE de escala reducida (menos de 100 millones de parametros) entrenadas desde cero para idiomas de bajos recursos, un nicho donde la mayoria de los modelos publicados proceden de familias grandes y multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts dispersa (12 capas, hidden size 512) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | Entrenado a 2048; maximo configurado 8192 (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (FP16) |

Detalle adicional de parametros por componente:

| Componente | Parametros |
|---|---|
| Expertos (todas las capas) | 66.060.288 |
| Embedding de tokens (compartido con la salida) | 24.576.000 |
| Atencion | 7.864.320 |
| Routers | 36.864 |
| Normalizacion | 12.800 |
| Total | 98.550.272 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de 12 capas y ancho 512 con atencion de consulta agrupada: 8 cabezas de consulta y 2 cabezas clave-valor. El componente multiescala combina capas locales con ventana deslizante de 4096 tokens y capas globales en las capas 3, 7 y 11 (numeracion desde 0). Cada capa incorpora un experto compartido que siempre se ejecuta y 6 expertos enrutados de los cuales se seleccionan los 2 mejores por token; el bloque de experto es SwiGLU con tamano intermedio 512. Se aplica una perdida auxiliar de balanceo de carga en el router con coeficiente 0,01. El resto de detalles incluyen RMSNorm en pre-norm, embeddings posicionales rotatorios (theta 500.000), pesos de entrada y salida compartidos y ausencia de terminos de sesgo en las capas lineales.

El entrenamiento se realizo con AdamW (betas 0.9 y 0.95), learning rate pico de 6e-4, warmup de 200 pasos y decaimiento coseno hasta el 10 % del pico, weight decay 0.1, gradiente clipping 1.0, 131.072 tokens por paso de optimizador y alrededor de 4.769 pasos planificados, con objetivo de 625 millones de tokens en precision mixta (bfloat16 o float16). La semilla de inicializacion es 1234, compartida en toda la familia. Los datos provienen del conjunto MSSE-Dataset-Arabic; cada documento se tokeniza, se termina con el token `</s>` y se empaqueta en secuencias de longitud fija.

## Capacidades

- Generacion de texto autoregresiva en arabe como modelo base de completado.
- Razonamiento y generacion libre condicionada por el prefijo, sin modo instruccion explicito.
- Codigo y matematicas: no se documentan capacidades especificas ni evaluaciones en informacion disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al arabe; resultados esperados debiles en otros idiomas.
- Capacidades especiales: no se documenta vision, audio ni modo thinking.

## Casos de uso

- Experimentacion en investigacion sobre arquitecturas MoE pequenas: util como banco de pruebas reproducible (arquitectura, inicializacion y receta de entrenamiento documentadas) para estudiar como el muestreo top-2 de expertos y el balanceo de carga afectan a modelos de menos de 100 millones de parametros.
- Punto de partida para fine-tuning en arabe: al ser un modelo base con licencia CC-BY-4.0 y pesos FP16 en safetensors, puede adaptarse a tareas concretas (clasificacion de texto, continuacion de dominio) partiendo de una representacion preentrenada en arabe.
- Generacion de texto auxiliar en entornos docentes: permite ilustrar en clase el funcionamiento de un LM causal y de un MoE con su router, ejecutando inferencia en local.
- Prototipado de sistemas de completado de texto en arabe de baja latencia: por su tamano reducido (98,5 millones de parametros totales, unos 61 millones activos), puede ejecutarse en CPU o en GPUs pequenas para pruebas rapidas de ideacion.
- Investigacion sobre tokenizadores arabes: el modelo usa el tokenizador propio MSSE-Tokenizer (vocabulario de 48.000), lo que facilita estudiar el efecto del vocabulario en la tokenizacion de textos arabes.
- Filtrado o scoring de texto en arabe mediante perplejidad: las log-probabilidades del modelo pueden usarse para puntuar candidatos y detectar frases atipicas en pipelines de datos.
- Base para comparar familias de modelos (MSSE-100M-Urdu y variantes Arabic): permite estudiar el comportamiento de la misma arquitectura en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una perdida aproximada de entre 2 y 3, sin desglose de evaluaciones estandar (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos mas los estados de activacion; el repositorio ocupa 0,2 GB.
- VRAM estimada en cuantizacion de 8 bits o 4 bits: no disponible (no se documentan pesos cuantizados).
- GPU recomendadas: no se documenta una recomendacion por modelo; el tamano permite ejecucion en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, dado el tamano reducido (menos de 100 millones de parametros); la practica puede ser viable incluso en CPU.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El modelo requiere el codigo propio (`model.py`) y no carga con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables evaluados en la misma informacion. La propia familia MSSE incluye variantes en urdu (MSSE-100M-Urdu-1 a MSSE-100M-Urdu-8), segun la model card.

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| MSSE-100M-Arabic-4 | 98.550.272 | 2048 entrenado / 8192 maximo configurado | Arabe | CC-BY-4.0 | Sin benchmarks publicados | Hugging Face |
| MSSE-100M-Urdu-1 a 8 | No disponible | No disponible | Urdu | No disponible | No disponible | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base pequeno: puede producir texto falso, repetitivo o incoherente; la perdida reportada (2 a 3) no garantiza utilidad ni precision.
- No sigue instrucciones: al no estar ajustado con datos de instruccion ni RLHF, su comportamiento como asistente no esta alineado.
- Riesgo de alucinacion y de perpetuar sesgos, errores u contenido ofensivo del corpus de entrenamiento (MSSE-Dataset-Arabic).
- Entrenado solo en arabe: se esperan resultados debiles fuera de ese idioma.
- Contexto de entrenamiento de 2048 tokens aunque la configuracion permita 8192: no hay garantia de calidad mas alla de 2048.
- Fuera de alcance segun el autor: decisiones medicas, legales, financieras o de seguridad.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, sin condiciones adicionales; las peticiones de uso responsable del autor no anaden clausulas a la licencia.
- Carga no estandar: requiere el codigo `model.py` del repositorio y no funciona con cargadores genericos tipo `AutoModelForCausalLM`.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Mateenkhan1122/alif-arabic-04-100m
- Tokenizador MSSE: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Familia de modelos MSSE en urdu (ejemplo): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- Paper, blog o demo adicionales: no disponible
