# MrZrX/G-2_BSnA

## Resumen

WikiGPT-124M (publicado en Hugging Face como MrZrX/G-2_BSnA) es un modelo de lenguaje decoder-only de 124 millones de parametros entrenado desde cero por el autor independiente MrZrX sobre aproximadamente 2.500 millones de tokens de la Wikipedia en ingles (version 20231101.en). Sigue la arquitectura GPT-2 Small: 12 capas, 12 cabezas de atencion y una dimension oculta de 768, con una ventana de contexto de 512 tokens y un tokenizador BPE de GPT-2 gestionado mediante tiktoken con un vocabulario de 50.304 entradas.

El modelo se presenta explicitamente como un proyecto educativo y experimental, no como una alternativa a modelos de escala industrial. Su interes tecnico esta en dos elementos poco habituales en modelos de este tamano: un ajuste fino supervisado (SFT) sobre 1.200 pares de preguntas y respuestas del dataset SQuAD combinado con una capa de personalidad, y un mecanismo de "puerta de confianza" (confidence gate) que monitoriza en tiempo real la probabilidad de generacion de cada token y desvia las consultas inciertas hacia un sistema de rechazo en tres niveles.

Es relevante ahora por dos motivos: demuestra que es viable entrenar un modelo de 124M parametros desde cero en una unica GPU en la nube (NVIDIA L4) con un presupuesto reducido, y documenta de forma transparente (aunque con matices) el uso de asistencia por IA generativa en su construccion, un aspecto cada vez mas comun en proyectos independientes. La licencia MIT facilita su reutilizacion, aunque sus capacidades reales son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 Small (transformer decoder-only) |
| Parametros totales | 124,0 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP16 en la exportacion oficial (~248 MB); no se documentan otras |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (PyTorch); no se publican safetensors ni GGUF |
| Capas / cabezas / dimension oculta | 12 / 12 / 768 |
| Tokenizador | tiktoken (BPE de GPT-2, vocabulario de 50.304) |
| Datos de preentrenamiento | ~2.500 millones de tokens de wikimedia/wikipedia (20231101.en) |
| Pasos de preentrenamiento | 9.500 pasos (~262.000 tokens por paso) |
| Post-entrenamiento | SFT sobre 1.200 pares de rajpurkar/squad + personalidad y rechazo en 3 niveles |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con atencion causal completa, identica en configuracion al GPT-2 Small original: 12 bloques, 12 cabezas de atencion por bloque, embedding de 768 dimensiones y embeddings posicionales aprendidos. No emplea atencion lineal, mezcla de expertos, SSM ni decodificacion especulativa. El tokenizador es el BPE de GPT-2 reimplementado con tiktoken, con un vocabulario rellenado hasta 50.304 entradas.

El preentrenamiento se realizo desde cero (sin inicializacion a partir de pesos preexistentes) sobre ~2.500 millones de tokens de la Wikipedia inglesa, en 9.500 pasos de aproximadamente 262.000 tokens cada uno, sobre una unica GPU NVIDIA L4. Posteriormente se aplico un ajuste fino supervisado balanceado sobre 1.200 pares de preguntas y respuestas de SQuAD, complementado con datos de personalidad y un sistema de enrutamiento de rechazo en tres niveles. No se documenta el uso de RLHF ni DPO. La innovacion mas destacable no es arquitectonica sino de comportamiento: la puerta de confianza que inspecciona la probabilidad de cada token generado para decidir si responder, admitir desconocimiento, rechazar preguntas imposibles o responder con sarcasmo ante prompts absurdos.

## Capacidades

- Generacion de texto en ingles sobre temas enciclopedicos generales, con fluidez razonable para su escala.
- Respuesta a preguntas factuales simples, reforzada por el SFT sobre SQuAD.
- Sistema de rechazo en tres niveles ante incertidumbre: admision honesta, rechazo a preguntas imposibles o sobre el futuro y respuestas sarcasticas ante prompts absurdos.
- Personalidad definida y consistente inyectada durante el SFT.
- Ejecucion en CPU sin GPU, gracias a su tamano reducido y a un script de chat interactivo incluido en el repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ingles.

## Casos de uso

- Docencia sobre entrenamiento de LLM: el modelo sirve como caso de estudio completo de un pipeline desde cero (tokenizacion, preentrenamiento, SFT, exportacion) reproducible en una sola GPU, util en asignaturas de aprendizaje profundo.
- Prototipado rapido de interfaces conversacionales: permite validar la UX de un chatbot en local sin coste de API, aunque la calidad de las respuestas sera limitada.
- Experimentacion con tecnicas de rechazo y calibracion: el sistema de puerta de confianza en tres niveles es un banco de pruebas para investigar como mitigar alucinaciones en modelos pequenos.
- Generacion de texto enciclopedico de relleno: util para producir borradores sobre temas genericos de dominio publico donde no se requiera precision factual alta.
- Base para fine-tuning ligero: al ser un GPT-2 Small con licencia MIT y pesos en FP16, es un punto de partida barato para tareas de clasificacion o generacion especificas en ingles.
- Demos educativas sin GPU: su ejecucion en CPU con solo torch y tiktoken lo hace adecuado para talleres y entornos con hardware restringido.
- Investigacion sobre personalidad y estilo: el SFT con rasgos de personalidad permite estudiar como se transfieren tonos y estilos en modelos de escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 250-300 MB de pesos, con un consumo total tipico por debajo de 1 GB incluyendo cache de atencion para 512 tokens.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el autor lo entreno en una NVIDIA L4, y funciona igualmente en RTX 3060, RTX 4060, T4 o incluso GPUs integradas.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor distribuye un script chat_local.py que solo requiere torch y tiktoken.
- Opciones de despliegue: PyTorch nativo con el script del autor; vLLM, llama.cpp, Ollama y TGI no estan documentados ni se proporcionan pesos en GGUF, por lo que requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; por escala, se espera una generacion en tiempo real en GPU y de pocos tokens por segundo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiGPT-124M (MrZrX/G-2_BSnA) | 124M | 512 | Ingles | MIT | Hugging Face, pesos PyTorch |
| GPT-2 Small (OpenAI) | 124M | 1.024 | Ingles | MIT | Hugging Face, safetensors |
| DistilGPT-2 (Hugging Face) | 82M | 1.024 | Ingles | Apache 2.0 | Hugging Face, safetensors |
| TinyLlama-1.1B | 1.100M | 2.048 | Ingles | Apache 2.0 | Hugging Face, multiples formatos |

Frente a GPT-2 Small, WikiGPT-124M comparte arquitectura y tamano pero ofrece la mitad de contexto (512 frente a 1.024) y no publica resultados de evaluacion comparables. Frente a DistilGPT-2 es algo mayor y con licencia MIT en lugar de Apache 2.0. Frente a TinyLlama-1.1B queda muy por debajo en parametros, contexto y capacidades generales, aunque su huella de hardware es mucho menor. No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Escala reducida: con 124M parametros y 2.500 millones de tokens de entrenamiento, la recall factual y el razonamiento son muy limitados; el propio autor lo describe como modelo educativo.
- Riesgo alto de alucinacion: la puerta de confianza mitiga parcialmente el problema, pero no lo elimina; las respuestas pueden ser plausibles y falsas.
- Solo ingles: no hay soporte de castellano ni de otros idiomas, y el tokenizador BPE de GPT-2 penaliza textos no ingleses.
- Contexto corto: 512 tokens limitan conversaciones multi-turno y documentos largos.
- Datos de entrenamiento sesgados: la Wikipedia inglesa introduce sesgos de cobertura geografica y cultural, ademas de los sesgos propios de sus editores.
- Estilo de rechazo sarcastico: el tercer nivel de rechazo puede resultar inapropiado en entornos profesionales o de atencion al cliente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia de los datos de SQuAD y Wikipedia en el contexto de uso.
- Formato de pesos unico: solo se distribuye pytorch_model.bin, lo que obliga a conversion manual para usarlo con llama.cpp, Ollama o vLLM y a asumir riesgos de seguridad al cargar un binario de terceros.
- Sin benchmarks publicados: no es posible evaluar su calidad de forma objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrZrX/G-2_BSnA
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de ajuste fino: https://huggingface.co/datasets/rajpurkar/squad
- Repositorio de tiktoken: https://github.com/openai/tiktoken
- Paper de GPT-2 (arquitectura base): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
