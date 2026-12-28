# alexhegit/microduck-last-pirouette

## Resumen

Microduck-last-pirouette es una política de control para robots caminantes Microduck, distribuida en formato ONNX y entrenada mediante PPO en UniLab (MuJoCo) con el repositorio microduck_rl_unilab. El modelo recibe 61 observaciones y devuelve 14 objetivos de posición articular a 50 Hz, pensado para simulación.

El autor (alexhegit) lo presenta como entrada para el evento `got-a-talent` de la Microduck Arena: tres patos caminan en V, giran, asienten, ruedan uno tras otro y terminan con un giro completo de 360 grados, con tres patos que hacen volteretas y dos que se sientan y se levantan detrás. La política cambia entre get-up stand, walk, roulade y DancePirouette360, entrenada con parámetros de servo HD1910 y ejecutada aquí sobre XL330.

Es relevante por su naturaleza de política de robótica de bajo coste, con licencia Apache 2.0 y formato ONNX, aunque el propio autor indica que existe una copia mantenida en `alexhegit/microduck-policies` (`last-pirouette-xl330-unilab-v1`) y advierte que el contenido es solo de simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control para robótica, salida 14 objetivos de posición articular a 50 Hz; arquitectura de red no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de 61 observaciones |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Se trata de una política de control entrenada con PPO (Proximal Policy Optimization) en el entorno UniLab sobre MuJoCo, a partir del repositorio microduck_rl_unilab. La interfaz es de 61 observaciones de entrada y 14 salidas de posición articular a 50 Hz, lo que corresponde a un bucle de control de robots caminantes Microduck.

La política compone varios comportamientos entrenados: get-up stand, walk, roulade y DancePirouette360. El autor indica que estos comportamientos se entrenaron con parámetros de servo HD1910 y se ejecutan aquí sobre servos XL330. No se dispone de información sobre número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas adicionales. El propio autor advierte que es solo simulación y que el mantenimiento real del modelo se encuentra en otro repositorio.

## Capacidades

- Generación de comandos de control articular: 14 objetivos de posición a 50 Hz.
- Ejecución de comportamientos locomotorios: get-up stand, walk, roulade y DancePirouette360.
- Secuencias coreografiadas multi-agente: tres patos en V, giro, asentimiento y giro completo de 360 grados.
- Soporte de observaciones de 61 dimensiones como entrada.
- No es un modelo de lenguaje: no dispone de capacidades de texto, razonamiento, código, visión, audio ni multilingüismo.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-step en el sentido de LLM: no disponible; la política actúa como controlador reactivo.

## Casos de uso

- Control de robots caminantes Microduck en simulación: la política genera objetivos articulares a 50 Hz y puede integrarse en bucles de control MuJoCo para reproducir secuencias de locomoción y baile.
- Evaluación en competiciones de robótica: entrada para el evento `got-a-talent` de la Microduck Arena, donde se valoran comportamientos coreografiados como el giro de 360 grados final.
- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como referencia de una política entrenada con PPO en UniLab para comparar estrategias de entrenamiento.
- Prototipado de comportamientos multi-robot: la secuencia en V con tres patos delante y cinco detrás permite estudiar coordinación de varios agentes en simulación.
- Transferencia de políticas entre servos: el autor entrena con HD1910 y ejecuta en XL330, lo que sirve como caso de estudio de transferencia de parámetros de servo.
- Benchmark de formatos ONNX en robótica: al estar en ONNX, puede cargarse en runtimes de inferencia para evaluar latencia de control a 50 Hz.
- Base para reentrenamiento o ajuste: con licencia Apache 2.0, se puede reutilizar el pipeline microduck_rl_unilab para generar nuevas coreografías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0.0 GB y el formato es ONNX, por lo que el modelo parece muy ligero, pero no se indican parámetros ni tamaño real de los pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del repositorio, pero no hay confirmación en la información disponible.
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otros) y, por el origen, entorno MuJoCo/UniLab; vLLM, llama.cpp, Ollama y TGI no aplican al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible; el control opera a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables de la misma categoría (políticas de control para robots caminantes Microduck) en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Simulation only". No hay evidencia de despliegue en robots físicos.
- Existe una copia mantenida en `alexhegit/microduck-policies`; este repositorio es un mirror y puede no estar actualizado.
- Entrenada con parámetros de servo HD1910 y ejecutada sobre XL330, lo que puede introducir diferencias de comportamiento respecto al entrenamiento.
- No se dispone de información sobre sesgos (fuera del ámbito de lenguaje), riesgos de alucinación o limitaciones de idioma.
- Limitaciones de contexto: la política recibe 61 observaciones por paso; no hay información sobre historia o ventana temporal.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales indicadas en la información disponible.
- Caveat para producción: al ser una política entrenada en simulación para una tarea coreografiada concreta, la generalización a otras tareas o entornos no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-last-pirouette
- Repositorio de políticas mantenido: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/last-pirouette-xl330-unilab-v1
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
