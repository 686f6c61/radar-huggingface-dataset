# narla7/nemo-27m

## Resumen

nemo-27m es un modelo de lenguaje de 27,58 millones de parametros con arquitectura GPT-2 entrenado desde cero por el usuario narla7 sobre el dataset TinyStories. Su proposito es generar cuentos infantiles cortos en ingles, no actuar como asistente conversacional ni como modelo de proposito general.

El modelo emplea una arquitectura transformer decoder-only clasica (8 capas, d_model 512, 8 cabezas de atencion, tamano de bloque 512) con tokenizador BPE a nivel de byte de 4096 tokens y embeddings de entrada/salida compartidos. Se entreno con 700 millones de tokens de TinyStories en dos ejecuciones de 350 millones cada una, alcanzando una perdida de validacion de 1,1525.

Su relevancia es principalmente educativa y de investigacion: sirve como ejemplo reproducible de entrenamiento de un modelo pequeno desde cero, con licencia MIT y pesos en fp32, adecuado para experimentar con tecnicas de generacion en modelos de baja capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | 27.579.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (block size) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en fp32; al ser safetensors puede convertirse a otras precisiones con herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32, layout GPT-2 de Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 estandar: 8 capas transformer con 8 cabezas de atencion, dimension de modelo 512, activacion GELU exacta, LayerNorm con epsilon 1e-5 y embeddings de entrada y salida compartidos (tied embeddings). El tokenizador es un BPE a nivel de byte con vocabulario de 4096 tokens y token `<eos>` en el id 0.

El entrenamiento se realizo exclusivamente sobre TinyStories, un corpus de cuentos infantiles cortos en ingles, con un total de 700 millones de tokens divididos en dos ejecuciones de 350 millones. La perdida de validacion paso de 1,2121 tras los primeros 350 millones de tokens a 1,1525 al finalizar el entrenamiento completo. No se menciona en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles orientada a cuentos infantiles cortos.
- Generacion autoregresiva con muestreo configurable (temperatura, top-k) y longitud maxima de hasta 512 tokens de contexto.
- No es un asistente conversacional: no esta disenado para dialogos multi-turno ni instrucciones complejas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Generacion de cuentos infantiles sinteticos: el modelo puede producir historias cortas y coherentes a partir de un prompt inicial como "Once upon a time", gracias a su entrenamiento especifico en TinyStories y su ventana de 512 tokens.
- Investigacion sobre modelos pequenos: sirve como punto de partida reproducible para estudiar el efecto del tamano, la tokenizacion o el numero de tokens de entrenamiento en la calidad de generacion, al estar entrenado desde cero con hiperparametros documentados.
- Educacion en entrenamiento de LLM: su reducido tamano (27,58 M de parametros) y su licencia MIT permiten usarlo en cursos y talleres para ilustrar el ciclo completo de entrenamiento e inferencia con transformers.
- Generacion de datos sinteticos simples para tareas de NLP: puede utilizarse para crear corpus de texto infantil en ingles destinados a entrenar o evaluar modelos mas pequenos de clasificacion o generacion.
- Pruebas de pipelines de inferencia: su baja huella de memoria y sus pesos en safetensors lo hacen adecuado para validar integraciones con Hugging Face Transformers, vLLM o llama.cpp en entornos de desarrollo.
- Experimentos de cuantizacion y destilacion: al ser un modelo pequeno con pesos fp32, es un banco de pruebas comodo para medir el impacto de cuantizaciones o para destilar conocimiento hacia modelos aun menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion: 1,1525 tras 700 millones de tokens (frente a 1,2121 tras los primeros 350 millones).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 110 MB en fp32 (27,58 M de parametros x 4 bytes); alrededor de 55 MB en fp16/bf16 y menos de 30 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe incluso en CPU y en GPUs integradas.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en la mayoria de CPUs.
- Opciones de despliegue: Hugging Face Transformers (uso documentado en la model card), llama.cpp y Ollama si se convierte a GGUF, y vLLM/TGI para servir con la API compatible de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemo-27m | 27,58 M | 512 tokens | TinyStories (700 M tokens) | MIT | Hugging Face (narla7/nemo-27m) |
| TinyStories-1M (roneneldan) | ~1 M | 512 tokens | TinyStories | MIT | Hugging Face |
| TinyStories-33M (roneneldan) | ~33 M | 512 tokens | TinyStories | MIT | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | WebText | MIT | Hugging Face |

La comparativa se basa en modelos publicos de la misma familia (GPT-2 pequenos entrenados sobre TinyStories), aunque no se dispone en la informacion proporcionada de cifras de benchmarks para contrastar el rendimiento relativo.

## Limitaciones y advertencias

- Entrenado exclusivamente con TinyStories: su dominio es muy estrecho (cuentos infantiles en ingles) y no responde bien a preguntas generales, codigo, matematicas ni conversacion.
- No es un asistente: no sigue instrucciones complejas ni mantiene dialogos multi-turno.
- Ventana de contexto muy limitada: 512 tokens, insuficiente para documentos largos.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion: aunque el dominio es acotado, puede generar contenido incoherente o repetitivo al superar la longitud para la que fue entrenado.
- Sesgos: no se documentan analisis de sesgos; el corpus TinyStories puede introducir sesgos propios de las historias infantiles.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no esta pensado para aplicaciones de produccion fuera de su dominio.
- Caveat de produccion: el modelo se publico en fp32 y con un tokenizador propio de 4096 tokens; cualquier integracion debe usar el tokenizador incluido en el repositorio para evitar discrepancias.

## Enlaces

- Hugging Face: https://huggingface.co/narla7/nemo-27m
- Repositorio de pesos y tokenizador: https://huggingface.co/narla7/nemo-27m/tree/main
- Dataset TinyStories (referencia del entrenamiento): no disponible como enlace en la informacion proporcionada.
