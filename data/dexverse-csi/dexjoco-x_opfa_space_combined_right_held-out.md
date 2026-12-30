# Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_held-out

## Resumen

DexJoCo-X_OPFA_space_combined_right_held-out es un artefacto de política de manipulación diestra (dexterous manipulation) para robótica, publicado por Dexverse-CSI bajo el paraguas del benchmark DexJoCo-X. Se trata de la mitad derecha de una política combinada concebida para ejecutar tanto tareas de brazo único como bimanuales, y se distribuye junto a su contraparte izquierda (DexJoCo-X_OPFA_space_combined_left_held-out), siguiendo una separación mano izquierda/mano derecha.

El modelo opera en el espacio latente de la mano OPFA (1024 dimensiones) proyectado en sus 32 coordenadas principales, lo que permite compartir una representación entre distintas morfologías de mano (cross-embodiment). Ha sido entrenado en 36 celdas de entrenamiento y evaluado sobre 6 celdas held-out no vistas durante el entrenamiento (hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji, bimanual_microwave_cook:xhand, bimanual_photograph:allegro y bimanual_unlock_ipad:wuji).

Es relevante ahora porque el repo acaba de publicarse (creado el 30 de diciembre de 2026) con 0 descargas y 0 likes, por lo que su interés es fundamentalmente para investigadores que quieran reproducir o extender el benchmark DexJoCo-X en el espacio OPFA. No se han publicado ni la arquitectura de red ni el número de parámetros en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de robótica en espacio latente OPFA; estructura de red no publicada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de robótica, no de texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.1 GB; contiene `settings.json` de configuración de entrenamiento) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una política entrenada para manipulación diestra en el benchmark DexJoCo-X, diseñada para manejar tanto tareas de brazo único como bimanuales con una sola política. La acción se representa en el espacio latente de la mano OPFA (1024-D) restringido a sus 32 coordenadas principales, una decisión que permite la transferencia entre morfologías distintas de mano robótica (xhand, allegro, wuji), el eje del atributo cross-embodiment.

El entrenamiento cubre 36 celdas y deja 6 celdas fuera para evaluación held-out, de modo que el modelo sirve como base para medir generalización a configuraciones mano-tarea no vistas. No se han publicado detalles sobre el número de tokens, la composición del dataset, si se aplicó RLHF/DPO ni innovaciones técnicas concretas; la configuración exacta de entrenamiento está en `settings.json` dentro del repositorio, pero su contenido no aparece en la información proporcionada.

## Capacidades

- Manipulación diestra de la mano derecha en tareas de brazo único y bimanuales.
- Política única entrenada para el benchmark DexJoCo-X, con soporte de las morfologías xhand, allegro y wuji en las celdas held-out.
- Representación de acciones en el espacio latente OPFA (1024-D) en 32 coordenadas principales, lo que facilita el cross-embodiment.
- Evaluación held-out en tareas: hammer_nail (xhand), pick_bucket (allegro), single_hand_hanoi (wuji), bimanual_microwave_cook (xhand), bimanual_photograph (allegro) y bimanual_unlock_ipad (wuji).
- Requiere emparejarse con DexJoCo-X_OPFA_space_combined_left_held-out para ejecutar la política bimanual completa.
- No se reportan capacidades de generación de texto, tool calling, agentes, visión ni multilingüismo.

## Casos de uso

- Investigación en cross-embodiment: usar el espacio latente OPFA (1024-D, 32 coordenadas principales) para transferir una misma política entre manos de distintas marcas (xhand, allegro, wuji) sin reentrenar desde cero.
- Replicar y extender el benchmark DexJoCo-X: las 6 celdas held-out permiten medir la generalización a combinaciones mano-tarea no vistas y contrastar con nuevas variantes del modelo.
- Políticas bimanuales en manipulación de objetos grandes: combinando esta mitad derecha con la mitad izquierda se puede entrenar o evaluar una política común para tareas como bimanual_microwave_cook, bimanual_photograph y bimanual_unlock_ipad.
- Estudio de separación de manos: el diseño left/right permite analizar si el comportamiento bimanual emerge mejor con pesos compartidos o con pesos específicos por mano.
- Evaluación en simulación antes de sim-to-real: las celdas held-out son un banco de pruebas para el rendimiento fuera de distribución antes de validar en hardware.
- Base de referencia para nuevos benchmarks de robótica diestra: al ser un artefacto pequeño (0.1 GB) y con `settings.json`, es utilisable como punto de partida para experimentos comparativos.
- Investigación de controles espaciales latentes: usar las 32 coordenadas principales como espacio de acción de baja dimensión para comparar con espacios articulares directos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0.1 GB, pero no se ha publicado el tamaño de los pesos ni la precisión, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible.
- Comportamiento en GPU de consumo: no disponible; por el tamaño del repo (0.1 GB) es plausible que el checkpoint sea pequeño, pero no hay confirmación de los pesos ni de su formato.
- Opciones de despliegue: no disponible; la información no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y estas herramientas están orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_OPFA_space_combined_right_held-out | Política de manipulación diestra (DexJoCo-X) | No disponible | No aplica | No disponible | Hugging Face (0 descargas) |
| DexJoCo-X_OPFA_space_combined_left_held-out | Mitad izquierda de la política combinada | No disponible | No aplica | No disponible | Hugging Face (Dexverse-CSI) |
| Otras políticas cross-embodiment de manipulación diestra | No disponible | No disponible | No aplica | No disponible | No disponible |

No se dispone de información sobre alternativas concretas del mismo autor o de terceros en la información proporcionada, por lo que la comparativa se limita a la contraparte izquierda publicada por el mismo autor.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin conocimiento previo; conviene consultar con el autor antes de cualquier aplicación productiva.
- Es solo la mitad derecha de una política combinada; usada de forma aislada no reproduce la política bimanual completa (requiere el artefacto `_left_held-out`).
- Artefacto recién creado (30 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia externa de validación ni de resultados de rendimiento.
- Las 6 celdas held-out son, por definición, no vistas en entrenamiento; las tasas de acierto en ellas pueden ser sensiblemente menores que en las 36 celdas de entrenamiento y no están reportadas.
- No se ha publicado arquitectura, número de parámetros, formato de pesos ni hiperparámetros (solo un `settings.json` no incluido en la información), lo que dificulta la reproducción.
- No se han reportado sesgos, riesgos de alucinación ni limitaciones de idioma aplicables (no es un modelo de lenguaje); sí aplica el riesgo propio de la robótica: comportamiento erróneo en simulación puede no trasladarse a hardware real.
- La cobertura de morfologías se limita a xhand, allegro y wuji en las celdas held-out; la validez en otras manos no está demostrada.
- Riesgo de alucinación: no aplica en el sentido textual, pero las políticas de robótica pueden producir acciones inválidas fuera de distribución.

## Enlaces

- Modelo (este): https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_held-out
- Contraparte izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_held-out
- Repositorio del autor en Hugging Face: https://huggingface.co/Dexverse-CSI
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
