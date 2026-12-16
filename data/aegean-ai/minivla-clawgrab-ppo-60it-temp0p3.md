# aegean-ai/minivla-clawgrab-ppo-60it-temp0p3

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-temp0p3` es un checkpoint de un modelo de visión-lenguaje-acción (VLA) denominado PicoVLA-D, afinado mediante refuerzo por política proximal (PPO) frente a una recompensa dispersa de entrega, en su variante con temperatura 0,3. Lo publica el usuario `aegean-ai` en Hugging Face bajo licencia Apache 2.0 y con pesos en formato safetensors.

El modelo parte de una política entrenada por clonación de comportamiento (behavioral cloning) y se ajusta durante 60 iteraciones de PPO, según se deduce del identificador del repositorio. El sufijo `temp0p3` indica que la variante se generó o muestreó con temperatura 0,3. La model card es mínima: incluye la licencia y una tabla con una única métrica llamada `history`, descrita como una lista de 7 valores, sin desglose numérico disponible.

Es relevante como ejemplo de aplicación de aprendizaje por refuerzo a políticas VLA de robótica o agentes encarnados con recompensas dispersas, donde la clonación de comportamiento por sí sola suele ser insuficiente. El número de descargas (35) y de likes (0) indica un uso muy limitado y un proyecto en fase temprana o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action); detalles internos no disponibles |
| Parametros totales | 915.853 (según metadatos del Hub; no se especifica si incluye todos los componentes) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones publicadas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia PicoVLA-D y que se ha afinado con PPO frente a una recompensa dispersa de entrega (*sparse delivery reward*), partiendo de una política de clonación de comportamiento. El identificador sugiere 60 iteraciones de PPO y una temperatura de muestreo de 0,3 durante la generación de trayectorias o la evaluación.

No se detalla en la model card la arquitectura interna (codificador visual, backbone de lenguaje, cabeza de acciones), el número de tokens de entrenamiento, la composición del conjunto de datos, ni si hubo fases adicionales de ajuste supervisado o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño del repositorio aparece como 0.0 GB y el número de parámetros de 915.853, cifra inusualmente baja para un VLA completo, lo que sugiere que el repositorio podría contener solo una cabeza de política o un subconjunto de los pesos; esto no se confirma en la información disponible.

## Capacidades

- Control de agente o robot guiado por observaciones visuales y lenguaje, orientado a tareas de entrega con recompensa dispersa (según el nombre y la descripción del autor).
- Afinado por refuerzo (PPO) sobre una política de clonación de comportamiento, lo que en principio mejora la política base en la tarea objetivo.
- Generación de acciones o decisiones secuenciales propias de un VLA; no se documentan capacidades de generación de texto libre.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del bucle de control implícito en un VLA.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): visión implícita por ser un VLA; audio y modo de razonamiento no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el checkpoint sirve como punto de partida o referencia para reproducir el ajuste PPO con recompensa dispersa sobre una política de clonación de comportamiento en tareas de entrega.
- Evaluación de políticas VLA en simuladores: puede cargarse en un entorno simulado para medir la tasa de éxito en la tarea de entrega y comparar la variante con temperatura 0,3 frente a otras variantes del mismo autor.
- Estudio de sensibilidad a la temperatura de muestreo: el sufijo `temp0p3` permite comparar el efecto de la temperatura en la estabilidad de la política entrenada con PPO.
- Línea base para experimentos de RL: al ser un checkpoint pequeño (915.853 parámetros según metadatos), es adecuado como línea base ligera en experimentos de ablación sobre recompensas dispersas.
- Docencia y prototipado de VLA: útil para ilustrar el flujo clonación de comportamiento seguido de PPO en un caso concreto y con pesos abiertos bajo Apache 2.0.
- Integración en pipelines de investigación reproducibles: al publicarse en safetensors y con licencia permisiva, puede incorporarse a scripts de evaluación internos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una métrica denominada `history`, descrita como una lista de 7 valores, sin valores numéricos ni definición de la métrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 915.853 parámetros declarados, el modelo cabría en cualquier GPU consumer, pero si el repositorio solo contiene una cabeza de política, la VRAM real dependerá del backbone VLA no incluido en los metadatos.
- GPU recomendadas: no disponible; por el tamaño declarado, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente para los pesos publicados.
- Cabe en GPU consumer: sí, según el tamaño declarado de los pesos; no confirmado para el sistema completo.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser un VLA, el despliegue típico requeriría un entorno de simulación o control robótico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este checkpoint con alternativas concretas de la misma categoría (VLA afinados con PPO). Se indica "no disponible" para parámetros, contexto y rendimiento de modelos comparables, ya que la model card no ofrece datos de referencia ni el autor publica comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-temp0p3 | 915.853 (metadatos) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card es mínima: no documenta arquitectura, datos de entrenamiento, métricas ni procedimiento de evaluación, lo que dificulta validar su comportamiento en producción.
- El número de parámetros declarado (915.853) es anómalamente bajo para un VLA completo; es posible que el repositorio contenga solo una parte del modelo (por ejemplo, la cabeza de política), por lo que no debe asumirse que sea autónomo.
- Riesgo de alucinación y sesgos: no evaluado ni documentado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de seguridad para aplicaciones robóticas reales.
- Caveat para producción: el uso de PPO con recompensa dispersa puede producir políticas sobreajustadas a la tarea de entrega concreta y con poca generalización fuera del entorno de entrenamiento; no hay evidencia publicada de robustez.
- El identificador sugiere una variante con temperatura 0,3; no se documenta cómo afecta esa elección a la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp0p3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
