# issai/foggen

## Resumen

FogGen es un modelo de lenguaje de 0,6 mil millones de parametros desarrollado por issai, obtenido mediante ajuste fino (fine-tuning) de Qwen/Qwen3-0.6B. Su proposito no es responder preguntas de forma autonoma, sino actuar como enrutador edge-cloud para preguntas de opcion multiple: el modelo genera primero un valor de confianza verbalizado (0,0, 0,25, 0,5, 0,75 o 1,0) y despues la respuesta. Si la confianza supera un umbral tau, la respuesta se queda en el dispositivo edge; si no, la consulta se deriva a un modelo cloud de mayor tamano (Qwen3-30B-A3B-Instruct-2507).

El checkpoint publicado corresponde a la ronda 14 (R14) de una cadena de entrenamiento continuo de 14 rondas sobre siete dominios: finanzas, ciencia, programacion, derecho, matematicas, cultura kazaja y medicina. En cada ronda, el modelo actual responde 8 veces a cada nueva pregunta de entrenamiento y el numero de aciertos determina la etiqueta de confianza con la que se entrena. La innovacion principal es el uso de confianza verbalizada como senal de enrutamiento, lo que permite reducir el coste de inferencia en la nube sin sacrificar demasiada precision.

Es relevante ahora porque propone una alternativa practica al enrutamiento basado en clasificadores externos o en incertidumbre de logits: un modelo pequeno que cabe en hardware modesto y que decide por si mismo cuando necesita ayuda de un modelo mayor. Su licencia Apache 2.0 y su base Qwen3 lo hacen facilmente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA sobre Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) y kazajo (kk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

FogGen parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 596 millones de parametros. El ajuste fino se realiza con LoRA de rango 16, alpha 32, aplicado a todas las capas lineales, con tasa de aprendizaje 5e-5, 2 epocas por ronda y precision bf16. La cadena de entrenamiento consta de una ronda inicial R0 (buffer de calibracion de 1.800 filas) y 14 rondas R1-R14, una por dominio. Cada ronda usa 1.800 filas: hasta 300 filas nuevas del dominio correspondiente, 60 filas de repeticion (replay) por cada dominio anterior y las filas del buffer R0.

La innovacion tecnica clave es el etiquetado de confianza: para cada pregunta nueva, el modelo en curso la responde 8 veces con temperatura 0,7; el numero de respuestas correctas se mapea a uno de cinco valores discretos (0, 0,25, 0,5, 0,75, 1). El modelo se entrena para emitir primero esa confianza verbalizada y despues la letra de la opcion. En inferencia, un umbral tau (por defecto 0,5) decide si la respuesta se queda en el edge o se enruta al modelo cloud Qwen3-30B-A3B-Instruct-2507. Los datos de entrenamiento y evaluacion provienen de los datasets issai/foggen-data e issai/KazCulture, generados con el modelo cloud.

## Capacidades

- Generacion de texto en formato estructurado: emite "Confidence: <valor>" y "Final answer: <letra>" de forma consistente.
- Razonamiento sobre preguntas de opcion multiple en siete dominios: finanzas, ciencia, programacion, derecho, matematicas, cultura kazaja y medicina.
- Confianza verbalizada calibrada: el modelo estima su propia probabilidad de acierto en cinco niveles discretos.
- Enrutamiento edge-cloud: la salida de confianza se usa directamente para decidir si derivar la consulta a un modelo mayor.
- Capacidades multilingues limitadas a ingles y kazajo.
- Soporte de modo sin razonamiento explicito: la plantilla de chat se usa con `enable_thinking=False` y el modelo no debe emitir etiquetas think.
- No se documentan capacidades de tool calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Enrutamiento edge-cloud en aplicaciones moviles: el modelo se ejecuta en el dispositivo y solo envia a la nube las consultas con confianza inferior a tau, reduciendo coste y latencia media en torno al 21% de consultas derivadas en la evaluacion R14.
- Sistemas de Q&A educativo con opcion multiple: el modelo responde preguntas de examen y marca su confianza, lo que permite al sistema pedir ayuda a un modelo mayor solo cuando el edge no esta seguro.
- Clasificacion y triaje de consultas en finanzas, derecho o medicina: el modelo actua como primera capa que decide si la consulta puede resolverse localmente o requiere un modelo cloud especializado.
- Atencion al cliente con preguntas cerradas: en dominios con respuestas de opcion multiple (formularios, encuestas, seleccion de categoria), el modelo resuelve localmente y deriva los casos dudosos.
- Evaluacion de calibracion en investigacion: el modelo sirve como banco de pruebas para estudiar confianza verbalizada y enrutamiento basado en incertidumbre.
- Despliegue en dispositivos con recursos limitados: con 596 millones de parametros y pesos en safetensors, cabe en GPUs de consumo y en entornos edge, actuando como filtro previo a un modelo cloud.
- Aplicaciones en kazajo: el modelo mantiene un rendimiento alto en cultura kazaja (90,9% edge only en la evaluacion R14), lo que lo hace util para consultas locales en ese idioma.

## Benchmarks y rendimiento

Resultados de R14 con tau = 0,5 sobre 16.217 preguntas de evaluacion (claves corregidas de issai/foggen-data). La precision del sistema cuenta la respuesta edge en consultas retenidas y la respuesta cloud en consultas enrutadas.

| Dominio | Preguntas | Solo cloud | Solo edge | Enrutamiento aleatorio | FogGen | Enrutadas a cloud |
|---|---|---|---|---|---|---|
| Finanzas | 4.425 | 92,3% | 62,3% | 68,7% | 73,9% | 21,5% |
| Ciencia | 1.742 | 93,6% | 61,4% | 67,9% | 72,2% | 20,1% |
| Programacion | 1.762 | 93,5% | 64,8% | 70,1% | 75,0% | 18,6% |
| Derecho | 1.846 | 87,7% | 57,1% | 63,2% | 67,0% | 19,8% |
| Matematicas | 1.703 | 95,5% | 46,6% | 69,5% | 77,0% | 46,8% |
| Cultura kazaja | 1.317 | 96,2% | 90,9% | 90,9% | 91,5% | 1,1% |
| Medicina | 1.840 | 88,9% | 57,4% | 63,8% | 68,5% | 20,2% |
| Media | | 92,5% | 62,9% | 70,6% | 75,0% | 21,2% |

FogGen supera al enrutamiento aleatorio en 4,4 puntos en R14 y en 5,6 puntos de media entre las rondas 1 y 14. El error de calibracion esperado medio es de 8,3 en R14. Frente a las claves almacenadas de la primera version, R14 alcanza 65,0% frente al 63,0% del enrutamiento aleatorio. El script `evaluate.py` de issai/foggen-data reproduce estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 596 millones de parametros, en bf16 ocupa aproximadamente 1,2 GB de pesos, y en cuantizacion de 8 bits o 4 bits cabe por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bf16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para el modelo edge.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan recetas para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FogGen (issai/foggen) | 596 M | No disponible | Enrutador edge-cloud con confianza verbalizada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 596 M | No disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |
| issai/foggen-qwen3-1.7b | No disponible | No disponible | Misma cadena de enrutamiento con Qwen3-1.7B | No disponible | Hugging Face |
| issai/foggen-gemma3-1b | No disponible | No disponible | Misma cadena de enrutamiento con Gemma3-1B | No disponible | Hugging Face |
| issai/foggen-gemma3-270m | No disponible | No disponible | Misma cadena de enrutamiento con Gemma3-270M | No disponible | Hugging Face |

Los checkpoints hermanos de issai permiten comparar el mismo metodo de enrutamiento sobre bases de distinto tamano (Qwen3-1.7B, Gemma3-1B y Gemma3-270M). No se dispone de datos de benchmarks de esos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en preguntas de opcion multiple con formato fijo; no es un asistente generalista.
- La confianza verbalizada puede estar mal calibrada: el error de calibracion esperado medio es de 8,3 en R14, y una confianza no parseable se enruta a cloud por defecto.
- El rendimiento edge-only es bajo en matematicas (46,6%) y derecho (57,1%), por lo que el enrutamiento es imprescindible en esos dominios.
- La evaluacion usa claves corregidas de issai/foggen-data que excluyen 1.582 items cuya clave no pudo corregirse; los resultados pueden variar con otras claves.
- Idiomas limitados a ingles y kazajo; no se documenta soporte para castellano.
- El modelo no debe emitir etiquetas think; su uso con plantillas que activen razonamiento explicito puede degradar el formato de salida.
- Aunque la licencia es Apache 2.0, el uso en produccion debe validar la calibracion de la confianza con datos propios y fijar tau de forma empirica.
- No se documentan sesgos especificos ni riesgos de alucinacion mas alla de los propios de un modelo de 0,6B; la evaluacion se limita a opcion multiple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issai/foggen
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/issai/foggen-data
- Dataset de cultura kazaja: https://huggingface.co/datasets/issai/KazCulture
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo cloud: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Checkpoint hermano Qwen3-1.7B: https://huggingface.co/issai/foggen-qwen3-1.7b
- Checkpoint hermano Gemma3-1B: https://huggingface.co/issai/foggen-gemma3-1b
- Checkpoint hermano Gemma3-270M: https://huggingface.co/issai/foggen-gemma3-270m
- Checkpoint con tareas abiertas: https://huggingface.co/issai/foggen-r15-oe
- Paper (IEEE Transactions on Mobile Computing, 2026): https://doi.org/10.1109/TMC.2026.3758658
