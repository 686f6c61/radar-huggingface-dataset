# danew87/ppo-SoccerTwos

## Resumen

`danew87/ppo-SoccerTwos` es un modelo de aprendizaje por refuerzo entrenado con el algoritmo PPO sobre el entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario danew87 como artefacto de un entrenamiento local ejecutado en CPU con el ejecutable del curso de Hugging Face, y se distribuye en formato ONNX para su uso con la librería `ml-agents`. No es un modelo de lenguaje ni un modelo generativo: es una política de control entrenada para jugar partidos de fútbol 2 contra 2 en el simulador de Unity.

El modelo tiene un alcance muy limitado y experimental. El propio autor indica que la métrica reportada (recompensa media de grupo de -0,153) corresponde a una estadística de entrenamiento en el paso 16.384, no a una evaluación sobre datos retenidos, lo que sugiere un entrenamiento corto e incompleto. No se declaran parámetros, arquitectura de red, licencia ni idiomas soportados en la información disponible.

Su relevancia es fundamentalmente educativa: sirve como ejemplo reproducible de un pipeline de RL con ML-Agents y como referencia para quien quiera inspeccionar el formato de exportación ONNX de políticas PPO en entornos competitivos multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) para Unity ML-Agents; topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de RL) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se entrenó con el algoritmo PPO (Proximal Policy Optimization) mediante Unity ML-Agents versión 1.1.0, en un entrenamiento local sobre CPU usando el ejecutable del curso de Hugging Face. El entorno es SoccerTwos, un escenario competitivo multiagente de ML-Agents en el que dos equipos de dos agentes compiten por marcar goles. La política se exporta en ONNX para su inferencia dentro del runtime de ML-Agents.

No se dispone de detalles sobre el número de capas, unidades ocultas, funciones de activación, hiperparámetros de PPO (learning rate, clip ratio, batch size), número total de pasos de entrenamiento ni composición de observaciones y acciones. El autor remite a `configuration.yaml` y `training.txt` del repositorio para más detalle, pero esos ficheros no se han incluido en la información proporcionada. La única cifra de entrenamiento conocida es que el último resumen con episodios completados se registró en el paso 16.384, con una recompensa media de grupo de -0,153.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents mediante inferencia ONNX.
- Toma de decisiones en un escenario competitivo multiagente 2 contra 2.
- Ejecución de la política entrenada dentro del runtime de ML-Agents.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Docencia y formación en RL: el modelo sirve como ejemplo reproducible de un entrenamiento PPO con ML-Agents y de la exportación de la política a ONNX, útil en cursos y tutoriales sobre aprendizaje por refuerzo.
- Depuración de pipelines de ML-Agents: permite verificar que el flujo de entrenamiento, exportación ONNX e inferencia en Unity funciona de extremo a extremo antes de escalar a entrenamientos más largos.
- Punto de partida para fine-tuning o reentrenamiento: al ser un artefacto pequeño y de entrenamiento corto, puede usarse como inicialización para experimentos con más pasos o hiperparámetros ajustados en SoccerTwos.
- Investigación en entornos competitivos multiagente: sirve para estudiar el comportamiento de políticas PPO en escenarios de suma cero con dos agentes por equipo.
- Comparación de configuraciones de entrenamiento: al conocerse el paso 16.384 y la recompensa -0,153, puede usarse como línea base para medir mejoras al variar hiperparámetros o duración del entrenamiento.
- Integración en simulaciones de Unity: la política ONNX puede cargarse en un proyecto Unity con ML-Agents para ejecutar partidas de demostración o generar datos de comportamiento de agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Entorno | Metrica | Valor | Verificado |
|---|---|---|---|
| ML-Agents-SoccerTwos | Mean group reward | -0,153 | No |

El autor advierte explícitamente de que se trata de una estadística de entrenamiento en el paso 16.384, no de una evaluación sobre datos retenidos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se entrenó en CPU y el tamaño del repositorio es de 0,0 GB, lo que indica un artefacto muy pequeño.
- GPU recomendadas: no disponible; el entrenamiento se realizó en CPU local.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño mínimo del artefacto, aunque no se especifican requisitos.
- Opciones de despliegue: runtime de Unity ML-Agents con modelo ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas PPO para SoccerTwos en ML-Agents) con los que establecer una comparación de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenamiento muy corto: la métrica reportada corresponde al paso 16.384 y a una estadística de entrenamiento, no a una evaluación retenida, por lo que el rendimiento real de la política es incierto.
- Recompensa media negativa (-0,153): sugiere que la política no ha convergido a un comportamiento competitivo sólido.
- Sin licencia declarada: no se especifican términos de uso comercial ni redistribución, lo que impide asumir permisos de uso en producción.
- Sin información de arquitectura ni parámetros: no es posible auditar el modelo ni estimar con precisión sus requisitos de cómputo.
- Ámbito muy restringido: solo aplica al entorno SoccerTwos de ML-Agents; no es transferible a tareas de lenguaje, visión u otras.
- Riesgo de sobreajuste al entorno de entrenamiento: al no haber evaluación retenida, no se puede descartar que la política generalice mal fuera de las condiciones vistas durante el entrenamiento.
- Dependencia de la versión de ML-Agents: el autor indica ML-Agents 1.1.0, por lo que la compatibilidad con versiones posteriores no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/danew87/ppo-SoccerTwos
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
