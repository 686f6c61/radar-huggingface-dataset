# kaeru-shigure/hanezu-tts

## Resumen

Hanezu TTS es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario independiente kaeru-shigure. Se trata de un modelo extremadamente ligero, con solo 1,7 millones de parámetros en el cuerpo principal de síntesis, que se complementa con un modelo auxiliar de predicción de lectura (tsqyomi) de 70 millones de parámetros utilizado en el frontend para mejorar la entonación. El objetivo declarado del autor es lograr inferencia rápida incluso en CPU manteniendo una calidad "aceptable" y capacidad de leer correctamente textos que mezclan inglés y japonés.

El modelo no parte de un transformer de gran escala al uso, sino de una arquitectura propia (descrita por el autor como "casi original") cuyo principio de diseño es transformar la información de entrada a formatos manejables para reducir la dificultad de la tarea que asume la red neuronal. El corpus de entrenamiento es un conjunto sintético generado por el propio autor: alrededor de 30.000 frases balanceadas de japonés con fonemas especializados de pyopenjtalk-plus, y un dataset de audio sintético de unas 35 horas producido con Qwen3-TTS más un LoRA de japonés y un LoRA de características de hablante de 4 parámetros.

La relevancia del modelo es acotada pero clara: demuestra que es posible construir un TTS japonés funcional con un presupuesto de parámetros minúsculo, pensado para entornos sin GPU. Es un experimento derivado, sin código de entrenamiento publicado, y con un tamaño de repositorio de 0,0 GB según Hugging Face, lo que sugiere que los pesos no están alojados en el repositorio principal o se distribuyen por otra vía.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Propia, descrita por el autor como "casi original"; no se especifica el tipo exacto (no es un transformer estándar declarado) |
| Parametros totales | 1,7M en el modelo de síntesis; 70M en el modelo auxiliar de predicción de lectura tsqyomi |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja); lee textos con mezcla de inglés de forma "razonablemente correcta" |
| Licencia | MIT |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El autor no detalla la arquitectura interna más allá de describirla como "casi original" y de explicar su filosofía de diseño: convertir la información que maneja el modelo a una representación lo más tratable posible para reducir la dificultad de la tarea asignada a la red. El cuerpo de síntesis tiene 1,7M de parámetros, y se apoya en un frontend que utiliza pyopenjtalk-plus para el análisis fonético y el modelo tsqyomi (70M) para la predicción de lectura, que aporta una mejora de entonación descrita como "pequeña" y prescindible.

El entrenamiento se realizó sobre un corpus generado por el propio autor: unas 30.000 frases balanceadas de japonés con fonemas especializados de pyopenjtalk-plus. El dataset de audio es sintético, de aproximadamente 35 horas, producido con Qwen3-TTS más un LoRA de japonés y un LoRA de características de hablante de 4 parámetros. El autor indica explícitamente que evitó usar voces de referencia por motivos de derechos, de ahí que todo el material acústico sea sintético. No se mencionan fases de RLHF ni DPO, ni el número total de tokens de entrenamiento. El código de entrenamiento no se publicará según el autor.

## Capacidades

- Síntesis de voz a partir de texto en japonés, con inferencia rápida incluso en CPU.
- Lectura de textos que mezclan japonés e inglés de forma "razonablemente correcta".
- Análisis fonético mediante pyopenjtalk-plus en el frontend.
- Predicción de lectura y mejora de entonación mediante el modelo auxiliar tsqyomi (70M), de efecto limitado.
- Control de características de hablante mediante un LoRA de 4 parámetros en la generación del dataset (no se documenta como capacidad de inferencia del modelo publicado).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta capacidad multilingüe más allá del japonés y la lectura de términos en inglés.

## Casos de uso

- Lectura por voz en aplicaciones de escritorio o web sin GPU: el modelo de 1,7M de parámetros puede ejecutarse en CPU, lo que permite integrar TTS en clientes ligeros o entornos sin acelerador.
- Asistentes de lectura para contenidos en japonés: dado su soporte nativo de pyopenjtalk-plus, encaja en pipelines que ya usan esta herramienta para el análisis fonético y solo necesitan una capa de síntesis.
- Prototipado rápido de interfaces de voz en japonés: la licencia MIT y el tamaño reducido facilitan pruebas en entornos de desarrollo sin infraestructura dedicada.
- Generación de audio para pruebas automatizadas de sistemas de reconocimiento de voz: al ser un TTS ligero, permite producir clips de verificación en japonés a bajo coste computacional.
- Aplicaciones educativas de pronunciación del japonés: la lectura basada en fonemas de pyopenjtalk-plus y la mezcla con inglés permiten generar ejemplos de frases con terminología técnica.
- Sistemas embebidos o de borde con recursos limitados: el reducido número de parámetros hace viable la inferencia en dispositivos con poca memoria, siempre que se acepte la calidad descrita por el autor como "aceptable".
- Experimentación académica sobre TTS de bajo presupuesto: sirve como referencia para estudiar hasta dónde llega un modelo de 1,7M de parámetros con un frontend fonético bien diseñado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas objetivas (MOS, WER, RTF) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,7M de parámetros en el cuerpo principal y 70M en el modelo auxiliar, el modelo cabe holgadamente en memoria de sistema. No se publican cifras exactas.
- GPU recomendadas: no se especifican; el diseño está orientado a CPU, por lo que cualquier GPU moderna es más que suficiente.
- Cabe en GPU de consumo: sí, con enorme margen, dado el tamaño del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor publica una demo web y un repositorio de código en GitHub, que son las vías de uso previstas.
- Latencia y throughput estimados: no disponibles; el autor afirma inferencia rápida en CPU pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanezu TTS | 1,7M (+70M auxiliar) | No disponible | Japonés | MIT | Pesos en Hugging Face (repo de 0,0 GB), demo web y código en GitHub |
| Qwen3-TTS | No disponible | No disponible | No disponible | No disponible | Usado por el autor para generar el dataset sintético; no se dispone de ficha comparativa en la información proporcionada |
| Alternativas TTS japonesas de código abierto | No disponible | No disponible | Japonés | No disponible | No disponible |

No se dispone de datos verificables de otros modelos comparables en la información proporcionada; la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Calidad declarada por el autor como "aceptable", no de nivel producción; la entonación y el tamaño del modelo admiten mejora según sus propias notas.
- Dataset de entrenamiento completamente sintético, generado con Qwen3-TTS: puede heredar artefactos o sesgos acústicos del modelo generador.
- No se publica el código de entrenamiento, lo que dificulta la reproducibilidad y la auditoría del proceso.
- El repositorio de Hugging Face figura con 0,0 GB, por lo que la disponibilidad y el formato exacto de los pesos deben verificarse antes de integrarlo.
- Soporte limitado a japonés; la lectura de inglés se describe como "razonablemente correcta", sin garantías.
- No se documentan mecanismos de control de hablante, emoción ni prosodia en la inferencia publicada.
- Licencia MIT: permite uso comercial, pero al ser un proyecto personal sin mantenimiento comprometido, no hay garantías de soporte ni de corrección de errores.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de pronunciaciones incorrectas en términos ambiguos o extranjeros.

## Enlaces

- Hugging Face: https://huggingface.co/kaeru-shigure/hanezu-tts
- Demo: https://kaeru-shigure.github.io/hanezu-tts/
- Código: https://github.com/kaeru-shigure/hanezu-tts
- GitHub del autor: https://github.com/kaeru-shigure
- Contacto Discord: kaeru_dev
