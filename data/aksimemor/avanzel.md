# aksimemor/avanzel

## Resumen
Avanzel librarian es un modelo derivado de Qwen/Qwen3.5-4B, afinado por el usuario aksimemor para la aplicacion Avanzel, un "segundo cerebro" voice-first para macOS. Su tarea no es conversacional: lee una nota, pensamiento o transcripcion de llamada y decide en que paginas de una biblioteca Markdown debe archivarse, generando ademas el contenido de cada pagina (resumen, estado, siguientes pasos y una linea de registro).

El modelo se distribuye exclusivamente en formato GGUF cuantizado en Q5_K_M (3,2 GB) para ejecutarse con llama-server de llama.cpp, y esta disenado para dos pasos diferenciados por prompt de sistema: "Decide" (seleccion de paginas y estantes) y "Write" (redaccion del contenido de una pagina). El autor indica que la cuantizacion Q5_K_M es deliberada: a Q4_K_M los mismos pesos generaban paginas duplicadas e inventaban estados en notas reales.

Es relevante como ejemplo de fine-tuning LoRA muy especializado sobre un modelo base pequeno (4.326 millones de parametros) con datos sinteticos verificados por modelos juez, orientado a una tarea de clasificacion y generacion estructurada en JSON, no a chat general. El modelo solo soporta ingles y ruso y no debe usarse fuera del esquema de Avanzel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B; detalles internos de la arquitectura base no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card indica que las llamadas largas se leen en partes de aproximadamente 3.000 tokens |
| Tipos de cuantizacion | GGUF Q5_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B (licencia Apache 2.0) y se ha afinado mediante LoRA de rango 64 aplicado a todas las capas lineales, durante 3 epocas con una tasa de aprendizaje de 2e-4. Posteriormente, la LoRA se fusiona con los pesos base y el resultado se cuantiza con llama.cpp al formato GGUF Q5_K_M. No se detallan innovaciones arquitectonicas propias; las capacidades tecnicas heredadas de Qwen3.5-4B (como atencion, contexto nativo o modo de razonamiento) no se especifican en la informacion disponible.

El entrenamiento utilizo aproximadamente 7.900 ejemplos sinteticos en ingles y ruso, generados especificamente para esta tarea. Cada respuesta fue primero determinada por codigo, despues redactada por un modelo profesor de pesos abiertos y finalmente verificada pagina a pagina por dos modelos juez tambien de pesos abiertos. No se emplearon notas de personas reales en el entrenamiento. No se indica si hubo RLHF o DPO; el procedimiento descrito corresponde a un ajuste supervisado con datos sinteticos filtrados.

## Capacidades
- Clasificacion y enrutado: dado un conjunto de estantes, unas diez paginas candidatas y una captura (nota, pensamiento o llamada), decide que paginas actualizar y en que estantes crear paginas nuevas.
- Generacion estructurada: produce un objeto JSON pequeno como respuesta en cada uno de los dos pasos (Decide y Write).
- Redaccion de contenido de pagina: genera una frase de registro, un resumen, un estado y siguientes pasos para una pagina concreta.
- Diferenciacion de tareas por prompt de sistema: distingue el paso Decide del paso Write unicamente a partir del prompt de sistema.
- Multilingue limitado: ingles y ruso.
- No es un modelo de chat general; no se documentan capacidades de tool calling, agentes, vision, audio, matematicas ni codigo.

## Casos de uso
- Archivado automatico de notas en un segundo cerebro: el modelo recibe una captura y la biblioteca de paginas candidatas y devuelve que paginas actualizar y en que estantes crear nuevas, permitiendo que Avanzel aplique el resultado (front matter, enlaces, indice y log) sin intervencion manual.
- Generacion de resumenes y estados de pagina: en el paso Write, el modelo produce para una pagina concreta una frase de registro, un resumen, un estado y siguientes pasos, que la aplicacion inserta en el Markdown correspondiente.
- Procesamiento de transcripciones de llamadas: la model card indica que las llamadas largas se leen en partes de aproximadamente 3.000 tokens, por lo que el modelo puede archivar fragmentos de transcripciones en las paginas relevantes de la biblioteca.
- Clasificacion de pensamientos capturados por voz: integrado en el flujo voice-first de Avanzel en macOS, el modelo decide el destino de cada pensamiento dictado sin requerir que el usuario elija manualmente la pagina.
- Creacion de paginas nuevas en estantes existentes: cuando ninguna pagina candidata encaja, el modelo indica en que estante crear una pagina nueva, lo que permite mantener la organizacion de la biblioteca de forma consistente.
- Flujo bilingue ingles-ruso: al soportar ambos idiomas, puede archivar capturas en ingles y en ruso dentro de la misma biblioteca Markdown.
- Evaluacion de pipelines de archivado sintetico: al haberse entrenado con datos sinteticos verificados por modelos juez, puede servir como referencia para comparar estrategias de enrutado de notas en bibliotecas Markdown.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una observacion cualitativa: a Q4_K_M los mismos pesos generaban paginas duplicadas e inventaban un estado en notas reales, mientras que a Q5_K_M y superiores no lo hacian.

## Requisitos de hardware
- VRAM estimada para inferencia: el unico archivo publicado pesa 3,2 GB (Q5_K_M), por lo que se necesita al menos ese espacio de memoria mas la sobrecarga de contexto y runtime de llama.cpp.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no se indica explicitamente; por tamano del archivo (3,2 GB) es plausible en GPU de consumo con suficiente VRAM, pero no hay datos confirmados en la model card.
- Opciones de despliegue: llama.cpp mediante llama-server, que es el runtime que Avanzel descarga y ejecuta. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Parametros de ejecucion recomendados: temperatura 0 y razonamiento desactivado.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias
- El modelo esta disenado para el esquema de biblioteca de Avanzel y espera los prompts de Avanzel; otros usos no han sido probados.
- Puede elegir una pagina razonable pero no siempre la que elegiria el propietario, y puede modificar mas paginas de las necesarias.
- Solo soporta ingles y ruso.
- Las llamadas largas se leen en partes de aproximadamente 3.000 tokens, lo que implica fragmentacion del contexto en entradas extensas.
- Debe ejecutarse con temperatura 0 y razonamiento desactivado; no se documenta el comportamiento fuera de esa configuracion.
- A Q4_K_M se observaron paginas duplicadas y estados inventados en notas reales; el autor recomienda Q5_K_M o superior.
- Riesgo de alucinacion: el propio autor documenta que en cuantizaciones inferiores el modelo inventaba estados, lo que indica sensibilidad a la cuantizacion en tareas de generacion estructurada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-4B tambien es Apache 2.0 segun la model card.
- Caveat para produccion: el modelo no es conversacional y devuelve JSON pequeno; integrarlo fuera del flujo Decide/Write de Avanzel requiere validacion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/aksimemor/avanzel
- Repositorio de Avanzel: https://github.com/Spar9a/Avanzel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
