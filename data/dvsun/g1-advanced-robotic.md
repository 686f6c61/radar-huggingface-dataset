# DVSun/g1-advanced-robotic

## Resumen

G1 Advanced Robotic es un repositorio de modelos de aprendizaje automático orientado a robótica humanoide, publicado por el usuario DVSun en Hugging Face. Contiene dos artefactos principales: un modelo de flow matching estado-latente (300.000 actualizaciones con EMA) que genera estados futuros y latentes VAE a partir del historial propioceptivo actual, y un modelo VAE de seguimiento de movimiento de referencia en formato ONNX (mejor checkpoint 43250, media posterior) con 1.576 dimensiones de entrada y 29 de salida. El repositorio está etiquetado para el robot Unitree G1 de 29 grados de libertad y se distribuye en ONNX para su uso en simulación con MuJoCo.

El modelo resuelve el problema de generación de trayectorias y seguimiento de movimiento para control robótico, empleando flow matching para producir estados futuros condicionados por el historial. Es relevante como ejemplo de aplicación de técnicas generativas (flow matching, VAE) al dominio del control robótico, aunque el propio autor advierte de que se trata de una versión de investigación en simulación: el entrenamiento está completo, pero la guía (guidance) no ha alcanzado los objetivos de mejora de velocidad del proyecto y no se ha validado en hardware real ni en despliegue en tiempo real.

El tamaño del repositorio es de 2,8 GB, con soporte declarado para chino e inglés, y 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching estado-latente + VAE (decoder-only ONNX); modelo de seguimiento de movimiento VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (con metadatos JSON y fichero de paridad NPZ) |
| Tamano del repositorio | 2,8 GB |
| Dimension de entrada (VAE tracking) | 1.576 |
| Dimension de salida (VAE tracking) | 29 (grados de libertad del Unitree G1) |
| Entrada del decoder ONNX | latent[32] + history[930] |
| Actualizaciones de entrenamiento (flow) | 300.000 con EMA |

## Arquitectura y entrenamiento

El componente principal es un modelo de flow matching estado-latente entrenado durante 300.000 actualizaciones con media móvil exponencial (EMA). Genera estados futuros y latentes VAE a partir del historial propioceptivo actual, y admite gradientes de entrada y guía de velocidad planar (velocity guidance). El repositorio incluye además un decoder-only ONNX cuyo espacio de entrada combina un latente de 32 dimensiones y un historial de 930 dimensiones.

El segundo componente es un VAE de seguimiento de movimiento de referencia (checkpoint best-43250, media posterior) en ONNX, con 1.576 dimensiones de entrada y 29 de salida, acompañado de metadatos JSON y un fichero de paridad NPZ para verificar la equivalencia numérica entre implementaciones. El autor indica que el flow matching es una versión de investigación en simulación: el entrenamiento está completado, pero la guía no ha alcanzado el objetivo de mejora de velocidad del proyecto y no se ha validado en robot real ni en despliegue en tiempo real. No se dispone de información sobre el número de tokens, composición del dataset ni si se empleó RLHF o DPO, dado que el dominio es robótico y no de lenguaje.

## Capacidades

- Generación de estados futuros y latentes VAE condicionada por el historial propioceptivo actual mediante flow matching.
- Seguimiento de movimiento de referencia con el VAE de 1.576 entradas y 29 salidas (grados de libertad del Unitree G1).
- Soporte de gradientes de entrada para el modelo de flow matching.
- Guía de velocidad planar (velocity guidance) para modular la trayectoria generada.
- Inferencia en formato ONNX, compatible con MuJoCo para simulación.
- Control orientado a un robot humanoide de 29 grados de libertad (Unitree G1).
- No se declaran capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el pipeline es de robótica.

## Casos de uso

- Simulación de control en MuJoCo: el modelo de flow matching permite generar trayectorias de estado futuras para el Unitree G1 dentro de MuJoCo, lo que facilita probar políticas de control antes de pasar a hardware real.
- Seguimiento de movimiento de referencia: el VAE de 1.576 entradas y 29 salidas traduce una referencia de movimiento en comandos articulares para el robot, adecuado para tareas de imitación de trayectorias en simulación.
- Investigación en flow matching aplicado a robótica: el checkpoint con 300.000 actualizaciones y EMA sirve como base para estudiar la generación de estados latentes y la guía de velocidad planar en un dominio físico.
- Verificación de paridad numérica: el fichero de paridad NPZ y los metadatos JSON permiten validar que una implementación propia del VAE reproduce los resultados del autor, útil en pipelines de integración.
- Desarrollo de guías de velocidad: aunque la guía no ha alcanzado el objetivo de mejora de velocidad, el modelo admite gradientes de entrada, por lo que es un punto de partida para experimentar con técnicas de guidance en robótica.
- Prototipado de control para humanoides de 29 grados de libertad: el decoder-only ONNX con latent[32] y history[930] se puede integrar en un bucle de control en simulación para evaluar el comportamiento del G1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la guía no ha alcanzado el objetivo de mejora de velocidad del proyecto y que no se ha completado la validación en hardware real ni en despliegue en tiempo real, pero no se proporcionan métricas numéricas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,8 GB en disco y se distribuye en ONNX, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo ONNX de robótica de tamaño moderado, es plausible su ejecución en GPU de consumo, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: inferencia ONNX (runtime estándar de ONNX), con integración en MuJoCo para simulación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el autor advierte de que no se ha validado el despliegue en tiempo real.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de flow matching o VAE para control del Unitree G1 con los que establecer una comparativa de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Versión de investigación en simulación: el autor indica explícitamente que el modelo de flow matching no ha completado la validación en robot real ni en despliegue en tiempo real.
- Guía de velocidad sin objetivo cumplido: la guidance no ha alcanzado el objetivo de mejora de velocidad del proyecto, por lo que su rendimiento en ese aspecto es inferior al esperado.
- Licencia no disponible: no se especifica la licencia, lo que impide determinar las restricciones de uso comercial o de redistribución.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero no hay datos sobre la fiabilidad de las trayectorias generadas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: los idiomas declarados (chino e inglés) se refieren a la documentación; no hay información sobre el alcance del dominio de entrenamiento.
- Dependencia del hardware objetivo: el modelo está diseñado para el Unitree G1 de 29 grados de libertad; su uso en otras plataformas no está documentado.
- Popularidad mínima: 0 descargas y 1 like en el momento de la consulta, sin evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DVSun/g1-advanced-robotic
- Modelo de flow matching (directorio): https://huggingface.co/DVSun/g1-advanced-robotic/tree/main/10-29_flow_300000_velocity_v1
- VAE ONNX: https://huggingface.co/DVSun/g1-advanced-robotic/blob/main/10-26_advanced_robotic_vae_best_43250.onnx
- Metadatos del VAE: https://huggingface.co/DVSun/g1-advanced-robotic/blob/main/10-26_advanced_robotic_vae_best_43250.json
- Fichero de paridad: https://huggingface.co/DVSun/g1-advanced-robotic/blob/main/10-26_advanced_robotic_vae_best_43250.parity.npz
