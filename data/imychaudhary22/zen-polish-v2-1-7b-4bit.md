# imYChaudhary22/zen-polish-v2-1.7b-4bit

## Resumen

Kanso Koi 0.8 (publicado originalmente como ZenPolish v2) es un modelo de lenguaje especializado en la mejora de texto dictado, desarrollado por ZenVoice (BuilderHelm AI) y publicado bajo el identificador `imYChaudhary22/zen-polish-v2-1.7b-4bit`. Su funcion es tomar la salida cruda de un motor de reconocimiento automatico del habla (ASR), sin puntuacion ni mayusculas y con muletillas, y devolver texto limpio y bien formateado: puntuacion, mayusculas, eliminacion de rellenos y conversion de numeros, fechas y horas expresadas oralmente a su forma escrita.

El modelo parte de Qwen3-1.7B, sobre el que se aplica un ajuste fino mediante LoRA que despues se fusiona y se cuantiza a 4 bits. El resultado son 1.720.574.976 parametros en formato MLX safetensors (934 MB), pensado para ejecutarse integramente en local sobre Apple Silicon, sin enviar datos a la nube. La licencia es Apache-2.0, heredada del modelo base.

Es relevante por su enfoque vertical: no compite como modelo generalista, sino que resuelve una tarea concreta de postprocesado de dictado con metricas propias de evaluacion (WER, exact match, F1 de puntuacion). El autor lo marca como retirado en favor de Kanso-Koi-1.0 y Kanso-Satori-1.0, por lo que su interes actual es historico o para builds antiguas de ZenVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino LoRA fusionado y cuantizado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | ingles (el autor indica enfoque en ingles; v3 ampliara cobertura) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (934 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B. Sobre esa base se entrena un adaptador LoRA con `mlx-lm`, que posteriormente se fusiona con los pesos originales y se cuantiza a 4 bits para su ejecucion en MLX. El pipeline de entrenamiento, documentado en el repositorio de ZenVoice bajo `training/`, incluye un noisificador que degrada texto limpio a forma oral (muletillas, numeros hablados, ausencia de puntuacion), constructores de pares sinteticos y reales a partir de ASR, conjuntos de evaluacion congelados y un arnes de validacion (gate harness).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El prompt de sistema exacto utilizado se encuentra en `training/common.py` del repositorio de ZenVoice, y el modelo se invoca con formato ChatML y el modo de razonamiento desactivado (etiquetas think deshabilitadas).

## Capacidades

- Formateo de texto dictado: restauracion de puntuacion, mayusculas y separacion en frases.
- Eliminacion de muletillas y rellenos propios del habla espontanea.
- Conversion de numeros, fechas, horas y porcentajes expresados oralmente a su forma escrita.
- Correccion de mayusculas con una precision reportada del 94,2 % en el conjunto de evaluacion sintetico.
- Generacion de texto conversacional basica (pipeline `text-generation`).
- Ejecucion integra en local sobre Apple Silicon mediante MLX, sin conexion a servicios externos.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Postprocesado de dictado en macOS: integrado en la aplicacion ZenVoice, recibe la transcripcion cruda del ASR y devuelve texto listo para pegar en un editor, correo o documento. Su tamano de 934 MB y su ejecucion en MLX lo hacen adecuado para correr en local en un Mac sin GPU dedicada.
- Limpieza de transcripciones de reuniones: tras un motor ASR, el modelo anade puntuacion y mayusculas y elimina muletillas, reduciendo el trabajo manual de edicion sobre actas y notas.
- Normalizacion de fechas y horas en notas: convierte expresiones habladas como "el martes a las tres y media" en su forma escrita, util en agendas y sistemas de recordatorios.
- Preprocesado para pipelines de NLP: al mejorar la puntuacion y la capitalizacion, facilita tareas posteriores de segmentacion, analisis sintactico o busqueda sobre texto transcrito.
- Prototipado de asistentes de voz en local: sirve como etapa de formateo en arquitecturas de dictado o asistentes que deben mantener los datos en el dispositivo por privacidad.
- Evaluacion de tecnicas de ajuste fino: su receta documentada (noisificador, pares sinteticos y reales, conjuntos congelados) resulta util como referencia para quien quiera entrenar modelos de postprocesado ASR similares.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre conjuntos de evaluacion congelados de ZenVoice, decodificacion greedy y comparados con Qwen3-1.7B-Instruct original bajo el mismo prompt.

Conjunto sintetico de 300 filas:

| Metrica | Koi 0.8 | Base original |
|---|---|---|
| WER | 5,0 % | 10,1 % |
| Exact match | 20,3 % | 11,3 % |
| F1 de puntuacion | 0,391 | 0,143 |
| Tasa de contenido nuevo (alucinacion) | 3,1 % | 4,3 % |
| Precision de mayusculas | 94,2 % | 89,9 % |

Banco de entrada real limpia (120 filas):

| Metrica | Koi 0.8 | Base original |
|---|---|---|
| WER | 7,6 % | 11,0 % |
| Exact match | 7,5 % | 5,0 % |

El autor senala que el WER es peor sobre entrada limpia que sobre entrada ruidosa tipo ASR (7,6 % frente a 5,0 %), y que el entrenamiento con mezcla de identidad en v3 corrige esa brecha.

## Requisitos de hardware

- VRAM equivalente: los pesos ocupan 934 MB en 4 bits; en Apple Silicon se comparten con la memoria unificada del sistema.
- GPU recomendadas: Apple Silicon (serie M) con MLX; el modelo esta disenado para ejecucion en el dispositivo.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA en la informacion disponible.
- Opciones de despliegue: libreria `mlx` / `mlx-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanso Koi 0.8 (este) | 1,72 B | no disponible | Formateo de dictado | Apache-2.0 | Retirado; pesos disponibles |
| Kanso Koi 1.0 | no disponible | no disponible | Formateo de dictado | Apache-2.0 | Recomendado por el autor |
| Kanso Satori 1.0 | no disponible (variante 4B en desarrollo) | no disponible | Formateo de dictado | Apache-2.0 | Recomendado por el autor |
| Qwen3-1.7B-Instruct | 1,7 B | no disponible | Modelo generalista | Apache-2.0 | Disponible |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de benchmarks de las alternativas mas alla de la comparacion con el modelo base incluida en la model card.

## Limitaciones y advertencias

- Modelo retirado: el autor recomienda migrar a Kanso-Koi-1.0 o Kanso-Satori-1.0.
- Enfoque en ingles: la cobertura multilingue se anuncia para v3, no para esta version.
- Puntos debiles documentados: reescritura de correos electronicos y URL, cantidades de dinero expresadas oralmente y reparacion de homofonos.
- Riesgo de alucinacion: aunque el modelo esta disenado para no anadir contenido, la tasa de contenido nuevo reportada es del 3,1 %, no nula.
- Rendimiento inferior sobre entrada limpia en comparacion con entrada ruidosa tipo ASR.
- Dependencia de la plataforma: requiere MLX y Apple Silicon; no hay pesos en GGUF ni soporte documentado para otras plataformas.
- Licencia Apache-2.0: permite uso comercial, pero se hereda del modelo base Qwen3-1.7B y debe respetarse la atribucion correspondiente.
- No se documentan sesgos especificos ni limites de contexto en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imYChaudhary22/zen-polish-v2-1.7b-4bit
- Organizacion BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Kanso-Koi-1.0: https://huggingface.co/BuilderHelm/Kanso-Koi-1.0
- Kanso-Satori-1.0: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Pagina de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
