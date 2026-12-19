# jjwilkin/island-pilot-skates

## Resumen

Island Skater es un modelo de política (pilot) entrenado con PPO para el entorno de simulación MicroDuck Wipeout, desarrollado por el usuario jjwilkin. Su función es controlar a un agente tipo pato en los niveles de isla del juego, ejecutando las habilidades nativas (stock skills) del entorno. El modelo se distribuye en formato ONNX dentro de la librería `onnx` y está etiquetado para la tarea de robótica.

Se trata de un modelo de muy pequeño tamaño (el repositorio ocupa 0.0 GB) orientado a un caso de uso muy específico: pilotar un agente en un entorno de simulación concreto. La model card indica que el agente percibe el curso y la superficie, y actúa mediante habilidades, con un comportamiento fijo sobre hielo: cuchillas de patinaje hacia abajo y marcha lenta. No hay información sobre arquitectura interna, número de parámetros ni datos de entrenamiento más allá de la mención a PPO.

Su relevancia es acotada: sirve como ejemplo de política entrenada con aprendizaje por refuerzo para un entorno de robótica o simulación, y como componente del Space MicroDuck Wipeout. No es un modelo de lenguaje ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política entrenada con PPO; se distribuye en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica que el modelo es un pilot entrenado con PPO (Proximal Policy Optimization) sobre los niveles de isla de MicroDuck Wipeout, conduciendo las habilidades nativas del entorno. No se especifica la arquitectura de la red (capas, dimensiones, tipo de red neuronal) ni el número de parámetros.

Las entradas sensoriales declaradas son el curso y la superficie, y las salidas son acciones sobre las habilidades disponibles. El agente lleva equipo de patinaje (skates) y aplica una regla fija sobre hielo: cuchillas hacia abajo y marcha lenta. No se detallan el número de tokens, la composición del dataset, ni si hubo fases adicionales de ajuste.

## Capacidades

- Control de un agente en los niveles de isla del entorno MicroDuck Wipeout.
- Percepción de dos señales: curso y superficie.
- Ejecución de las habilidades nativas (stock skills) del entorno.
- Comportamiento especializado sobre hielo: cuchillas de patinaje hacia abajo y marcha lenta.
- No se declaran capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Simulación de robótica en MicroDuck Wipeout: el modelo actúa como política de control del agente en los niveles de isla, ejecutando las habilidades del entorno a partir de las señales de curso y superficie.
- Integración en el Space MicroDuck Wipeout: el modelo se usa como pilot dentro de la demo interactiva del Space del autor, cargando los pesos ONNX en el runtime correspondiente.
- Evaluación de políticas PPO en entornos de juego: sirve como referencia para comparar el comportamiento de una política entrenada con PPO frente a reglas heurísticas en un entorno con superficies distintas (hielo frente a otras).
- Pruebas de despliegue ONNX en inferencia ligera: al distribuirse en ONNX y ocupar un repositorio de 0.0 GB, puede cargarse en runtimes ONNX (ONNX Runtime, etc.) para validar pipelines de inferencia de bajo coste.
- Estudio de comportamiento sobre hielo: el modelo implementa una regla fija concreta (cuchillas hacia abajo y marcha lenta) que puede analizarse como caso de política especializada por superficie.
- Base para experimentos de aprendizaje por refuerzo: puede servir como punto de partida o comparativa para reentrenar políticas PPO en los mismos niveles de isla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, por lo que el modelo es de tamaño muy reducido.
- GPU recomendadas: no disponible; al ser un modelo ONNX de tamaño mínimo, no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifican requisitos concretos.
- Opciones de despliegue: ONNX Runtime u otros runtimes compatibles con ONNX; el modelo se integra en el Space MicroDuck Wipeout.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas PPO para MicroDuck Wipeout u otros entornos equivalentes).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Modelo altamente especializado en un entorno concreto (MicroDuck Wipeout, niveles de isla); no generaliza a otras tareas.
- Comportamiento sobre hielo fijado por regla (cuchillas hacia abajo y marcha lenta), sin margen de adaptación declarado.
- No se especifican arquitectura, parámetros ni datos de entrenamiento, lo que dificulta auditar su funcionamiento.
- Sin idiomas ni capacidades de lenguaje declarados; no es apto para tareas de texto, código o visión.
- Sin benchmarks publicados que permitan evaluar su rendimiento frente a alternativas.
- El repositorio no contiene información sobre sesgos, alucinación o restricciones de producción más allá de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/jjwilkin/island-pilot-skates
- Space MicroDuck Wipeout: https://huggingface.co/spaces/jjwilkin/microduck-wipeout
