# keanucz/realitycheck-joon-combo-policy

## Resumen

Reality Check policy weights (team "robot go brrrr") es un paquete de pesos para robótica de manipulación publicado por el usuario keanucz en Hugging Face bajo el identificador `keanucz/realitycheck-joon-combo-policy`. No se trata de un modelo de lenguaje, sino de una colección de sub-políticas y modelos de percepción que un router (`policy.router:RouterPolicy`) carga desde el directorio `/weights` para resolver episodios de una tarea de ensamblaje mecánico, asignando cada instrucción a la sub-política correspondiente.

El paquete combina detectores y estimadores de pose basados en Ultralytics YOLO11 (segmentación de piezas, pose de fixture y pose de tuercas en cámara de muñeca) con políticas de actuación de tipo ACT (Action Chunking Transformer) entrenadas por el equipo sobre datos de su propio simulador. El objetivo es ejecutar instrucciones como colocar una arandela sobre un tornillo vertical o apilar arandela y tornillo, usando renders sintéticos de las tareas públicas y escenas sintéticas con todas las piezas.

Es relevante en el contexto de competiciones de robótica tipo Reality Check, donde los equipos publican checkpoints entrenados exclusivamente con datos propios y sin recurrir a modelos fundacionales de terceros. El repositorio ocupa 0,1 GB y acumula 227 descargas, con licencia AGPL-3.0 heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: detectores YOLO11s-seg / YOLO11s-pose (Ultralytics) + políticas ACT (Action Chunking Transformer) + modelos gaussianos y plantillas NumPy |
| Parametros totales | no disponible (pesos repartidos en múltiples checkpoints `.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch/Ultralytics sin cuantización publicada) |
| Idiomas soportados | no disponible (las instrucciones se enrutan por texto, pero no se documenta cobertura lingüística) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics), `.json`, `.npz` |

## Arquitectura y entrenamiento

El sistema se organiza como un router que despacha cada episodio a una sub-política según la instrucción recibida. Para percepción, incluye `rc_v1/part_seg.pt`, un YOLO11s-seg con 14 clases (fixture más cada pieza del kit, incluida `nut_m36`), entrenado por Tika sobre renders del simulador de las tareas públicas y escenas sintéticas con todas las piezas, usando cámaras de muñeca, izquierda y derecha. Se acompaña de `rc_v1/bolt_size_model.json`, una gaussiana por cámara sobre (log ancho de cabeza, log ancho de vástago) de las máscaras de tornillo, que corrige las etiquetas de tamaño a partir de la geometría métrica, y de `rc_v1/fixture_pose.pt`, un YOLO11s-pose afinado sobre renders con 11 keypoints del fixture (7 bocas de asiento y 4 esquinas de huella).

Para las instrucciones de manipulación, `ring_act/` contiene la política ACT de Joon para colocar arandela sobre tornillo y los modelos de cámara de muñeca (`act.pt`, `ring_act.pt`, `wrist.pt`, `landmarks.npz`, `size.npz`, `inference.json`). `lean_stack/` agrupa los modelos de pose en muñeca y plantillas para apilar arandela y tornillo (`m36_pose.pt`, `m30_pose.pt`, `stack_pose.npz`, `stack_goal.npz`, `face_scan.npz`). Todas las políticas ACT y modelos de muñeca se entrenaron con datos propios del simulador del equipo, sin checkpoints de modelos fundacionales de terceros. Los YOLO son fine-tunes de pesos preentrenados de Ultralytics YOLO11.

## Capacidades

- Detección y segmentación de 14 clases de piezas y fixture en imágenes de tres cámaras (muñeca, izquierda, derecha).
- Estimación de pose del fixture con 11 keypoints (bocas de asiento y esquinas de huella).
- Estimación de pose de tuercas M36 y M30 en cámara de muñeca para tareas de apilado.
- Corrección de etiquetas de tamaño de tornillo mediante modelo gaussiano sobre geometría métrica.
- Política de actuación ACT para colocar arandela sobre tornillo vertical.
- Política de actuación para apilar arandela y tornillo con plantillas de objetivo y escaneo de cara.
- Enrutado de episodios por instrucción mediante `RouterPolicy`.
- No dispone de generación de texto, razonamiento lingüístico, tool calling ni capacidades multilingües documentadas.

## Casos de uso

- Ensamblaje automatizado de arandela sobre tornillo: la sub-política `ring_act/` ejecuta la colocación usando la pose de muñeca y los landmarks calibrados, adecuada para celdas de montaje con tornillos verticales.
- Apilado arandela-tornillo: `lean_stack/` emplea las poses M36/M30 y las plantillas de objetivo para guiar la secuencia de apilado en cámara de muñeca.
- Inspección y localización de piezas: `part_seg.pt` segmenta las 14 clases del kit en las tres cámaras, útil para inventario visual y verificación de presencia de componentes.
- Calibración de tamaño de tornillos: `bolt_size_model.json` corrige etiquetas métricas a partir de las máscaras, aplicable en control de calidad dimensional.
- Localización del fixture para agarre: `fixture_pose.pt` estima los 11 keypoints del fixture, permitiendo al robot posicionarse respecto a las bocas de asiento.
- Enrutado de instrucciones en un pipeline de competición: `RouterPolicy` selecciona la sub-política adecuada por instrucción, lo que facilita orquestar múltiples tareas en un mismo entorno simulado.
- Reproducción de experimentos en simulación: los pesos permiten replicar los episodios de las tareas públicas del entorno Reality Check.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de YOLO11s y políticas ACT pequeñas, la huella es reducida, pero no se documentan cifras.
- GPU recomendadas: no disponible; por el tamaño de los checkpoints (repo de 0,1 GB), es compatible con GPUs consumer, aunque no se especifica modelo.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de los pesos, pero no confirmado en la información disponible.
- Opciones de despliegue: carga vía `policy.router:RouterPolicy` desde `/weights`; los YOLO se sirven con la librería Ultralytics; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de manipulación para Reality Check con percepción YOLO11 + ACT).

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de simulador propios; el rendimiento en el mundo real no está documentado y puede degradarse por la brecha sim-to-real.
- Las políticas ACT están especializadas en tareas concretas (arandela sobre tornillo, apilado); no generalizan a otras manipulaciones.
- El detector de piezas cubre 14 clases cerradas; piezas fuera del kit no serán reconocidas.
- El enrutado depende de la coincidencia entre instrucción y sub-política; instrucciones no contempladas pueden fallar.
- Licencia AGPL-3.0: el uso comercial o la integración en servicios en red exige cumplir las obligaciones de copyleft de AGPL.
- La descripción del robot incluida en el código conserva sus propias licencias (LICENSE-UR12e, LICENSE-2F140), que deben respetarse por separado.
- No se documentan sesgos, idiomas ni riesgos de alucinación por tratarse de un modelo de robótica y no de lenguaje.
- Repositorio con 0 likes y 227 descargas; sin validación externa ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/keanucz/realitycheck-joon-combo-policy
- Ultralytics YOLO11 (dependencia de los detectores): https://github.com/ultralytics/ultralytics
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repos del equipo ni demos adicionales.
