# kaiiddo/LucidexAi

## Resumen

LucidexAi es un modelo de lenguaje pequeno (98,5 millones de parametros) de tipo decoder-only, disenado para generacion de texto y conversacion en ingles. Lo desarrolla Aryan Rathod, un creador independiente de Gujarat (India), y se publica bajo licencia MIT en Hugging Face con el identificador `kaiiddo/LucidexAi`. El modelo se entreno desde cero con aproximadamente 120,55 millones de tokens de datos reales y se ajusto posteriormente con instrucciones (SFT) sobre unos 99.000 ejemplos de conversacion.

La relevancia de LucidexAi no reside en su rendimiento frente a modelos frontera, sino en su caracter de proyecto educativo y de investigacion reproducible: un transformer GPT clasico de 98,5M de parametros, comparable en escala a GPT-1 (117M, 2018), entrenado con una GPU T4 gratuita de Kaggle. Es un ejemplo de como construir, entrenar y publicar un LLM funcional con recursos muy limitados.

El modelo usa una arquitectura transformer densa con 24 capas, atencion con Grouped Query Attention (9 cabezas de consulta y 3 de clave/valor), embeddings compartidos y codificacion posicional RoPE. Su ventana de contexto es de 2.048 tokens y no dispone todavia de versiones cuantizadas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT) |
| Parametros totales | 98.531.904 (98,5M) |
| Parametros activos | 98,5M (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (sin cuantizar; Q8 y Q4 planificados) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |
| Numero de capas | 24 |
| Tamano oculto | 576 |
| Cabezas de atencion | 9 (3 cabezas KV, GQA) |
| Dimension de cabeza | 64 |
| Tamano intermedio | 1.408 |
| Vocabulario | 32.768 tokens |
| Codificacion posicional | RoPE, theta 100.000 |
| Normalizacion QK | Si |
| Embeddings compartidos | Si |
| Modalidad | Texto |
| Hardware de entrenamiento | GPU T4 de Kaggle |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

LucidexAi es un transformer decoder-only denso con 24 capas, tamano oculto de 576, 9 cabezas de atencion con Grouped Query Attention (3 cabezas de clave/valor), dimension de cabeza de 64 y capa intermedia de 1.408. Emplea codificacion posicional RoPE con theta de 100.000, normalizacion QK y embeddings compartidos entre entrada y salida. El vocabulario tiene 32.768 tokens y el modelo se entreno con tokens especiales de estilo ChatML para separar turnos de usuario y asistente.

La fase 1 de preentrenamiento utilizo aproximadamente 120,55 millones de tokens de datos reales distribuidos asi: FineWeb-Edu (50,05M), Cosmopedia-v2 (28,08M), DCLM (14,00M), datos de dialogo (12,01M), Wikipedia (6,18M), FineMath (5,18M) y TinyStories (5,04M). Tras el preentrenamiento se aplico un ajuste por instrucciones (SFT) sobre unos 99.000 ejemplos reales de conversacion, complementado con datos adicionales de saludos, identidad, gramatica y comprension. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El autor indica que no hay respuestas codificadas de forma fija: todas las respuestas se generan token a token.

## Capacidades

- Generacion de texto en ingles con modo conversacional de un solo turno o multi-turno dentro de la ventana de 2.048 tokens.
- Conversacion general (chitchat) e interacciones basicas de asistente, entrenadas con ejemplos de dialogo.
- Conocimiento gramatical y de comprension basica del ingles, reforzado en la fase de SFT.
- Generacion de texto de dominio general procedente de corpus educativos (FineWeb-Edu, Cosmopedia, Wikipedia, TinyStories).
- Razonamiento matematico basico, al estar presente FineMath en el corpus de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito, vision, audio ni capacidades multilingues (solo ingles).

## Casos de uso

- Prototipado educativo de LLM: sirve para estudiar el ciclo completo de construccion de un transformer (tokenizacion, preentrenamiento, SFT, despliegue) en un entorno academico con recursos limitados, dado su tamano de 98,5M y su licencia MIT.
- Asistente conversacional ligero en aplicaciones de demostracion: puede gestionar conversaciones basicas de tipo chitchat con hasta 2.048 tokens de contexto, adecuado para demos y entornos de prueba sin infraestructura GPU.
- Generacion de cuentos y textos cortos: el entrenamiento incluye TinyStories y Cosmopedia-v2, lo que lo hace util para generar textos educativos breves o narrativas simples en tareas de investigacion sobre modelos pequenos.
- Ajuste fino experimental (fine-tuning): su tamano pequeno (98,5M, FP16 ~197 MB) permite experimentar con tecnicas de ajuste y evaluacion en una sola GPU de gama media o incluso en CPU con paciencia.
- Evaluacion comparativa de tecnicas de entrenamiento: como caso de estudio empirico frente a GPT-1 y otros modelos del mismo orden de magnitud, permite medir el impacto de datasets y SFT en modelos pequenos.
- Investigacion sobre cuantizacion: con versiones Q8/Q4 planificadas, es un candidato para estudiar el impacto de la cuantizacion en modelos densos pequenos y su despliegue en CPU o dispositivos moviles.
- Generacion en aplicaciones con requisitos minimos de hardware: al caber en una GPU modesta o en CPU tras cuantizacion, puede integrarse en pipelines de generacion de texto de baja latencia para prototipos.

## Benchmarks y rendimiento

El autor publica un mini benchmark propio, casero y no oficial, que compara LucidexAi (98,5M) con los valores estaticos del paper de GPT-1 (117M). Los resultados deben interpretarse con cautela por el caracter no estandar del benchmark; los resultados oficiales con EleutherAI lm-evaluation-harness estan pendientes.

| Categoria | GPT-1 117M (paper) | LucidexAi 98,5M | Diferencia |
|---|---|---|---|
| NLI | 82,1 | 66,7 | -15,4 |
| Sentido comun | 82,6 | 81,7 | -0,9 |
| Semantica | 82,0 | 75,0 | -7,0 |
| Sentimiento | 91,3 | 91,7 | +0,4 |
| Gramatica | 45,4 | 100,0 | +54,6 |
| **Global** | **72,8** | **83,0** | **+10,2** |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 200 MB para los pesos (197 MB en `model.safetensors`) mas la memoria de activaciones y KV cache, que con 2.048 tokens de contexto es reducida; en la practica cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; dado su tamano, una T4, una RTX 3060 o incluso una GPU integrada son suficientes. El propio autor lo entreno en una T4 de Kaggle.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, y tambien en CPU con rendimiento aceptable, especialmente tras las cuantizaciones Q8/Q4 planificadas.
- Opciones de despliegue: la model card proporciona `model_architecture.py` y carga directa con `safetensors` y `tokenizers` en PyTorch. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, aunque el commit futuro a GGUF lo permitiria.
- Latencia y throughput: no disponible.
- Configuracion de generacion recomendada: temperature 0,7, top-p 0,9, repetition penalty 1,1 y max new tokens 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| LucidexAi | 98,5M | 2.048 | Ingles | MIT | Hugging Face, PyTorch/safetensors | Mini benchmark propio (83,0 global) |
| GPT-1 | 117M | 512 | Ingles | No open source | Paper 2018 | Valores de paper (72,8 global en el mismo mini benchmark) |
| DistilGPT-2 | 82M | 1.024 | Ingles | MIT | Hugging Face | No comparable directamente |
| GPT-2 small | 124M | 1.024 | Ingles | MIT | Hugging Face | No comparable directamente |

La comparativa mas justa, segun el propio autor, es contra GPT-1 (117M), por clase de tamano y por ser un transformer decoder-only clasico. Frente a DistilGPT-2 y GPT-2 small, LucidexAi tiene un contexto mayor (2.048 frente a 1.024), pero no se han publicado resultados de benchmarks estandarizados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un modelo de investigacion de 98,5M de parametros; su calidad es muy inferior a la de modelos frontera y no debe usarse como sustituto de estos.
- Solo soporta ingles; el soporte de hindi esta en la hoja de ruta.
- El autor reconoce que la comprension NLI y semantica sigue por detras de GPT-1.
- Riesgo de alucinacion y errores factuales: no debe emplearse para consejo medico, legal ni en aplicaciones criticas de seguridad.
- Los resultados de benchmark publicados son caseros y no oficiales; la evaluacion con lm-evaluation-harness esta pendiente.
- La ventana de contexto es limitada (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- No hay cuantizaciones oficiales (Q8/Q4) publicadas todavia; las versiones planificadas pueden cambiar el rendimiento.
- No se documenta soporte para tool calling, agentes ni modo de razonamiento; cualquier integracion en pipelines agenticos requeriria verificar empiricamente esas capacidades.
- El modelo no tiene datos publicados de latencia, throughput ni de comportamiento en produccion.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero el modelo se distribuye sin garantia y sin soporte oficial.

## Enlaces

- Hugging Face: https://huggingface.co/kaiiddo/LucidexAi
- Contacto del autor: hello.kaiiddo@gmail.com
- Repositorio de archivos del modelo: https://huggingface.co/kaiiddo/LucidexAi/tree/main
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la informacion disponible.
