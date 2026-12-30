# ambitionmagician/drbrentallenjensen-homesteading

## Resumen

`drbrentallenjensen-homesteading` es un ajuste fino (LoRA) de Qwen/Qwen3-1.7B orientado a conocimiento historico de agricultura de subsistencia, huerta y pequena granja. Lo publica el investigador independiente Dr. Brent Allen Jensen dentro de su linea "Deep Archives" de Radical Blueprinting Research, en el repositorio `ambitionmagician/drbrentallenjensen-homesteading` de Hugging Face.

El modelo se entrena exclusivamente sobre tres libros de dominio publico de principios del siglo XX (Bolton Hall, Charles L. Goodrich y F. F. Rockwell), con un total de 202.911 palabras, y responde preguntas sobre construccion de suelo, seleccion de semillas, diseno de huerta, arboles frutales, ganado menor y conservacion de alimentos en el registro linguistico de esas fuentes.

Su relevancia es metodologica y de nicho: demuestra que un ajuste LoRA de 300 pasos sobre Qwen3-1.7B puede completarse de principio a fin en una NVIDIA Jetson Orin Nano de 4 GB, y publica un protocolo de evaluacion con preguntas retenidas (ultimo 15 % de cada libro) para comparar el modelo ajustado contra su base. Se distribuye en formato GGUF y es ejecutable con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B), ajuste fino LoRA sobre proyecciones q/v (r=8, alpha=16, adaptador en fp32) |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; el autor no la especifica) |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas del repo no detalladas en la informacion disponible); entrenamiento realizado sobre base NF4 4-bit (`unsloth/Qwen3-1.7B-bnb-4bit`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`); tamano del repositorio 1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y aplica un ajuste fino LoRA limitado a las proyecciones de query y value (rango 8, alpha 16, adaptador en fp32). El entrenamiento consistio en 300 pasos con batch efectivo de 8, tasa de aprendizaje 1.5e-4 con decaimiento coseno hasta 1.5e-5 y 20 pasos de warmup. El conjunto de datos consta de 1.267 filas: 1.139 pares pregunta-respuesta y 128 pasajes en bruto, generados a partir de los tres libros fuente.

Las fuentes son *Three Acres and Liberty* de Bolton Hall (81.216 palabras), *The First Book of Farming* de Charles L. Goodrich (63.346 palabras) y *Home Vegetable Gardening* de F. F. Rockwell (58.349 palabras), todos de dominio publico via Project Gutenberg. El formato de entrenamiento es de completado plano, no de chat: la entrada se presenta como `Instruction: {pregunta}` seguida de `Response:`. Todo el entrenamiento se ejecuto en una NVIDIA Jetson Orin Nano de 4 GB en diciembre de 2026.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre agricultura historica de subsistencia: construccion de suelo, estiercol y abonos, seleccion de semillas, practicas de siembra, diseno de huerta, cuidado de arboles frutales y ganado menor.
- Conservacion de alimentos segun metodos de la epoca.
- Terminologia y nomenclatura historica de aperos, variedades y practicas agrarias.
- Formato de completado plano con la plantilla `Instruction: {pregunta}` / `Response:`; no es un modelo afinado para formato de chat conversacional pese a la etiqueta `conversational` del Hub.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; la informacion disponible no las contempla.

## Casos de uso

- Consulta documental sobre horticultura historica: recuperar practicas descritas en Hall, Goodrich y Rockwell (por ejemplo, tamanos de maceta para acodado en maceta) citando el enfoque de la epoca. Adecuado por el ajuste especifico sobre esas tres obras y su registro linguistico.
- Investigacion historica y humanidades digitales: analizar como se formulaban recomendaciones agricolas a principios del siglo XX, usando el modelo como generador de respuestas en el estilo de las fuentes.
- Base para la creacion de un asistente local de huerta en una placa Jetson o un equipo domestico: el tamano de 1,1 GB en GGUF y la ejecucion via Ollama permiten inferencia sin GPU dedicada de gama alta.
- Prototipado de pipelines de evaluacion con preguntas retenidas: el autor publica su protocolo (retencion del 15 % final de cada libro) como plantilla replicable para validar ajustes finos de dominio sobre modelos pequenos.
- Recuperacion de vocabulario tecnico agrario en desuso: util como componente de busqueda o generacion en proyectos de digitalizacion de textos historicos de agricultura.
- Educacion y divulgacion con advertencia explicita: generar explicaciones historicas sobre metodos de cultivo con la salvedad de que no son consejo profesional actual.
- Referencia metodologica para ajuste fino en hardware de borde: reproducir el flujo LoRA de 300 pasos en 4 GB como caso de estudio para modelos de nicho.

## Benchmarks y rendimiento

El autor publica resultados sobre un examen sellado de 50 preguntas retenidas (ultimo 15 % de cada libro excluido del entrenamiento) medido con F1.

| Conjunto / modelo | Base F1 | Ajustado F1 |
|---|---|---|
| Global (modelo enviado, paso 225) | 0,181 | 0,256 |
| Goodrich — *The First Book of Farming* | 0,197 | 0,264 |
| Hall — *Three Acres and Liberty* | 0,183 | 0,277 |
| Rockwell — *Home Vegetable Gardening* | 0,162 | 0,220 |
| Brazo alternativo LFM2-1.2B (entrenado en la nube) | 0,164 | 0,217 |

Progresion por checkpoints en el mismo examen: paso 200 → 0,239; paso 225 → 0,256 (enviado); paso 275 → 0,248; paso 300 → 0,242. El umbral de aceptacion se fijo a priori en base + 0,05 y exigia que ningun libro quedase por debajo de su puntuacion base. No se publican cifras de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- Inferencia en GGUF: un repositorio de 1,1 GB; con cuantizacion de 4 bits el peso ronda los 1 GB y la VRAM necesaria es aproximadamente 1,5-2,5 GB incluyendo contexto.
- Cabe en GPU de consumo: tarjetas con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090 sin problema) y en hardware integrado. El propio autor lo opero sobre una Jetson Orin Nano de 4 GB durante el entrenamiento.
- GPU de clase centro de datos (A100, H100) no son necesarias; el modelo desaprovecharia su capacidad.
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-homesteading`) es la via documentada; tambien es compatible con llama.cpp y cualquier runtime GGUF. vLLM y TGI requeririan pesos en safetensors, no incluidos en el repositorio descrito.
- Latencia y throughput: no disponibles. Por el tamano (1,7 mil millones de parametros) se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el examen sellado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-homesteading | 1,72 B | No disponible | F1 0,256 (base 0,181) | Apache-2.0 | Hugging Face (GGUF), Ollama |
| LFM2-1.2B (brazo alternativo del mismo experimento) | 1,2 B | No disponible | F1 0,217 (base 0,164) | No disponible en la informacion | No indicada |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible en la informacion | F1 0,181 en el mismo examen | Apache-2.0 | Hugging Face |

La comparacion solo es valida dentro del examen propio del autor; no hay datos que permitan situarlo frente a otros modelos especializados en agricultura, que no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Contenido historicamente peligroso: los libros fuente incluyen remedios de la epoca (emulsion de keroseno, arseniato de plomo, verde de Paris y similares). El modelo puede reproducirlos; el autor advierte explicitamente de que son registro historico y no consejo actual.
- No es asesoramiento profesional: los metodos, ingredientes y supuestos de principios del siglo XX pueden incumplir normas de seguridad modernas.
- Riesgo de alucinacion relevante: el F1 en el examen sellado es 0,256, lo que indica una capacidad de recuperacion fiel limitada; cualquier dato critico debe verificarse contra fuentes primarias modernas.
- Solo ingles; sin soporte documentado para castellano ni otros idiomas.
- Formato de completado plano: fuera de la plantilla `Instruction: ... / Response:` el comportamiento no esta garantizado. Aunque el Hub lo etiqueta como `conversational`, no se ha entrenado como modelo de chat multi-turno.
- Dominio muy acotado a tres obras concretas; las preguntas fuera de ese corpus probablemente produzcan respuestas genericas o inventadas.
- Longitud de contexto no especificada por el autor; no debe asumirse la ventana completa de Qwen3-1.7B sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso de contenido historico potencialmente peligroso recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-homesteading
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Base de entrenamiento en 4 bits: https://huggingface.co/unsloth/Qwen3-1.7B-bnb-4bit
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Fuentes de dominio publico en Project Gutenberg: #4509 (*Three Acres and Liberty*, Bolton Hall), #16900 (*The First Book of Farming*, Charles L. Goodrich), #7123 (*Home Vegetable Gardening*, F. F. Rockwell) — https://www.gutenberg.org/ebooks/4509, https://www.gutenberg.org/ebooks/16900, https://www.gutenberg.org/ebooks/7123
- Modelos hermanos de la linea Deep Archives mencionados en la model card: `drbrentallenjensen-chocolate`, `drbrentallenjensen-candy`, `drbrentallenjensen-old-recipes`, `drbrentallenjensen-chocolate-granite`, `drbrentallenjensen-woodwork`, `drbrentallenjensen-metalwork`, `drbrentallenjensen-sewing` (bajo el mismo autor en Hugging Face y Ollama).
