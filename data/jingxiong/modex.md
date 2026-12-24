# jingxiong/MoDex

## Resumen

MoDex es un conjunto de diez políticas de agarre diestro multiobjeto entrenadas mediante aprendizaje por refuerzo, publicadas por Jing Xiong y colaboradores (artículo arXiv 2610.23888). No es un modelo de lenguaje, sino un modelo de robótica: aprende correcciones residuales sobre una trayectoria de referencia para agarrar varios objetos, usando un único agarre cuando los objetos están próximos y una secuencia de interacciones cuando están separados. Las políticas son de tipo "state-based", es decir, consumen el estado de observación y el historial de la trayectoria en lugar de imágenes o vídeo.

La relevancia está en que el agarre diestro multiobjeto con manos articuladas (Shadow, WUJI, Inspire) y brazos manipuladores (Franka FR3) es un problema abierto por la alta dimensionalidad de las acciones, los contactos múltiples y la generalización a configuraciones de objetos distintas. MoDex aborda esto con una formulación residual, un único esquema de recompensa binaria y un entrenamiento corto (8.000 iteraciones), lo que resulta poco habitual y facilita la reproducción.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos de las políticas en PyTorch (`.pt`), sin pesos en formato safetensors ni GGUFs. Su publicación es reciente (diciembre de 2026), con 0 descargas y 0 "likes" en el momento de la consulta, y la licencia Apache 2.0 cubre los checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de aprendizaje por refuerzo; la model card no detalla la red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en punto flotante PyTorch; no hay versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de robótica; no procesa lenguaje) |
| Licencia | Apache 2.0 (cubre los checkpoints; activos y código de terceros mantienen sus licencias) |
| Formato de pesos | PyTorch `.pt`, en rutas `checkpoints/<experiment_id>/model_8000.pt` |

## Arquitectura y entrenamiento

MoDex formula el agarre multiobjeto como el aprendizaje de correcciones residuales sobre una trayectoria de referencia. El agente no genera la trayectoria completa, sino una desviación respecto a la referencia, lo que reduce el espacio de búsqueda de la política. Para objetos próximos, el modelo aprende un único agarre que cubre varios objetos; para objetos separados, aprende una secuencia de interacciones sucesivas. El entorno de simulación es Isaac Gym Preview 4 con una versión parcheada de IsaacGymEnvs, y el entrenamiento emplea aprendizaje por refuerzo con recompensas binarias (éxito/fracaso) durante 8.000 iteraciones.

Las diez políticas cubren combinaciones de mano diestra y brazo: Shadow, WUJI, Shadow + FR3 e Inspire + FR3, en configuraciones próximas ("prox") y separadas ("sep015", "sep020", "sep025", donde el sufijo corresponde a la separación en metros). Los archivos se distribuyen como `shadow_prox_binary`, `shadow_sep015_binary`, `shadow_sep020_binary`, `shadow_sep025_binary`, `wuji_prox_binary`, `wuji_sep020_binary`, `fr3shadow_prox_binary`, `fr3shadow_sep020_binary`, `fr3inspire_prox_binary` y `fr3inspire_sep020_binary`. La model card no especifica número de tokens, composición del dataset (no aplica), ni uso de RLHF o DPO (no aplica). Tampoco detalla la red neuronal concreta (capas, tamaño de capa, función de valor), por lo que ese dato queda como no disponible.

## Capacidades

- Control de agarre diestro multiobjeto en simulación para manos Shadow, WUJI e Inspire, con o sin brazo Franka FR3.
- Ejecución de un único agarre sobre varios objetos próximos ("prox").
- Ejecución de secuencias de agarre sobre objetos separados, con separaciones de 0,15 m, 0,20 m y 0,25 m.
- Operación basada en estado (observaciones de estado y trayectoria de referencia), sin necesidad de cámara ni procesamiento visual.
- Aprendizaje de correcciones residuales sobre una trayectoria de referencia, lo que permite acoplar la política a distintos planificadores que aporten la referencia.
- Evaluación reproducible mediante los scripts `reproduce.py verify` y `reproduce.py eval --experiment <id> --smoke` del repositorio oficial.
- No soporta tool calling, ni agentes de lenguaje, ni capacidades multilingües, ni visión, ni audio: no es un modelo de lenguaje ni multimodal.

## Casos de uso

- **Recogida de objetos en almacén con mano Shadow:** la política `shadow_prox_binary` permite agarrar varios objetos situados en un mismo racimo con un solo cierre, reduciendo el número de ciclos de manipulación frente a un agarre objeto a objeto.
- **Clasificación de piezas separadas con Shadow:** las políticas `shadow_sep015_binary`, `sep020` y `sep025` cubren objetos separados entre 0,15 y 0,25 m, adecuadas para tareas de pick-and-place secuencial sobre bandejas con separación conocida.
- **Manipulación con brazo Franka FR3 y mano Shadow:** `fr3shadow_prox_binary` y `fr3shadow_sep020_binary` sirven para validar en simulación una célula robotizada que combine brazo de 7 ejes y mano de 24 articulaciones antes de llevar el controlador a hardware.
- **Investigación en aprendizaje por refuerzo residual:** el repositorio permite reproducir el entrenamiento con recompensa binaria en 8.000 iteraciones, útil como línea base para comparar formulaciones residuales frente a políticas que generan la trayectoria completa.
- **Transferencia a mano WUJI:** `wuji_prox_binary` y `wuji_sep020_binary` permiten evaluar la misma formulación en una mano de menor coste que la Shadow, con vistas a despliegues con restricciones de presupuesto.
- **Generación de datos de entrenamiento en simulación:** las políticas pueden ejecutarse en Isaac Gym para producir trayectorias de agarre etiquetadas que alimenten un modelo de imitación o un planificador de alto nivel.
- **Validación de planificadores de trayectoria:** al ser residual, la política acepta referencias de un planificador externo; se puede medir la robustez de dicho planificador observando cuánto necesita corregir la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe la metodología (correcciones residuales, recompensa binaria, 8.000 iteraciones) y los comandos de evaluación, sin tasas de éxito ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,2 GB, de modo que los diez checkpoints juntos caben holgadamente en cualquier GPU con varios GB de memoria; el peso de cada política individual es aún menor.
- GPU recomendadas: no disponibles explícitamente. La evaluación requiere Linux, CUDA e Isaac Gym Preview 4, que exige una GPU NVIDIA compatible con CUDA; no se especifica modelo mínimo.
- GPU de consumo: no se indica compatibilidad; la dependencia de Isaac Gym Preview 4 limita el despliegue a GPUs NVIDIA con CUDA, pero no se confirma funcionamiento en RTX 4090 ni en gamas inferiores.
- Opciones de despliegue: el único soporte documentado es el repositorio MoDex con Isaac Gym Preview 4 e IsaacGymEnvs parcheado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponibles. La prueba de humo ejecuta una ronda con 64 entornos en paralelo, pero no se publican tiempos.
- Descarga de pesos: `hf download jingxiong/MoDex --include "checkpoints/*" --local-dir .`.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye referencias a líneas base ni a otros métodos de agarre diestro multiobjeto con los que contrastar parámetros, contexto o rendimiento. Cualquier comparación numérica sería inventada, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Las políticas son "state-based": requieren exactamente las definiciones de observación y acción del entorno MoDex; no funcionan con entradas distintas sin reentrenamiento.
- Solo se han validado en simulación. La propia model card advierte de que los resultados en simulación no establecen un funcionamiento seguro en robots físicos.
- Cada checkpoint está asociado a un robot y a un intervalo de separación concretos; usar la política equivocada para la mano, el brazo o la disposición de objetos no está soportado.
- La recompensa binaria puede provocar comportamientos poco suaves o frágiles ante contactos no vistos durante el entrenamiento.
- No hay cuantizaciones ni formatos alternativos: el despliegue en hardware embebido o con requisitos de latencia estricta exigiría trabajo adicional.
- Licencia Apache 2.0 para los checkpoints, pero los activos y el código de terceros (por ejemplo Isaac Gym, IsaacGymEnvs) mantienen sus propias licencias, que deben revisarse antes de uso comercial.
- No se publican métricas de éxito, sesgos ni análisis de fallos; la evaluación queda a cargo de quien reproduzca el entorno.
- Idioma y documentación: la model card está en inglés y no se declaran idiomas soportados (no aplica a un modelo de robótica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jingxiong/MoDex
- Checkpoints: https://huggingface.co/jingxiong/MoDex/tree/main/checkpoints
- Artículo (arXiv 2610.23888): https://arxiv.org/abs/2610.23888
- Repositorio de código: https://github.com/Aurora-Xiong/MoDex
- Implementación de referencia (commit): https://github.com/Aurora-Xiong/MoDex/tree/c11efbb6d676233b8c5e5392ed88299a379bc87d
- Guía de instalación: https://github.com/Aurora-Xiong/MoDex#installation
- Licencia de los checkpoints: https://huggingface.co/jingxiong/MoDex/blob/main/checkpoints/LICENSE
- Aviso legal: https://huggingface.co/jingxiong/MoDex/blob/main/checkpoints/NOTICE
