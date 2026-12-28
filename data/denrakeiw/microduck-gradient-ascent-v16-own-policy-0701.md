# DenRakEiw/microduck-gradient-ascent-v16-own-policy-0701

## Resumen

`microduck-gradient-ascent-v16-own-policy-0701` es una política de control para el robot microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo (RL) que genera una marcha perpetua a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones, pensada para cargarse en una ranura de política del daemon `robotctl`.

El autor entrenó desde cero una red pequeña (dos capas ocultas de 256 unidades) que además de la observación estándar consume altura, velocidad y distancia. Primero imitó la marcha de la política base `dafrost22/microduck-rosscomp-hill-get-your-own-policy` y después la optimizó para velocidad con PPO en una réplica en GPU de la física de la Arena. El resultado son cinco carreras grabadas (0,701 s) en los cinco puntos de salida oficiales de la Arena.

La relevancia es acotada pero concreta: sirve como referencia reproducible de entrenamiento de políticas RL para robótica de bajo coste y como ejemplo de política que, por limitaciones de la propia Arena (no entrega altura, velocidad ni distancia a las entradas), se distribuye como reproducción de grabaciones en lugar de como red entrenada. El archivo incluye `policy.onnx` con el normalizador de observaciones integrado y un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. Es simulación únicamente, no apto para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward de dos capas ocultas de 256 unidades (según la model card); política RL para control robótico |
| Parametros totales | no disponible (no se publica el recuento; la red entrenada no está incluida en el repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: no es un modelo de lenguaje; ventana de observación de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (no aplica; modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible en los metadatos; la model card incluye una regla de cortesía no vinculante ("house rule, on your honour") sobre el nombre de derivados |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña con dos capas ocultas de 256 neuronas que consume un vector de observación de 61 dimensiones y emite 14 acciones a 50 Hz. Respecto a la política base, la red añade tres entradas: altura, velocidad y distancia. El entrenamiento se realizó en dos fases: primero aprendizaje de la marcha a partir de la política de `dafrost22/microduck-rosscomp-hill-get-your-own-policy` (cuyo autor invita explícitamente a continuar entrenando desde ella) y después optimización de velocidad con PPO en una copia en GPU de la física de la Arena. Durante parte del entrenamiento se usó como referencia el ritmo (distancia/tiempo) de tres políticas de `jrubiosainz` (`microduck-hill-d36-own-policy-64d902d3`, `microduck-hill-d46-own-policy-d22fe3a6` y `microduck-hill-d49-own-policy-9e9856ae`), sin reutilizar acciones grabadas de ellas.

Un detalle técnico importante: la red entrenada no se distribuye en el repositorio, porque la Arena no proporciona a las entradas la altura, la velocidad y la distancia que necesita. En su lugar, el archivo reproduce las cinco carreras grabadas, reconocidas por la pose de salida; desde cualquier otro punto de partida se ejecuta una red anterior del autor (`songkran-duck_6027`). El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor indica que el código se escribió con agentes de IA.

## Capacidades

- Control locomotor perpetuo del robot microduck: genera una marcha continua hasta que se le indica lo contrario, cargada en una ranura de política.
- Observación de 61 dimensiones y salida de 14 acciones a 50 Hz, con normalizador de observaciones integrado en `policy.onnx` (se alimenta con observaciones en bruto).
- Reproducción de cinco carreras grabadas en los cinco puntos de salida oficiales de la Arena, con un tiempo de 0,701 s.
- Reconocimiento de la pose de salida para seleccionar la grabación correspondiente.
- Marcha de respaldo mediante la red anterior `songkran-duck_6027` desde puntos de salida no reconocidos.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües, ni visión, ni audio: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas RL en simulación: cargar la política en una ranura de `robotctl` y comparar su tiempo de 0,701 s frente a otras entradas de la Arena para calibrar el efecto de añadir altura, velocidad y distancia a la observación.
- Punto de partida para entrenamiento propio: la model card autoriza explícitamente usar esta política como maestra ("no strings attached") para entrenar nuevas políticas, lo que permite reutilizar la marcha aprendida y optimizar otros objetivos (energía, estabilidad, terreno irregular).
- Reproducción de experimentos: al incluir `manifest.json` conforme al esquema 2 y un `policy.onnx` con normalizador integrado, sirve para verificar que el pipeline de carga de políticas del daemon funciona de extremo a extremo.
- Docencia y divulgación de RL aplicado a robótica: es un caso compacto (red de dos capas de 256) con fases claras de imitación y PPO, útil para explicar el ciclo completo desde la política base hasta la entrada en una competición simulada.
- Benchmarking de réplicas físicas en GPU: el autor entrenó sobre una copia en GPU de la física de la Arena; la política resultante permite comprobar la fidelidad de esa réplica frente a los resultados de la Arena oficial.
- Integración en el daemon `robotctl`: el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v16-own-policy-0701` permite desplegarla en un microduck físico para pruebas de carga de políticas, aunque el propio autor advierte que es solo simulación y no apta para un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es el tiempo de 0,701 s registrado en las cinco carreras de la Arena, sin tabla comparativa ni métricas adicionales (estabilidad, consumo, distancia recorrida).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La red descrita (dos capas ocultas de 256) es de tamaño muy reducido y cabe holgadamente en cualquier dispositivo, pero no se publica el recuento de parámetros ni el tamaño del ONNX (el repositorio figura con 0,0 GB).
- GPU recomendadas: no disponible. No se especifican requisitos; para el entrenamiento el autor menciona una copia en GPU de la física de la Arena, sin detallar el modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño de la red, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: carga mediante el daemon `robotctl` (`sudo robotctl policy load <slot> ...`) y ejecución del ONNX con el runtime que use dicho daemon; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La frecuencia de control es de 50 Hz (20 ms por paso), pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v16-own-policy-0701 | Política RL microduck (ONNX) | 61-D / 14 acciones, 50 Hz | 0,701 s en cinco carreras de la Arena | no disponible | Hugging Face, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL microduck (base) | no disponible en la información | no disponible | no disponible | Hugging Face (modelo base citado) |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política RL microduck | no disponible | no disponible (usada como referencia de ritmo) | no disponible | Hugging Face (citado) |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política RL microduck | no disponible | no disponible (usada como referencia de ritmo) | no disponible | Hugging Face (citado) |
| jrubiosainz/microduck-hill-d49-own-policy-9e9856ae | Política RL microduck | no disponible | no disponible (usada como referencia de ritmo) | no disponible | Hugging Face (citado) |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es para un robot real.
- La red entrenada no está en el repositorio: el archivo reproduce cinco carreras grabadas reconocidas por la pose de salida; fuera de esos cinco puntos de partida se ejecuta una red anterior (`songkran-duck_6027`), no la política anunciada.
- Dependencia de la Arena: la política necesita altura, velocidad y distancia, entradas que la Arena no proporciona a las entradas, lo que motiva la solución de reproducción de grabaciones.
- Licencia no disponible en los metadatos: no se puede confirmar el régimen de uso comercial. La model card añade una regla de cortesía no vinculante ("on your honour") que pide llamar "DenRakEiw's Unpaid Intern" a los derivados que solo pulan, editen o empalmen las grabaciones.
- Reproducibilidad del entrenamiento limitada: el código se exportó desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`) y se escribió con agentes de IA.
- Sin datos de sesgo, alucinación ni cobertura lingüística: no aplican a un modelo de control robótico, pero tampoco hay evaluación de robustez ante terrenos, perturbaciones o fallos de sensores.
- Sin benchmarks comparativos publicados: el único dato es el tiempo de 0,701 s, sin métricas de estabilidad ni de consumo.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso externo ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v16-own-policy-0701
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Referencia de ritmo 3: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); no se proporciona URL directa en la información disponible.
