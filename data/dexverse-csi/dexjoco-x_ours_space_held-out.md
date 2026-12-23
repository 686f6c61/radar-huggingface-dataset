# Dexverse-CSI/DexJoCo-X_Ours_space_held-out

## Resumen

DexJoCo-X_Ours_space_held-out es un artefacto de investigación publicado por Dexverse-CSI dentro del proyecto DexJoCo-X, orientado a manipulación diestra (dexterous manipulation) y aprendizaje entre morfologías (cross-embodiment) en robótica. No es un modelo de lenguaje, sino un conjunto de pesos y ficheros de configuración que definen un espacio latente jerárquico de dedos de 32 dimensiones (`hier_codec.pt`, `morph.json`, `hands.json`, `settings.json`) para una mano derecha en tareas de un solo brazo.

Su relevancia radica en que propone una representación compacta y compartida del espacio de dedos que permite transferir control entre manos con distinta morfología. El repositorio se publica como versión de desarrollo con celdas *held-out* (hammer_nail con xhand, pick_bucket con allegro y single_hand_hanoi con wuji) que no se usaron durante el entrenamiento, lo que sugiere que su función principal es servir como banco de evaluación de generalización entre morfologías.

El repositorio tiene un tamaño de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y no incluye información sobre licencia, idiomas ni parámetros del modelo. La model card advierte explícitamente de que la estructura final del artefacto no está fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de robótica; espacio latente jerárquico de dedos de 32 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`hier_codec.pt`) junto con ficheros JSON de configuración (`morph.json`, `hands.json`, `settings.json`) |

## Arquitectura y entrenamiento

La información disponible describe un *codec* jerárquico de espacio de dedos (`hier_codec.pt`) que proyecta el control de la mano en un espacio latente de 32 dimensiones. El artefacto se organiza en la carpeta `right_single/`, correspondiente a mano derecha y tareas de un solo brazo, con 18 celdas de entrenamiento según la tabla de la model card.

Las celdas *held-out* empleadas para evaluación son tres combinaciones mano-tarea: `hammer_nail:xhand`, `pick_bucket:allegro` y `single_hand_hanoi:wuji`. No se proporcionan datos sobre el número de tokens, la composición del dataset, el algoritmo de entrenamiento ni si hubo fases de ajuste por refuerzo o preferencias. La model card indica que se trata de una versión de desarrollo y que la estructura final no está fijada, por lo que la arquitectura concreta del codec (tipo de red, capas, dimensionalidad interna) no está documentada.

## Capacidades

- Representación latente jerárquica del espacio de dedos en 32 dimensiones para control de manos diestras.
- Transferencia entre morfologías (cross-embodiment) entre distintas manos robóticas, con celdas de evaluación que cubren xhand, allegro y wuji.
- Soporte de tareas de manipulación de un solo brazo con mano derecha (`right_single/`).
- Evaluación de generalización mediante celdas *held-out* no vistas en entrenamiento.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües, modo de razonamiento o audio.

## Casos de uso

- Evaluación de generalización entre morfologías: usar las tres celdas *held-out* (`hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`) para medir cuánto degrada el codec cuando cambia la mano o la tarea respecto a las 18 celdas de entrenamiento.
- Control de mano derecha en tareas de un solo brazo: cargar `right_single/` junto con `morph.json` y `hands.json` para mapear acciones de alto nivel al espacio de dedos de la mano objetivo en un pipeline de simulación.
- Base para investigación en representaciones compartidas de manos: el espacio latente de 32 dimensiones sirve como interfaz común entre políticas entrenadas para manos distintas, reduciendo el coste de reentrenar por morfología.
- Punto de partida para ablaciones de estructura: al declararse versión de desarrollo con estructura no fijada, es adecuado para comparar variantes del codec jerárquico frente a representaciones planas del espacio de dedos.
- Integración en bancos de pruebas de manipulación diestra: los ficheros JSON de morfología y manos permiten reproducir la configuración de cada celda de evaluación en un entorno simulado tipo MuJoCo.
- Referencia para comparativas de cross-embodiment: sirve como línea base "Ours" frente a otros métodos del proyecto DexJoCo-X en las mismas celdas *held-out*.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un artefacto muy pequeño, pero no se documenta el número de parámetros de `hier_codec.pt`.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifica el tamaño del codec).
- Opciones de despliegue: no disponible; el formato de pesos es PyTorch (`.pt`), por lo que la carga se haría con PyTorch, pero no se documenta ningún servidor de inferencia compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados numéricos frente a alternativas del mismo proyecto o de la literatura de cross-embodiment.

## Limitaciones y advertencias

- Versión de desarrollo: la model card advierte de que la estructura final no está fijada, por lo que la interfaz y los ficheros pueden cambiar sin aviso.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Cobertura limitada: solo se publica la carpeta `right_single/` (mano derecha, tareas de un solo brazo, 18 celdas de entrenamiento); no hay artefactos para mano izquierda ni tareas bimanuales en la información disponible.
- Sin documentación de arquitectura ni de entrenamiento: no se detallan capas, datos, ni procedimiento de ajuste, lo que dificulta reproducir o auditar el artefacto.
- Sin métricas publicadas: no hay benchmarks ni curvas de aprendizaje que permitan estimar el rendimiento real en las celdas *held-out*.
- Riesgo de sobreajuste a las 18 celdas de entrenamiento: al ser un conjunto reducido de celdas, la generalización a morfologías o tareas nuevas no está cuantificada.
- Repositorio sin tracción: 0 descargas y 0 likes, sin señales de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_Ours_space_held-out
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
