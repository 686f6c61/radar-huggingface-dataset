# marinabluesea/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario `marinabluesea` en Hugging Face como artefacto de un curso de RL, empleando la librería Sample-Factory 2.0 de Alex Petrenko. El objetivo del agente es navegar un escenario 3D en primera persona de Doom, recoger paquetes de salud y sobrevivir el máximo tiempo posible, una tarea clásica de control continuo con observaciones visuales.

El interés práctico es doble: por un lado sirve como ejemplo reproducible de cómo empaquetar y distribuir políticas de RL mediante el Hub de Hugging Face y la integración nativa de Sample-Factory; por otro, permite a estudiantes e investigadores reanudar el entrenamiento o evaluar el agente sin tener que reproducir el pipeline completo. El repositorio pesa 0,1 GB e incluye los pesos y los ficheros de TensorBoard del experimento.

No se trata de un transformer ni de un modelo generativo: no procesa lenguaje natural ni genera texto. Sus "capacidades" se limitan a la política de control entrenada. La información pública disponible es escasa (sin licencia declarada, sin idiomas, sin descripción ampliada) y los resultados declarados proceden únicamente del model-index del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + capas densas (política y función de valor) entrenada con APPO; no es un transformer |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observaciones de píxeles del entorno ViZDoom; ventana de memoria recurrente no especificada) |
| Tipos de cuantización | no disponible (no se documentan versiones cuantizadas; pesos en formato nativo de Sample-Factory) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos nativos de Sample-Factory (checkpoint del experimento, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que desacopla los workers de recogida de experiencia del learner mediante una cola de políticas. La política consume observaciones visuales del entorno ViZDoom (`doom_health_gathering_supreme`), un escenario de laberinto en primera persona donde el agente debe localizar y recoger botiquines mientras evita perder salud. La arquitectura concreta (número de capas convolucionales, tamaño de la capa recurrente, unidades del encoder) no se detalla en la model card.

No se especifican en la información disponible el número total de pasos de entorno, la composición del dataset (en RL no hay dataset estático, sino experiencia generada por interacción), ni si se aplicaron técnicas de ajuste adicionales. El repositorio incluye logs de TensorBoard, lo que sugiere que el experimento se siguió con las herramientas estándar de Sample-Factory. La innovación técnica relevante es el uso de APPO con workers asíncronos, que permite escalar el entrenamiento en CPU/GPU de forma eficiente.

## Capacidades

- Control de un agente en un entorno 3D en primera persona (ViZDoom) a partir de observaciones de píxeles.
- Navegación y recogida de objetos (paquetes de salud) en un laberinto.
- Política estocástica entrenada con APPO, reanudable desde el checkpoint publicado.
- Evaluación mediante el script `enjoy` de Sample-Factory.
- Reentrenamiento o ajuste fino continuado con el script `train` y `--restart_behavior=resume`.
- Registro de métricas de entrenamiento en TensorBoard.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Docencia en cursos de RL: el repositorio sirve como ejemplo listo para descargar y ejecutar en una práctica de laboratorio, evitando que el alumnado tenga que entrenar desde cero.
- Reproducción de experimentos: permite verificar el resultado declarado (mean_reward 9,79 ± 5,48) ejecutando el script `enjoy` sobre el checkpoint publicado.
- Punto de partida para ajuste fino: un investigador puede reanudar el entrenamiento con `--restart_behavior=resume` y probar variantes de hiperparámetros o recompensas.
- Comparación de algoritmos: sirve como baseline APPO frente a otras políticas entrenadas en el mismo entorno (por ejemplo, PPO síncrono o variantes con memoria recurrente).
- Integración en pipelines de investigación: al estar alojado en el Hub y ser compatible con Sample-Factory, se puede descargar programáticamente con `sample_factory.huggingface.load_from_hub` dentro de un flujo automatizado.
- Estudio de robustez visual: el escenario ViZDoom permite analizar cómo generaliza la política ante cambios de texturas, iluminación o posición inicial del agente.
- Demostración de despliegue de políticas de RL en el Hub: ejemplifica el flujo completo de publicación, descarga y evaluación de un agente entrenado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9,79 ± 5,48 |

No se han publicado otros resultados de benchmarks en la información disponible. No hay comparación con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política convolucional pequeña, es previsible que quepa en GPU de consumo, pero no se documenta la cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada; Sample-Factory soporta entrenamiento en GPU y evaluación en CPU.
- Compatibilidad con GPU de consumo: probable (política de tamaño reducido), aunque no confirmado por el autor.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes comparables publicados en el Hub ni resultados de referencia frente a los que contrastar. Como referencia cualitativa, cabría comparar con políticas APPO o PPO entrenadas en el mismo entorno ViZDoom dentro de Sample-Factory, pero no se aportan datos concretos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no admite instrucciones en lenguaje natural.
- La licencia no está declarada, por lo que el uso comercial queda sin marco legal explícito y requiere contactar con el autor.
- Los resultados del model-index están marcados como `verified: false`; no han sido validados de forma independiente.
- La desviación típica de la recompensa (5,48 sobre una media de 9,79) indica alta varianza entre episodios, lo que sugiere una política poco estable.
- El agente está especializado en un único entorno (`doom_health_gathering_supreme`) y no generaliza a otras tareas sin reentrenamiento.
- No se documentan sesgos, pero al ser una política entrenada por refuerzo podría explotar atajos del entorno (reward hacking) no analizados.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es que la política falle o se comporte de forma errática fuera de la distribución de entrenamiento.
- No hay información sobre la composición del entrenamiento (pasos, semillas, configuración), lo que dificulta la reproducibilidad exacta.
- El repositorio es un artefacto de curso, sin mantenimiento ni soporte declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marinabluesea/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- ViZDoom (entorno): no se ha encontrado enlace específico en la búsqueda web proporcionada.
