# aegean-ai/minivla-clawgrab-bc

## Resumen

MiniVLA-clawgrab-bc es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida publicado por aegean-ai. Se trata de un MiniVLA entrenado mediante clonación de comportamiento (behavioral cloning) sobre las demostraciones del operador ClawGrab, con modulación FiLM activada. El objetivo de este tipo de modelos es mapear observaciones visuales y una instrucción en lenguaje natural a acciones de control de un robot o agente, en este caso dentro de un entorno concreto de manipulación denominado ClawGrab.

La relevancia del modelo es fundamentalmente experimental: con 915.853 parámetros totales (menos de un millón) y un repositorio de tamaño prácticamente nulo, se sitúa en la categoría de políticas VLA ultraligeras, pensadas para iterar rápido en investigación de robótica y aprendizaje por imitación. No es un modelo de propósito general ni un LLM: no genera texto libre ni resuelve tareas cognitivas, sino que produce acciones condicionadas por la observación y la tarea.

La información pública disponible es escasa. La model card solo documenta la licencia Apache 2.0 y dos métricas de entrenamiento (loss final de 1,2607 y tiempo de entrenamiento de unos 106 segundos), lo que sugiere un entrenamiento corto sobre un conjunto reducido de demostraciones. Cualquier dato sobre arquitectura interna, contexto, idiomas o benchmarks no está publicado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniVLA (vision-language-action) con modulacion FiLM; detalle interno no disponible |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma MiniVLA, una familia de políticas visión-lenguaje-acción compactas que combinan un codificador visual, una representación del lenguaje de la tarea y un cabezal de acciones. La model card indica explícitamente que la modulación FiLM (Feature-wise Linear Modulation) está activada, lo que implica que las características visuales se reescalan y desplazan condicionalmente según la instrucción o el estado de la tarea antes de alimentar el decodificador de acciones. No se detalla la dimensión de las capas, el codificador visual empleado ni el número de tokens de contexto.

El entrenamiento se realizó por clonación de comportamiento sobre las demostraciones del operador ClawGrab, es decir, aprendizaje supervisado de pares observación-acción sin refuerzo ni preferencias humanas. Las únicas métricas publicadas son el loss final (1,2607) y el tiempo total de entrenamiento (105,95 segundos), coherentes con un conjunto de datos pequeño y un modelo de menos de un millón de parámetros. No se especifica el número de tokens, la composición del dataset, el número de episodios de demostración ni si hubo aumento de datos.

## Capacidades

- Control visomotor: genera acciones a partir de observaciones visuales y una instrucción de tarea en el entorno ClawGrab.
- Condicionamiento por lenguaje mediante FiLM: la instrucción modula las representaciones visuales antes de la predicción de acciones.
- Aprendizaje por imitación: reproduce comportamientos del operador humano presentes en las demostraciones.
- Ejecución de políticas de manipulación de corto horizonte propias del entorno de entrenamiento.
- No dispone de generación de texto libre, razonamiento simbólico, matemáticas ni código.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible (fuera del alcance del modelo).
- Capacidades multilingües: no disponible; el condicionamiento lingüístico, si existe, está limitado al vocabulario de las demostraciones.
- Capacidades especiales (modo thinking, visión general, audio): únicamente percepción visual integrada en el bucle de control.

## Casos de uso

- Investigación en clonación de comportamiento: servir como línea base reproducible y ultraligera para comparar variantes de MiniVLA con y sin FiLM en el mismo entorno ClawGrab.
- Prototipado rápido de políticas robóticas: al tener menos de un millón de parámetros, se puede entrenar y reentrenar en minutos (el autor reporta unos 106 segundos), lo que permite iterar sobre el dataset de demostraciones sin infraestructura pesada.
- Evaluación de técnicas de modulación condicional: el modelo permite aislar el efecto de FiLM sobre el rendimiento en manipulación, comparándolo con una variante sin FiLM.
- Simulación y pruebas en bucle cerrado: integrarlo en un simulador del entorno ClawGrab para medir tasas de éxito de la política antes de transferirla a hardware.
- Educación y divulgación: ejemplo didáctico de pipeline VLA completo (visión, lenguaje, acción) con un coste computacional mínimo.
- Generación de datos sintéticos de política: usar el modelo como política de referencia para etiquetar trayectorias en simulador y ampliar el conjunto de demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss final (clonacion de comportamiento) | 1,2607122831808117 |
| Tiempo de entrenamiento (segundos) | 105,94694018363953 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 915.853 parámetros (unos 3,7 MB en fp32 y unos 1,8 MB en fp16); el cuello de botella real será el codificador visual y el bucle de simulación, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también cabe en CPU para pruebas de inferencia aisladas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en placas integradas para inferencia por lotes pequeños.
- Opciones de despliegue: carga directa con la librería de transformers o con safetensors; para el bucle de control conviene un runtime propio del entorno ClawGrab. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones.
- Latencia y throughput: no disponibles; dependerán del codificador visual y del simulador, no del tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-bc | 915.853 | no disponible | VLA para ClawGrab | Apache 2.0 | Hugging Face |
| OpenVLA | 7.000 millones (aprox.) | no disponible en esta ficha | VLA generalista de manipulacion | no disponible en esta ficha | publico |
| RT-2 | no disponible | no disponible | VLA de gran escala | propietaria | no publico |

La comparación cuantitativa con alternativas no es posible con la información disponible. MiniVLA-clawgrab-bc se distingue por su escala (tres a cuatro órdenes de magnitud menor que OpenVLA) y por estar especializado en un único entorno, lo que limita la comparación directa de rendimiento.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada solo sobre demostraciones del operador ClawGrab; no se espera generalización a otras tareas, entornos ni morfologías de robot.
- Riesgo de sobreajuste y de copia literal de las trayectorias del operador: con un loss de 1,26 y un entrenamiento de menos de dos minutos, la diversidad del dataset es presumiblemente muy baja.
- Alucinación en el sentido de acciones fuera de distribución: ante observaciones no vistas, el modelo puede producir acciones erráticas sin señal de confianza.
- Sesgos: hereda los sesgos del operador humano y de las condiciones de captura de las demostraciones (iluminación, posiciones iniciales, objetos).
- Idiomas: no hay información sobre el vocabulario o los idiomas de las instrucciones; se desconoce si acepta instrucciones en castellano.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; la responsabilidad sobre el despliegue en hardware real recae en el usuario.
- No apto para producción sin evaluación previa: no hay benchmarks, ni tasas de éxito, ni validación en bucle cerrado publicadas.
- Seguridad física: al tratarse de una política de control, su uso en robots reales requiere límites de par, paradas de emergencia y validación en simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-bc
