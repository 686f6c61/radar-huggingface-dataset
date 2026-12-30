# laurelthejas/c-caption-transformer

## Resumen

C-Caption Transformer es un modelo de lenguaje decoder-only entrenado desde cero por laurelthejas, disponible en tres versiones (1, 2 y 3). La version 3, recomendada, cuenta con 99,2 millones de parametros y esta especializada en generar programas en C a partir de descripciones en ingles, planificar los pasos de escritura, explicar codigo C, responder preguntas sobre el lenguaje y reparar programas que no compilan. El modelo se distribuye bajo licencia MIT y el repositorio ocupa 1,3 GB.

La propuesta destaca por su caracter didactico y auto-contenido: los pesos, el tokenizador, los scripts de entrenamiento, los generadores de datos y la aplicacion de inferencia estan abiertos. Las tres versiones se entrenaron con GPUs gratuitas (T4 en Google Colab y Kaggle), lo que lo convierte en una referencia practica para experimentar con transformers desde cero en un portatil.

Es relevante ahora porque demuestra que un modelo pequeno (99,2 M de parametros, contexto de 2.048 subpalabras) puede abordar tareas de generacion de codigo C verificadas por compilacion y ejecucion, con resultados medidos sobre 951 peticiones de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero) |
| Parametros totales | 99,2 M (version 3); 11,1 M (v1); 20,3 M (v2) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 subpalabras (v3); 2.048 caracteres (v2); 1.024 caracteres (v1) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin quantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (c_caption_transformer.safetensors); tokenizador en tokenizer.json (v3); configuracion en config.json |

Configuracion de la version 3: 12 capas, 12 cabezas de atencion, ancho de modelo 768. Tokenizador de subpalabras con 8.192 tokens (v1 y v2 usan tokenizacion por caracteres con 92 simbolos).

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional, entrenada desde cero sin inicializacion desde pesos preentrenados. La version 3 utiliza un tokenizador de subpalabras de 8.192 tokens y una ventana de contexto de 2.048 subpalabras; las versiones 1 y 2 emplean tokenizacion por caracteres (92 simbolos) con ventanas de 1.024 y 2.048 caracteres respectivamente.

Datos de entrenamiento de la version 3: alrededor de 581.000 programas distribuidos en mas de 470 tipos de tareas, y 118.076 pares de preguntas y respuestas. Las versiones anteriores usaron conjuntos menores (10.000 programas y 876 preguntas y respuestas en v1; unos 141.000 programas en v2). La version 3 se entreno en Kaggle con dos GPUs T4 durante 59.500 pasos, con una loss de validacion de 0,105 por subpalabra; v1 y v2 se entrenaron en Google Colab con una T4 (8.000 y 24.000 pasos respectivamente). No se indica en la informacion disponible si se emplearon tecnicas de RLHF, DPO o ajuste por instrucciones.

Innovaciones y rasgos tecnicos destacables: el modelo trabaja mediante continuacion de texto con marcadores de formato (por ejemplo, prefijos del tipo comentario de C con la etiqueta Caption, Question, Answer o Explanation, y cierre con `// END`) y expone metodos de alto nivel en Python (`write_program`, `ask`, `explain_code`). La aplicacion asociada genera varias muestras por peticion, las compila y ejecuta, y selecciona la salida por votacion mayoritaria, lo que reduce la variabilidad.

## Capacidades

- Generacion de programas en C a partir de descripciones en ingles, incluyendo planificacion previa de los pasos.
- Composicion de programas que combinan varias habilidades (ordenacion, grafos, graficos).
- Cobertura tematica declarada: estadistica, metodos numericos, algebra lineal, transformadas, procesado de imagen, vision por computador, procesamiento de lenguaje natural, aprendizaje profundo, IA generativa y agente, aprendizaje por refuerzo, logica borrosa, dispositivos embebidos y robotica.
- Explicacion de codigo C siguiendo los valores paso a paso.
- Respuesta a preguntas sobre C y temas relacionados.
- Reparacion de errores de compilacion a partir del codigo, en 15 tipos de error.
- Reconocimiento explicito de temas fuera de su dominio de entrenamiento.
- Soporte multilengue natural: solo ingles.
- No se documentan capacidades de tool calling ni de vision o audio.

## Casos de uso

- Asistente didactico de programacion en C: el modelo convierte una descripcion en ingles en un plan, un programa y una explicacion, lo que sirve para apoyar el aprendizaje de C con ejemplos ejecutables.
- Generacion de ejercicios y soluciones para docentes: con 470 tipos de tarea cubiertos, se pueden producir enunciados y programas de referencia en areas numericas y de sistemas.
- Reparacion de errores de compilacion en flujos de integracion continua: dado un archivo C con errores, el modelo propone una version corregida sin necesidad de trazas del compilador, util como primer filtro rapido.
- Explicacion automatica de codigo heredado: el metodo `explain_code` permite obtener una explicacion paso a paso de funciones C existentes, util para documentar proyectos pequenos.
- Prototipado rapido en portatil: al ocupar 1,3 GB y caber en CPU, sirve para experimentos locales sin GPU, por ejemplo en clases o pruebas de concepto.
- Chat tecnico sobre el lenguaje C: responde preguntas concretas sobre funciones de la biblioteca estandar (como malloc) dentro de las formulaciones vistas en entrenamiento.
- Investigacion sobre entrenamiento desde cero: el repositorio incluye datos, tokenizador, entrenamiento, pruebas y aplicacion, lo que facilita reproducir y modificar el pipeline completo.

## Benchmarks y rendimiento

Los resultados de la version 3 se midieron compilando y ejecutando cada programa; se considera acierto solo si la salida impresa coincide exactamente. Sobre 951 peticiones de prueba:

| Prueba | Resultado |
|---|---|
| Peticiones similares a los datos de entrenamiento | 81% de acierto al primer intento; 87% cuando responde |
| Peticiones excluidas del entrenamiento, temas antiguos | 68% al primer intento; 83% cuando responde |
| Peticiones excluidas del entrenamiento, 14 areas mas recientes | 86% al primer intento; 91% cuando responde |
| Programas que combinan varias habilidades | 74% al primer intento; 87% cuando responde |
| Programas con error de compilacion reparados solo con el codigo | 63 de 100 |
| Errores de compilacion de 9 tipos mas nuevos reparados | 113 de 135 |
| Explicaciones de programas combinados, con ejecucion del programa | 66% indican todos los resultados correctamente |
| Explicaciones solo a partir del codigo | 44% indican todos los resultados correctamente |
| Preguntas sobre C | 30 de 30 con las formulaciones del conjunto de datos; 28% sobre el tema correcto con formulaciones nuevas |
| Temas fuera del entrenamiento reconocidos como tales | 63 de 80 |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 99,2 M de parametros en version 3 y pesos en safetensors, el modelo cabe holgadamente en cualquier GPU de consumo y puede ejecutarse en CPU (el ejemplo de la model card usa el dispositivo `cpu`).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en T4, H100 o A100 sin aprovechamiento completo.
- Cabe en GPU consumer: si; en modelos con 4 GB o mas de VRAM y tambien en CPU, segun los ejemplos publicados.
- Opciones de despliegue: inferencia propia mediante la libreria `c_caption_model` del repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamanos de repositorio: 1,3 GB en Hugging Face, incluyendo las tres versiones.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la informacion disponible. Por su tamano (99,2 M) y su enfoque en generacion de codigo C desde cero, no se dispone de referencias con las que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo puede generar codigo que compila pero produce un resultado distinto al solicitado; la model card recomienda ejecutar los programas para verificarlos.
- Su mayor rendimiento se concentra en los temas de entrenamiento (mas de 470 tipos de tarea); fuera de ellos puede generar el programa mas parecido que conozca.
- Los numeros en las explicaciones son mas fiables cuando se ejecuta el programa simultaneamente (66% frente a 44% solo desde el codigo).
- Las respuestas a preguntas nuevas sobre C son debiles (28% sobre el tema correcto con formulaciones distintas a las del conjunto de datos).
- Limitacion idiomatica: solo ingles; toda entrada en otro idioma carece de soporte documentado.
- Contexto limitado a 2.048 subpalabras en la version 3, restringiendo tareas que requieran archivos o razonamientos largos.
- Licencia MIT: uso comercial permitido con atribucion, sin restricciones adicionales declaradas.
- La aplicacion recomendada depende del codigo del repositorio de GitHub, no solo de los pesos; hay que mantener juntos los archivos de cada version y fijar la revision al usar `hf download`.
- No se documentan cuantizaciones publicadas ni integraciones con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/laurelthejas/c-caption-transformer
- Repositorio GitHub (codigo, notebooks, datos y aplicacion): https://github.com/laurelthejas/c-caption-transformer
- Conjunto de datos: https://huggingface.co/datasets/laurelthejas/c-caption-dataset
- Comparativa de versiones: https://github.com/laurelthejas/c-caption-transformer/blob/main/VERSIONS.md
