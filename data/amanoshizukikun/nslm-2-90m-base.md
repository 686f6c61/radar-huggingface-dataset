# AmanoShizukikun/NSLM-2-90M-Base

## Resumen

NSLM-2-90M-Base es un modelo de lenguaje base (preentrenado, sin ajuste por instrucciones) desarrollado por AmanoShizukikun como parte de la serie NSLM-2 (Nagato Sakura Language Model 2). Se trata de un transformer decoder-only de 89,3 millones de parametros entrenado desde cero con el chino tradicional de Taiwan como idioma principal y el ingles y el japones como secundarios. Su interes principal radica en ser un modelo extremadamente compacto (0,4 GB de pesos en float32) capaz de operar en CPU y de manejar contextos de hasta 65.536 tokens, algo poco habitual en esta franja de tamano.

El modelo se distribuye como base pura: solo sabe continuar texto y no ha recibido ajuste por instrucciones, entrenamiento conversacional ni alineamiento de seguridad. Esto lo hace inadecuado como asistente directo, pero lo convierte en un punto de partida razonable para experimentacion academica, investigacion sobre tokenizacion del chino tradicional o como semilla para un ajuste fino posterior.

La relevancia actual del modelo es limitada pero concreta: ofrece una arquitectura moderna (GQA, atencion local/global hibrida, RoPE de alta frecuencia, QK-Norm) en un tamano que cabe en cualquier portatil, con licencia Apache-2.0 y un corpus de entrenamiento documentado y libre de datos con restricciones no comerciales. Es, en la practica, un banco de pruebas de bajo coste para tecnicas de entrenamiento y para el estudio de modelos pequenos en lenguas de bajos recursos como el chino tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pre-norm, RMSNorm y SwiGLU |
| Parametros totales | 89.255.470 (16.777.216 en el embedding de entrada/salida compartido) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (32.768 en la fase 1 de entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos se publican en float32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Chino tradicional (principal), ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

Otros datos tecnicos: 24 capas, ancho oculto de 512, FFN de 1.536, vocabulario de 32.768 tokens con BPE byte-level optimizado para chino tradicional, GQA con 8 cabezas de query y 2 de KV (head_dim 64), RoPE con theta de 2.500.000 en todas las dimensiones.

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con pre-norm, RMSNorm y activacion SwiGLU. La atencion usa GQA (8 cabezas de query, 2 de KV, head_dim 64) con QK-Norm, puerta de salida por cabeza y value residual. La innovacion mas destacable es el patron de atencion hibrida local/global: de cada cuatro capas, una tiene atencion global completa y las otras tres aplican una ventana deslizante de solo 128 tokens, lo que reduce drasticamente el coste de atencion en contextos largos. Las posiciones se codifican con RoPE de theta 2.500.000 aplicado a todas las dimensiones, disenado para generalizar a secuencias largas.

El entrenamiento se realizo en dos fases con un total aproximado de 16.700 millones de tokens, en precision mixta bf16 y con un batch efectivo de 131.072 tokens por paso. Los pesos de las matrices de las capas ocultas se optimizaron con Muon y el resto de parametros (embeddings, normalizaciones) con AdamW, con weight decay 0,1 y recorte de gradiente 1,0. La fase 1 uso 16.108.617.728 tokens con secuencias de 32.768, 122.899 pasos y learning rates de 4e-3 (Muon) y 2e-3 (AdamW); la fase 2 de extension de contexto uso 599.916.544 tokens con secuencias de 65.536, 4.577 pasos y learning rates de 6e-4 y 3e-4. El corpus combina FineWeb-2 (subconjunto en chino tradicional), Wikipedia en chino (dump de 2026 en caracteres tradicionales), datos educativos de preguntas y respuestas derivados de OpenCSG Fineweb-Edu-Chinese, FineWeb-Edu en ingles y la coleccion Aozora Bunko en japones, con deduplicacion, anonimizacion de datos personales y un 2 % de cada fuente reservado como conjunto de validacion. No se aplico descontaminacion contra benchmarks publicos y el corpus no incluye conversaciones, instrucciones ni codigo.

## Capacidades

- Generacion y continuacion de texto en chino tradicional, con especial atencion al registro de Taiwan.
- Continuacion de texto en ingles y japones, aunque con menor calidad y volumen de datos.
- Manejo de contextos largos de hasta 65.536 tokens, con recuperacion exacta verificada hasta 8.192 tokens en pruebas internas.
- Razonamiento basico de continuacion: el autor reporta un 32 % de acierto en 40 preguntas simples de conocimiento general con decodificacion voraz.
- Capacidad de copia literal dentro del contexto: 100 % de acierto replicando texto previo en ventanas de 8.192 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.
- No ha sido entrenado con instrucciones ni formato conversacional: los tokens reservados para chat, etiquetas think, herramientas y emojis existen en el vocabulario pero no se usaron durante el preentrenamiento.

## Casos de uso

- Investigacion sobre tokenizacion del chino tradicional: el tokenizer BPE byte-level esta optimizado para caracteres tradicionales (1,59 caracteres por token en web y 1,81 en textos educativos), lo que permite estudiar la eficiencia de compresion frente a tokenizadores genericos en corpus de Taiwan.
- Punto de partida para ajuste fino supervisado: al ser un modelo base de 89 M con contexto de 65.536, sirve como semilla barata para entrenar un modelo conversacional o de una tarea concreta en chino tradicional sin partir de cero.
- Experimentacion con arquitecturas hibridas de atencion: el patron de una capa global por cada tres locales con ventana de 128 tokens permite reproducir y comparar el comportamiento de la atencion local/global en un modelo que cabe en una sola GPU de consumo.
- Generacion de texto creativo y continuacion literaria: el modelo puede continuar prosa en chino tradicional o japones clasico (por el sesgo de Aozora Bunko) en tareas de escritura asistida donde no se requiere precision factual.
- Prototipado en entornos sin GPU: al ejecutarse en CPU con pesos float32 de 0,4 GB, permite desplegar demos de generacion de texto en portatiles o contenedores ligeros sin acelerador.
- Estudio de sesgos y alucinacion en modelos pequenos: su naturaleza de base sin alineamiento lo hace util para analizar como un modelo de este tamano fabrica detalles (fechas, cifras, nombres) y para calibrar detectores de alucinacion.
- Generacion de datos sinteticos de bajo coste en chino tradicional: puede producir texto de relleno o variaciones estilisticas para aumentar corpus en tareas de aumento de datos, siempre con revision humana.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan dos metricas internas:

| Metrica | Resultado | Contexto |
|---|---|---|
| Bits-per-byte en conjunto de validacion (global) | 1,113 | Fase 2 finalizada |
| Bits-per-byte, Wikipedia | 1,137 | Conjunto de validacion |
| Bits-per-byte, Wikipedia textos largos | 1,088 | Conjunto de validacion |
| Bits-per-byte, web en chino tradicional | 1,156 | Conjunto de validacion |
| Bits-per-byte, web en chino tradicional larga | 1,212 | Conjunto de validacion |
| Bits-per-byte, preguntas educativas | 0,857 | Conjunto de validacion |
| Bits-per-byte, ingles | 1,099 | Conjunto de validacion |
| Bits-per-byte, ingles textos largos | 1,114 | Conjunto de validacion |
| Bits-per-byte, japones textos largos | 1,230 | Conjunto de validacion |
| Acierto en 40 preguntas de conocimiento general | 32 % | Sonda propia, decodificacion voraz |
| Copia literal en contexto de 8.192 tokens | 100 % | Sonda propia |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float32 (pesos) mas el coste de activaciones y cache KV; en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU moderna, desde una GTX 1050 Ti hasta una H100; no requiere acelerador de gama alta.
- Cabe en GPU de consumo: si, en todas las GPU de consumo actuales, incluidas las integradas con memoria compartida.
- Ejecucion en CPU: viable y documentada por el autor; el modelo esta pensado para funcionar en CPU sin problemas.
- Opciones de despliegue: transformers 5.x con `trust_remote_code=True` (unico metodo documentado); no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSLM-2-90M-Base | 89,3 M | 65.536 | Chino tradicional, ingles, japones | Apache-2.0 | Hugging Face, pesos safetensors float32 |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingue (incluye chino) | Apache-2.0 | Hugging Face, multiples formatos |
| SmolLM2-135M | 135 M | 8.192 | Principalmente ingles | Apache-2.0 | Hugging Face, GGUF disponible |
| TinyLlama-1.1B | 1,1 B | 2.048 | Ingles | Apache-2.0 | Hugging Face, GGUF disponible |

La comparativa es orientativa: NSLM-2-90M-Base es el unico de la lista con contexto de 65.536 tokens y foco explicito en chino tradicional, pero carece de versiones cuantizadas y de integracion con runtimes de inferencia populares, a diferencia de SmolLM2 y TinyLlama. No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento superficial y alta propension a inventar hechos: el propio autor advierte que las cifras, fechas y nombres suelen ser fabricados; no debe usarse como fuente de consulta.
- Repeticion en la generacion, especialmente con decodificacion voraz; se recomienda muestreo con penalizacion de repeticion.
- No ha aprendido conversacion, instrucciones ni codigo: no sigue ordenes y su capacidad de programacion es muy limitada.
- Japones sesgado hacia el registro clasico de Aozora Bunko; el japones moderno es debil. El ingles representa solo alrededor del 10 % del corpus.
- Ausencia total de alineamiento de seguridad: puede generar contenido sesgado, ofensivo o incorrecto, y hereda los sesgos de los datos web de origen.
- La recuperacion precisa en contextos largos solo se ha verificado hasta 8.192 tokens, aunque el entrenamiento llegue a 65.536.
- Sin descontaminacion frente a benchmarks publicos, por lo que cualquier evaluacion estandar puede estar inflada.
- Licencia Apache-2.0 para pesos y codigo, pero los datos de entrenamiento tienen sus propias licencias (Wikipedia CC BY-SA 4.0, FineWeb ODC-By 1.0 y terminos de Common Crawl, Aozora Bunko CC BY 4.0) que deben respetarse en el uso derivado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `configuration_ns.py` y `modeling_ns.py` antes de desplegarlo.
- Sin integracion con vLLM, llama.cpp, Ollama ni TGI, y sin pesos cuantizados publicados: el despliegue en produccion exigiria trabajo adicional de conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-Base
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Aozora Bunko Clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
