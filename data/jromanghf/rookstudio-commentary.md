# jromanghf/rookstudio-commentary

## Resumen

RookStudio-commentary es un modelo de lenguaje especializado en la generación de comentarios breves sobre jugadas de ajedrez, desarrollado por jromanghf como componente del programa de análisis de partidas RookStudio. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, posteriormente fusionado (merged) y publicado en formato GGUF cuantizado Q4_K_M para su ejecución en hardware modesto. El modelo no juega al ajedrez ni calcula variantes: recibe los hechos que el motor de ajedrez del programa ya ha computado y los convierte en texto explicativo en inglés o francés.

La relevancia del modelo reside en su enfoque de diseño restringido: no se busca un asistente generalista, sino un generador de comentarios que se ciña estrictamente a los hechos proporcionados. RookStudio impone una gramática y un verificador (checker) sobre la salida del modelo, con retroceso a plantillas propias cuando un comentario no se ajusta a los hechos. Esta arquitectura híbrida (modelo + validador + fallback) reduce el riesgo de alucinación en un dominio donde la precisión factual es crítica.

Con 4.205.751.296 parámetros y un tamaño de repositorio de 5,4 GB, el modelo se distribuye en dos archivos GGUF de 2,7 GB cada uno, pensados para ejecutarse en una tarjeta gráfica de 8 GB o en CPU. La versión v11 se entrenó sobre 21.700 comentarios generados por un modelo mayor a partir de los hechos del programa, conservando únicamente aquellos que el verificador aceptó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, ajustada y fusionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parámetros, y se ha sometido a un proceso de ajuste fino seguido de fusión (merge) de pesos. No se especifica en la información disponible si el ajuste empleó LoRA, QLoRA u otra técnica, ni los hiperparámetros del entrenamiento. El resultado se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M.

El conjunto de entrenamiento de la versión v11 consta de 21.700 comentarios generados por un modelo de mayor tamaño a partir de los hechos que el programa RookStudio computa con su motor de ajedrez. Los prompts de entrenamiento replican exactamente el formato que el programa utiliza en inferencia, y solo se conservaron los comentarios que el verificador del programa aceptó. Esta selección por verificador actúa como un filtro de calidad factual. El modelo aprendió a explicar por qué falla una jugada y qué logra la jugada mejor, además de emplear terminología ajedrecística específica (defensor desviado, mayoría de peones, estructura de Carlsbad, oposición, cuadrado del peón) cuando los hechos la sustentan.

## Capacidades

- Generación de comentarios breves sobre jugadas de ajedrez en inglés y francés, a partir de hechos computados por el motor del programa.
- Explicación de errores: indica por qué una jugada falla y qué consigue la jugada mejor.
- Empleo de vocabulario técnico ajedrecístico cuando los hechos lo respaldan (defensor desviado, mayoría de peones, estructura de Carlsbad, oposición, cuadrado del peón).
- Salida sujeta a una gramática y a un verificador externos; el programa retrocede a plantillas propias si el comentario no se ajusta a los hechos.
- Soporte de conversación multi-turno según la etiqueta "conversational" del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de partidas en RookStudio: el modelo genera los comentarios que el programa muestra al usuario tras cada jugada, a partir de los hechos que el motor ya ha calculado. Es su uso principal y para el que fue entrenado.
- Explicación didáctica de errores: en una jugada fallida, el modelo describe por qué falla y qué logra la alternativa mejor, lo que sirve para el aprendizaje de jugadores en formación.
- Comentario bilingüe inglés/francés: el programa puede ofrecer la misma explicación en dos idiomas sin depender de un servicio de traducción externo.
- Despliegue local en hardware modesto: con 2,7 GB por archivo GGUF, el modelo cabe en una GPU de 8 GB o se ejecuta en CPU, lo que permite análisis de ajedrez sin conexión ni servicios en la nube.
- Integración en herramientas de ajedrez de terceros: cualquier aplicación que compute hechos con un motor y necesite verbalizarlos puede reutilizar el modelo siempre que respete el formato de prompt del programa.
- Filtrado por verificador en producción: el par modelo + checker permite generar texto factualmente controlado, útil en dominios donde la alucinación es inaceptable.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación, medida sobre 120 partidas no vistas en entrenamiento (2.296 comentarios a escribir, en inglés y francés):

| Metrica | Resultado |
|---|---|
| Comentarios aceptados por el verificador de RookStudio | 99,7 % |
| Comentarios aceptados al primer intento | 98,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con cuantización Q4_K_M (archivo de 2,7 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; el autor indica que funciona en una tarjeta de 8 GB.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más (por ejemplo, gama RTX 3060/4060 y superiores).
- Ejecución en CPU: soportada según el autor, al ser un GGUF de 2,7 GB.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; el repositorio incluye la etiqueta "endpoints_compatible". No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables especializados en comentario de ajedrez. Como referencia, se compara con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| RookStudio-commentary | 4.205.751.296 | no disponible | apache-2.0 | GGUF Q4_K_M | Comentario de ajedrez especializado |
| Qwen/Qwen3.5-4B | 4.205.751.296 | no disponible | no disponible | safetensors | Modelo generalista base |

No se conocen alternativas especializadas en la misma tarea con las que establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: no es un asistente general; fuera de la generación de comentarios de ajedrez a partir de hechos, su comportamiento no está garantizado.
- Dependencia del verificador: la calidad factual reportada (99,7 %) se mide con el checker de RookStudio; sin ese filtro, la fiabilidad de los comentarios no está avalada.
- Riesgo de alucinación en terminología ajedrecística si los hechos de entrada no sustentan las nociones que el modelo menciona; el programa mitiga esto con la gramática y el fallback a plantillas.
- Idiomas limitados a inglés y francés; no se documenta soporte de español.
- Longitud de contexto no disponible; podría limitar la cantidad de hechos que se pueden pasar en un solo prompt.
- Solo se distribuye en GGUF Q4_K_M; no hay versiones en otros formatos o precisiones en la información disponible.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no se detalla en la información proporcionada.
- El modelo está acoplado a versiones concretas del programa: cada versión de RookStudio descarga el archivo correspondiente, y los nombres de archivo cambian entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jromanghf/rookstudio-commentary
- Repositorio del programa RookStudio: https://github.com/jromang/rookstudio
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
