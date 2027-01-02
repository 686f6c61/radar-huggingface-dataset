# Icodetools/Vulcan-1-coding-GGUF

## Resumen
Vulcan-1-Coder (GGUF) es una variante cuantizada en formato GGUF de un modelo de lenguaje de 2,5 mil millones de parámetros orientado a programación, razonamiento y matemáticas, desarrollado por el usuario Icodetools a partir de CherryPit 1.1/1.2-2B de DRUPEs. El modelo se ha obtenido mediante una técnica propia denominada "selección artificial en espacio entero" (Integer Space Artificial Selection), que no requiere entrenamiento desde cero ni clústeres de GPU: según el autor, el proceso se ejecutó en una GPU de 6 GB de VRAM en una sola tarde, generando varias decenas de variantes y seleccionando la mejor en competición.

Su relevancia radica en dos factores. Primero, demuestra que es posible exprimir capacidades latentes de un modelo base pequeño mediante selección y cuantización dirigida, en lugar de entrenar con más datos. Segundo, la distribución principal es un único fichero Q4_K_M de 1,56 GB que ocupa poca memoria y está pensado para ejecutarse en local con llama.cpp, LM Studio u Ollama, lo que lo hace accesible para portátiles y equipos de consumo. El autor advierte de que el Q4_K_M es el único cuantizado que funciona correctamente, porque el propio proceso de selección se realizó en ese espacio de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de CherryPit 1.2-2B, familia MiniCPM; sin confirmacion explicita en la informacion disponible) |
| Parametros totales | 2.516.756.480 (aprox. 2,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el uso de thinking se ha probado hasta 24K tokens generados |
| Tipos de cuantizacion | Q4_K_M (unico fichero recomendado); existieron Q8_0 y otros, retirados por ineficaces |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors "coming soon" segun el autor) |

## Arquitectura y entrenamiento
El modelo parte de CherryPit 1.2-2B (con CherryPit 1.1-2B como referencia de base en los metadatos), un transformer de 2,5B parámetros de la familia MiniCPM. Sobre esa base, Icodetools aplica un metodo de seleccion en espacio cuantizado: en lugar de entrenar con grandes volumenes de datos, explora variantes y elige, mediante una "liga" de evaluacion con preguntas propias, las combinaciones de pesos que mejor rinden en tareas de programacion, matematicas, agentes y razonamiento. Segun el autor, los elementos que faltaban en el modelo base se añadieron mediante parches y ejecuciones cortas de entrenamiento, solo para poder seleccionarlos despues.

El punto tecnico mas llamativo es que el proceso se realizo directamente sobre el fichero GGUF Q4_K_M, de modo que el modelo final esta optimizado para ese nivel de cuantizacion concreto. El autor señala que reclasificar ese fichero a otros tamaños (por ejemplo Q8) empeora los resultados, y lo atribuye al propio criterio de seleccion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. El fichero publicado, `Vulcan-1-Coder-Q4_K_M-league.gguf` (1,56 GB), corresponde a los pesos exactos que ganaron la liga de seleccion.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Programacion y resolucion de problemas de codigo, con enfasis declarado en preguntas de dificultad alta.
- Razonamiento matematico y de competicion: los benchmarks publicados son de AIME.
- Modo thinking (etiquetas think) activado en las evaluaciones, con generaciones de hasta 24K tokens.
- Razonamiento agente y de varios pasos: las preguntas de la liga de seleccion incluyeron tareas agenticas.
- Conocimiento general y razonamiento abstracto, evaluados dentro de la liga de seleccion.
- Ejecucion local mediante llama.cpp, LM Studio y Ollama.
- No se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Soporte multilingue limitado al ingles.

## Casos de uso
- Asistente de programacion en local para portatiles: el fichero Q4_K_M de 1,56 GB se ejecuta con llama.cpp u Ollama en equipos con 4-6 GB de VRAM o incluso solo CPU, y el modelo esta afinado para codigo y razonamiento en ese formato exacto.
- Autocompletado y generacion de funciones en editores (VS Code, Neovim) mediante LM Studio o llama.cpp como backend local, sin enviar codigo a servicios en la nube.
- Resolucion de problemas matematicos con modo thinking: en AIME 2026 obtuvo 23/30 con hasta 24K tokens de razonamiento, por lo que es util como tutor paso a paso para problemas de competicion.
- Prototipado de agentes y flujos de razonamiento multi-paso en entornos de investigacion, dado que el modelo fue seleccionado con preguntas agenticas de dificultad alta.
- Filtro o evaluador previo de preguntas de programacion en pipelines internos: puede clasificar y resolver ejercicios antes de escalar a un modelo grande, reduciendo coste y latencia.
- Uso embebido en aplicaciones de escritorio o dispositivos con recursos limitados, gracias al tamaño reducido y a la licencia Apache 2.0, que permite redistribucion.
- Investigacion sobre tecnicas de seleccion y cuantizacion: sirve como caso de estudio reproducible de mejora de un modelo base sin entrenamiento masivo.

## Benchmarks y rendimiento
Los datos publicados son exclusivamente de AIME, ejecutados por el autor con un arnes propio, sin herramientas y con el modelo cuantizado. Las cifras de AIME 2025 se midieron sobre un Q8_0 exportado de un BF16 anterior y estan pendientes de repeticion con el fichero actual.

| Benchmark | Resultado | Configuracion | Notas |
|---|---|---|---|
| AIME 2025 (run 1) | 21/30 = 70,0% | thinking, hasta 24K tokens, temperatura 1,0, 1 muestra, Q8_0 | Medido sobre el Q8_0 anterior, pendiente de repeticion |
| AIME 2026 (run 1) | 23/30 = 76,7% | thinking, hasta 24K tokens, temperatura 1,0, 1 muestra, Q4_K_M | Fichero de la liga, sin herramientas |
| AIME 2026 (run 2) | 21/30 = 70,0% | thinking, hasta 24K tokens, temperatura 1,0, 1 muestra, Q8_0 | Medido sobre el Q8_0 anterior, pendiente de repeticion |
| Liga de seleccion (interna) | Primer puesto | Q4_K_M, temperatura 1,0, puntuacion 0/0,5/1 | Preguntas propias (Claude, ChatGPT, DeepSeek y el autor), no benchmarks oficiales |

No se han publicado resultados de MMLU, HumanEval ni GSM8K. El autor indica que los benchmarks de codigo estan "quizas" proximos y que no se ha realizado un entrenamiento ni una evaluacion completa adicional tras la seleccion. El cuantizado Q4_K_M presenta un KL medio de 0,0615 y una concordancia top-1 del 91,6% frente al modelo en precision completa, sobre 40 muestras retenidas de 512 tokens.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 2-3 GB con Q4_K_M (fichero de 1,56 GB mas la cache KV), dependiendo de la longitud de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo RTX 3050 4 GB, GTX 1660, RTX 4060), y tambien en modo CPU.
- GPUs recomendadas: cualquiera con al menos 4-6 GB de VRAM; el propio autor indica que genero y probo el modelo en un portatil con GPU de 6 GB. Para contexto muy largo (hasta 24K tokens) se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF; la ficha incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo.
- Nota importante: el autor desaconseja usar cuantizaciones distintas de Q4_K_M porque el proceso de seleccion se hizo en ese formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Vulcan-1-Coder (Q4_K_M) | 2,5B | No disponible (pruebas hasta 24K tokens de thinking) | AIME 2026: 76,7% y 70,0% | Apache 2.0 | GGUF |
| CherryPit 1.2-2B (base) | 2,5B | No disponible | Base de la liga de seleccion; quedo por detras de Vulcan | No disponible | No disponible |
| CherryPit 1.1-2B (base declarada) | 2,5B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de 2-3B orientados a codigo (por ejemplo Qwen2.5-Coder de 1,5B o 3B, o los modelos de 1-3B de la familia Llama): la informacion proporcionada no incluye sus resultados ni especificaciones en esta fuente, por lo que no se ofrecen cifras que no esten verificadas en el material disponible.

## Limitaciones y advertencias
- Modelo en fase temprana: el propio autor advierte de que no se ha probado ni entrenado a fondo tras la seleccion y que puede presentar fallos, como generar secuencias de simbolos sin sentido.
- Cuantizado unico valido: el Q4_K_M es el unico fichero que funciona correctamente segun la documentacion; otras cuantizaciones se han retirado por degradar el rendimiento.
- Sin safetensors: la distribucion actual es solo GGUF; la version en safetensors esta anunciada como "proxima".
- Idioma: solo ingles; no se documenta soporte de castellano ni otros idiomas.
- Riesgo de alucinacion: al ser un modelo pequeno (2,5B) y sin evaluaciones exhaustivas, la probabilidad de invencion en conocimiento factual y en codigo, y la posibilidad de errores sintacticos, son destacables.
- Sesgos: no se documenta analisis de sesgos; la licencia Apache 2.0 no impone restricciones de uso comercial, pero no se proporcionan garantias de calidad ni soporte.
- Longitud de contexto: no se especifica la ventana oficial; las pruebas con thinking llegan a 24K tokens generados, lo que exige memoria adicional y puede degradar la coherencia en contextos muy largos.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero conviene conservar el aviso de licencia y verificar los terminos del modelo base si se reutiliza de forma derivada.
- Metodologia no publicada: la descripcion detallada de la tecnica de seleccion en espacio entero esta pendiente de publicacion, por lo que la reproducibilidad es limitada por ahora.
- Evaluacion parcial: los resultados de AIME 2025 y parte de AIME 2026 se midieron con Q8_0 y estan pendientes de repetir con el fichero Q4_K_M publicado; no hay benchmarks de codigo.

## Enlaces
- Modelo en Hugging Face (Icodetools): https://huggingface.co/Icodetools/Vulcan-1-coding-GGUF
- Modelo base CherryPit 1.2: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Modelo base CherryPit 1.1: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Analisis del Q4_K_M referenciado por el autor: https://huggingface.co/MisasAI/Vulcan-1-small-GGUF#analysis
- Imagen de la ficha y capturas de resultados AIME: incluidas en la model card del enlace de Hugging Face anterior
