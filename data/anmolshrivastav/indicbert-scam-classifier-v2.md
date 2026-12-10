# anmolshrivastav/indicbert-scam-classifier-v2

## Resumen

IndicBERT Scam Classifier v2 es un modelo de clasificación de secuencias (text-classification) afinado sobre `ai4bharat/IndicBERTv2-MLM-only`, orientado a la detección de mensajes fraudulentos, de phishing y de estafa en 14 lenguas y variedades lingüísticas de la India, incluido el hinglish escrito en alfabeto latino. Lo desarrolla el usuario independiente anmolshrivastav y resuelve un problema muy concreto del ecosistema de telecomunicaciones indio: el filtrado automático de SMS y mensajes de aplicaciones de mensajería que suplantan a bancos, servicios postales, compañías eléctricas o programas gubernamentales.

La versión 2 no cambia el backbone (un BERT multilingüe de 278 millones de parámetros), sino la metodología de entrenamiento: enmascarado agresivo de entidades (URL, dominios desnudos, protocolos ofuscados y números de teléfono), ponderación de clases para penalizar exponencialmente los falsos negativos y un bucle de retroalimentación con minería de errores duros sobre la versión 1. El resultado declarado es una precisión global del 99,64 % sobre un conjunto de evaluación multilingüe de 1.400 muestras (100 por lengua), frente al 98,29 % de la v1.

Es relevante ahora por dos motivos: el fraude por SMS y mensajería en India es un vector de ataque masivo y las soluciones comerciales suelen cubrir bien el inglés pero fallan en lenguas indias; y el modelo se distribuye con licencia MIT, pesos en safetensors y ONNX, y es compatible con text-embeddings-inference y endpoints de Hugging Face, lo que lo hace desplegable en infraestructura modesta. No es un modelo generativo: es un clasificador binario (estafa / legítimo) de propósito específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (IndicBERTv2), cabeza de clasificación de secuencias |
| Parámetros totales | 278.042.882 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del backbone IndicBERTv2; no se especifica en la model card) |
| Tipos de cuantización | no disponible (se distribuyen safetensors y ONNX; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | as, bn, en, gu, hi, hi-Latn (hinglish), kn, ks, ml, mr, or, pa, ta, te |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification |
| Modelo base | ai4bharat/IndicBERTv2-MLM-only |
| Dataset de entrenamiento | anmolshrivastav/scam_ham_india_14_languages |
| Tamaño del repositorio | 3,1 GB |
| Descargas / likes | 12 / 1 |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un encoder BERT multilingüe (IndicBERTv2 en su variante MLM-only) con una cabeza lineal de clasificación binaria añadida para la tarea scam/ham. No hay decodificación autoregresiva, ni atención lineal, ni decodificación especulativa: es un clasificador puro que produce una distribución sobre dos etiquetas a partir del token de clasificación. El backbone está preentrenado con enmascarado de lenguaje sobre corpus indios, lo que explica su cobertura de 13 lenguas con escritura propia más el hinglish.

El entrenamiento de la v2 se ejecutó en una GPU Nvidia T4 y consta de tres componentes diferenciados. Primero, un preprocesado con expresiones regulares que sustituye URL, dominios desnudos y protocolos ofuscados (por ejemplo `hxxp://`) por el token `[URL]`, y números de teléfono de 10 dígitos y prefijos internacionales por `[PHONE]`; esto fuerza al modelo a aprender patrones semánticos y estructurales en lugar de memorizar indicadores concretos. Segundo, una función de pérdida con pesos de clase que penaliza los falsos negativos (estafa clasificada como legítima) exponencialmente más que los falsos positivos, decisión coherente con el coste asimétrico del dominio. Tercero, un bucle de retroalimentación continua: los errores de la v1 se registran como "hard mistakes", se sobremuestrean, se mezclan con una fracción del dataset original para evitar olvido catastrófico y se reentrenan con una tasa de aprendizaje muy baja (1e-5) para actualizaciones semánticas dirigidas.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Clasificación binaria de mensajes en estafa (scam) o legítimo (ham) en 14 lenguas y variedades de la India.
- Detección de amenazas de corte de suministros (electricidad, agua) y falsas desconexiones.
- Detección de suplantación de entidades: bancos, India Post, servicios de mensajería y paquetería.
- Detección de falsos premios de lotería, subvenciones y programas gubernamentales.
- Detección de solicitudes de pago sospechosas y cobros de tasas de procesamiento.
- Detección de phishing y enlaces maliciosos, incluidos dominios desnudos y protocolos ofuscados.
- Detección de solicitudes de OTP, contraseñas, PIN o datos bancarios.
- Detección de mensajes falsos de entrega, reembolso, verificación de cuenta y KYC.
- Detección de promociones y recompensas sospechosas.
- Distinción de mensajes transaccionales legítimos: notificaciones de OTP, alertas de débito, recordatorios de facturas y avisos oficiales.
- Capacidad multilingüe real, incluida la transliteración (hinglish en alfabeto latino).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado de SMS en pasarelas de operador: el modelo se sitúa como clasificador previo a la entrega del mensaje al usuario, con un umbral ajustable para priorizar la reducción de falsos negativos; su coste de inferencia es bajo porque el backbone tiene 278 millones de parámetros y la tarea es una sola pasada forward.
- Moderación de mensajes en aplicaciones de mensajería: integrado como servicio de clasificación por lotes sobre el texto del mensaje, permite marcar conversaciones sospechosas en hindi, tamil o bengalí sin depender de reglas manuales por lengua.
- Protección de banca móvil y banca por SMS: el modelo distingue alertas transaccionales legítimas de intentos de phishing que imitan el formato del banco, lo que permite mostrar avisos al usuario solo cuando la clasificación es de riesgo.
- Automatización de denuncias y triaje en centros de atención al ciudadano: clasificación previa de los mensajes reenviados por usuarios para enrutar los casos de fraude a un equipo especializado y descartar notificaciones legítimas.
- Análisis forense y de inteligencia de amenazas: procesamiento por lotes de corpus de mensajes reportados para extraer patrones de campañas de estafa por lengua y por tipo de suplantación.
- Filtrado de correo y notificaciones push en aplicaciones de comercio electrónico: detección de falsos avisos de entrega y reembolso que suplantan a plataformas logísticas.
- Enriquecimiento de datasets para entrenamiento: etiquetado automático de grandes volúmenes de mensajes en lenguas indias como paso previo a la revisión humana, gracias a su licencia MIT y a los formatos safetensors/ONNX.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un conjunto de evaluación multilingüe propio del autor, con 100 muestras por lengua (50 scam y 50 ham), 1.400 en total. No son benchmarks académicos estándar y no se comparan con modelos externos.

| Métrica | v1 baseline | v2 optimizada |
|---|---:|---:|
| Muestras de evaluación | 1.400 | 1.400 |
| Predicciones correctas | 1.376 | 1.395 |
| Predicciones incorrectas | 24 | 5 |
| Precisión global | 98,29 % | 99,64 % |

| Lengua | Muestras | Correctas | Precisión |
|---|---:|---:|---:|
| Assamés (as) | 100 | 99 | 99,00 % |
| Bengalí (bn) | 100 | 100 | 100,00 % |
| Inglés (en) | 100 | 100 | 100,00 % |
| Gujarati (gu) | 100 | 100 | 100,00 % |
| Hindi (hi) | 100 | 100 | 100,00 % |
| Hinglish (hi-Latn) | 100 | 100 | 100,00 % |
| Kannada (kn) | 100 | 100 | 100,00 % |
| Cachemir (ks) | 100 | 99 | 99,00 % |
| Malayalam (ml) | 100 | 100 | 100,00 % |
| Maratí (mr) | 100 | 99 | 99,00 % |
| Odia (or) | 100 | 100 | 100,00 % |
| Punjabi (pa) | 100 | 99 | 99,00 % |
| Tamil (ta) | 100 | 100 | 100,00 % |
| Telugu (te) | 100 | 99 | 99,00 % |
| Total | 1.400 | 1.395 | 99,64 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de precisión, recall o F1 desagregadas por clase.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278 millones de parámetros × 4 bytes), más activaciones y overhead; en la práctica, entre 1,5 y 2,5 GB según el tamaño de lote y la longitud de secuencia.
- En fp16/bf16: aproximadamente 0,56 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una RTX 3060, RTX 4060, RTX 4090, T4, L4, A10G o A100 son suficientes; el entrenamiento de la v2 se realizó en una T4.
- Cabe en GPU consumer: sí, en todas las gamas actuales con 4 GB o más, e incluso en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime (hay pesos ONNX en el repositorio), text-embeddings-inference y endpoints de Hugging Face. No se documentan artefactos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y una latencia de milisegundos por muestra, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros clasificadores de spam o estafa en lenguas indias dentro de la información proporcionada. Se puede establecer una comparación estructural con el modelo base y con la versión anterior del mismo autor:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicBERT Scam Classifier v2 | 278 M | no disponible | Clasificación scam/ham, 14 lenguas | MIT | Hugging Face |
| IndicBERT Scam Classifier v1 | no disponible | no disponible | Clasificación scam/ham | no disponible | Hugging Face (referenciado) |
| ai4bharat/IndicBERTv2-MLM-only | 278 M (aproximado, mismo backbone) | no disponible | Masked language modeling | no disponible en la información | Hugging Face |

No se conocen modelos comparables de terceros con cobertura equivalente de lenguas indias para esta tarea concreta en la información disponible.

## Limitaciones y advertencias

- El modelo es una ayuda a la clasificación, no un sistema definitivo de verificación de fraude: un mensaje legítimo puede parecer una estafa y una estafa sofisticada puede parecer una notificación legítima, según advierte el propio autor.
- Riesgo de falsos positivos derivado de la ponderación asimétrica de la pérdida, que prioriza reducir falsos negativos; conviene calibrar el umbral de decisión según el coste operativo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas confiadas en dominios fuera de distribución (nuevas campañas de estafa, jergas regionales no cubiertas).
- La cobertura lingüística se limita a las 14 variedades declaradas; no cubre otras lenguas indias ni variantes dialectales no incluidas en el dataset.
- El conjunto de evaluación es propio del autor, con 100 muestras por lengua, lo que limita la significación estadística de las precisiones del 100 % reportadas.
- El enmascarado de URL y teléfonos implica que el modelo no distingue entre distintos enlaces o números concretos; la decisión se basa en el resto del texto y en la estructura del mensaje.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base `ai4bharat/IndicBERTv2-MLM-only`, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene un número muy bajo de descargas y likes, por lo que no ha pasado por una validación amplia de la comunidad; para producción se recomienda una evaluación propia sobre datos del dominio objetivo.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset indio puede heredar sesgos de representación entre lenguas y registros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anmolshrivastav/indicbert-scam-classifier-v2
- Modelo base: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Dataset de entrenamiento: https://huggingface.co/datasets/anmolshrivastav/scam_ham_india_14_languages
