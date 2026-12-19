# Freddiex/neuromancer

## Resumen

Neuromancer es un repositorio de investigación publicado por el usuario Freddiex en Hugging Face que, a fecha de su creación, no contiene ningún modelo entrenado, ejecutable ni integración funcional. Se trata de un documento de planificación que describe la visión de un sistema local compuesto por un modelo de lenguaje trabajador ("worker") y un controlador de agente independiente llamado Wintermute, con el objetivo de explorar la continuidad de agencia entre inferencias discontinuas.

El problema que aborda es el de la coordinación entre un modelo de lenguaje que genera respuestas y eventos externos (finalización de tests, cancelaciones, temporizadores) que ocurren después de que la generación ha terminado. La hipótesis de investigación es si un controlador neural (Wintermute) puede aprender cuándo actuar localmente, pedir ayuda al modelo o esperar, en lugar de depender únicamente de reglas fijas.

El repositorio cita como referencia el trabajo de Hao et al. sobre razonamiento en espacio latente continuo (arXiv:2412.06769) y propone experimentos comparativos entre interfaces explícitas de mensajes y puentes neuronales aprendidos entre representaciones. No hay arquitectura, parámetros ni pesos publicados; el tamaño del repositorio es de 0.0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de planificación sin modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (según metadatos del repositorio) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo definida en la información disponible. El repositorio describe un diseño propuesto de aplicación local con dos componentes: un modelo de lenguaje "worker" para deliberación y un controlador llamado Wintermute que gestiona el estado de la tarea, responde a eventos y coordina acciones dentro de los permisos del usuario. Cada componente mantiene su propio estado mutable y el runtime entrega eventos, protege recursos e implementa efectos físicos.

En cuanto al entrenamiento, la hoja de ruta propone congelar ambos componentes y comparar una interfaz explícita de mensajes tipados frente a un puente neuronal aprendido (mapeo entre representaciones) en una tarea concreta, como la selección de memoria relevante. Solo se consideraría entrenamiento conjunto si el puente demuestra beneficios medibles en flujos de trabajo retenidos. Se mencionan como técnicas a explorar: entrenamiento solo del puente, adaptadores del worker y entrenamiento conjunto limitado, en ese orden. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- No hay capacidades implementadas ni verificables en el repositorio.
- El documento describe capacidades previstas para el sistema futuro: coordinación de tareas asíncronas entre modelo y controlador, gestión de cancelaciones, temporizadores y eventos de finalización de procesos.
- Soporte previsto de mensajes tipados y peticiones de herramientas (tool requests) a través de una interfaz explícita.
- Soporte previsto de agentes multi-sesión: el controlador podría atender otra sesión mientras el worker razona.
- Capacidad prevista de suspensión y reactivación del worker (mantener caliente, dormir o descargar tras inactividad).
- Capacidades multilingües: no disponibles; los metadatos solo indican inglés.
- No se mencionan modos de razonamiento, visión, audio ni etiquetas think.

## Casos de uso

- Coordinación de tareas de reparación de código: el controlador registraría una cancelación del usuario mientras el worker genera un parche y evitaría que el parche tardío modifique archivos, demostrando gestión de eventos asíncronos.
- Ejecución de tests con notificación de resultados: el sistema recordaría por qué se lanzó un test y decidiría si el worker debe despertar al recibir el resultado, un escenario de continuidad de agencia entre inferencias.
- Gestión de múltiples sesiones concurrentes: el controlador atendería una sesión mientras el worker razona sobre otra, con canales asíncronos acotados y control de backpressure.
- Interacción por CLI con el agente: Wintermute gestionaría localmente estado, interrupción y aclaraciones breves mientras la generación continúa, manteniendo la aplicación de permisos.
- Evaluación comparativa de políticas de control: rejugar los mismos eventos a través de reglas fijas y de una política Wintermute v3 para medir escalaciones perdidas, despertares innecesarios, tiempo de respuesta y energía en reposo.
- Investigación sobre puentes neuronales: probar un mapeo aprendido unidireccional desde la memoria de Wintermute a las entradas del worker, comparándolo con texto de presupuesto equivalente y vectores irrelevantes.
- Gestión de energía en despliegue local: comparar mantener el modelo caliente, dormirlo o descargarlo tras inactividad, midiendo CPU en reposo, memoria, latencia de despertar e inferencia desperdiciada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No hay modelo ni pesos publicados, por lo que no es posible estimar VRAM de inferencia.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras).
- No se indica compatibilidad con GPU de consumo.
- No se mencionan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI u otras).
- El documento propone como objetivo futuro un ejecutable local único con componentes intercambiables y comportamiento offline, pero no reporta latencia ni throughput.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo desplegable y no se identifican alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es exclusivamente de planificación: no incluye modelo, ejecutable ni integración, según indica explícitamente la model card.
- No hay licencia especificada, lo que impide determinar restricciones de uso comercial.
- No existen pesos, arquitectura ni datos de entrenamiento verificables.
- Los experimentos descritos (puentes neuronales, entrenamiento conjunto) son hipótesis a validar, no resultados.
- El idioma declarado es únicamente inglés.
- Cualquier evaluación de rendimiento, sesgos o alucinación es imposible con la información disponible.
- La fecha de creación del repositorio (2026-12-14) y el tamaño de 0.0 GB confirman que no hay artefactos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Freddiex/neuromancer
- Research hub (Wintermute): https://huggingface.co/Freddiex/wintermute
- Wintermute v1: https://huggingface.co/Freddiex/wintermute-v1
- Wintermute v2: https://huggingface.co/Freddiex/wintermute-v2
- Wintermute v3: https://huggingface.co/Freddiex/wintermute-v3
- Paper de referencia (Hao et al., razonamiento en espacio latente continuo): https://arxiv.org/abs/2412.06769
