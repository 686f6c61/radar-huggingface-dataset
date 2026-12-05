# LXYZ1o2o3XYZL/TTT-v1-14M-GGUF

## Resumen

TTT-v1-14M es un modelo de lenguaje de tipo transformer decoder-only de 14,16 millones de parametros, entrenado integramente desde cero en PyTorch por el autor independiente LXYZ1o2o3XYZL sobre una unica GPU de portatil (RTX 3050 Ti con 4 GB de VRAM). Sigue una arquitectura compatible con Llama (RMSNorm, RoPE, SwiGLU, atencion con GQA y FlashAttention), con 8 capas, dimension oculta de 384 y una ventana de contexto de solo 256 tokens.

Su interes no es la competicion en calidad, sino la demostracion de que es viable entrenar y publicar un LLM funcional con recursos de consumo: el modelo se ha preentrenado con el dataset sintetico TinyStories y posteriormente se ha ajustado con SFT para uso conversacional. Se distribuye unicamente en formato GGUF (F16), lo que permite ejecutarlo en llama.cpp, LM Studio, Enclave (iOS) o PocketPal sin necesidad de GPU dedicada.

Por su tamano y contexto, es un modelo de juguete o educativo: util para experimentar con pipelines de inferencia local, validar integraciones GGUF o como base para investigacion didactica sobre entrenamiento de LLMs, pero no apto para tareas de produccion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, GQA, FlashAttention) |
| Parametros totales | 15.735.168 (14,16M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 (unico fichero publicado: `TTT-v1-14M-F16.gguf`) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Capas | 8 |
| Dimension oculta | 384 |
| Cabeceras de atencion | 6 Q / 2 KV (GQA) |
| Vocabulario | 4.096 tokens (Byte-Level BPE propio) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only compatible con Llama: 8 capas con RMSNorm pre-normalizacion, embeddings posicionales rotatorios (RoPE), activacion SwiGLU en el feed-forward y atencion con grouped-query attention (6 cabeceras de query y 2 de key/value). Incorpora FlashAttention como mecanismo de atencion eficiente. El vocabulario es un Byte-Level BPE propio de 4.096 tokens, muy reducido en comparacion con los 32k-128k habituales, lo que limita la eficiencia de tokenizacion pero reduce el tamano de la matriz de embeddings.

El entrenamiento se realizo en dos fases: un preentrenamiento sobre el dataset sintetico `roneneldan/TinyStories` (cuentos infantiles generados, con vocabulario y sintaxis simples) y una segunda fase de supervised fine-tuning (SFT) para habilitar comportamiento conversacional. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset de SFT ni el uso de RLHF o DPO. Todo el proceso se ejecuto en una RTX 3050 Ti de 4 GB, lo que constituye la principal innovacion del proyecto: viabilidad de entrenamiento completo en hardware de consumo.

## Capacidades

- Generacion de texto en ingles, limitada a dominios simples y narrativos propios de TinyStories.
- Conversacion basica de un solo turno o multi-turno muy corto, gracias al SFT aplicado.
- Generacion de cuentos e historias infantiles coherentes a corta escala.
- Completado de texto y continuacion de prompts sencillos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni otras modalidades.
- Multilingue: no, unicamente ingles.
- Capacidad de codigo y matematicas: no documentada y previsiblemente muy limitada por el corpus de entrenamiento.

## Casos de uso

- Inferencia local en dispositivos moviles: el fichero GGUF F16 ocupa unas decenas de MB y puede ejecutarse en Enclave (iOS) o PocketPal, lo que permite probar pipelines de generacion de texto en telefonos sin conexion.
- Educacion e investigacion didactica: sirve como caso de estudio reproducible de entrenamiento from-scratch de un LLM en una GPU de 4 GB, util en cursos y talleres sobre fundamentos de transformers.
- Pruebas de integracion con llama.cpp y LM Studio: permite validar toolchains de inferencia GGUF, carga de modelos y APIs compatibles con endpoints antes de desplegar modelos mayores.
- Generacion de cuentos infantiles sinteticos: el modelo esta especializado en el dominio TinyStories, por lo que puede producir narraciones cortas y simples para prototipos de aplicaciones educativas.
- Benchmark de referencia para tokenizadores y arquitecturas minimas: util para comparar configuraciones de GQA, RoPE o vocabulario reducido en experimentos academicos.
- Pruebas de latencia y consumo en hardware de bajos recursos: al ser un modelo minimo, sirve para medir overhead de frameworks de inferencia sin que el coste computacional del modelo enmascare los resultados.
- Demos de chatbot con contexto muy corto: para prototipos donde 256 tokens de contexto sean suficientes (saludos, respuestas de una o dos frases).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en F16, dado el tamano de 15,7M de parametros (aproximadamente 31 MB de pesos en F16 mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor lo entreno en una RTX 3050 Ti de 4 GB. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida la gama integrada, y en telefonos moviles (Enclave iOS, PocketPal).
- Opciones de despliegue: llama.cpp, LM Studio, Enclave (iOS), PocketPal; tecnicamente compatible con cualquier runtime que soporte GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada; por tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos por token en CPU movil, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TTT-v1-14M | 15,7M | 256 | MIT | GGUF (F16) | Entrenado from-scratch en TinyStories, solo ingles |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | safetensors, GGUF | Entrenado por Hugging Face con corpus web amplio; mucho mayor y mas capaz |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | safetensors, GGUF | Entrenado con 3T tokens; calidad muy superior, requiere mas recursos |
| Qwen2.5-0.5B | 0,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Multilingue, contexto muy amplio, soporte de tool calling |

No se dispone de datos de benchmarks del modelo en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: insuficiente para conversaciones reales, documentos o razonamiento multi-paso.
- Entrenado exclusivamente con TinyStories, un corpus sintetico de cuentos infantiles: el conocimiento del mundo, el vocabulario y la sintaxis estan severamente limitados.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera del dominio narrativo simple.
- Solo soporta ingles; no hay capacidades multilingues.
- Vocabulario de 4.096 tokens: tokenizacion ineficiente y posible fragmentacion excesiva de palabras poco frecuentes.
- No hay datos publicados sobre sesgos, evaluacion de seguridad ni filtrado del corpus de SFT.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento.
- No apto para produccion: descargas nulas y un solo like en Hugging Face indican ausencia de validacion por la comunidad.
- Licencia MIT: permite uso comercial y modificacion, pero la calidad del modelo hace inviable su uso en productos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LXYZ1o2o3XYZL/TTT-v1-14M-GGUF
- Dataset de preentrenamiento TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Enclave (iOS): https://enclaveai.app
- PocketPal: https://pocketpal.ai
