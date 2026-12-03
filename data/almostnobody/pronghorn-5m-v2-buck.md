# AlmostNobody/Pronghorn-5M-v2-Buck

## Resumen

Pronghorn-5M-v2-Buck es un modelo de lenguaje autoregresivo de 5,49 millones de parametros entrenado desde cero por el autor independiente AlmostNobody. Se trata de un experimento de investigacion educativa que explora como se comporta un Transformer decoder-only de escala muy reducida cuando se entrena con un volumen de datos sustancialmente mayor que el de su predecesor, Pronghorn-5M-v2-Fawn. El modelo emplea una arquitectura Transformer con normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE) y activacion SwiGLU, con una ventana de contexto de 256 tokens.

El modelo se entrena sobre Taleweave-1B-4K, un corpus de aproximadamente 929,5 millones de tokens compuesto al 50/50 por TinyStories y Children Stories Collection, lo que lo orienta a la generacion de narrativa infantil sencilla. Incluye su propio tokenizador Byte-Level BPE de 4.000 tokens, tambien entrenado desde cero.

Su relevancia es fundamentalmente didactica y de investigacion: demuestra el pipeline completo de preentrenamiento (tokenizador, arquitectura, datos y entrenamiento) en hardware modesto (2 x NVIDIA Tesla T4) y sirve como banco de pruebas para estudiar el comportamiento de modelos diminutos. No esta pensado para uso en produccion ni para tareas generales de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-normalizado |
| Parametros totales | 5.489.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dictionary; no se distribuyen GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre cuentos infantiles en ingles, segun las fuentes de datos) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dictionary (no safetensors, no GGUF) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Dimension del modelo | 192 |
| Capas Transformer | 8 |
| Cabezas de atencion | 6 |
| Dimension por cabeza | 32 |
| Dimension feed-forward (SwiGLU) | 768 |
| Tamano de vocabulario | 4.000 |
| Normalizacion | RMSNorm |
| Codificacion posicional | RoPE |
| Activacion | SwiGLU |
| Embeddings | Atados (token embedding y LM head comparten pesos) |
| Tokenizador | Byte-Level BPE propio de 4K |
| Objetivo de entrenamiento | Prediccion causal del siguiente token |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only pre-normalizado con 8 capas, dimension de 192, 6 cabezas de atencion de dimension 32 y una red feed-forward SwiGLU con dimension oculta de 768. Aplica RMSNorm antes de las subcapas de atencion y feed-forward, RoPE a las representaciones de query y key, atencion causal multi-cabeza con la implementacion de scaled dot-product attention de PyTorch, conexiones residuales en ambas subcapas y atado de pesos entre la matriz de embeddings y la proyeccion de salida. El tokenizador es un Byte-Level BPE propio de 4.000 tokens con tokens especiales `<|endoftext|>` (id 0), `<|pad|>` (id 1) y `<|unk|>` (id 2).

El entrenamiento se realizo desde inicializacion aleatoria sobre Taleweave-1B-4K, un corpus de 929.495.205 tokens de entrenamiento y 5.000.000 de tokens de validacion (13.742 cuentos), construido mezclando al 50/50 TinyStories y Children Stories Collection mediante muestreo intercalado, con aproximadamente 2,92 millones de cuentos limpios. El pipeline de preparacion incluyo limpieza de caracteres de control, colapso de saltos de linea triples, filtrado de cuentos de menos de 40 caracteres y exclusion de los 80.000 cuentos usados para ajustar el tokenizador. La configuracion de entrenamiento fue: una sola pasada, batch global de 64 secuencias (32 por GPU), contexto de 256, 16.384 tokens por paso de optimizador, AdamW con betas (0,9, 0,95) y 2 x NVIDIA Tesla T4. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva de cuentos infantiles sencillos en el dominio de TinyStories y Children Stories Collection.
- Continuacion de narrativa breve con coherencia local dentro de una ventana de 256 tokens.
- Tokenizacion propia Byte-Level BPE entrenada especificamente para el corpus.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues no disponibles; el entrenamiento se limita a fuentes de cuentos en ingles.
- No dispone de modo de razonamiento extendido, vision ni audio.
- Capacidad de razonamiento general, codigo y matematicas: no disponible (fuera del alcance del modelo).

## Casos de uso

- Investigacion educativa sobre preentrenamiento a escala minima: sirve para estudiar el efecto del volumen de datos sobre un Transformer de 5M de parametros comparandolo con su predecesor Fawn, manteniendo arquitectura y optimizacion constantes.
- Generacion de cuentos infantiles de prueba: el modelo produce narrativa breve y simple adecuada para prototipos de aplicaciones de cuentos, dado su entrenamiento exclusivo en ese dominio.
- Banco de pruebas de pipelines de entrenamiento: util para validar infraestructura de tokenizacion, carga de datos y entrenamiento distribuido en GPUs modestas (T4) antes de escalar.
- Experimentos academicos de scaling laws: al compartir arquitectura con Fawn, permite aislar la variable de exposicion de tokens en estudios comparativos.
- Ensenanza de arquitecturas Transformer: el modelo, su tokenizador y su codigo de entrenamiento documentado sirven como ejemplo didactico completo de un LLM desde cero.
- Pruebas de inferencia en CPU y hardware limitado: con 5,49M de parametros, puede ejecutarse en entornos sin GPU para demostraciones y validacion de pipelines.
- Generacion de datos sinteticos de dominio restringido: util para crear ejemplos de texto sencillo en experimentos controlados, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (5,49M de parametros ocupan aproximadamente 22 MB en FP32, 11 MB en FP16), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1050 o superior; el entrenamiento original se realizo en 2 x NVIDIA Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: PyTorch nativo (pesos en state dictionary); no se distribuyen formatos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI. Seria necesario convertir los pesos manualmente para usarlos con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pronghorn-5M-v2-Buck | 5,49M | 256 | MIT | Hugging Face (PyTorch) |
| Pronghorn-5M-v2-Fawn | no disponible (misma familia, menor exposicion de datos) | no disponible | MIT (presumible, misma familia) | Hugging Face |
| TinyStories (modelos de referencia) | 1M-33M (segun variante) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad linguistica muy limitada: con 5,49M de parametros y contexto de 256 tokens, no puede mantener coherencia mas alla de pasajes muy breves.
- Dominio restringido: entrenado exclusivamente con cuentos infantiles; su rendimiento fuera de ese dominio sera deficiente.
- Riesgo de alucinacion y de generar texto incoherente o repetitivo, especialmente en secuencias largas.
- Ventana de contexto muy corta (256 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Idiomas: no hay confirmacion oficial de los idiomas soportados; las fuentes de datos son en ingles.
- No apto para produccion: carece de alineamiento (RLHF/DPO), filtros de seguridad ni soporte de tool calling.
- Sesgos: no documentados; al derivar de cuentos infantiles podria reflejar sesgos de esas colecciones, sin mitigacion conocida.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de calidad ni de idoneidad para aplicaciones reales.
- Formato de pesos en PyTorch state dictionary: requiere codigo propio para cargar el modelo; no hay integracion directa con frameworks de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/Pronghorn-5M-v2-Buck
- Dataset Taleweave-1B-4K: https://huggingface.co/datasets/AlmostNobody/taleweave-1b-4k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Children Stories Collection: https://huggingface.co/datasets/ajibawa-2023/Children-Stories-Collection
