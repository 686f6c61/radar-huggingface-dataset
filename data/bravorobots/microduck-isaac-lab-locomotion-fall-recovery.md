# BravoRobots/microduck-isaac-lab-locomotion-fall-recovery

## Resumen

MicroDuck es un controlador residual de aterrizaje para robots bípedos, desarrollado por BravoRobots dentro de un experimento de simulación con Isaac Lab. No es una política de caminata autónoma: es un actor de red neuronal pequeña que, en el instante del touchdown, predice diez ajustes acotados sobre los parámetros de un controlador de marcha existente. El modelo se distribuye como pesos PyTorch en formato safetensors y funciona en CPU.

El paquete exportado contiene únicamente el actor, las estadísticas de normalización de entradas y las escalas de salida. Quedan excluidos el crítico, las mallas del robot y la política externa de levantarse, por lo que el modelo solo tiene sentido integrado en el sistema completo de entrenamiento o evaluación. La arquitectura es un MLP con dos capas ocultas de 64 y 32 unidades y activación tanh, con 5.586 parámetros totales.

Su relevancia radica en mostrar un caso de control híbrido en robótica: una política de marcha congelada más un ajuste residual aprendido mediante PPO sobre episodios simulados de caída y recuperación. La ficha documenta con precisión las métricas del sistema completo, los límites del experimento y la ausencia de validación en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) con dos capas ocultas de 64 y 32 unidades, activación tanh |
| Parametros totales | 5.586 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 47 valores; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, pensado para ejecución en CPU con PyTorch) |
| Idiomas soportados | en (etiqueta de idioma de la model card; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El actor es una red feedforward de dos capas ocultas (64 y 32 unidades, tanh) que recibe un vector de 47 valores con el estado del robot en el instante del touchdown: posición raíz relativa al origen (3), cuaternión de la raíz xyzw (4), velocidades lineales y angulares de la raíz (6), posiciones articulares de 14 articulaciones (14), velocidades articulares en el mismo orden (14), cargas normales izquierda y derecha en newtons (2), velocidad angular en marco del cuerpo (3) y ángulo de pendiente transversal con signo en radianes (1). Produce diez correcciones acotadas que se suman, en orden, a los índices de parámetros de marcha `[1, 2, 3, 5, 9, 10, 11, 12, 14, 15]`; son correcciones de parámetros, no objetivos articulares.

El entrenamiento se realizó con PPO sobre aterrizajes simulados en Isaac Lab, utilizando una mezcla archivada de resultados exitosos y fallidos para inicializar la línea base de valor. La exportación del actor se validó contra los datos originales: coincidió exactamente con las salidas CPU en 1.535 estados de touchdown registrados, de 1.536 episodios de referencia (uno carecía de touchdown registrado). El sistema completo de la ronda 5, que incluye el controlador de levantarse congelado y parámetros de marcha específicos por lado, superó 659 de 1.536 pruebas de siete segundos en la semilla 6025; el lado 2 a −15° superó 24 de 384, y ninguna prueba cumplió el límite estricto de deslizamiento. El modelo asume una inclinación conocida y no hay validación de despliegue en hardware ni transferencia a simulador independiente. Entre las innovaciones técnicas destaca el esquema de control residual sobre política congelada con aterrizajes fallidos como señal de entrenamiento.

## Capacidades

- Predice diez ajustes acotados de parámetros de marcha en el touchdown a partir de 47 valores de estado.
- Acepta una vector único o un lote de vectores de estado mediante `inference.predict(state)`.
- Soporta ejecución en CPU con PyTorch y safetensors, sin GPU ni cuantización.
- Recuperación de caídas y aterrizajes en simulación cuando se combina con el sistema completo (controlador de levantarse y parámetros de marcha por lado).
- Modelado de pendiente transversal conocida como entrada explícita.
- No dispone de capacidades de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso: es exclusivamente una política de control.

## Casos de uso

- Experimentación en Isaac Lab: integrar el actor como política residual en un entorno de simulación de bípedo para reproducir los conteos de éxito de la ronda 5 y comparar variantes de aterrizaje.
- Ajuste de controladores de marcha existentes: añadir las diez correcciones como etapa de posprocesado en el instante de contacto para corregir aterrizajes fallidos sin reentrenar la política base.
- Investigación en aprendizaje residual: emplear la configuración PPO con línea base inicializada con resultados fallidos como plantilla para estudiar señal de recuperación en otros robots y tareas.
- Estrategias de entrada reducida: usar la concatenación de cargas normales y velocidades como señal barata para detectar impactos y disparar la corrección residual en un controlador de bajo nivel.
- Validación de tuberías de exportación: comprobar que la inferencia en CPU reproduce las salidas originales del entrenamiento en estados registrados, antes de llevar el actor a un pipeline mayor.
- Prototipado de control en tiempo real en CPU: aunque no hay validación en hardware, la red de 5.586 parámetros permite probar el bucle de decisión de touchdown en un ordenador sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de evaluación proceden del experimento de simulación:

| Métrica | Resultado |
|---|---|
| Coincidencia exacta de salidas CPU del actor exportado | 1.535 de 1.536 estados de touchdown registrados |
| Sistema completo ronda 5 en semilla 6025 | 659 de 1.536 pruebas de 7 segundos superadas |
| Lado 2 a −15° | 24 de 384 superadas |
| Pruebas que cumplen el límite estricto de deslizamiento | 0 de 1.536 |

Estos conteos corresponden al sistema completo, no al actor aislado.

## Requisitos de hardware

- VRAM estimada: despreciable por el tamaño (5.586 parámetros); ejecución en CPU prevista por el autor.
- GPU recomendadas: no disponibles (no se requieren; el autor valida la ejecución en CPU).
- Compatibilidad con GPU de consumo: irrelevante, el modelo cabe en cualquier equipo.
- Opciones de despliegue: PyTorch y safetensors como única vía documentada (`python inference.py` con `torch` y `safetensors`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se han identificado modelos comparables publicados con la misma tarea de ajuste residual de parámetros de marcha en el touchdown, ni se aportan referencias en la información suministrada.

## Limitaciones y advertencias

- El actor es un componente de un experimento de simulación, no una política de caminata independiente; requiere el crítico excluido, el controlador de levantarse congelado y los parámetros de marcha por lado para funcionar como sistema.
- Los datos de éxito de la ronda 5 (659/1.536) y el lado 2 a −15° (24/384) evalúan el sistema completo, no al modelo aislado.
- Ninguna prueba cumplió el límite estricto de deslizamiento.
- Asume una inclinación conocida; no se documenta comportamiento sin conocimiento previo de la pendiente.
- Sin validación de despliegue en hardware ni transferencia a simulador independiente.
- Las entradas dependen exactamente de las convenciones del entorno PhysX de entrenamiento; un cambio de orden o de unidades invalida la predicción.
- Sesgo y riesgo de alucinación no aplican en el sentido habitual, pero sí el riesgo de generalización: el actor solo se ha validado en los estados de touchdown del experimento.
- Restricciones de licencia: los pesos y el ejemplo de inferencia son Apache 2.0, pero los recursos del simulador y las políticas de marcha de terceros quedan excluidos y tienen sus propios términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BravoRobots/microduck-isaac-lab-locomotion-fall-recovery
- Repositorio GitHub personal: https://github.com/david2526IA/microduck-isaac-lab-locomotion-fall-recovery
- Bravo Robots en GitHub: https://github.com/Bravo-Robots/microduck-isaac-lab-locomotion-fall-recovery
- Paper: no disponible
- Demo: no disponible
