# HSM1/pusht-franka-diffusion-policy

## Resumen

El modelo `HSM1/pusht-franka-diffusion-policy` es una política de imitación basada en Diffusion Policy entrenada con la librería LeRobot para una tarea concreta de manipulación robótica: empujar un bloque con forma de T hasta una diana fija con la misma forma, usando una varilla sostenida por un brazo Franka Panda en el simulador MuJoCo. No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador visomotor que mapea dos imágenes de cámara y el estado del robot a un comando de posición 2D del extremo de la varilla sobre la mesa.

El checkpoint publicado corresponde a la ejecución `dp_image` en el paso 50.000, con un total de 89.102.566 parámetros en formato safetensors y un repositorio de 0,4 GB. La entrada visual consiste en dos cámaras de 96×96 píxeles (vista cenital y vista de muñeca) y la salida es el punto `[x, y]` objetivo en metros, emitido a 10 Hz. Los datos de entrenamiento son demostraciones de teleoperación humana con ratón en simulación.

Su relevancia es la de un artefacto de referencia reproducible: el repositorio incluye metadatos (`pusht_meta.json`) con fps, definiciones de cámara, resolución de imagen y el XML de física de los datos de entrenamiento, de modo que el simulador puede reconstruir exactamente las condiciones originales. Resulta útil para validar pipelines de LeRobot, comparar muestreadores de difusión en control robótico y servir de línea base en tareas de imitación con observaciones visuales de baja resolución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión condicionada por observaciones visuales y de estado) |
| Parámetros totales | 89.102.566 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); horizonte de acción definido por la política |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo robótico, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Entrada | `observation.images.overhead` (96×96), `observation.images.wrist` (96×96), `observation.state` |
| Salida | posición `[x, y]` del extremo de la varilla en metros |
| Frecuencia de control | 10 Hz |
| Checkpoint | `dp_image`, paso 050000 |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un modelo generativo de difusión que aprende la distribución condicional de secuencias de acciones dada la observación. La observación combina dos imágenes de 96×96 píxeles (cámara cenital y cámara de muñeca) con el vector de estado del robot; la red produce comandos de posición 2D del extremo de la varilla sobre la mesa a 10 Hz. El checkpoint corresponde a la variante `dp_image` de LeRobot, que procesa las imágenes mediante codificadores convolucionales antes de la difusión sobre acciones.

El entrenamiento se realizó por imitación supervisada sobre demostraciones de teleoperación humana con ratón en el simulador MuJoCo, no sobre datos reales de robot. La model card reporta el muestreador DDPM como configuración por defecto de entrenamiento, con 50 episodios de evaluación y una tasa de éxito del 82 % bajo el criterio de cobertura de al menos el 90 % de la diana durante 0,5 s. No se documentan en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de refinamiento por preferencias humanas (RLHF/DPO), algo que en cualquier caso no aplica de forma convencional a una política de control.

## Capacidades

- Control visomotor de manipulación: genera comandos de posición 2D del extremo de una varilla para empujar un objeto en el plano de la mesa.
- Percepción multimodal de baja resolución: procesa simultáneamente dos vistas de cámara (cenital y de muñeca) de 96×96 píxeles junto con el estado del robot.
- Generación de acciones por difusión: muestrea trayectorias de acción multimodales mediante DDPM, lo que permite representar distribuciones de comportamiento no unimodales.
- Generalización dentro de la distribución de demostraciones: reproduce la tarea con variaciones de posición inicial dentro de lo visto en los datos de teleoperación.
- Reproducibilidad de simulación: los metadatos incluidos permiten reconstruir fps, cámaras, resolución y física del entorno de entrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, generación de texto ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Línea base para investigación en imitation learning: sirve como referencia reproducible de Diffusion Policy sobre Push-T para comparar nuevos métodos de política visomotora con una métrica de éxito ya reportada (82 % con DDPM).
- Validación de pipelines de LeRobot: el checkpoint y los metadatos asociados permiten verificar de extremo a extremo la descarga, carga y ejecución de políticas en el ecosistema LeRobot (`scripts/09_download_model.py`, `demo/sim_demo.py`).
- Estudio comparativo de muestreadores de difusión: al estar entrenado con DDPM, permite evaluar el efecto de cambiar el muestreador (por ejemplo, variantes deterministas o con menos pasos) sobre la tasa de éxito y la latencia de control.
- Docencia en robótica de manipulación: la tarea Push-T en MuJoCo con un Franka Panda es un escenario didáctico acotado para explicar percepción, políticas de imitación y evaluación por criterios de cobertura.
- Pruebas de integración simulador-política: útil para validar la sincronización a 10 Hz entre el bucle de simulación MuJoCo y la inferencia de la política con dos cámaras y estado.
- Prototipado de control 2D de extremo de herramienta: el mapeo imagen a posición `[x, y]` puede reutilizarse como plantilla para tareas de empuje o posicionamiento plano con otras geometrías, reentrenando sobre nuevas demostraciones.
- Análisis de robustez ante cambios de cámara o resolución: los metadatos de cámara permiten alterar parámetros controladamente y medir la degradación de la política.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, referidos a la tarea Push-T en simulación con el criterio de éxito de cobertura de al menos el 90 % de la diana durante 0,5 s:

| Muestreador | Episodios de evaluación | Tasa de éxito |
|---|---|---|
| DDPM (por defecto en entrenamiento) | 50 | 82 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con otras políticas en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 89,1 M de parámetros en safetensors (aproximadamente 0,36 GB en FP32), la política cabe holgadamente en cualquier GPU consumer, y también en CPU para inferencia a 10 Hz, aunque la latencia no está documentada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para la política; el cuello de botella real es el renderizado del simulador MuJoCo con dos cámaras de 96×96.
- Cabe en GPU consumer: sí, en cualquier modelo actual (por ejemplo, RTX 3060 en adelante); también es viable en placas integradas para la parte de red, con el simulador en CPU.
- Opciones de despliegue: LeRobot como librería principal; el repositorio incluye scripts de descarga y demo en simulación. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política emite comandos a 10 Hz según la model card; no se proporcionan medidas de latencia por inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSM1/pusht-franka-diffusion-policy | 89,1 M | control a 10 Hz, salida 2D | 82 % de éxito (DDPM, 50 episodios) | no disponible | Hugging Face, librería LeRobot |
| Otras políticas Push-T en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de modelos alternativos comparables (por ejemplo, otras políticas de imitación para Push-T o variantes de Diffusion Policy) con parámetros, contexto y rendimiento medidos en las mismas condiciones, por lo que la comparación cuantitativa se marca como no disponible.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada exclusivamente para la tarea Push-T con una varilla y un Franka Panda en simulación; no es transferible sin reentrenamiento a otras tareas, objetos o morfologías.
- Brecha simulación-realidad: los datos provienen de teleoperación con ratón en MuJoCo, sin evidencia de despliegue en robot físico ni de calibración de cámaras reales.
- Resolución de entrada baja (96×96): limita la precisión de percepción y la robustez ante cambios de iluminación, oclusión o texturas no vistas.
- Licencia no disponible: la ausencia de licencia explícita impide asumir permisos de uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Riesgo de fallo silencioso: como toda política de imitación, puede generar acciones plausibles pero incorrectas fuera de la distribución de demostraciones, sin señal de incertidumbre calibrada.
- Sesgos de los datos: las demostraciones humanas con ratón introducen estilos de control y sesgos de trayectoria que la política reproduce; no se documenta el tamaño ni la diversidad del dataset.
- Evaluación limitada: la tasa de éxito del 82 % se reporta con 50 episodios y un único muestreador (DDPM); no hay datos de varianza, ablaciones ni evaluación con otros muestreadores.
- Sin soporte de texto ni multilingüe: no debe emplearse como modelo de lenguaje, asistente conversacional ni sistema de razonamiento simbólico.
- Metadatos dependientes del entorno: la reproducibilidad depende de usar el XML de física y las definiciones de cámara incluidas en `pusht_meta.json`; cambios en el simulador pueden invalidar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HSM1/pusht-franka-diffusion-policy
- Repositorio GitHub del proyecto (referenciado en la model card, scripts `scripts/09_download_model.py` y `demo/sim_demo.py`): no disponible la URL exacta en la información proporcionada
- LeRobot (librería): no disponible la URL en la información proporcionada
- Paper de Diffusion Policy: no disponible la URL en la información proporcionada
- Entorno Push-T / MuJoCo: no disponible la URL en la información proporcionada
