# AEmotionStudio/anazurie-hy-motion

## Resumen

HY-Motion 1.0 (copia espejo distribuida por AEmotionStudio bajo el nombre `anazurie-hy-motion`) es un paquete de pesos que reproduce sin modificaciones el punto de control `HY-Motion-1.0/latest.ckpt` publicado por Tencent, junto con el cuerpo estandar de `assets/dump_wooden` del repositorio `Aero-Ex/Hy-Motion1.0`. El autor del espejo (AEmotionStudio) no ha entrenado ni desarrollado el modelo: el repositorio existe para que la herramienta Anazurie siga funcionando si la fuente original deja de estar disponible.

El contenido es un artefacto de animacion: un modelo de generacion de movimiento (motion) orientado a personajes, empaquetado en formato `.ckpt`, no en `safetensors` ni GGUF. El repositorio ocupa 4,2 GB y no declara pipeline, idiomas ni pesos cuantizados; la model card es minima y se limita a describir el origen de los ficheros y las restricciones de licencia.

Su relevancia practica es acotada: es un espejo de disponibilidad para proyectos que ya dependen de HY-Motion 1.0, pero su licencia Tencent Hunyuan Community impide expresamente el uso en la Union Europea, el Reino Unido y Corea del Sur, lo que lo descalifica para la mayoria de despliegues de produccion en Espana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de generacion de movimiento; sin detalle arquitectonico en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos originales en `.ckpt`) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | `other` / tencent-hunyuan-community (texto en `LICENSE.txt`) |
| Formato de pesos | `.ckpt` (checkpoint PyTorch); tamano del repo 4,2 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada en la model card proporcionada. El repositorio contiene una copia sin cambios de `HY-Motion-1.0/latest.ckpt` procedente de `tencent/HY-Motion-1.0` y una copia del cuerpo estandar de `assets/dump_wooden` procedente de `Aero-Ex/Hy-Motion1.0`. El nombre del modelo y la naturaleza de los activos (`dump_wooden`, checkpoint de motion) indican que se trata de un modelo de captura o generacion de movimiento para personajes de animacion o motores como Unity, pero la arquitectura concreta (transformer, difusion, modelo de control por rig, etc.), el volumen de datos de entrenamiento y si hubo fases de ajuste con datos humanos no figuran en la informacion disponible.

Como espejo, no se ha realizado ningun entrenamiento adicional ni cuantizacion: los pesos son identicos a los originales. La model card aclara explicitamente que Tencent no respalda esta copia y que el trabajo no es de AEmotionStudio.

## Capacidades

- Reproduccion de las funciones de HY-Motion 1.0 en el contexto de la herramienta Anazurie (copia espejo del checkpoint original y del cuerpo estandar de `dump_wooden`).
- Suministro de pesos estables para animacion o control de cuerpo ("dump_wooden" apunta a un rig o maniqui de madera estandar para retargeting de motion).
- No es un modelo de lenguaje: no se le atribuyen capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues.
- Cualquier capacidad de generacion de animaciones, retargeting o edicion de movimiento dependeria de la integracion con Anazurie o con el codigo de HY-Motion 1.0, no documentada en este repositorio.

## Casos de uso

- Integracion en Anazurie: el espejo garantiza que la herramienta pueda seguir descargando `latest.ckpt` y `dump_wooden` aunque el repositorio original de Tencent cambie de ubicacion, evitando roturas en pipelines de animacion existentes.
- Archivado y reproducibilidad de investigacion: permite congelar una copia byte a byte de HY-Motion 1.0 para replicar resultados ya publicados, siempre que el uso se realice fuera de la UE, el Reino Unido y Corea del Sur.
- Prototipos de animacion de personajes en entornos academicos o internos: se emplearia el checkpoint para generar o retargetizar movimientos sobre un cuerpo estandar de referencia, sin servicio web expuesto.
- Pruebas de integracion en motores 3D: el cuerpo `dump_wooden` sirve como sujeto de pruebas para validar pipelines de importacion de animacion en herramientas de escritorio.
- Evaluacion comparativa de modelos de motion: al ser copia sin cambios, es un punto de referencia que permite contrastar el rendimiento de otros generadores frente al original de Tencent.
- Base para desarrollos de terceros fuera de las regiones excluidas: equipos que ya tienen un acuerdo de licencia Hunyuan Community pueden usar este espejo como fuente de los pesos en sus pipelines de produccion de contenido animado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de animacion, error de reconstruccion, ni comparaciones con otros modelos de generacion de movimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio pesa 4,2 GB en pesos, pero la model card no documenta la memoria necesaria para cargar y ejecutar el modelo).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no documentadas en el repositorio; los pesos en `.ckpt` requieren cargarse con el codigo de HY-Motion 1.0 o Anazurie, no con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifican en la informacion disponible modelos comparables de generacion de movimiento con los que contrastar parametros, contexto, rendimiento y licencia. La unica referencia conocida es el propio `tencent/HY-Motion-1.0`, del que este repositorio es una copia sin cambios (mismos pesos y licencia, distinto mantenedor y sin respaldo de Tencent).

| Modelo | Origen | Formato | Licencia | Region permitida |
|---|---|---|---|---|
| `AEmotionStudio/anazurie-hy-motion` | Espejo de Tencent HY-Motion 1.0 | `.ckpt` | tencent-hunyuan-community | Excluye UE, Reino Unido y Corea del Sur |
| `tencent/HY-Motion-1.0` | Original | `.ckpt` | tencent-hunyuan-community | Excluye UE, Reino Unido y Corea del Sur |
| `Aero-Ex/Hy-Motion1.0` | Origen de `dump_wooden` | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restriccion geografica: la licencia Tencent Hunyuan Community prohibe el uso en la Union Europea, el Reino Unido y Corea del Sur. En Espana no existe permiso para usar el modelo ni las animaciones generadas con el.
- Licencia adicional para productos muy grandes: el texto remite a una licencia separada para productos a gran escala.
- Prohibicion de mejora de otros modelos: los terminos impiden usar el modelo para mejorar otros sistemas de IA.
- No respaldado por Tencent: el autor del modelo original no avala esta copia; cualquier problema de procedencia o cambios en la licencia original puede afectar al espejo.
- Sin documentacion tecnica: no hay informacion sobre sesgos, riesgo de alucinacion en generacion de movimiento ni limites de calidad; tampoco datos de parametros, contexto o cuantizaciones.
- Artefacto sin pipeline declarado: no es un modelo de lenguaje y no debe tratarse como tal en evaluaciones de NLP.
- Riesgo de obsolescencia: al ser una copia de un checkpoint concreto, no incorpora mejoras posteriores de Tencent.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/anazurie-hy-motion
- Licencia: https://huggingface.co/AEmotionStudio/anazurie-hy-motion/blob/main/LICENSE.txt
- Modelo original: https://huggingface.co/tencent/HY-Motion-1.0
- Origen de `assets/dump_wooden`: https://huggingface.co/Aero-Ex/Hy-Motion1.0
- Proyecto Anazurie: https://github.com/AEmotionStudio/Anazurie
