# aegean-ai/minivla-clawgrab-bc

## Resumen

PicoVLA-D es un modelo de visión-lenguaje-acción (VLA) de apenas 915.853 parámetros, desarrollado por aegean-ai y entrenado mediante clonación de comportamiento (behavioral cloning) sobre demostraciones del operador ClawGrab. El modelo emplea condicionamiento FiLM (Feature-wise Linear Modulation) activado, lo que indica que las características visuales o de estado se modulan mediante parámetros aprendidos en lugar de concatenarse directamente.

Se trata de un modelo de escala muy reducida, orientado a control robótico o tareas de manipulación específicas del entorno ClawGrab, y no a generación de texto general. Su relevancia radica en su tamaño mínimo (menos de un millón de parámetros), lo que permite inferencia en hardware muy limitado y entrenamiento rápido: la model card reporta un tiempo de entrenamiento de aproximadamente 106 segundos y una pérdida final de 1,2607.

La información pública disponible es muy escasa: no se especifican arquitectura detallada, contexto, idiomas ni benchmarks. La ficha se completa con los datos disponibles y se indica explícitamente "no disponible" en el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA con condicionamiento FiLM activado) |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe PicoVLA-D como un modelo VLA (visión-lenguaje-acción) entrenado por clonación de comportamiento sobre demostraciones del operador ClawGrab, con FiLM activado. El condicionamiento FiLM aplica transformaciones afines (escala y desplazamiento) a las activaciones de la red en función de una señal de condicionamiento, lo que en modelos VLA suele emplearse para inyectar la instrucción lingüística o el estado de la tarea en el backbone visual. No se detalla el backbone, el número de capas, la dimensionalidad de las representaciones ni el esquema de fusión multimodal.

El entrenamiento se realizó exclusivamente con behavioral cloning (aprendizaje supervisado sobre pares observación-acción), sin que la información disponible mencione RLHF, DPO ni otros métodos de ajuste por preferencias. Los únicos datos de entrenamiento publicados son la pérdida final (1,2607122831808117) y el tiempo total (105,94694018363953 segundos). No se especifica el número de tokens, el volumen de demostraciones ni la composición del dataset.

## Capacidades

- Control robótico o de manipulación en el entorno ClawGrab mediante imitación de demostraciones del operador.
- Condicionamiento multimodal con FiLM activado (fusión de señal de condicionamiento con características del backbone).
- Entrenamiento por behavioral cloning sobre trayectorias de experto.
- No hay evidencia en la información disponible de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en el entorno ClawGrab: el modelo reproduce las acciones del operador a partir de observaciones, adecuado por su entrenamiento directo sobre demostraciones de esa tarea concreta.
- Investigación en clonación de comportamiento a escala mínima: con 915.853 parámetros y ~106 segundos de entrenamiento, sirve como banco de pruebas rápido para estudiar FiLM y políticas VLA ligeras.
- Inferencia en hardware embebido: el tamaño inferior a un millón de parámetros permite desplegar la política en dispositivos con recursos muy limitados, siempre que el formato safetensors sea compatible con el runtime.
- Prototipado de políticas de imitación: útil para validar pipelines de datos (observación-acción) antes de escalar a modelos mayores.
- Educación y reproducción de experimentos: la pérdida y el tiempo de entrenamiento publicados permiten reproducir y comparar configuraciones de FiLM en tareas de agarre.
- Evaluación de generalización en tareas de agarre ("claw grab"): permite medir el comportamiento de una política pequeña ante variaciones del entorno ClawGrab, aunque no hay métricas publicadas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (behavioral cloning) | 1,2607122831808117 |
| Tiempo de entrenamiento (s) | 105,94694018363953 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en pesos (915.853 parámetros en fp32 ≈ 3,7 MB; en fp16 ≈ 1,8 MB), más el coste de las activaciones del backbone visual, que no se detalla.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU y en GPUs integradas.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente, e incluso en dispositivos embebidos.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo VLA de política, requeriría un runtime específico de robótica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas VLA de escala mínima entrenadas por behavioral cloning en entornos de agarre).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse solo con demostraciones de un operador (ClawGrab), la política hereda los sesgos y estilo de ese operador.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero una política de imitación puede producir acciones fuera de distribución ante observaciones no vistas.
- Limitaciones de contexto o idioma: no disponible; no se documenta ventana de contexto ni soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, con atribución y conservación del aviso de licencia.
- Caveats para producción: el modelo es específico de la tarea ClawGrab; no hay métricas de éxito en entorno real, ni documentación de arquitectura, ni garantías de robustez. La pérdida de entrenamiento (1,26) no es interpretable como rendimiento de la política sin métricas de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-bc
