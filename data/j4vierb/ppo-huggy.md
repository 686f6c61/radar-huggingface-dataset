# j4vierb/ppo-Huggy

## Resumen

`j4vierb/ppo-Huggy` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Huggy, un escenario de Unity ML-Agents en el que un perro virtual debe aprender a recuperar un palo. Lo publica el usuario j4vierb en Hugging Face dentro de la librería `ml-agents`, con los pesos exportados en formato ONNX y en el formato nativo `.nn` de ML-Agents.

No se trata de un modelo de lenguaje, sino de una política neuronal que mapea observaciones del entorno a acciones de control. Es relevante como ejemplo reproducible de un pipeline completo de reinforcement learning: entrenamiento con ML-Agents, exportación a ONNX y despliegue interactivo en el navegador mediante el visor de Hugging Face.

El repositorio ocupa 0,2 GB y no declara licencia ni idiomas, algo coherente con su naturaleza de agente de control y no de modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica entrenada con PPO (Unity ML-Agents) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `.nn` (formato nativo de ML-Agents) y `.onnx` |

## Arquitectura y entrenamiento

El agente se entrena con el algoritmo PPO implementado en Unity ML-Agents, un método on-policy de gradiente de política con recorte de la ratio de probabilidades para limitar la magnitud de las actualizaciones. La política es una red neuronal pequeña que consume las observaciones del entorno Huggy (estado del agente y del palo) y produce las acciones de movimiento y salto.

No se dispone de detalles sobre el número de pasos de entrenamiento, la configuración del fichero YAML, el tamaño de las capas ocultas, ni si se aplicaron técnicas auxiliares como recompensas intrínsecas o currículo. La model card solo indica que el entrenamiento se puede reanudar con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`.

## Capacidades

- Control de un agente en el entorno Huggy de Unity ML-Agents: movimiento y recuperación del palo.
- Exportación a ONNX para inferencia fuera de Unity (por ejemplo, con ONNX Runtime).
- Reproducción interactiva en el navegador a través del visor de Hugging Face para entornos oficiales de ML-Agents.
- Reanudación del entrenamiento desde el checkpoint publicado.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo.

## Casos de uso

- Docencia de reinforcement learning: usar el agente como ejemplo funcional de un pipeline PPO completo con ML-Agents, desde el entrenamiento hasta la exportación.
- Reproducción de experimentos: reanudar el entrenamiento con `--resume` para comparar hiperparámetros o curvas de recompensa frente al checkpoint publicado.
- Integración en Unity: cargar el fichero `.nn` en un proyecto de Unity con el paquete ML-Agents para controlar el personaje Huggy en tiempo real.
- Inferencia fuera de Unity: desplegar el `.onnx` con ONNX Runtime en un servicio o script Python para evaluar la política sin depender del motor de Unity.
- Demostración interactiva: enlazar el modelo en el visor de Hugging Face para que un usuario lo vea jugar en el navegador sin instalar nada.
- Punto de partida para fine-tuning: emplear los pesos como inicialización en variantes del entorno Huggy con recompensas u observaciones modificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: suficiente, al tratarse de una red neuronal pequeña típica de ML-Agents; no se dispone de cifras exactas de VRAM.
- GPU: no requiere GPU dedicada para inferencia; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera el entrenamiento, pero no es imprescindible.
- Cabe en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: Unity ML-Agents (`.nn`), ONNX Runtime (`.onnx`) y el visor web de Hugging Face para entornos oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| j4vierb/ppo-Huggy | PPO (ML-Agents) | Huggy | `.nn`, `.onnx` | no disponible | Hugging Face |
| Agentes oficiales de unity en Hugging Face | PPO/SAC (ML-Agents) | Varios entornos oficiales | `.nn`, `.onnx` | no disponible | Hugging Face (org. unity) |
| Alternativas PPO para Huggy de otros usuarios | PPO (ML-Agents) | Huggy | `.nn`, `.onnx` | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada; conviene contactar con el autor antes de cualquier uso comercial o redistribución.
- El agente está especializado en el entorno Huggy y no generaliza a otras tareas ni entornos.
- No se han publicado métricas de recompensa ni curvas de entrenamiento, por lo que no se puede evaluar su calidad objetiva.
- Al ser un modelo de control y no de lenguaje, no aplican consideraciones de alucinación, sesgo lingüístico ni contexto, pero sí el riesgo de sobreajuste al escenario concreto de entrenamiento.
- La reanudación del entrenamiento requiere el fichero YAML original, que no se incluye en la información disponible.
- El visor web de Hugging Face solo funciona si el entorno está entre los oficiales de ML-Agents.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4vierb/ppo-Huggy
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización de Unity en Hugging Face: https://huggingface.co/unity
