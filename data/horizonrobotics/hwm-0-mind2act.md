# HorizonRobotics/HWM-0-Mind2Act

## Resumen

HWM-0-Mind2Act es un checkpoint de pesos publicado por HorizonRobotics bajo el identificador HWM (probablemente "Horizon World Model"), orientado al denominado "Mind2Act World". El repositorio contiene un snapshot de pesos EMA en el paso 50k, un VAE de vídeo congelado, un codificador de texto, la configuración de inferencia, la normalización de observaciones y acciones, y la cinemática del enlace X5. Se distribuye en formato diffusers (safetensors) y ocupa 17,3 GB en el repositorio.

La model card es extremadamente escueta y de carácter operativo: indica que el snapshot debe descargarse en el directorio `model/` del snapshot fuente emparejado y que el servicio XPolicyLab se lanza siguiendo el README de dicho snapshot fuente para cada caso de benchmark. No se especifican arquitectura, número de parámetros, licencia, idiomas ni resultados de evaluación.

Por tanto, esta ficha describe lo que se puede inferir con rigor de los metadatos y de la nomenclatura (VAE de vídeo, codificador de texto, normalización de acciones, cinemática de un enlace robótico), y marca explícitamente como "no disponible" todo aquello que la información proporcionada no cubre. Es relevante ahora porque apunta a un modelo de mundo condicionado por lenguaje y acciones para robótica (posiblemente un world model de tipo difusión vídeo-acción), una categoría en rápido crecimiento, pero sin datos públicos suficientes para evaluarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (los componentes declarados son un VAE de vídeo congelado, un codificador de texto y un módulo de política/acción; la arquitectura del HWM no se detalla) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería diffusers) |
| Tamaño del repositorio | 17,3 GB |
| Checkpoint | EMA a 50k pasos |
| Componentes incluidos | pesos HWM, VAE de vídeo congelado, codificador de texto, configuración de inferencia, normalización de observaciones y acciones, cinemática del enlace X5 |
| Servicio de inferencia | XPolicyLab (lanzado desde el snapshot fuente emparejado) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del HWM. Los componentes declarados en el snapshot permiten inferir un pipeline de tipo modelo de mundo para robótica: un VAE de vídeo congelado que comprime observaciones visuales, un codificador de texto congelado que aporta condicionamiento lingüístico, y un módulo aprendido (los pesos HWM) que consume observaciones y acciones normalizadas y produce predicciones, presumiblemente en el espacio latente del VAE. La presencia de "X5 link kinematics" sugiere que el modelo está acoplado a la cinemática de un manipulador concreta (brazo X5), lo que condiciona su aplicabilidad a otros robots.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El único dato de entrenamiento es el paso del checkpoint (50k) y que se trata de pesos EMA, lo que indica un entrenamiento con media móvil exponencial de parámetros para estabilizar la inferencia.

## Capacidades

- Modelado de mundo condicionado por texto y acciones: el snapshot incluye codificador de texto y normalización de acciones, lo que apunta a predicción de dinámica o de observaciones futuras a partir de instrucciones y comandos motores.
- Generación en espacio latente de vídeo: el VAE de vídeo congelado permite codificar y decodificar observaciones visuales, habilitando rollouts imaginados o predicción de frames.
- Control de un manipulador concreto: la cinemática del enlace X5 está incluida, de modo que el modelo está preparado para producir o interpretar acciones en el espacio de ese robot.
- Integración con un servicio de inferencia (XPolicyLab) para ejecutar casos de benchmark.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión, audio u otras capacidades especiales: no disponible más allá del condicionamiento visual/textual descrito.

## Casos de uso

- Evaluación de políticas robóticas en benchmark: descargar el snapshot en el directorio `model/` del snapshot fuente y lanzar XPolicyLab para reproducir los casos de benchmark definidos por el autor; es el uso previsto explícito según la model card.
- Modelo de mundo para planificación con imaginación: usar el HWM para predecir rollouts latentes condicionados por instrucciones de texto y secuencias de acciones, y seleccionar la trayectoria con mejor recompensa estimada antes de ejecutarla en el robot X5.
- Aprendizaje por refuerzo en simulador aprendido: emplear el modelo como entorno diferenciable o muestreado para entrenar políticas sin coste de simulación física, aprovechando el VAE de vídeo para generar observaciones plausibles.
- Investigación en imitación condicionada por lenguaje: entrenar o afinar políticas que mapeen instrucciones en lenguaje natural a comandos del manipulador X5, usando la normalización de acciones incluida para mantener coherencia de escalas.
- Generación de datos sintéticos de manipulación: producir secuencias de vídeo y acciones coherentes con la cinemática X5 para aumentar datasets de entrenamiento de percepción o de control.
- Reproducibilidad de resultados: al fijar el checkpoint EMA 50k y la configuración de inferencia, permite replicar experimentos de forma determinista en entornos de investigación.
- Prototipado de pipelines texto-a-acción: integrar el codificador de texto y el módulo de acción en un servicio propio para experimentar con instrucciones en lenguaje natural sobre el robot X5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 17,3 GB en safetensors, por lo que cargar todos los componentes en fp16 requiere del orden de 17-20 GB de VRAM, y en fp32 aproximadamente el doble. El VAE de vídeo añade memoria adicional proporcional a la resolución y número de frames.
- GPU recomendadas: no disponibles de forma oficial; por el tamaño del checkpoint, una GPU con 24 GB (RTX 4090, A10G, L4 con cuantización) es el mínimo razonable para cargar el conjunto completo, y A100/H100 de 40-80 GB para lotes mayores o vídeo de alta resolución.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 (24 GB) con los pesos en fp16 y lotes pequeños; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: el servicio XPolicyLab indicado por el autor; al estar en formato diffusers, es compatible con la librería `diffusers` de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión vídeo-acción).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones que permitan una comparación rigurosa con otros world models o políticas robóticas (por ejemplo, variantes de diffusion policy o modelos de mundo vídeo-acción). Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre datos de manipulación robótica, puede heredar sesgos de las distribuciones de tareas, objetos y entornos del dataset, con degradación fuera de ellos.
- Riesgo de alucinación: en un modelo de mundo, se traduce en predicciones visuales o dinámicas plausibles pero físicamente incorrectas; no debe usarse como sustituto de un simulador físico validado en producción.
- Acoplamiento a hardware: la cinemática del enlace X5 incluida limita la transferencia directa a otros robots sin recalibración.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: no se puede garantizar el comportamiento del codificador de texto en castellano u otros idiomas.
- Snapshot de investigación: el checkpoint es un EMA a 50k pasos y el flujo de uso exige un snapshot fuente emparejado; no es un artefacto autónomo listo para producción.
- Sin métricas publicadas: no hay evidencia de rendimiento fuera del benchmark del autor, por lo que la evaluación en el caso de uso propio es imprescindible.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Mind2Act
- Snapshot fuente emparejado (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Documentación de XPolicyLab: no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
