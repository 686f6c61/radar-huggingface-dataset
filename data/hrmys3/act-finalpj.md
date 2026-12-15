# Hrmys3/ACT-FinalPJ

## Resumen

ACT-FinalPJ es un paquete de pesos y artefactos de investigación publicado por el usuario Hrmys3 en Hugging Face, asociado a un trabajo académico sobre aprendizaje por imitación robótica con la arquitectura ACT (Action Chunking Transformer). El repositorio no contiene un modelo de lenguaje, sino un conjunto de checkpoints, estadísticas de normalización, configuraciones y utilidades de evaluación para dos tareas de manipulación robótica: Lift (pinza Panda con demostraciones RoboMimic PH) y Push-T (manipulación con dos brazos ARX X5).

El paquete ocupa aproximadamente 6,5 GB e incluye 103 recursos, de los cuales 28 son ficheros de modelo y 75 son configuraciones, estadísticas, registros y entradas de análisis. La documentación describe 25 modelos o controladores etiquetados (L1-L2, P1-P5, A1-A5, E1-E4, G2-G10) y remite a un repositorio GitHub con el código de entrenamiento y evaluación, así como a una memoria con resultados experimentales.

Es relevante para investigadores en robótica y aprendizaje por imitación que quieran reproducir experimentos de ACT sobre tareas de manipulación con horizonte de predicción, evaluación por horizontes de ejecución (H) y comparación entre objetivos absolutos y residuales. No es un modelo de propósito general ni está pensado para inferencia fuera de los entornos de simulación descritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), transformer con codificador visual y decodificador de acciones; detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de política robótica; ventana de observación e historial no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (`checkpoint.pt`, `policy_best.ckpt`, `policy_last.ckpt`), cabezas auxiliares en `.npz`, más YAML/JSON de configuración y estadísticas `.pkl` |

## Arquitectura y entrenamiento

El paquete agrupa políticas basadas en ACT, una arquitectura de aprendizaje por imitación que combina un codificador visual con un transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales. En Lift se emplea una pinza Panda con demostraciones RoboMimic PH, semilla 42, 2.000 actualizaciones, predicción de 20 pasos y control a 20 Hz, con el decodificador leyendo la capa `0`. En Push-T se usan tres cámaras, estado y acción de 14 dimensiones, control a 25 Hz y predicción de 50 pasos, con el decodificador leyendo la capa `-1`.

Los experimentos cubren objetivos absolutos y residuales (P1-P3), entrenamiento de mayor presupuesto (P3 con 100.000 actualizaciones), ajuste sobre una única demostración experta de 373 fotogramas en el layout fijo 92 (P4 y P5, 2.000 actualizaciones), cabezas auxiliares de corrección y observación local (A1-A5), comparativas tempranas con intervención sobre variables latentes (E1-E4) y experimentos de integración temporal, diagnóstico de contacto, reinyección de profesor y etiquetas proxy (G2-G10). No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se aplicó RLHF o DPO, algo esperable dado que no es un modelo de lenguaje.

## Capacidades

- Control robótico por imitación en tareas de manipulación: Lift con pinza Panda y Push-T con dos brazos ARX X5.
- Predicción de chunks de acciones con horizontes de ejecución configurables (H=1, 2, 5, 10, 20, 30, 40, 50 según el experimento).
- Políticas con objetivo absoluto y con objetivo residual (predicción del cambio respecto al estado actual).
- Cabezas auxiliares de corrección de acciones, predicción de observación local, fase de operación y retroalimentación visual lateral.
- Control híbrido con plantillas de contacto y parámetros de control multi-layout (A5, 35 plantillas).
- Evaluación con integración temporal, diagnóstico de contacto y reinyección de profesor.
- No soporta tool calling, agentes de lenguaje, razonamiento textual ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de ACT en Lift: cargar L1 o L2 con el script `scripts/lift/eval/run_act_validation.py` para validar el efecto del número de demostraciones (20 frente a 50) y del horizonte de ejecución H sobre el éxito de la tarea.
- Evaluación de generalización entre objetos en Lift: usar L2 con las instrucciones de `docs/lift/OBJECT_GENERALIZATION.md` para medir el rendimiento con objetos no vistos durante el entrenamiento.
- Comparativa de objetivos de entrenamiento en Push-T: ejecutar P1 (absoluto) frente a P2 (residual) con los mismos horizontes H para analizar estabilidad y precisión de la política resultante.
- Estudio de presupuesto de entrenamiento: emplear P3 (100.000 actualizaciones) frente a P1 (10.000) para medir si el incremento de cómputo mejora la reconstrucción y el éxito en evaluación.
- Ajuste fino sobre una demostración única: usar P4 y P5 en el layout fijo 92 para estudiar cuánto puede aprender ACT con 373 fotogramas expertos y H=1.
- Control híbrido multi-layout: combinar P4, P5 y A5 para probar plantillas de contacto y parámetros de control en 35 configuraciones distintas.
- Análisis de mecanismos internos: usar E1-E4 para intervenir sobre variables latentes y observar su efecto en la política, tal como se describe en la sección 5.1.4 de la memoria.
- Validación de integridad de un paquete de investigación: ejecutar `sha256sum --check SHA256SUMS` sobre los 103 recursos para verificar que los checkpoints y estadísticas no están corruptos antes de lanzar evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a tablas y secciones de una memoria (capítulo 4, tablas 13(b), secciones 5.1 a 5.6 y apéndice A) que no se incluyen en el repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (6,5 GB) incluye 28 ficheros de modelo y 75 artefactos auxiliares, por lo que la VRAM real de un checkpoint individual será menor, pero no se especifica.
- GPU recomendadas: no disponible. La documentación indica que el entrenamiento real y el despliegue de políticas requieren CUDA, y que la evaluación de Push-T necesita dos GPU distintas (una para la política y otra para el simulador), con UUID e índice de GPU configurables.
- Cabe en GPU de consumo: no disponible. Los modelos ACT típicos son ligeros, pero no hay datos en la información proporcionada para confirmarlo.
- Opciones de despliegue: scripts propios del repositorio GitHub (`run_act_validation.py`, `eval_act_development.py`) con MuJoCo como simulador (`MUJOCO_GL=glfw`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible, aunque se especifican frecuencias de control de 20 Hz en Lift y 25 Hz en Push-T.

## Comparativa con modelos similares

No se han incluido en la información disponible modelos comparables con datos suficientes para elaborar una tabla. Como referencia cualitativa, ACT se sitúa en la familia de políticas de imitación tipo transformer (junto a enfoques como Diffusion Policy o VINN), pero no se aportan parámetros, contexto ni licencias de alternativas en el material proporcionado.

## Limitaciones y advertencias

- El repositorio no declara licencia, por lo que el uso comercial y la redistribución no están autorizados de forma explícita.
- No es un modelo de lenguaje ni un modelo multimodal de propósito general: no debe evaluarse con benchmarks de texto, código o visión estándar.
- Los checkpoints están atados a entornos de simulación concretos (Panda Lift con RoboMimic PH y Push-T con ARX X5); su transferencia a robots físicos no está documentada.
- La evaluación de Push-T requiere dos GPU y un entorno MuJoCo con assets y parches específicos; no es un despliegue autocontenido.
- Las configuraciones históricas contienen rutas absolutas de la máquina original y algunos experimentos (P4, P5) no guardan el número de capa del decodificador, por lo que hay que pasar `--decoder-output-layer -1` explícitamente.
- Las estadísticas de normalización (`dataset_stats.pkl`) son específicas de cada modelo y no deben mezclarse entre P1 y P2.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y no ha pasado por una revisión de la comunidad; conviene verificar los SHA256 antes de usarlo.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe el riesgo de sobreajuste a las demostraciones y de degradación fuera de la distribución de layouts u objetos.

## Enlaces

- Hugging Face: https://huggingface.co/Hrmys3/ACT-FinalPJ
- Repositorio GitHub (rama submission): https://github.com/Hrmys3/MachineLearning-FinalPJ/tree/submission
- Revisión concreta del repositorio: https://github.com/Hrmys3/MachineLearning-FinalPJ/tree/f26172bb13aa698de8fba6a69e5c5399a7666b13
- Ficheros citados en la model card (rutas relativas dentro del repositorio de Hugging Face): `MANIFEST.json`, `SHA256SUMS`, `模型与实验对应表.csv`, `扩展_早期对照/README.md`, `outputs/lift/`, `outputs/pusht/train/`, `data/`.
