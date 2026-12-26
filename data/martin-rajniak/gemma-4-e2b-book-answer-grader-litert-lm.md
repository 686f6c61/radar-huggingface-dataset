# martin-rajniak/gemma-4-e2b-book-answer-grader-litert-lm

## Resumen
Este modelo es un fine-tune experimental de google/gemma-4-E2B-it, desarrollado por el usuario martin-rajniak, cuyo propósito es corregir y puntuar respuestas breves a preguntas sobre libros. El modelo recibe una pregunta junto con una respuesta corta y devuelve una puntuación de 0 a 100 y entre una y tres frases de retroalimentación. Se distribuye empaquetado como un único archivo .litertlm en formato LiteRT-LM, orientado a inferencia en dispositivo (on-device) con pesos cuantizados a 4 bits y entrada exclusivamente de texto. Su relevancia actual radica en mostrar un caso de uso muy específico de fine-tuning ligero mediante QLoRA para tareas de evaluación educativa local, con la advertencia explícita de que es un experimento pequeño y no apto para exámenes ni decisiones sobre personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it, no se detallan variaciones propias) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo sugiere el sufijo E2B del base, pero no se especifica el conteo exacto) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (pesos cuantizados a 4-bit, segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E2B-it y se ha ajustado mediante QLoRA. El entrenamiento se realizó sobre aproximadamente 400 ejemplos; tanto las respuestas como sus puntuaciones fueron inventadas y generadas por un modelo de IA, sin datos de usuarios reales. No se indica el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo RLHF o DPO posterior. La innovación principal es operativa: empaquetar el fine-tune en un único archivo .litertlm cuantizado a 4 bits que se abre con el runtime LiteRT-LM 0.17.1, orientado a ejecución local. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto en modo evaluación: puntúa respuestas cortas con una nota numérica de 0 a 100.
- Retroalimentación breve: produce de una a tres frases explicando la valoración.
- Entrada exclusivamente de texto (no hay visión ni audio documentados).
- Diseñado para una tarea y un prompt muy concretos (la model card advierte que espera un prompt específico).
- Ejecución on-device mediante LiteRT-LM 0.17.1.
- No se documenta soporte de tool calling, función calling, agentes, razonamiento multi-paso, modo thinking ni capacidades multilingües.

## Casos de uso
- Evaluación autónoma de comprensión lectora en dispositivos locales: el modelo puntuaría respuestas breves a preguntas sobre un libro directamente en el dispositivo, sin enviar datos a servidores, gracias al empaquetado .litertlm y los pesos de 4 bits.
- Prototipos de herramientas de estudio para libros: integrar una interfaz que pase pregunta y respuesta al modelo y muestre la nota y el comentario; es adecuado por su formato de salida compacto (nota + frases), siempre sin usarlo para calificaciones oficiales.
- Experimentación en educación con datos sintéticos: investigadoras pueden usar el fine-tune como ejemplo de QLoRA con 400 ejemplos generados por IA para comparar metodologías de evaluación automática.
- Validación de pipelines LiteRT-LM: sirve como caso de prueba para desarrolladores que quieran verificar la carga y ejecución de modelos .litertlm en dispositivos limitados de recursos.
- Demos offline de corrección de respuestas: en movilidad o aulas sin conectividad, el modelo puede dar una valoración orientativa inmediata sobre respuestas de libros; es adecuado por ser local y ligero, con la advertencia de no usarlo para decisiones sobre personas.
- Investigación sobre fiabilidad de evaluadores automáticos: al ser un modelo pequeño y con sesgos documentados (puede puntuar demasiado alto respuestas seguras pero erróneas), es útil para estudiar tasas de sobrevaloración comparándolo con otros evaluadores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: no se indica cifra exacta; el tamaño del repositorio es de 2,8 GB con pesos a 4 bits, por lo que la huella de memoria aproximada rondará ese orden, aunque no es un dato publicado del runtime.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; el enfoque es on-device mediante LiteRT-LM, no se ofrecen requisitos de GPU.
- Opciones de despliegue: LiteRT-LM 0.17.1 (runtime documentado); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay información suficiente para una comparativa fiable; se indica "no disponible" en los modelos alternativos y sus datos. El único punto de referencia documentado es el modelo base google/gemma-4-E2B-it, del que este fine-tune hereda arquitectura, licencia Apache 2.0 y formato de pesos (este último convertido a .litertlm). No constan parámetros, contexto ni rendimiento del base en la información proporcionada.

## Limitaciones y advertencias
- Tamaño experimental pequeño: entrenado con solo unos 400 ejemplos, lo que limita su generalización.
- Sesgo de puntuación: la model card advierte que puede puntuar demasiado alto respuestas seguras pero incorrectas.
- Dependencia de prompt: espera un formato de prompt muy concreto; fuera de ese formato el comportamiento no está garantizado.
- Exclusiones de uso: no debe usarse para exámenes ni para tomar decisiones sobre personas.
- Idiomas: no se especifican idiomas soportados.
- Contexto: no se especifica la longitud máxima de entrada.
- Licencia: Apache 2.0, aunque al ser un modelo derivado de Google, la model card aclara que este fine-tune no está hecho ni respaldado por Google.
- Datos sintéticos: las respuestas y puntuaciones de entrenamiento fueron generadas por IA, lo que puede introducir errores sistemáticos en la corrección.

## Enlaces
- Hugging Face: https://huggingface.co/martin-rajniak/gemma-4-e2b-book-answer-grader-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
