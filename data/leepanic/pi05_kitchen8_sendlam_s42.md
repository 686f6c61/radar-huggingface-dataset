# leepanic/pi05_kitchen8_sendlam_s42

## Resumen

pi05_kitchen8_sendlam_s42 es un conjunto de checkpoints agregados de un modelo de política robótica (vision-language-action, VLA) derivado de pi0.5 (openpi), entrenado mediante aprendizaje federado sobre el conjunto de tareas de cocina RoboCasa365. Lo publica el usuario leepanic en Hugging Face y se enmarca en un experimento de investigación sobre agregación de pesos en entrenamiento federado, concretamente la variante denominada "sender lambda" (método B) con semilla 42.

El modelo parte de pi05_base y se ajusta completamente (full fine-tune) en un escenario federado de 8 clientes durante 100 rondas de 250 pasos cada una, con batch de 32 muestras propias y 16 ventanas del banco compartido. La innovación metodológica consiste en ponderar la pérdida del banco compartido con un coeficiente lambda por cliente (media 0,237) en lugar de un peso global uniforme, y en aplicar el gradiente del banco únicamente al experto de acción.

Es relevante para investigadores en robótica y aprendizaje federado porque publica no solo los pesos agregados del servidor (cada 10 rondas, de la 10 a la 100) sino también estadísticas por cliente y ronda y, cuando están disponibles, evaluaciones de 50 episodios por celda. El repositorio es grande (134,1 GB) y está pensado para reproducir y comparar métodos de coentrenamiento federado, no para despliegue directo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 sobre backend openpi JAX; no se detalla la configuración interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints de tensores entrenables, cargables con `decent-vla`, backend openpi) |
| Tamano del repositorio | 134,1 GB |
| Punto de partida | pi05_base |
| Entrenamiento | Federado, 8 clientes, 100 rondas x 250 pasos, batch 32 propias + 16 ventanas de banco |
| Checkpoints incluidos | Rondas 10 a 100, una cada 10 rondas (10 ficheros) |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo es un ajuste de pi0.5 en su implementación openpi (JAX), una política VLA que combina percepción visual y lenguaje para generar acciones robóticas. La model card no detalla la arquitectura interna (número de capas, dimensión, mecanismo de atención), por lo que esos datos deben consultarse en la documentación de openpi y pi0.5. Sí se especifica que el ajuste es completo desde pi05_base y que el gradiente de la pérdida del banco compartido se propaga únicamente al experto de acción, lo que sugiere una separación entre un tronco compartido y un módulo específico de acción.

El entrenamiento es federado con 8 clientes y 100 rondas de 250 pasos. En cada paso se combinan 32 muestras locales del cliente con 16 ventanas del banco compartido, y la contribución del banco se pondera con un coeficiente lambda propio de cada cliente que libera su trozo (media 0,237). Este diseño corresponde al método "sender lambda", gemelo del brazo "Ours" del artículo de referencia con coeficiente w010 y experto local. El conjunto de datos es RoboCasa365, escenario kitchen8, con 8 celdas de tareas de cocina. No se indica el número total de tokens ni la composición detallada del dataset más allá de esta descripción.

## Capacidades

- Control robótico de manipulación en entornos de cocina simulados (RoboCasa365, escenario kitchen8).
- Generación de acciones a partir de observaciones visuales e instrucciones en lenguaje, propia de la familia pi0.5.
- Ejecución de políticas multi-paso con replanificación cada 5 pasos (`replan 5` en la configuración de evaluación).
- Evaluación en modo clutter (`clutter_mode 1`), es decir, con objetos adicionales que dificultan la percepción y la manipulación.
- Coentrenamiento federado: los checkpoints reflejan la agregación de 8 clientes, útil para estudiar dinámicas de compartición de pesos.
- No se documentan capacidades de tool calling, agentes conversacionales, matemáticas ni generación de texto general; el modelo está especializado en acción robótica.

## Casos de uso

- Investigación en aprendizaje federado para robótica: comparar la variante "sender lambda" con el brazo de referencia w010 usando los checkpoints de las rondas 10 a 100 y las estadísticas por cliente.
- Reproducción de experimentos: cargar los checkpoints con `decent-vla` (backend openpi) y el `config.json` de la ejecución para replicar las evaluaciones de 50 episodios por celda.
- Estudio de la ponderación por cliente: analizar cómo el coeficiente lambda individual (media 0,237) afecta a la convergencia y a la transferencia entre clientes usando los ficheros `accord_cotrain_c*.jsonl`.
- Evaluación de políticas VLA en cocina simulada: medir tasas de éxito en las 8 celdas de kitchen8 con semilla 42 y clutter_mode 1.
- Análisis de la evolución por rondas: comparar el rendimiento de los checkpoints de ronda 10, 20, ..., 100 para estudiar curvas de aprendizaje federado.
- Punto de partida para ajuste posterior: usar un checkpoint agregado como inicialización para nuevos experimentos federados o centralizados en RoboCasa365.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona directorios `eval_r50/` y `eval_r100/` con 8 celdas x 50 episodios, pero no incluye las cifras de éxito en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 134,1 GB y cada checkpoint contiene los tensores entrenables, por lo que el requisito depende del tamaño real del modelo pi0.5, no especificado.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio y el backend JAX de openpi, se requiere hardware de centro de datos (A100/H100) para entrenamiento; para inferencia habría que confirmar el tamaño del modelo.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos de cuantización ni de versiones GGUF.
- Opciones de despliegue: `decent-vla` con backend openpi (JAX) y el `config.json` de la ejecución. No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a políticas robóticas de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_kitchen8_sendlam_s42 | no disponible | no disponible | VLA robótica, RoboCasa kitchen8 | MIT | Hugging Face (leepanic) |
| Brazo de referencia w010 (paper "Ours") | no disponible | no disponible | VLA robótica, RoboCasa kitchen8 | no disponible | no disponible |
| pi05_base (openpi) | no disponible | no disponible | VLA robótica general | no disponible | openpi (Physical Intelligence) |

La comparación cuantitativa con alternativas no está disponible: la model card no incluye cifras de rendimiento ni especificaciones de tamaño que permitan una comparativa numérica rigurosa.

## Limitaciones y advertencias

- Modelo de investigación: los checkpoints son agregados de servidor de un experimento federado concreto; no están pensados como producto listo para producción.
- Especialización estrecha: entrenado en RoboCasa365 kitchen8 con clutter_mode 1; el rendimiento fuera de ese dominio no está documentado.
- Sin datos de sesgo, alucinación o robustez: no se han publicado análisis de sesgos ni evaluaciones de seguridad.
- Licencia MIT: permite uso comercial, pero el modelo depende de pi05_base y openpi, cuyas licencias deben verificarse por separado.
- Tamaño del repositorio: 134,1 GB dificulta la descarga y el almacenamiento; conviene descargar solo los checkpoints necesarios.
- Idiomas: no disponibles; el modelo no está orientado a texto multilingüe.
- Reproducibilidad: los resultados dependen de la semilla 42, de la configuración `decent-vla` y de la rama `feat/sender-lambda-4cell`; cambios en el código pueden alterar las evaluaciones.
- Sin métricas publicadas en la model card: las cifras de éxito de `eval_r50/` y `eval_r100/` no se incluyen en el texto, por lo que no se puede validar el rendimiento sin ejecutar la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/leepanic/pi05_kitchen8_sendlam_s42
- Código `decent-vla` (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`): https://github.com/kevinDuan1/decent-vla
- openpi (Physical Intelligence): no disponible en la información proporcionada
- Artículo de referencia del brazo "Ours" (w010): no disponible en la información proporcionada
- RoboCasa365: no disponible en la información proporcionada
