# keanucz/realitycheck-natalie-policy

## Resumen

Reality Check policy weights es un conjunto de pesos para robótica de manipulación desarrollado por el equipo "robot go brrrr" y publicado bajo el identificador `keanucz/realitycheck-natalie-policy`. No se trata de un modelo de lenguaje, sino de un paquete de políticas y detectores visuales que un enrutador (`policy.router:RouterPolicy`) carga desde el directorio `/weights` para resolver tareas de ensamblaje mecánico a partir de la instrucción recibida en cada episodio. El repositorio combina detectores YOLO11s de Ultralytics (segmentación de piezas y estimación de pose de utillaje), modelos de tamaño de tornillo y políticas de actuación ACT para operaciones concretas como colocar arandelas o apilar tornillos.

La relevancia del paquete es acotada y muy específica: está pensado como entrega de un equipo para un entorno de competición o benchmark de robótica ("reality check"), con datos de entrenamiento generados íntegramente en simulador. No hay información pública sobre el número de parámetros, la longitud de contexto ni los idiomas soportados, porque el concepto de contexto no aplica a este tipo de modelos. El tamaño total del repositorio es de 0,1 GB y acumula 130 descargas en el momento de la consulta.

Conviene subrayar que la model card no documenta métricas de éxito, tasas de acierto ni protocolos de evaluación. La ficha que sigue refleja exclusivamente lo que el autor declara, marcando como "no disponible" todo aquello que no figura en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: detectores YOLO11s (segmentación y pose) de Ultralytics + políticas ACT (Action Chunking Transformer) + modelos gaussianos de tamaño de tornillo y plantillas `.npz` |
| Parametros totales | no disponible (no se publica el recuento; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de política robótica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones se enrutan por texto, pero no se declara cobertura lingüística) |
| Licencia | AGPL-3.0 (redes YOLO); el robot description incluido mantiene sus propias licencias LICENSE-UR12e y LICENSE-2F140 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics), `.json` (modelo gaussiano e inferencia), `.npz` (plantillas y landmarks) |

## Arquitectura y entrenamiento

El paquete no es un modelo único sino un enrutador que despacha cada episodio a una sub-política según la instrucción. Los componentes declarados son: `rc_v1/part_seg.pt`, un YOLO11s-seg con 14 clases (el utillaje más cada pieza del kit, incluida `nut_m36`), entrenado por Tika sobre renders de simulador de las tareas públicas y escenas sintéticas con todas las piezas y tres cámaras (muñeca, izquierda y derecha); `rc_v1/bolt_size_model.json`, una gaussiana por cámara sobre (log ancho de cabeza, log ancho de caña) de las máscaras de tornillo, usada para corregir etiquetas de tamaño a partir de geometría métrica; y `rc_v1/fixture_pose.pt`, un YOLO11s-pose ajustado sobre renders de simulador con 11 keypoints del utillaje (7 bocas de asiento y 4 esquinas de huella).

Las políticas de actuación son de Joon: `ring_act/` contiene `act.pt`, `ring_act.pt`, `wrist.pt`, `landmarks.npz`, `size.npz` e `inference.json`, una política ACT para colocar arandelas sobre tornillos y modelos de cámara de muñeca, entrenados por el equipo con datos propios de simulador y sin checkpoints de modelos fundacionales de terceros. `lean_stack/` incluye `m36_pose.pt`, `m30_pose.pt`, `stack_pose.npz`, `stack_goal.npz` y `face_scan.npz`, modelos de pose de cámara de muñeca y plantillas para las instrucciones de apilado arandela-luego-tornillo. No se documentan volúmenes de datos, número de tokens ni procesos de RLHF o DPO, que en este dominio no aplican.

## Capacidades

- Detección y segmentación de piezas de un kit mecánico con 14 clases, incluyendo tuerca `nut_m36`.
- Estimación de pose de utillaje con 11 keypoints (7 bocas de asiento y 4 esquinas de huella).
- Corrección de etiquetas de tamaño de tornillo mediante un modelo gaussiano sobre geometría métrica de las máscaras.
- Política ACT para colocar arandelas alrededor de un tornillo en posición vertical.
- Políticas de pose y plantillas para apilar arandela y tornillo (instrucciones de "lean stack").
- Enrutado por instrucción: el router selecciona la sub-política adecuada para cada episodio.
- Entrada multimodal de cámaras: muñeca, izquierda y derecha.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes multi-paso ni audio.

## Casos de uso

- Ensamblaje mecánico automatizado en simulación: el router recibe la instrucción del episodio y despacha a `part_seg.pt` para localizar piezas y a `fixture_pose.pt` para estimar la pose del utillaje, permitiendo planificar la manipulación con coordenadas métricas.
- Colocación de arandelas sobre tornillos verticales: la política `ring_act/` ejecuta la secuencia de aproximación y encaje usando la cámara de muñeca, adecuada porque fue entrenada específicamente para esa instrucción.
- Apilado arandela-tornillo: `lean_stack/` aporta modelos de pose y plantillas de objetivo para las instrucciones de apilado, con `face_scan.npz` para el escaneo de caras.
- Verificación de tamaño de tornillo: `bolt_size_model.json` corrige las etiquetas de tamaño a partir de la geometría de las máscaras, útil en control de calidad o en pipelines de datos sintéticos donde las etiquetas iniciales son ruidosas.
- Generación de datos sintéticos etiquetados: los detectores entrenados sobre renders de simulador pueden usarse para preetiquetar nuevas escenas y acelerar la anotación en un bucle de entrenamiento.
- Baseline para competiciones de robótica: al estar empaquetado como router con pesos y plantillas, sirve como punto de partida reproducible para equipos que participen en el mismo benchmark "reality check".
- Investigación en políticas visomotoras: las políticas ACT y los modelos de pose por cámara son un ejemplo concreto de pipeline sim-a-real acotado a un kit de piezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,1 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se documenta el consumo real.
- GPU recomendadas: no disponible. Por el tamaño de los modelos YOLO11s y las políticas ACT, una GPU de consumo media sería suficiente en principio, pero es una inferencia no confirmada por el autor.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el tamaño del repositorio lo hace plausible.
- Opciones de despliegue: la librería declarada es `ultralytics`, por lo que los `.pt` se cargan con esa librería; el resto de componentes (`.json`, `.npz`) se cargan desde el router `policy.router:RouterPolicy`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de manipulación para ensamblaje con YOLO11 + ACT) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre renders de simulador y escenas sintéticas; no se documenta validación en robot real, por lo que el gap sim-a-real es un riesgo abierto.
- La model card no reporta tasas de éxito, métricas de precisión ni protocolos de evaluación; no hay evidencia cuantitativa de su rendimiento.
- Dependencia fuerte de un kit de piezas concreto (14 clases, utillaje con 11 keypoints): no es un modelo generalista y no se espera que generalice a otras piezas o utillajes.
- El enrutado por instrucción asume un conjunto acotado de instrucciones; no se declara cobertura multilingüe ni robustez ante paráfrasis.
- Licencia AGPL-3.0 en las redes YOLO: el uso comercial en servicios en red puede obligar a liberar el código derivado; el robot description mantiene además LICENSE-UR12e y LICENSE-2F140, que hay que respetar por separado.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí existe riesgo de detecciones falsas o poses erróneas que el router podría propagar a la política de actuación.
- No se documentan sesgos demográficos ni lingüísticos; el sesgo relevante es de dominio (piezas, iluminación y cámaras del simulador).
- Sin garantías de mantenimiento: el repositorio se creó y actualizó el mismo día (2026-11-29) y no tiene likes ni issues públicos registrados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/keanucz/realitycheck-natalie-policy
- Ultralytics YOLO11 (dependencia declarada): https://github.com/ultralytics/ultralytics
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos del autor.
