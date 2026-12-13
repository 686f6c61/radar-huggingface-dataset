# dn5772/LaWAM-RoboCerebra

## Resumen

LaWAM-RoboCerebra es un conjunto de políticas robóticas (VLA, vision-language-action) obtenidas mediante ajuste supervisado (SFT) del modelo preentrenado LaWAM sobre el conjunto de datos RoboCerebra. Lo publica el usuario dn5772 y se distribuye como un repositorio con una carpeta por versión, cada una con sus propios datos de entrenamiento, checkpoints, configuración y registro de selección de datos. El modelo resuelve el problema de generar acciones de manipulación robótica de horizonte largo a partir de instrucciones en lenguaje natural e imágenes, y resulta relevante porque la versión principal `train100-aug` se entrena exclusivamente con el split de entrenamiento oficial, separado del benchmark, lo que permite una evaluación independiente.

La primera versión, `train100-aug`, parte del checkpoint `jialei02/lawam_pretrain@62b14a8` y se entrena sobre 100 tareas de horizonte largo seleccionadas del split de entrenamiento oficial de RoboCerebra, con aumentación de renderizado de texturas y posiciones de distractores. El entrenamiento alcanza los 30.000 updates de optimizador con batch global 512 y EMA desactivado. Los checkpoints se distribuyen en el formato `.pt` original de LaWAM, no en safetensors pese a la etiqueta del repositorio, y el tamaño total del repo es de 117,4 GB.

Es importante señalar que la tasa de éxito en bucle cerrado no se ha medido todavía: todas las métricas publicadas son de pérdida offline (loss/MSE) sobre validación, no de éxito de tarea. El modelo está pensado para investigación en robótica y manipulación, con soporte declarado de inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en LaWAM; detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; checkpoints en formato `.pt` original de LaWAM |
| Idiomas soportados | en, ko |
| Licencia | other (`upstream-component-licenses`, ver LICENSES.md) |
| Formato de pesos | `.pt` (PyTorch original de LaWAM); no safetensors pese a la etiqueta |
| Modelo base | jialei02/lawam_pretrain (revision 62b14a8) |
| Dataset de entrenamiento | qiukingballball/RoboCerebra (revision 5d2e1e3), split de entrenamiento |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del preentrenado LaWAM, un modelo de tipo vision-language-action orientado a robótica. La model card no detalla la arquitectura interna (número de capas, dimensión, mecanismo de atención ni codificador visual), por lo que esos datos no están disponibles. El repositorio incluye el código de entrenamiento de `RLinf/LaWAM@4ea6fda` más un wrapper de carga de datos propio en `code/`.

El entrenamiento de `train100-aug` parte de 100 tareas de horizonte largo del split de entrenamiento oficial, que se descomponen en 1.360 episodios de subtarea y se expanden a 12 variantes de aumentación (texturas y posiciones de distractores), totalizando 16.212 episodios y 1.618.854 frames. La selección de las 100 tareas sigue el protocolo del paper de RoboCerebra (NeurIPS 2025) con una asignación por escena de 80/13/7 (coffee_table/kitchen_table/study_table) y un ranking determinista por número de subtareas, frames anotados y frames raw. El entrenamiento usa batch global 512, EMA desactivado y un schedule cosine de 60k, con checkpoints a 20k, 25k y 30k updates. La validación se hace sobre 20 tareas disjuntas del split de entrenamiento (162 episodios) sin aumentación.

Una innovación destacable del repositorio es la separación explícita respecto al benchmark: se verificó que no hay ningún segmento ni ventana de 32 frames que coincida exactamente con el benchmark, a diferencia del modelo Unified SFT 25k, que se construyó a partir de demostraciones del propio benchmark. También se conservan los estados completos de reanudación de entrenamiento (modelo, optimizador, scheduler y RNG por rank) en `train100-aug/resume/`.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de instrucciones en lenguaje natural e imágenes (política VLA).
- Ejecución de tareas de horizonte largo descompuestas en subtareas anotadas temporalmente.
- Comprensión de instrucciones en inglés y coreano.
- Aumentación robusta a texturas y posiciones de distractores gracias al entrenamiento con 12 variantes de renderizado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, visión general fuera del entorno robótico, audio ni matemáticas.
- No se documentan capacidades de razonamiento simbólico ni de generación de texto libre.

## Casos de uso

- Manipulación robótica de horizonte largo en simulación: el modelo recibe la observación visual y la instrucción de subtarea y emite acciones; es adecuado porque se entrenó específicamente sobre tareas largas descompuestas en subtareas de RoboCerebra.
- Investigación en evaluación independiente de VLA: al estar entrenado solo con el split de entrenamiento y verificado sin solapamiento con el benchmark, sirve como referencia limpia para comparar políticas en RoboCerebraBench.
- Estudio de robustez visual: las 12 variantes de aumentación de texturas y distractores permiten analizar la sensibilidad del modelo a cambios de apariencia del entorno.
- Reproducción de experimentos: los checkpoints a 20k, 25k y 30k junto con los estados de reanudación y la configuración permiten reproducir curvas de entrenamiento y comparar puntos de la trayectoria.
- Ajuste fino posterior (fine-tuning) sobre nuevas tareas: al partir de un modelo ya adaptado a RoboCerebra, se puede reutilizar como inicialización para dominios específicos de manipulación.
- Análisis de pérdida offline por subtarea: útil para diagnosticar qué categorías de tarea concentran el error antes de lanzar evaluaciones en bucle cerrado costosas.
- Docencia y prototipado en robótica: permite montar un pipeline completo de inferencia con `prepare_benchmark.py` y `config.yaml` sobre el simulador de RoboCerebra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la tasa de éxito en bucle cerrado no se ha medido y que las métricas existentes son de pérdida offline (loss/MSE) sobre validación, sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (117,4 GB) incluye múltiples checkpoints, estados de reanudación y datos auxiliares, por lo que no equivale al tamaño de un único modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el código de `RLinf/LaWAM` y el formato `.pt` original; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Relación con el benchmark | Episodios / frames | Batch / schedule | Estado |
|---|---|---|---|---|---|
| LaWAM-RoboCerebra `train100-aug` | Split de entrenamiento oficial (100 tareas) + aumentación | Sin solapamiento verificado con el benchmark | 16.212 / 1.618.854 | 512 / 60k cosine (checkpoints 20k-30k) | Éxito no medido |
| LaWAM-RoboCerebra Unified SFT 25k | `lerobot/robocerebra_unified` (demostraciones del benchmark) | Construido a partir de demostraciones del benchmark | 6.660 / 571.116 | 256 / 25k cosine | Éxito no medido |
| LaWAM preentrenado (`jialei02/lawam_pretrain`) | No disponible | No aplica | No disponible | No disponible | Checkpoint base |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con otras familias de VLA.

## Limitaciones y advertencias

- La tasa de éxito en bucle cerrado no se ha medido; no hay evidencia publicada de que el modelo complete tareas en evaluación real.
- Todas las métricas disponibles son de pérdida offline y no garantizan buen comportamiento en ejecución.
- La selección de las 100 tareas no reproduce la lista de los autores del paper, que no está publicada; el sesgo hacia tareas con más subtareas es intencionado.
- El modelo solo declara inglés y coreano; no hay soporte documentado de otros idiomas.
- La licencia es `other` con componentes upstream (`upstream-component-licenses`); es imprescindible revisar `LICENSES.md` antes de cualquier uso comercial.
- Los pesos están en formato `.pt` original, no safetensors, lo que limita la integración con herramientas estándar de despliegue.
- El repositorio incluye datos auxiliares y estados de reanudación de gran tamaño (117,4 GB), lo que complica la descarga y el almacenamiento.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada, aunque al ser un modelo de acción el riesgo principal es la ejecución de acciones incorrectas en el entorno.
- Dependencia de las imágenes y del simulador de RoboCerebra para la inferencia; no se documenta generalización a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dn5772/LaWAM-RoboCerebra
- Repositorio del modelo base: https://huggingface.co/jialei02/lawam_pretrain/tree/62b14a8e8990050ec8aeb1e1b8c8694d2bf60e84
- Código LaWAM: https://github.com/RLinf/LaWAM/tree/4ea6fdadce6c9b8746028307a246b79ee2c4fd55
- Dataset RoboCerebra: https://huggingface.co/datasets/qiukingballball/RoboCerebra/tree/5d2e1e361bf65aabbe4d18179515f5a10936cc96
- Código de conversión de datos: https://github.com/buaa-colalab/RoboCerebra/tree/2573426c13dfcd5e7d7831c15587b058aaa1c0c0
- Dataset unified (modelo alternativo): https://huggingface.co/datasets/lerobot/robocerebra_unified/tree/279f0bcafc4564cc9ae0c5f3c4ccf0abffeb0637
- Modelo Unified SFT 25k: https://huggingface.co/dn5772/LaWAM-RoboCerebra-Unified-SFT-25k
- Licencias: https://huggingface.co/dn5772/LaWAM-RoboCerebra/blob/main/LICENSES.md
- Paper de RoboCerebra: arXiv 2606.15768 (referenciado en la model card)
