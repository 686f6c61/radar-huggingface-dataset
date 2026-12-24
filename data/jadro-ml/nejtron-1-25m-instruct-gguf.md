# Jadro-ML/Nejtron-1-25M-Instruct-GGUF

## Resumen
Nejtron-1-25M-Instruct-GGUF es la distribucion en formato GGUF del modelo Jadro-ML/Nejtron-1-25M-Instruct, un modelo de chat extremadamente pequeno (24,6 millones de parametros) desarrollado por Jadro ML. Se ha entrenado desde cero sobre cuentos infantiles sencillos y posteriormente se ha afinado sobre unos 20.000 dialogos simples en ingles, lo que le permite saludar, responder preguntas basicas, dar consejos simples y contar historias cortas.

La relevancia de este lanzamiento no esta en la capacidad bruta, sino en la disponibilidad: el repositorio GGUF ofrece todas las variantes de cuantizacion que soporta llama.cpp, desde F16 (49,5 MB) hasta IQ1\_S (7,4 MB), permitiendo ejecutar un modelo conversacional en navegador (el chat de chat.jadroml.com usa el archivo Q4\_K\_M), en moviles o en CPU sin GPU. El modelo base esta asociado al paper arXiv:2305.07759 (TinyStories), lo que enmarca su entrenamiento en la linea de investigacion sobre modelos de lenguaje que aprenden gramatica y coherencia a partir de corpus sinteticos de cuentos.

El repositorio ocupa 0,4 GB en el Hub y registra 2.942 descargas. La licencia Apache-2.0 permite uso comercial y modificaciones sin restricciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de tipo decoder-only (arquitectura derivada de TinyStories, arXiv:2305.07759) |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (16,1 bpw), Q8\_0 (8,6), Q6\_K (6,6), Q5\_K\_M (5,8), Q5\_K\_S (5,8), Q5\_1 (6,2), Q5\_0 (5,8), Q4\_K\_M (5,1), Q4\_K\_S (5,0), Q4\_1 (5,3), Q4\_0 (4,9), IQ4\_NL (4,9), IQ4\_XS (4,7), Q3\_K\_L (4,7), Q3\_K\_M (4,4), Q3\_K\_S (4,0), IQ3\_M (4,2), IQ3\_S (4,0), IQ3\_XS (3,9), IQ3\_XXS (3,5), Q2\_K (3,6), Q2\_K\_S (3,4), Q2\_0 (3,1, roto), IQ2\_M (3,2), IQ2\_S (3,1), IQ2\_XS (2,9), IQ2\_XXS (2,8), IQ1\_M (2,5), IQ1\_S (2,4), Q1\_0 (2,1, roto) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original esta disponible en el repositorio Jadro-ML/Nejtron-1-25M-Instruct |

## Arquitectura y entrenamiento
El modelo sigue la linea de los modelos decoder-only entrenados sobre TinyStories: un transformer pequeno inicializado desde numeros aleatorios, entrenado para predecir el siguiente token sobre cuentos infantiles sencillos. La model card describe el proceso como "leer historias e intentar adivinar la siguiente palabra, una y otra vez", con actualizaciones de pesos por cada error, y senala que el modelo base escribe historias simples de forma comparable a otros modelos entrenados en cuentos y mejor que GPT-2 en una evaluacion a ciegas.

Tras la fase base se aplico un afinado de instrucciones sobre aproximadamente 20.000 dialogos simples en ingles, lo que da lugar a la variante Instruct. Las cuantizaciones GGUF (salvo F16 y Q8\_0) se generaron con una importance matrix calculada sobre 1.500 de los dialogos de entrenamiento. La tabla de tokens se mantiene en alta precision en todas las variantes, de modo que los bits por peso efectivos son superiores a los que sugiere el nombre del tipo de cuantizacion. La plantilla de chat esta incluida en los archivos, las respuestas se detienen en el token de fin de turno y el prompt no lleva token de inicio de secuencia (`<s>`), siguiendo la convencion de entrenamiento. Las etiquetas think no se mencionan en la informacion disponible.

## Capacidades
- Generacion de texto conversacional: saludos, respuestas a preguntas simples y consejos sencillos en ingles.
- Narracion de cuentos cortos, heredada del entrenamiento TinyStories.
- Chat multi-turno basico mediante la plantilla incluida en los archivos GGUF.
- Capacidad de "chat" preservada en cuantizaciones muy bajas: segun el autor, todo hasta IQ2\_XXS sigue conversando correctamente; IQ1\_M e IQ1\_S escriben frases pero pierden la identidad.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Demos de chat en navegador: los archivos Q4\_K\_M (15,7 MB) se ejecutan dentro del navegador mediante llama.cpp o WebAssembly, como demuestra el propio chat de Jadro ML, sin instalacion y sin servidor.
- Educacion e investigacion sobre modelos pequenos: permite estudiar loss de validacion, escalado y efectos del corpus en modelos de 24,6M de parametros con coste computacional minimo y licencia permisiva.
- Pruebas de cuantizacion: el repositorio cubre todos los tipos de llama.cpp, por lo que sirve como banco de pruebas para medir degradacion de calidad por eje de cuantizacion en un modelo muy pequeno donde la tabla de tokens tiene un peso relativo alto.
- Aplicaciones embebidas y IoT: con 7,4 MB (IQ1\_S) o 10,4 MB (Q2\_K\_S) el modelo cabe en microcontroladores o dispositivos con poca memoria para generar textos o mensajes muy breves.
- Generacion de cuentos infantiles simples: el modelo hereda de TinyStories la capacidad de producir narraciones cortas coherentes, util para prototipos de contenido didactico en ingles.
- Evaluacion de plantillas de chat y pipelines de inferencia: servir como modelo "smoke test" en integraciones de llama.cpp, LM Studio u Ollama antes de pasar a modelos mayores.
- Clientes ligeros de escritorio: archivos de 15-16 MB que se cargan instantaneamente en ordenador sin GPU, utiles para tests de interfaz de chat o de cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye graficas (validation loss, calidad de cuentos evaluada a ciegas, y puntuaciones de HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) pero sin valores numericos en el texto; el autor indica que, en la mayoria de benchmarks estandar, los modelos base puntuan cerca de adivinar al azar, y que en chat el modelo se queda atras respecto a comparables (evaluacion manual de 30 preguntas por modelo Instruct).

## Requisitos de hardware
- VRAM estimada para inferencia: desde unos 7,4 MB de pesos (IQ1\_S) hasta 49,5 MB (F16); con overhead de contexto y runtime, el consumo real es de decenas de MB.
- GPU recomendadas: cualquier GPU consumer es sobrada; el modelo esta disenado para CPU y navegador.
- Cabe en cualquier GPU consumer (GTX, RTX, integradas) y en moviles y navegadores via WebAssembly.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (por el tag `llama.cpp` y `endpoints_compatible`) y ejecucion en navegador como en chat.jadroml.com.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con este tamano la generacion es practicamente inmediata en CPU.

## Comparativa con modelos similares
No se dispone de datos numericos de los modelos comparables en la informacion proporcionada; la model card solo cita comparaciones cualitativas y graficas frente a otros modelos pequenos de historias (incluido GPT-2) y frente a modelos de chat en una evaluacion ciega.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct-GGUF | 24,6M | No disponible | Apache-2.0 | GGUF (30 variantes) | Entrenado en TinyStories y afinado en ~20.000 chats |
| GPT-2 | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible | Citado en la model card: Nejtron base escribe historias simples mejor que GPT-2 |
| Otros modelos pequenos de historias | No disponible | No disponible | No disponible | No disponible | Evaluados en grafica a ciegas, sin cifras en el texto |

## Limitaciones y advertencias
- Conocimiento del mundo muy limitado: el propio autor senala que en la mayoria de benchmarks estandar los modelos base puntuan cerca de adivinar al azar.
- En chat rinde por debajo de otros modelos comparables, segun la evaluacion manual de 30 preguntas por modelo Instruct.
- Riesgo alto de alucinacion y de perdida de coherencia en hechos: el corpus de entrenamiento es de cuentos infantiles y dialogos simples, no de datos factuales.
- Solo ingles; no hay soporte multilingue documentado, por lo que el uso en castellano producira resultados pobres.
- Longitud de contexto no documentada: no debe asumirse una ventana amplia; el modelo procede de un regimen de cuentos cortos.
- Cuantizaciones extremas rotas: Q2\_0 produce "word salad" y Q1\_0 repite una palabra; IQ1\_M e IQ1\_S pierden la identidad ("I am the Mosk Cloud"); IQ2\_XXS mezcla hechos pequenos. El autor recomienda F16, Q8\_0, Q5\_K\_M y Q4\_K\_M.
- No hay informacion sobre sesgos, filtros de contenido ni evaluaciones de seguridad; no es adecuado para produccion en atencion al cliente, sanidad, legal o cualquier tarea con requisitos factuales.
- Los archivos no anteponen token `<s>` al prompt: una integracion que lo anada con un runtime distinto puede alterar el comportamiento respecto al entrenamiento.
- Licencia Apache-2.0: permite uso comercial sin restricciones practicas, incluyendo modificacion y redistribucion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Chat en navegador: https://chat.jadroml.com
- Paper TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Recursos graficos del repositorio: training-light.png, stories-light.png, benchmarks-light.png, quality_size-light.png y nejtron-1-light.webp (en `assets/` del repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
