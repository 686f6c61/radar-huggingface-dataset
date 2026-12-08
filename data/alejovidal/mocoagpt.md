# alejovidal/MocoaGPT

## Resumen

MocoaGPT es un modelo de lenguaje de tipo GPT decoder-only con 20.426.496 parámetros, desarrollado desde cero por alejovidal en PyTorch como trabajo final de un curso de Inteligencia Artificial. El modelo se preentrena sobre Wikipedia en español y un corpus propio sobre Mocoa y el Putumayo, y posteriormente se ajusta con supervisión (SFT) para responder preguntas sobre la capital del Putumayo (Colombia) y su entorno regional. Su relevancia es fundamentalmente pedagogica y divulgativa: demuestra el ciclo completo de construccion de un LLM (tokenizador BPE propio, preentrenamiento, ajuste fino y publicacion) con un coste de computo minimo.

Arquitectonicamente es un transformer de 8 capas, 6 cabezas de atencion y dimension de modelo 384, con pre-LayerNorm y pesos de embedding compartidos con la capa de salida, al estilo de GPT-2. El contexto es de solo 256 tokens y el vocabulario de 16.000 tokens BPE a nivel de bytes fue entrenado desde cero. El preentrenamiento se realizo sobre 50 millones de tokens y la perdida de validacion final fue de 3,39 (perplejidad 30).

No es un modelo apto para produccion ni para tareas generales: su tamano, contexto y volumen de datos lo sitúan en la categoria de modelo educativo. Resulta interesante como referencia para quienes quieran entender el entrenamiento de un LLM en castellano desde cero y con hardware de consumo (se entreno en 45 minutos en una RTX 5050 Laptop GPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, pre-LayerNorm, embedding compartido con la salida |
| Parametros totales | 20.426.496 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | espanol |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 capas, 6 cabezas de atencion y d_modelo de 384. La MLP proyecta 384 a 1536 y de vuelta a 384 con activacion GELU. Usa pre-LayerNorm y comparte los pesos del embedding de entrada con la proyeccion de salida, lo que reduce el numero de parametros. El tokenizador es un BPE a nivel de bytes con vocabulario de 16.000 tokens entrenado desde cero, e incluye los tokens especiales `bos`, `eos`, `pad`, `unk`, `usuario` y `asistente`.

El entrenamiento se dividio en dos fases. En el preentrenamiento se optimizo la prediccion del siguiente token sobre 50 millones de tokens procedentes de Wikipedia en espanol (202 MB, version 20231101.es) mas un corpus sobre Mocoa y el Putumayo. Se realizaron 8.000 pasos con lote efectivo de 64 x 256 tokens, optimizador AdamW (beta 0,9/0,95, weight decay 0,1), learning rate de 8e-4 con calentamiento y decaimiento coseno, y precision bfloat16. El coste fue de 45 minutos en una RTX 5050 Laptop GPU y la perdida de validacion final quedo en 3,39 (perplejidad 30). En la segunda fase, un ajuste fino supervisado (SFT) con 212 pares pregunta-respuesta sobre Mocoa y el Putumayo, 8 epocas y calculo de perdida solo sobre la respuesta. El repositorio incluye la carpeta `base_preentrenado/` con el modelo antes del SFT, que solo continua texto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en espanol a partir de continuacion de contexto, con el modelo base.
- Respuesta a preguntas sobre Mocoa y el Putumayo tras el ajuste fino supervisado, limitada al dominio del corpus de SFT.
- Formato de conversacion mediante tokens especiales de usuario y asistente.
- Generacion con parametros de muestreo (temperatura, max_tokens, token de fin).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al espanol (el modelo declara unicamente `es`).

## Casos de uso

- Demostracion educativa de entrenamiento de un LLM: sirve para ilustrar en clase o en un blog el pipeline completo (tokenizador BPE, preentrenamiento, SFT y publicacion en Hugging Face) con un coste de computo de menos de una hora en una GPU de portatil.
- Generacion de texto de continuacion en espanol: el modelo base (`base_preentrenado/`) puede usarse para experimentar con decodificacion y muestreo sobre textos cortos, dado su contexto de 256 tokens.
- Preguntas frecuentes sobre Mocoa y el Putumayo: el modelo ajustado responde a preguntas del dominio de su dataset de SFT (capital del departamento, lugares turisticos, entidades locales) con respuestas breves y en espanol.
- Prototipado de asistentes conversacionales de dominio cerrado: el formato de tokens de usuario y asistente permite montar un chatbot minimo para validar una interfaz antes de migrar a un modelo mayor.
- Base para experimentos de ajuste fino: al ser pequeno y de licencia MIT, es util para probar tecnicas de SFT, variaciones de learning rate o curriculos de datos sin coste de infraestructura.
- Material de divulgacion y docencia: sus ejemplos de conversacion y su curva de entrenamiento publicada lo hacen adecuado para articulos y tutoriales sobre LLM en castellano.
- Pruebas de tokenizacion en espanol: el tokenizador BPE de 16.000 tokens entrenado desde cero puede analizarse para estudiar como se segmenta el espanol en un vocabulario pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion del preentrenamiento (3,39, perplejidad 30) sobre el corpus de validacion propio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (20,4 M de parametros, aproximadamente 82 MB de pesos) y alrededor de 41 MB en bfloat16; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor lo entreno en una RTX 5050 Laptop GPU. Tambien funciona en CPU para inferencia.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050, RTX 4060 o superiores, y en CPU.
- Opciones de despliegue: el modelo se carga con PyTorch y la clase `MiniGPT` incluida en `modelo.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la inferencia en GPU consumer es del orden de milisegundos por token, aunque no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MocoaGPT | 20,4 M | 256 | MIT | Hugging Face | GPT decoder-only desde cero, espanol, ajustado a Mocoa/Putumayo |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face | Referencia clasica de modelo pequeno; mas parametros y contexto, pero no especifico de espanol |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face | Modelo mayor y multilingue; no comparable en coste ni en dominio |
| Modelos educativos desde cero en espanol | variable | variable | variable | no disponible | No se dispone de una comparativa publicada con alternativas equivalentes |

La comparacion con GPT-2 small es la mas util como referencia de escala, aunque MocoaGPT es seis veces menor en parametros y cuatro veces menor en contexto. No se dispone de benchmarks comunes para comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Modelo diminuto y educativo: puede equivocarse o inventar datos; no debe usarse como fuente de informacion sin verificacion.
- Responde mejor a preguntas parecidas a las de su dataset de ajuste fino (212 pares sobre Mocoa y el Putumayo); fuera de ese dominio su calidad cae de forma notable.
- Contexto de solo 256 tokens, insuficiente para conversaciones largas o documentos extensos.
- Entrenado unicamente en espanol; no se garantiza un comportamiento correcto en otros idiomas.
- Preentrenado sobre 50 millones de tokens, un volumen muy inferior al de los LLM actuales, lo que limita su conocimiento general y aumenta el riesgo de alucinacion.
- Sesgos potenciales derivados de Wikipedia en espanol y del corpus pedagogico sobre Mocoa y el Putumayo; no se documenta una evaluacion de sesgos.
- Licencia MIT para codigo y pesos, lo que permite uso comercial, pero el modelo no es adecuado para produccion por sus limitaciones de calidad y contexto.
- Los datos de Wikipedia estan bajo CC BY-SA 4.0, lo que conviene tener en cuenta al redistribuir derivados del corpus.
- No se documentan versiones cuantizadas ni integracion con servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alejovidal/MocoaGPT
- Codigo en GitHub: https://github.com/aLEAsu/LLM-MOCOAGPT
- Video explicativo: enlace pendiente segun la model card
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia (version 20231101.es)
