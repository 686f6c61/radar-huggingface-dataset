# kangdawei/PAAT-Web-Planner-4B-SFT-only

## Resumen

PAAT-Web-Planner-4B-SFT-only es el componente planificador de PAAT ("Plan Apart, Act Together"), un agente web para navegador Chromium controlado mediante BrowserGym y desarrollado por el usuario kangdawei. El modelo recibe en cada paso la tarea, las capturas de pantalla actual y previa, las acciones ya ejecutadas y su propio plan anterior, y produce un pensamiento breve, una instrucción de un solo paso (con los objetivos nombrados por su etiqueta visible) y un plan actualizado. Un ejecutor congelado de 4B convierte después esa instrucción en una acción GUI concreta.

Está inicializado a partir de `web/executor-4b-sft` y construido sobre Qwen/Qwen3.5-4B (revisión `851bf6e8`), con 4.659.865.088 parámetros. La propuesta metodológica consiste en destilar únicamente la planificación de un profesor grande (Qwen3.8-27B) en un planificador pequeño, manteniendo el ejecutor congelado. En WebArena-Lite (165 tareas) alcanza un 22,0 % de éxito frente al 16,0 % del ejecutor aislado, acercándose al límite superior del profesor de 27B (30,9 %).

Es relevante porque demuestra que una mejora sustancial en agentes de uso de ordenador puede obtenerse con un planificador de 4B entrenado con SFT en bucle con el ejecutor, sin necesidad de desplegar el profesor de 27B en inferencia. Se trata de un artefacto de investigación, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen/Qwen3.5-4B; no se detalla la arquitectura interna de forma específica |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se publica en safetensors sin cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other, con license_name tbd («to be announced with the release») |
| Formato de pesos | safetensors (repositorio de 9,3 GB en formato estándar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (SFT) sobre Qwen/Qwen3.5-4B orientado al pipeline `image-text-to-text`. En cada paso de interacción recibe texto (tarea, acciones ejecutadas, plan previo) e imagen (captura actual y anterior), y genera tres salidas estructuradas: un pensamiento corto, una instrucción de un solo paso y un plan. La instrucción es consumida por un ejecutor de 4B congelado que la traduce en una única acción GUI. El entrenamiento explota esta separación de roles: se distila únicamente la planificación del profesor Qwen3.8-27B sobre los estados alcanzados por el ejecutor congelado, de modo que las etiquetas que nunca llegan a ejecutarse quedan fuera del historial.

Los datos de SFT constan de 45.014 filas de planificador recogidas en bucle con el ejecutor: en cada estado alcanzado por el ejecutor de 4B, Qwen3.8-27B escribe el pensamiento, la instrucción y el plan; el profesor guía los primeros K pasos con K ~ U{0..20} y después el ejecutor continúa por su cuenta. El entrenamiento tuvo 175 pasos, batch global de 256, tasa de aprendizaje 5e-6, una época. Los datos de entrenamiento no se han publicado, aunque el README del repositorio describe cómo recolectarlos.

## Capacidades

- Planificación guiada por capturas de pantalla: genera una instrucción de un solo paso y un plan a partir de la tarea, la captura actual y la previa.
- Uso de ordenador (computer use) dentro de BrowserGym sobre un navegador Chromium: el modelo actúa como planificador de un agente GUI.
- Generación de un pensamiento breve antes de la instrucción, que actúa como traza intermedia de razonamiento.
- Interacción multi-turno basada en historial: incorpora las acciones ejecutadas y su propio plan anterior como contexto de decisión.
- Nombrado de objetivos por su etiqueta visible: las instrucciones referencian elementos mediante el texto que aparece en pantalla.
- Integración con un ejecutor congelado de 4B que convierte la instrucción en una acción GUI.
- No se documentan capacidades de tool calling, function calling, generación de código, matemáticas o multilingüismo específicas para este checkpoint.

## Casos de uso

- Investigación en agentes web con BrowserGym: evaluar el checkpoint dentro del harness del repositorio PAAT sobre WebArena-Lite para reproducir el 22,0 % de éxito documentado con el planificador de 4B.
- Estudio de métodos de destilación de planificación: usar este modelo como caso base frente al profesor de 27B (30,9 %) y al ejecutor aislado (16,0 %) para analizar la ganancia de destilar únicamente el planificador.
- Recolección de nuevas trayectorias con el ejecutor en bucle: el planificador pueden servir para generar historiales de planificación sobre los estados alcanzados antes de entrenar variantes del modelo.
- Experimentos de planificador con ejecutor congelado: sustituir el planificador por este checkpoint y manteniendo `web/executor-4b-sft` para medir el efecto de la planificación en entornos simulados.
- Análisis de planificación a largo plazo en tareas de navegación: estudiar cómo cambia el plan generado al variar el número de pasos guiados por el profesor (K en 0..20), parámetro con el que se construyeron los datos.
- Punto de partida para ajustes SFT en dominios web distintos: reutilizar el esquema de tres salidas (pensamiento, instrucción, plan) y el pipeline multimodal sobre Qwen3.5-4B en otro conjunto de tareas.

## Benchmarks y rendimiento

| Sistema | Exito en WebArena-Lite (%) |
|---|---:|
| Ejecutor de 4B solo | 16,0 |
| Este planificador + ejecutor de 4B | 22,0 (+6,0 sobre el ejecutor solo) |
| Planificador de 27B + ejecutor de 4B (límite superior) | 30,9 |

Condiciones: 165 tareas de evaluación, media de tres pasadas, máximo 100 pasos, éxito con retorno ≥ 0,999. Muestreo con el preset oficial del modelo y presence penalty de 1,5 para el planificador; greedy para el ejecutor. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia de orden de magnitud, en precisión nativa el repositorio ocupa 9,3 GB; cuantizaciones inferiores no están documentadas y el modelo base es de 4.659.865.088 parámetros.
- GPU recomendadas: no se especifican en la información disponible. El README indica que el checkpoint se sirve con SGLang dentro del harness de evaluación del repositorio.
- Cabe en GPU de consumo: no confirmado; el presupuesto de memoria en precisión nativa (unos 9,3 GB de pesos) está por encima de las GPUs de consumo de 8 GB y por debajo de las de 12–16 GB, dependiendo de la longitud de contexto y del servidor de inferencia.
- Opciones de despliegue: SGLang (método indicado por el autor). No se mencionan llama.cpp, Ollama ni TGI; los pesos están en safetensors y el modelo requiere processor y chat template para entrada imagen-texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebArena-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAAT-Web-Planner-4B-SFT-only | 4,66 B | no disponible | 22,0 % (con ejecutor 4B) | other (tbd) | Hugging Face, safetensors |
| Ejecutor PAAT 4B (`web/executor-4b-sft`) | 4B | no disponible | 16,0 % (aislado) | no disponible | checkpoint del repositorio PAAT |
| Planificador PAAT de 27B (profesor) | 27B | no disponible | 30,9 % (límite superior) | no disponible | uso solo en entrenamiento/evaluación |

No se dispone de datos de otros agentes web comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en los benchmarks citados y en sus entornos simulados; no se ha validado en sitios web reales.
- Es un artefacto de investigación: el agente puede ejecutar acciones irreversibles. No debe ejecutarse sin supervisión sobre cuentas o datos reales.
- Licencia aún por anunciar (`license_name: tbd`); las condiciones de uso comercial no están claras.
- Depende de un ejecutor congelado y del harness de evaluación del repositorio PAAT; no es un modelo autónomo de chat.
- No hay información sobre idiomas soportados, longitud de contexto, sesgos ni cuantizaciones publicadas.
- Los datos de entrenamiento no se han publicado, lo que limita la auditoría del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kangdawei/PAAT-Web-Planner-4B-SFT-only
- Repositorio del proyecto PAAT: https://github.com/WeiKangda/paat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
