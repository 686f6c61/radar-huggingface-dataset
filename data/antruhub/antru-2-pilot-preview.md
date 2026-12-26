# ANTRUhub/ANTRU-2-Pilot-Preview

## Resumen

ANTRU-2-Pilot-Preview es un modelo vision-lenguaje de aproximadamente 8.190 millones de parámetros desarrollado por ANTRUhub mediante un ajuste fino QLoRA (4 bits, rango 32) sobre Qwen/Qwen3-VL-8B-Instruct. Su objetivo es actuar como agente local de programación: elegir la herramienta correcta, emitir llamadas a herramientas con formato válido, editar código dentro de un repositorio y leer capturas de pantalla. Se publica en formato GGUF para llama.cpp y herramientas compatibles, lo que permite ejecución local.

La versión v0.2 (diciembre de 2026) se entrenó de forma incremental sobre v0.1 e incorpora correcciones de código verificadas por ejecución y acciones de interfaz gráfica de Windows a partir de capturas. El autor lo presenta explícitamente como una vista preliminar con limitaciones reconocidas: la selección de herramientas mejora respecto al modelo base (49,0 % frente a 30,6 % en 49 turnos de agente reservados), pero el clic sobre pantalla sigue siendo débil y los argumentos exactos de las herramientas apenas alcanzan el 7,1 %.

Su relevancia actual radica en que ocupa un nicho poco cubierto: agentes de código de tamaño medio (8B) con capacidades de visión, licencia Apache-2.0 y pesos GGUF listos para despliegue local en aplicaciones como OpenCode, con un esquema de entrenamiento reproducible en GPU gratuitas de Kaggle.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3-VL-8B-Instruct (ajuste fino QLoRA 4 bits, rango 32) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería: gguf; compatible con llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un modelo vision-lenguaje de unos 8B de parámetros, y se ajusta mediante QLoRA en 4 bits con rango 32. El entrenamiento se realizó en GPU gratuitas de Kaggle en sesiones cortas con reanudación desde checkpoints. La versión v0.2 se entrenó sobre v0.1, de modo que acumula lo aprendido en la versión anterior: uso de la aplicación de agente OpenCode, edición de repositorios y recuperación de errores.

Los conjuntos de datos declarados en las etiquetas del repositorio son nvidia/Nemotron-SFT-OpenCode-v1, TIGER-Lab/SWE-Next-SFT-Trajectories, nvidia/SWE-Hero-openhands-trajectories y vyokky/GUI-360. No se indica el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO. El autor publica además seis "skills" (carpetas con un SKILL.md y un pequeño programa en Python) en el repositorio, que no modifican los pesos: `name-magnet`, `guess-first`, `scent-trail`, `zoom-ladder`, `fact-notebook` y `web-scout`. Estas skills se validaron con Claude Haiku 5.5 como sustituto, no con ANTRU 2 Pilot, y su efecto sobre el modelo no se ha medido.

## Capacidades

- Generación de texto y razonamiento en inglés con entrada de imágenes (capturas de pantalla, diseños de interfaz y diagramas).
- Llamada a herramientas (tool calling) con formato mejorado respecto al modelo base: 87,8 % de llamadas válidas frente a 38,8 % del base en las pruebas publicadas.
- Elección de herramienta en turnos de agente: 49,0 % frente a 30,6 % del modelo base.
- Edición de código en repositorios y corrección de errores con verificación por ejecución (aprendido en v0.1 y v0.2).
- Recuperación de errores durante tareas de agente (capacidad entrenada en v0.1).
- Acciones de interfaz gráfica de Windows a partir de capturas de pantalla (capacidad entrenada en v0.2, con rendimiento bajo según el propio autor).
- Uso como agente multi-paso detrás de aplicaciones como OpenCode.
- Integración con skills externas que añaden memoria entre conversaciones (fact-notebook) y acceso web (web-scout) mediante Python, sin reentrenar el modelo.

## Casos de uso

- Asistente de programación local en un IDE o en OpenCode: el modelo elige la herramienta adecuada en un 49,0 % de los turnos reservados y emite llamadas con formato válido en un 87,8 % de los casos, por lo que sirve para flujos de edición de repositorio donde la latencia y la privacidad importan más que la precisión absoluta.
- Edición y corrección de errores en repositorios pequeños: entrenado sobre trayectorias SWE (SWE-Next y SWE-Hero) y datos de OpenCode, puede recibir el contexto de un fallo, localizar el fichero afectado y proponer un parche que el agente valida ejecutando los tests.
- Automatización de tareas de escritorio en Windows de baja criticidad: con la skill `zoom-ladder` puede localizar un botón mediante selección iterativa de regiones sobre una captura; adecuado para prototipos y entornos controlados, no para producción sin supervisión.
- Revisión de interfaces a partir de capturas: al aceptar imagen y texto, puede describir una pantalla, extraer la jerarquía de controles o señalar diferencias entre un diseño y su implementación.
- Agente de soporte con acceso a documentación y web: combinando las skills `web-scout` y `fact-notebook`, puede buscar información actual, guardarla con fuente y fecha y responder en sesiones posteriores sin reentrenar.
- Pipeline de CI/CD como paso de generación de parches: al ser GGUF y ejecutable con llama.cpp, puede desplegarse en un runner sin GPU de gama alta para proponer correcciones sobre ficheros concretos, dejando la validación al sistema de integración.
- Evaluación e investigación de agentes pequeños: útil como línea base reproducible de un agente de 8B con visión y licencia permisiva para comparar estrategias de prompting, skills y cuantización.

## Benchmarks y rendimiento

El autor publica una "release gate" con tres pruebas sobre las mismas preguntas, excluidas del entrenamiento. La tabla está truncada en la información disponible: la fila de clic en GUI solo muestra el nombre del test.

| Test | Qwen3-VL-8B (base) | ANTRU 2 Pilot v0.1 | ANTRU 2 Pilot v0.2 |
|---|---|---|---|
| Herramienta correcta elegida (49 turnos de agente reservados) | 30,6 % | 28,6 % | 49,0 % |
| Llamada a herramienta válida (formato correcto) | 38,8 % | 67,3 % | 87,8 % |
| Argumentos de herramienta exactos | 2,7 % | 6,0 % | 7,1 % |
| Clic en GUI (resultado) | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de visión en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8.190 millones de parámetros. En GGUF a 4 bits rondaría los 5-6 GB, en Q8 unos 9 GB y en FP16 unos 16-17 GB; estas cifras son estimaciones a partir del tamaño, no datos publicados por el autor.
- GPU recomendadas: no hay recomendaciones del autor. Por tamaño, una RTX 4090 (24 GB) permite FP16 con holgura y cuantizaciones altas; una RTX 3060 de 12 GB permite cuantizaciones de 4 a 8 bits.
- Cabe en GPU de consumo: sí, en modelos con 8-12 GB de VRAM usando cuantización de 4 a 6 bits.
- Opciones de despliegue: llama.cpp y LM Studio de forma nativa (formato GGUF); Ollama y vLLM pueden servir GGUF según soporte, no verificado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparación se limita a características declaradas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| ANTRU-2-Pilot-Preview | 8,19B | No disponible | Apache-2.0 | GGUF | Agente de código y GUI con visión, ajuste QLoRA de Qwen3-VL-8B |
| Qwen3-VL-8B-Instruct | ~8B | No disponible | Apache-2.0 (según el autor del ajuste) | No disponible en esta ficha | Modelo base vision-lenguaje general |
| ANTRU-3B | No disponible | No disponible | No disponible | No disponible | Modelo anterior de ANTRUhub |
| ANTRU-LEDGE | No disponible | No disponible | No disponible | No disponible | Modelo anterior de ANTRUhub |

En las pruebas del autor, ANTRU-2-Pilot v0.2 supera al base Qwen3-VL-8B-Instruct en herramienta correcta (49,0 % frente a 30,6 %) y en formato de llamada válido (87,8 % frente a 38,8 %), y ambos son igual de débiles en argumentos exactos (7,1 % frente a 2,7 %).

## Limitaciones y advertencias

- Es una vista preliminar: el propio autor advierte de que el clic en pantalla es débil (menciona un 4 % en la sección de límites) y que la elección de herramienta, aunque mejor que el base, sigue en el 49,0 %.
- Los argumentos exactos de las herramientas solo coinciden en el 7,1 % de los casos, lo que limita su fiabilidad en automatizaciones sin verificación posterior.
- Riesgo de alucinación y de "estar equivocado con confianza": una de las skills (`guess-first`) se diseñó específicamente para contrarrestar este comportamiento.
- Tendencia a repetir pasos en tareas largas, según la motivación de la skill `scent-trail`.
- El conocimiento está congelado en la fecha de entrenamiento; sin la skill `web-scout` no accede a información posterior.
- Solo inglés declarado: no hay garantía de calidad en castellano ni en otros idiomas.
- Soporte de idiomas y de acciones GUI limitado a Windows según la descripción del entrenamiento de v0.2.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen3-VL-8B-Instruct conviene verificar las condiciones aplicables al modelo base.
- Las skills se validaron con Claude Haiku 5.5 y no con ANTRU-2-Pilot; su efecto real sobre el modelo no está medido.
- No se publican datos de contexto máximo, cuantizaciones concretas disponibles, latencia ni throughput.
- Cero "likes" y 2.079 descargas en el momento de la consulta: comunidad y validación externa incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper citado (Iterative Narrowing): https://arxiv.org/abs/2411.13591
- Dataset nvidia/Nemotron-SFT-OpenCode-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset TIGER-Lab/SWE-Next-SFT-Trajectories: https://huggingface.co/datasets/TIGER-Lab/SWE-Next-SFT-Trajectories
- Dataset nvidia/SWE-Hero-openhands-trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset vyokky/GUI-360: https://huggingface.co/datasets/vyokky/GUI-360
- Repositorio de skills del autor: https://huggingface.co/ANTRUhub/ANTRU-2-Pilot-Preview/tree/main/skills (ruta dentro del repositorio, no verificada de forma independiente)
