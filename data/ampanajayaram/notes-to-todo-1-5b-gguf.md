# AmpanaJayaram/notes-to-todo-1.5B-GGUF

## Resumen

Notes to To-Do (1.5B, GGUF) es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct orientado a una tarea muy concreta: convertir notas desordenadas en listas de tareas (to-do) estructuradas en formato de checklist Markdown. Lo publica el usuario AmpanaJayaram en Hugging Face y se distribuye exclusivamente en formato GGUF cuantizado en Q4_K_M, pensado para ejecutarse en local con llama.cpp, Ollama o LM Studio.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros y una ventana de contexto heredada del modelo base. Su propuesta de valor es la privacidad y el coste cero: funciona en un portatil con unos 8 GB de RAM y sin GPU ni conexion a internet, de modo que las notas del usuario nunca salen de su equipo.

Es relevante en el contexto actual de modelos pequenos especializados que compiten con APIs en la nube para tareas acotadas. No obstante, conviene valorarlo con cautela: el ajuste se hizo con solo 36 ejemplos escritos a mano, el modelo es solo en ingles y la model card no publica resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); no se listan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de ~986 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. El metodo empleado fue QLoRA con rango r=16 durante 3 epocas, usando la libreria Unsloth sobre el modelo base cuantizado. El conjunto de entrenamiento consta de 36 ejemplos escritos a mano de pares nota a to-do, lo que supone un dataset extremadamente reducido incluso para una tarea de formato.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales; el modelo hereda el post-entrenamiento del Qwen2.5-1.5B-Instruct original. Tampoco se describen innovaciones tecnicas propias mas alla del propio ajuste. El resultado se exporta unicamente en GGUF Q4_K_M, con instrucciones de uso con plantilla Jinja (--jinja en llama.cpp) y un system prompt recomendado por el autor para forzar la salida en formato de checklist con "- [ ] ".

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Conversion de notas desordenadas en listas de tareas con formato de checklist Markdown ("- [ ] ").
- Extraccion de nombres, fechas y horas de las notas para incluirlos entre corchetes, segun el system prompt recomendado.
- Ejecucion local y offline en CPU, sin necesidad de GPU ni conexion a internet.
- Compatibilidad con endpoints de inferencia estandar (tag endpoints_compatible) y con el pipeline text-generation.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Gestion personal de tareas en el portatil: el usuario pega notas sueltas (por ejemplo, sobre una reparacion o una compra) y obtiene una checklist limpia sin enviar datos a la nube, aprovechando que el modelo cabe en ~1.5 GB de RAM.
- Automatizacion de bandeja de entrada de notas: integrar el modelo en un script local que procese archivos de notas o mensajes guardados y genere listas de tareas en Markdown para un gestor tipo Obsidian o Notion.
- Asistentes de productividad offline para entornos sin internet: equipos en zonas con conectividad limitada o con requisitos de privacidad estrictos pueden desplegarlo con Ollama o llama.cpp y procesar notas localmente.
- Prototipado de pipelines de extraccion estructurada: sirve como baseline barato para tareas de reformateo texto a lista antes de invertir en modelos mayores o en APIs de pago.
- Educacion y demos de IA local: por su tamano y su instalacion sencilla (ollama run o LM Studio), es util para ensenar inferencia local, cuantizacion GGUF y ajuste fino con QLoRA.
- Filtrado previo en aplicaciones de gestion de proyectos: generar borradores de tareas a partir de actas o notas de reunion en ingles que luego un humano revisa, reduciendo el trabajo manual de transcripcion.
- Uso en dispositivos con recursos modestos: al requerir unos 1.5 GB de RAM en Q4_K_M, puede ejecutarse en portatiles antiguos o mini-PC donde no caben modelos de 7B o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como MMLU, HumanEval, GSM8K ni evaluaciones especificas de la tarea de notas a to-do, y el ejemplo de salida aparece sin completar ("paste a real result from your notebook here").

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1.5 GB de RAM en cuantizacion Q4_K_M (tamano de archivo ~986 MB); el autor indica que funciona en un portatil con 8 GB de RAM.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU. Cualquier GPU consumer con 2 GB o mas de VRAM podria cargarlo, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos ~2 GB de VRAM, aunque no es el escenario previsto por el autor.
- Opciones de despliegue: Ollama (ollama run hf.co/AmpanaJayaram/notes-to-todo-1.5B-GGUF:Q4_K_M), LM Studio (buscar AmpanaJayaram/notes-to-todo), llama.cpp (llama-cli -hf ... --jinja). No se mencionan vLLM ni TGI, y al ser un unico GGUF Q4_K_M no hay variantes de cuantizacion alternativas publicadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Notes to To-Do 1.5B GGUF | ~1.5B | No disponible | GGUF Q4_K_M | Apache-2.0 | Ajuste fino para notas a to-do, solo ingles |
| Qwen2.5-1.5B-Instruct (base) | ~1.5B | No disponible | safetensors, GGUF (comunidad) | Apache-2.0 | Instrucciones generales, multilingue |
| Otros modelos pequenos de la familia Qwen2.5 (0.5B, 3B) | 0.5B-3B | No disponible | safetensors, GGUF | Apache-2.0 | Proposito general |

La comparativa se limita al modelo base y a variantes de la misma familia, ya que no se dispone de datos de benchmarks ni de otros ajustes finos equivalentes en la informacion proporcionada. Frente al Qwen2.5-1.5B-Instruct original, este ajuste sacrifica generalidad y multilingueismo a cambio de un formato de salida mas consistente para la tarea de notas a tareas, a costa de un dataset de entrenamiento muy pequeno.

## Limitaciones y advertencias

- Dataset de entrenamiento minimo (36 ejemplos): es probable que falle o pierda tareas en notas largas, ambiguas o muy desordenadas, tal como reconoce el autor.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion y de omision de tareas: al ser un modelo de 1.5B ajustado con pocos datos, puede inventar tareas o ignorar elementos de la nota; se recomienda revision humana.
- Contexto limitado en la practica: el autor indica que funciona mejor con notas cortas de unas pocas lineas; la longitud de contexto exacta no esta documentada en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo base y los datos de entrenamiento (36 ejemplos escritos a mano por el autor) deben verificarse si se redistribuye.
- Dependencia del system prompt: el rendimiento depende en gran medida del prompt de sistema recomendado; sin el, la salida puede no seguir el formato de checklist.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Un unico formato de cuantizacion (Q4_K_M): no hay variantes de mayor o menor precision publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AmpanaJayaram/notes-to-todo-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del autor: https://huggingface.co/AmpanaJayaram
- Ollama: https://ollama.com
- llama.cpp: no se proporciona enlace en la informacion disponible
- LM Studio: no se proporciona enlace en la informacion disponible
- Unsloth: no se proporciona enlace en la informacion disponible
