# gehaozhang/gam-robotwin

## Resumen

GAM-RoboTwin es un conjunto de pesos para robótica manipulativa bimanual publicado por el investigador GehaoZhang (repositorio `gehaozhang/gam-robotwin` en Hugging Face). Implementa el modelo GAM (Grounded Action Model), una política de imitación que fundamenta los objetos nombrados en la instrucción mediante un detector 3D de vocabulario abierto (WildDet3D), convierte cada objeto en una caja 3D, una nube de puntos y un conjunto reducido de tokens de imagen, y predice secuencias de acciones (action chunks) con un transformer de flow matching. El repositorio contiene el detector ajustado para RoboTwin y un "action expert" independiente para cada una de las 50 tareas del benchmark RoboTwin 2.0.

El modelo resuelve el problema de conectar instrucciones en lenguaje natural con la geometría 3D de la escena para generar acciones motrices, sin depender de mapas de profundidad del simulador ni del estado interno de los objetos: la configuración es monococular y el detector solo ve RGB. Es relevante porque demuestra que el grounding 3D explícito, aprendido de forma abierta, puede servir como base para políticas robóticas generalistas, y porque publica resultados por tarea en escenas limpias y aleatorizadas.

La ficha se basa únicamente en la información de la model card y los metadatos del repositorio. No se dispone de detalles sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de imitación con detector 3D de vocabulario abierto (WildDet3D) y transformer de flow matching para predicción de acciones |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idioma no especificado) |
| Licencia | sam-license (license: other, enlace a la licencia de SAM3 de Meta) |
| Formato de pesos | no disponible (repo de 99,5 GB; pesos referenciados desde `configs/robotwin/<task>.yaml`) |

## Arquitectura y entrenamiento

GAM combina dos componentes. Por un lado, un detector 3D de vocabulario abierto (WildDet3D) ajustado para RoboTwin que, a partir únicamente de la imagen RGB, localiza cada objeto nombrado en la instrucción y lo representa como caja 3D, nube de puntos retroproyectada desde su propia profundidad predicha y un puñado de tokens de imagen. Por otro, un transformer de flow matching que consume esas representaciones y predice chunks de acciones. El grounding se realiza por texto en cada fotograma (`grounding: text`), de modo que cada objeto se localiza a partir de su nombre.

El entrenamiento es de imitación (imitation learning) sobre demostraciones de RoboTwin 2.0, con un experto entrenado por tarea (50 en total). La configuración es monococular: no se usa profundidad del simulador ni estado de los objetos ni en entrenamiento ni en evaluación. Ocho tareas (`blocks_ranking_rgb`, `blocks_ranking_size`, `place_cans_plasticbox`, `place_container_plate`, `place_object_basket`, `press_stapler`, `rotate_qrcode`, `stack_blocks_two`) usan un checkpoint de un paso intermedio de entrenamiento, seleccionado mediante esta evaluación. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Manipulación robótica bimanual: ejecuta 50 tareas de RoboTwin 2.0 (apilar bloques, verter, abrir puertas, entregar objetos, pulsar interruptores, etc.).
- Grounding 3D de vocabulario abierto: localiza objetos a partir de su nombre en la instrucción y los representa con cajas 3D y nubes de puntos.
- Percepción monococular: funciona solo con RGB, sin profundidad del simulador ni estado de objetos.
- Predicción de chunks de acciones mediante flow matching.
- Generalización a escenas aleatorizadas (variante Hard) y a escenas limpias (Easy).
- Entrenamiento de expertos propios a partir de demostraciones del usuario.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo; es un modelo específicamente robótico.

## Casos de uso

- Evaluación de referencia en RoboTwin 2.0: ejecutar los 50 expertos publicados en escenas limpias y aleatorizadas para comparar políticas de manipulación bimanual con una línea base reproducible.
- Investigación en grounding 3D para robótica: usar el detector WildDet3D y las representaciones de caja y nube de puntos como módulo de percepción en nuevas políticas.
- Entrenamiento de políticas propias: reutilizar la configuración y el pipeline de instalación (`scripts/install.sh --robotwin`) para entrenar expertos a partir de demostraciones propias en el simulador.
- Estudio de robustez ante aleatorización: comparar el rendimiento Easy frente a Hard por tarea para identificar qué habilidades (p. ej., apilado fino, colocación en contenedores) degradan más con la variación de escena.
- Ablación de percepción monococular: medir el impacto de eliminar la profundidad del simulador y el estado de objetos en el éxito de la tarea.
- Prototipado de manipulación bimanual en simulación antes de transferir a un entorno real, dado que el modelo opera con percepción puramente visual.
- Análisis de fallos por tarea: las tareas con éxito bajo (p. ej., `move_stapler_pad` 12,5 %, `place_mouse_pad` 10,0 %) sirven como casos de estudio para mejorar la percepción o la planificación.

## Benchmarks y rendimiento

Resultados publicados en la model card: tasa de éxito (%) de los 50 expertos en escenas limpias (Easy) y aleatorizadas (Hard), 20 episodios por tarea, configuración monococular.

| Métrica | Easy | Hard | Media |
|---|---:|---:|---:|
| Media sobre 50 tareas | 67,6 | 44,0 | 55,8 |

Tareas destacadas (Easy / Hard / Media):

| Tarea | Easy | Hard | Media |
|---|---:|---:|---:|
| `adjust_bottle` | 100 | 100 | 100,0 |
| `grab_roller` | 100 | 100 | 100,0 |
| `shake_bottle` | 100 | 90 | 95,0 |
| `shake_bottle_horizontally` | 95 | 95 | 95,0 |
| `place_burger_fries` | 90 | 95 | 92,5 |
| `stack_bowls_two` | 85 | 95 | 90,0 |
| `click_alarmclock` | 95 | 80 | 87,5 |
| `handover_mic` | 100 | 75 | 87,5 |
| `open_laptop` | 100 | 75 | 87,5 |
| `place_mouse_pad` | 15 | 5 | 10,0 |
| `move_stapler_pad` | 25 | 0 | 12,5 |
| `blocks_ranking_rgb` | 15 | 15 | 15,0 |

El detalle completo de las 50 tareas está en la model card. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 99,5 GB, correspondiente al detector ajustado más 50 expertos de acción; los archivos se descargan bajo demanda desde `configs/robotwin/<task>.yaml`.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio proporciona código propio (GitHub `GehaoZhang6/Grounded-Action-Model`) con instalación mediante conda (Python 3.11) y `scripts/install.sh --robotwin /path/to/RoboTwin`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencias del mismo ámbito podrían citarse otras políticas para RoboTwin 2.0 o para manipulación bimanual, pero no se han incluido resultados que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAM-RoboTwin | no disponible | no disponible | 55,8 % media (Easy 67,6 / Hard 44,0) | sam-license | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy desigual por tarea: la media cae del 67,6 % (Easy) al 44,0 % (Hard), y varias tareas quedan por debajo del 25 % de éxito.
- Ocho tareas usan checkpoints intermedios de entrenamiento, no el modelo final, lo que limita la comparabilidad.
- Rendimiento evaluado únicamente en simulación (RoboTwin 2.0); no hay evidencia de transferencia a robots reales.
- Percepción monococular: la precisión depende de la calidad del detector 3D y de la profundidad predicha; errores de grounding se propagan a la acción.
- Un experto por tarea: no es un modelo único generalista y requiere seleccionar el checkpoint adecuado para cada tarea.
- Licencia `sam-license` (basada en la de SAM3 de Meta): deben revisarse las restricciones para uso comercial antes de desplegar.
- No se documentan sesgos, idiomas soportados ni comportamiento ante instrucciones fuera de distribución.
- Riesgo de sobreajuste a las distribuciones de RoboTwin 2.0; la generalización a otras escenas no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/gehaozhang/gam-robotwin
- Paper: https://arxiv.org/abs/2609.23863
- Código: https://github.com/GehaoZhang6/Grounded-Action-Model
- Modelo GAM-LIBERO-PRO: https://huggingface.co/gehaozhang/gam-libero-pro
- Detector GAM-WildDet3D: https://huggingface.co/gehaozhang/gam-wilddet3d
- Ficheros de tareas (dataset): https://huggingface.co/datasets/gehaozhang/gam-libero-pro-assets
- Licencia: https://github.com/facebookresearch/sam3/blob/main/LICENSE
