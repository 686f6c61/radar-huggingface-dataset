# KhaoDoesDev/mlagents-pyramids-short

## Resumen

`KhaoDoesDev/mlagents-pyramids-short` es un artefacto de entrenamiento de refuerzo (RL) generado con Unity ML-Agents, no un modelo de lenguaje. Contiene una política entrenada con PPO y random network distillation (RND) sobre el entorno Pyramids de ML-Agents durante 10.000 pasos, junto con los artefactos de entrenamiento (logs de TensorBoard) y la política exportada en ONNX.

El propio autor indica en la model card que se trata de una ejecución de prueba ("smoke run") destinada a verificar el pipeline de entrenamiento y la exportación del modelo, y que está muy por debajo de los aproximadamente un millón de pasos recomendados en el curso de referencia. En consecuencia, no se espera que la política resuelva la tarea del entorno.

Su relevancia es limitada: sirve como ejemplo reproducible de exportación ONNX de una política ML-Agents, pero no como modelo utilizable en producción ni como referencia de rendimiento. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal entrenada con PPO + random network distillation (RND) en Unity ML-Agents (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de RL sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible (exportación en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (política exportada) y artefactos de entrenamiento de ML-Agents |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo entrenada con el algoritmo PPO de Unity ML-Agents, complementado con random network distillation (RND), una técnica de exploración basada en recompensas intrínsecas que penaliza la predicción de características de estados novedosos. El entorno de entrenamiento es Pyramids, uno de los entornos de ejemplo de ML-Agents.

El entrenamiento se limitó a 10.000 pasos, frente al orden de un millón de pasos recomendado en el material del curso citado por el autor. La model card describe explícitamente la ejecución como una verificación del entorno Pyramids y de la exportación del modelo, y advierte de que no se espera que la política resuelva la tarea. No se documentan hiperparámetros, tamaño de red, composición de observaciones ni recompensas.

## Capacidades

- Control de agentes en el entorno Pyramids de Unity ML-Agents mediante una política exportada en ONNX.
- Inferencia de política (selección de acciones) a partir de observaciones del entorno, siempre que se integre en el runtime de ML-Agents o en un ejecutable de Unity compatible.
- Exportación a ONNX para su consumo en motores de inferencia compatibles.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente multi-paso ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Verificación de pipelines de exportación ONNX en ML-Agents: el artefacto permite comprobar que el flujo de entrenamiento y exportación produce un archivo ONNX cargable antes de lanzar entrenamientos largos.
- Pruebas de integración en Unity: sirve para validar que un ejecutable de Unity carga correctamente una política ONNX y ejecuta el bucle de inferencia, dado que el ejecutable no se incluye en el repositorio.
- Reproducción de un smoke test de PPO + RND: útil para comprobar que la configuración de RND y PPO arranca y registra métricas en TensorBoard sin errores.
- Docencia y demostración de conceptos de RL: ejemplo mínimo para ilustrar el ciclo entrenamiento-exportación-inferencia en ML-Agents, con la advertencia de que la política no resuelve la tarea.
- Depuración de logs de TensorBoard: los artefactos incluidos permiten inspeccionar el formato de las métricas generadas por ML-Agents en una ejecución corta.
- Base para experimentos comparativos: punto de partida para medir el efecto de aumentar los pasos de entrenamiento hasta el orden del millón recomendado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la política no se espera que resuelva la tarea tras 10.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política de RL de tamaño no documentado, la huella es previsiblemente pequeña, pero no hay datos confirmados.
- GPU recomendadas: no disponible; una política ONNX de ML-Agents suele ejecutarse en CPU o en GPU consumer, pero no se documenta.
- Cabe en GPU consumer: no confirmado por el autor; por la naturaleza del artefacto es probable, pero no hay especificación.
- Opciones de despliegue: runtime de Unity ML-Agents con backend ONNX (ONNX Runtime / Barracuda según versión); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (políticas ML-Agents para el entorno Pyramids) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenamiento truncado a 10.000 pasos: el autor advierte de que no se espera que la política resuelva la tarea; no debe usarse como referencia de rendimiento.
- Licencia no especificada: no hay información sobre condiciones de uso comercial o redistribución.
- Ejecutable de Unity no incluido: la política ONNX no es directamente ejecutable sin un entorno Unity compatible.
- Tamaño del repositorio de 0,0 GB y ausencia de descargas o likes: artefacto de escasa difusión y sin validación comunitaria.
- Sin documentación de hiperparámetros, arquitectura de red ni observaciones: dificulta la reproducibilidad y la auditoría.
- No es un modelo de lenguaje: no aplican consideraciones de sesgo lingüístico, alucinación o contexto, pero sí la limitación de que solo opera sobre el entorno Pyramids.
- Fecha de creación y actualización registradas en 2026: conviene verificar la vigencia y compatibilidad con la versión actual de ML-Agents antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/KhaoDoesDev/mlagents-pyramids-short
- Unity ML-Agents (documentación oficial del framework): https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents sobre entrenamiento e inferencia ONNX: https://unity-technologies.github.io/ml-agents/
