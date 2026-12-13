# aegean-ai/minivla-clawgrab-dagger

## Resumen

MiniVLA-clawgrab-dagger es un modelo de visión-lenguaje-acción (VLA) de muy pequeño tamaño (915.853 parámetros según los pesos en safetensors) desarrollado por aegean-ai. Se trata del resultado de aplicar tres rondas de DAgger (Dataset Aggregation) sobre el modelo base minivla-clawgrab-bc v1, una política de comportamiento clonado entrenada para una tarea concreta de manipulación robótica: la recogida y entrega de objetos (clawgrab).

El modelo resuelve el problema clásico de desviación de la distribución en imitación: el comportamiento clonado inicial falla cuando el robot se aleja de los estados vistos en las demostraciones, y DAgger corrige esto recolectando datos en los estados visitados por la propia política y etiquetándolos con un experto. El resultado es una política más robusta, especialmente en condiciones de arranque aleatorio.

Es relevante como ejemplo didáctico y reproducible de un pipeline completo de entrenamiento VLA (clonación de comportamiento más DAgger iterativo) sobre una tarea acotada, con métricas de éxito publicadas por ronda. No es un modelo de propósito general: es una política específica para una tarea de robótica dentro del ecosistema de materiales docentes de aegean.ai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción); detalles de la arquitectura no disponibles |
| Parámetros totales | 915.853 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (backbone visual, encoder de lenguaje, cabeza de acciones, número de capas o dimensión de las representaciones). Por el número de parámetros (menos de un millón) se trata de una política extremadamente compacta, coherente con un modelo diseñado para control robótico de baja latencia más que para generación de lenguaje general.

El entrenamiento siguió un esquema de DAgger en tres rondas partiendo de minivla-clawgrab-bc v1. La configuración publicada indica 500 rollouts por ronda (`n_roll: 500`), 3 rondas (`rounds: 3`) y 8000 pasos de entrenamiento (`steps: 8000`). El historial de entrenamiento registra el tamaño acumulado del dataset y las tasas de éxito en dos escenarios: entrega desde la rampa (`delivery_from_chute`) y entrega desde arranque aleatorio (`delivery_from_random_start`). El dataset crece de 95.779 a 148.374 muestras a lo largo de las rondas.

## Capacidades

- Control robótico de manipulación: ejecuta una política de agarre y entrega de objetos (tarea clawgrab) a partir de observaciones visuales y, presumiblemente, instrucción de lenguaje.
- Aprendizaje por imitación iterativo: el modelo incorpora datos de sus propios errores gracias a las rondas DAgger, lo que mejora la recuperación ante estados fuera de distribución.
- Robustez ante condiciones iniciales variables: las métricas incluyen éxito desde arranque aleatorio, no solo desde una posición fija.
- No se ha documentado soporte de tool calling, function calling, razonamiento multi-paso ni capacidades multilingües.
- No se ha documentado modo thinking, visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline DAgger de tres rondas con métricas por ronda, útil para comparar estrategias de agregación de datos.
- Docencia en robótica y VLA: el modelo acompaña materiales de clase (book page en aegean.ai) y permite a estudiantes inspeccionar un caso completo de clonación de comportamiento más DAgger.
- Prototipado de políticas de manipulación en simulación: al ser un modelo de menos de un millón de parámetros, se puede cargar y ejecutar en entornos de simulación sin requisitos de hardware significativos.
- Baseline para experimentos de recolección de datos: comparar el éxito desde arranque aleatorio (0,498 en la última ronda) frente a otros esquemas de recolección ayuda a medir el valor marginal de cada ronda DAgger.
- Evaluación de robustez fuera de distribución: la métrica `delivery_from_random_start` permite estudiar cómo decae el rendimiento cuando la política se inicializa lejos de las trayectorias de demostración.
- Integración en pipelines de investigación de robot learning: el formato safetensors y la licencia Apache 2.0 facilitan su incorporación en repositorios experimentales sin fricción legal.

## Benchmarks y rendimiento

Métricas de éxito publicadas en la model card por ronda acumulada de entrenamiento:

| Muestras | delivery_from_chute | delivery_from_random_start |
|---|---|---|
| 95.779 | 0,72 | 0,464 |
| 122.111 | 0,692 | 0,49 |
| 148.374 | 0,572 | 0,498 |

Se observa un descenso del éxito desde la rampa (0,72 a 0,572) y una mejora sostenida desde arranque aleatorio (0,464 a 0,498). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 3,7 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; una RTX 4090 o A100 son sobredimensionadas para este modelo, que puede ejecutarse incluso en CPU.
- Cabe en GPU consumer: sí, en todas las generaciones recientes (GTX 1050, RTX 3060, etc.) e incluso en dispositivos embebidos con suficiente memoria.
- Opciones de despliegue: carga directa con la librería de transformers o el framework del proyecto original; no se ha documentado soporte específico para vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje, no a políticas VLA).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minivla-clawgrab-dagger | 915.853 | no disponible | Manipulación clawgrab | apache-2.0 | Hugging Face |
| minivla-clawgrab-bc v1 | no disponible | no disponible | Manipulación clawgrab (clonación de comportamiento) | no disponible | Hugging Face (referenciado como punto de partida) |
| Otros VLA de referencia (p. ej. OpenVLA, RT-2) | miles de millones | no disponible | Manipulación general | variable | no disponible en esta ficha |

La comparación con modelos VLA de gran escala no es directa: este modelo es una política específica de tarea y tamaño mínimo, mientras que los VLA generales apuntan a manipulación multi-tarea con miles de millones de parámetros. No se dispone de datos de benchmarks cruzados.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (clawgrab) y no generaliza a otras tareas de manipulación sin reentrenamiento.
- Degradación del éxito desde la rampa: la métrica `delivery_from_chute` baja de 0,72 a 0,572 entre la primera y la última ronda, lo que sugiere un posible compromiso entre robustez general y precisión en el escenario nominal.
- Éxito desde arranque aleatorio por debajo del 50 %: la tasa final (0,498) indica que la política todavía falla en la mitad de los episodios desde posiciones no vistas, un caveat importante para uso en producción.
- Sesgos: no documentados, pero al ser un modelo entrenado sobre demostraciones de una tarea concreta, hereda los sesgos de las trayectorias del experto y del entorno de recolección.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erráticas fuera de distribución.
- Idiomas: no se documenta soporte multilingüe ni uso de lenguaje natural como entrada.
- Licencia: Apache 2.0 permite uso comercial, pero la idoneidad técnica para producción es limitada por las tasas de éxito publicadas.
- Información incompleta: no se detallan arquitectura, contexto, cuantizaciones ni requisitos de despliegue, lo que dificulta su reproducción fuera del ecosistema del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-dagger
- Página del libro/curso: https://aegean.ai/aiml-common/lectures/vla/minivla
- Modelo base referenciado: aegean-ai/minivla-clawgrab-bc@v1 (en Hugging Face, bajo el mismo autor)
