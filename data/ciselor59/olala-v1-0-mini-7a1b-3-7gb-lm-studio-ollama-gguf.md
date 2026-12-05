# ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo transformer desarrollado por OVHai LLM (OVHcloud) y publicado bajo licencia Apache 2.0. Esta ficha describe la cuantización GGUF independiente realizada por el usuario ciselor59 bajo la marca Ciselor, que reduce el modelo original de 13,59 GB en bf16 a un fichero de 3,72 GB manteniendo una fidelidad del 88,8 % en coincidencia de token top-1 respecto al modelo sin cuantizar. El modelo base cuenta con 6.775.272.608 parámetros reales (según safetensors) y la nomenclatura "7A1B" sugiere un esquema de mezcla de expertos con aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos por token, aunque la model card no detalla la arquitectura interna.

La relevancia de esta variante reside en su receta de cuantización por tensor (imatrix), que supera en fidelidad a ficheros hasta un 53 % más grandes y ofrece un 4 % más de velocidad de generación que el Q5_K_M oficial de OVHcloud. Incluye además una plantilla de chat v4 que reduce un 44 % los tokens generados sin incrementar errores. Una advertencia crítica: requiere el fork de llama.cpp de OVHcloud, ya que el llama.cpp estándar, LM Studio y Ollama no pueden cargar la arquitectura `olala` todavía.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `olala`, requiere fork de llama.cpp de OVHcloud); nomenclatura 7A1B sugiere MoE |
| Parámetros totales | 6.775.272.608 |
| Parámetros activos | no disponible (la nomenclatura sugiere ~1B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con receta mixta por tensor (imatrix); fichero de 3,72 GB |
| Idiomas soportados | no disponible (la benchmark incluye pruebas en francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes: plantilla original y plantilla v4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de OVHai LLM con 6.775 millones de parámetros en bf16 (13,59 GB). La nomenclatura "7A1B" es coherente con una arquitectura de mezcla de expertos (MoE) de aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos, si bien la model card no proporciona detalles sobre número de expertos, tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución técnica de esta ficha es la cuantización: ciselor59 diseñó una receta que asigna un formato de cuantización distinto a cada tensor, verificada y reconstruible con el propio `llama-quantize` de OVHcloud. La plantilla de chat v4 introduce un parámetro `reasoning_effort` con valores `low` (por defecto), `medium` y `high`; el valor `none` provocó bucles en las pruebas del autor. Los pesos son idénticos byte a byte entre las variantes con plantilla original y v4.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`low`, `medium`, `high`).
- Resolución de problemas matemáticos y lógicos (la benchmark de 40 preguntas incluye matemáticas, lógica y hechos verificables).
- Generación de código (incluido en el conjunto de evaluación del autor).
- Seguimiento de instrucciones y capacidad de rechazar inventar información.
- Capacidades multilingües, con francés verificado en la benchmark.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la plantilla usa etiquetas think para el razonamiento.

## Casos de uso

- Despliegue en CPU para asistentes conversacionales: con 3,72 GB y 23,3 tokens/s en un Intel i7-9750H de 6 hilos, es viable ejecutar el modelo en portátiles sin GPU para chat de propósito general.
- Prototipado rápido en LM Studio u Ollama: mediante el adaptador Ciselor (descarga automática del modelo y comando `CONNECT_OLLAMA`), un desarrollador puede tener un chatbot funcional en minutos sin gestionar dependencias manualmente.
- Evaluación de modelos MoE en hardware limitado: al ocupar menos de 4 GB, permite experimentar con arquitecturas de mezcla de expertos en máquinas con 8 GB de RAM.
- Generación de código asistida en local: el modelo aborda tareas de código en la benchmark del autor y puede integrarse en editores mediante el fork de llama.cpp como backend.
- Razonamiento matemático y lógico con coste controlado: el parámetro `reasoning_effort` permite ajustar la profundidad de razonamiento según la tarea, reduciendo tokens en consultas simples.
- Procesamiento por lotes en servidores sin GPU: la velocidad de 23,3 tokens/s en CPU y la reducción del 44 % de tokens con la plantilla v4 abaratan el coste por consulta en pipelines de clasificación o extracción de información.
- Investigación sobre cuantización: la receta por tensor es reproducible y sirve como referencia para estudiar el equilibrio entre tamaño, fidelidad y velocidad en modelos MoE.

## Benchmarks y rendimiento

Resultados de la benchmark de 40 preguntas del autor (temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, llama.cpp de OVHcloud, CPU Intel i7-9750H con 6 hilos):

| Configuración | Correctas | Erróneos | Bucles de repetición | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Métricas adicionales del autor: fidelidad del 88,8 % de coincidencia top-1 respecto a bf16 (frente al 85,2 % de un Q4_K_M de terceros), velocidad de 23,26 ± 0,06 tokens/s frente a 22,34 ± 0,14 del Q5_K_M oficial, y perplejidad medida con `llama-perplexity` sobre wikitext-2 test (valor numérico no detallado en la información disponible). El autor advierte que son indicaciones, no estadísticas, al ser una sola ejecución por pregunta.

## Requisitos de hardware

- VRAM/RAM estimada: 3,72 GB para el fichero GGUF, más overhead de contexto; viable en sistemas con 8 GB de RAM.
- GPU recomendadas: no disponible; el autor solo documenta ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con 6 GB o más de VRAM, aunque no está verificado en la información proporcionada.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (`github.com/OVHai-LLM/llama.cpp`); LM Studio y Ollama estándar no cargan la arquitectura `olala` y los botones "Use this model" de Hugging Face no funcionan.
- Latencia y throughput: 23,26 tokens/s en generación y procesamiento de prompt equivalente al Q5_K_M oficial, medido con `llama-bench` en CPU (Intel i7-9750H, 6 hilos, 5 ejecuciones, 128 tokens).

## Comparativa con modelos similares

| Modelo | Tamaño | Fidelidad top-1 vs bf16 | Velocidad (CPU) | Licencia |
|---|---|---|---|---|
| Ciselor 3.7G v4 | 3,72 GB | 88,8 % | 23,26 tokens/s | Apache 2.0 |
| OVHcloud Q5_K_M oficial | 5,99 GB | 92,2 % | 22,34 tokens/s | Apache 2.0 |
| Q4_K_M de terceros | 5,69 GB | 85,2 % | no disponible | Apache 2.0 |
| Receta compacta documentada por OVHcloud | 4,27 GB | 85,2 % | no disponible | Apache 2.0 |

No se dispone de comparación con modelos de otros fabricantes de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Requiere el fork de llama.cpp de OVHcloud: el llama.cpp estándar, LM Studio y Ollama no cargan la arquitectura `olala` a fecha de diciembre de 2026; los botones de despliegue automático de Hugging Face no funcionan.
- El modelo base presenta bucles de repetición con decodificación greedy a temperatura 0, incluso en bf16; el valor `reasoning_effort: none` también provocó bucles en las pruebas del autor.
- La benchmark del autor es de 40 preguntas con una sola ejecución cada una: los resultados son indicativos y no estadísticamente significativos.
- Dos respuestas erróneas documentadas: "je irai" en lugar de "j'irai" (error gramatical en francés) y la trampa de "cuántos meses tienen 28 días", que ningún fichero acierta.
- Idiomas soportados no documentados oficialmente; solo el francés está verificado en las pruebas.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones largas.
- La cuantización es independiente y no está afiliada a OVHcloud; la fidelidad del 88,8 % implica que aproximadamente 1 de cada 9 tokens top-1 difiere del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero el requisito del fork de llama.cpp condiciona la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante Q5_K_M v4 del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Adaptador Ciselor para LM Studio: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
