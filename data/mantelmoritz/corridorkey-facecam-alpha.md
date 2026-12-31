# mantelmoritz/CorridorKey-Facecam-Alpha

## Resumen
Facecam Alpha · Universal es un modelo de segmentación de imagen de tipo alpha matting orientado específicamente a la clave de croma (chroma key) sobre vídeo de webcam. Lo desarrolla mantelmoritz y se distribuye en Hugging Face bajo licencia MIT, con pesos en safetensors y pipeline de `image-segmentation`. Su público objetivo es muy concreto: creadores que aplican una clave de verde en OBS y necesitan separar el cabello y los bordes de la persona del fondo verde sin un segundo plano o un frame anterior.

Se trata de una red muy pequeña, de 107.465 parámetros, que procesa un único frame sRGB por pasada y devuelve una matte a la resolución de entrada. Esa ligereza permite inferencia en tiempo real en OBS sin depender de modelos de vídeo temporal. Incluye dos variantes de pesos: `facecam_alpha_unified_v1.safetensors` (Universal v1, la recomendada) y un `model.safetensors` heredado con la red original.

El modelo se entrenó con el dataset `mantelmoritz/CorridorKey-Facecam-Pairs` y tomó como referencia mattes offline generadas con CorridorKey 2.0 a resolución original. Su relevancia actual radica en que ofrece un matting de cabello razonable en hardware modesto, aunque con errores medibles en hebras finas oscuras, tela transparente y ciertos materiales como tul o cristal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación por frame (detalles arquitectónicos no disponibles) |
| Parametros totales | 107.465 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por frame individual) |
| Tipos de cuantizacion | No disponible (pesos PyTorch/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (.pt y .safetensors) |

## Arquitectura y entrenamiento
La arquitectura es una red de segmentación de imagen que recibe un único frame sRGB y devuelve una matte alpha a la misma resolución de entrada. El modelo no utiliza memoria temporal: no requiere el frame anterior ni un segundo modelo de vídeo, lo que reduce la latencia y simplifica el despliegue en OBS. El número de parámetros, 107.465, indica una red de muy baja capacidad, adecuada para predicción por frame en tiempo real.

El entrenamiento empleó el dataset `mantelmoritz/CorridorKey-Facecam-Pairs`, con pares de cámara y mattes de referencia generadas offline por CorridorKey 2.0 a resolución original. Hay dos versiones de pesos: la v1 original (`model.safetensors`) y la Universal v1 (`facecam_alpha_unified_v1.safetensors`), recomendada para nuevos usos. No se dispone de número de tokens ni de detalles sobre composición del dataset, técnicas de regularización o ajuste (RLHF/DPO no aplica a este tipo de modelo). El postprocesado incluye un parámetro `--despill` con valor por defecto 0,65 que reduce exceso de verde cerca de los bordes sin modificar la alpha.

## Capacidades
- Segmentación alpha (matting) de persona y cabello en un frame sRGB, devolviendo matte a resolución de entrada.
- Generación de salida en dos formatos: PNG de 16 bits para la matte y RGBA con RGB directo y alpha de 8 bits.
- Clave de croma verde para integración directa en filtros de OBS (modo «Schnellstart → Einsatz → Webcam mit Bewegung»).
- Procesamiento independiente por frame, sin memoria temporal ni modelo auxiliar.
- Eliminación de deriva de color verde (despill) configurable.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.

## Casos de uso
- Streaming en OBS con pantalla verde: colocar el checkpoint Universal en la carpeta `checkpoints` del filtro y aplicar la recomendación de Schnellstart para obtener un recorte de persona y cabello por frame sin necesidad de modelo temporal.
- Grabación de vídeo en webcam para tutoriales: generar mattes por frame que permitan sustituir el fondo verde por cualquier escena posteriormente en el editor.
- Producción de material para redes con fondo personalizado: usar la salida RGBA (RGB directo y alpha de 8 bits) para componer sobre fondos estáticos en tiempo real o en postproducción.
- Integración en pipelines de automatización con Python: emplear `predict.py` para procesar frames individuales en lote, obteniendo la matte en PNG de 16 bits para pipelines de composición.
- Investigación sobre alpha matting de bajo coste: usar el modelo como referencia ligera para comparar con modelos offline como CorridorKey 2.0 en experimentos de hair segmentation.
- Prototipado de filtros de OBS personalizados: la ausencia de dependencia temporal permite integrarlo en plugins que evalúan frames sueltos sin gestionar estado previo.
- Captura de accesos de vídeo con fondos verdes simples: adecuado para escenas con fondo uniforme y persona en movimiento moderado, siempre que se acepten pequeñas pérdidas en hebras finas.

## Benchmarks y rendimiento
Los datos publicados por el autor son errores absolutos medios en milésimas de alpha (menor es mejor), comparando contra la matte de referencia de CorridorKey 2.0:

| Medición de desarrollo | Action | Universal |
|---|---:|---:|
| Bordes, cinco clips de cámara | 42.33 | 41.94 |
| Ventanas de cabello | 32.51 | 31.83 |
| Otros bordes | 44.19 | 43.95 |
| Hebras finas oscuras, tres clips | 43.62 | 40.85 |
| Cambio en esas hebras, cambios grandes | 39.88 | 37.95 |
| Cambio en esas hebras, casi estático | 10.22 | 10.52 |
| Material de archivo antiguo, once fuentes | 101.22 | 101.18 |

Verificación posterior con pesos congelados, 32 frames consecutivos de tres producciones aparte (error × 1.000):

| Error × 1.000 | Fusion | Action | Universal |
|---|---:|---:|---:|
| Bordes de cabello | 24.76 | 25.65 | 26.32 |
| Cambio cerca de cabello en movimiento | 23.44 | 23.95 | 23.99 |

Comprobación HD independiente con cuatro personas (32 primeros frames por grabación):

| Error × 1.000 | Fusion | Action | Universal |
|---|---:|---:|---:|
| Bordes de cabello | 48.87 | 49.59 | 49.23 |

En materiales, una mano detrás de cristal mantuvo 99,96% de cobertura; donde el cristal mostraba verde, Universal dio 12,6% frente a 23,3% de la matte offline. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: mínima, dado que el modelo tiene 107.465 parámetros; los pesos caben en unos pocos cientos de kilobytes, por lo que es viable en CPU y en cualquier GPU de gama baja.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU con soporte PyTorch (incluidas GTX y RTX de gama baja) es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer.
- Opciones de despliegue: PyTorch con safetensors (script `predict.py` incluido); admite `huggingface_hub` para descarga y filtros de OBS basados en el proyecto CorridorKey.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto / procesamiento | Rendimiento (hair edges, error × 1.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Facecam Alpha · Universal (v1) | 107.465 | Frame único, sin temporal | 26.32 (final) / 49.23 (HD) | MIT | Hugging Face |
| Facecam Alpha · Fusion | No disponible | No disponible | 24.76 (final) / 48.87 (HD) | No disponible | Referenciado en la model card |
| Facecam Alpha · Action | No disponible | No disponible | 25.65 (final) / 49.59 (HD) | No disponible | Referenciado en la model card |
| CorridorKey 2.0 (offline) | No disponible | Offline, resolución original | Referencia de comparación | No disponible | Referenciado en la model card |
| Facecam Portrait | No disponible | Escenas de interior sin clave de croma | No disponible | No disponible | Hugging Face |

Comparativa estricta de contexto, licencia y disponibilidad de los modelos alternativos: no disponible para varios de ellos.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo está entrenado para clave de croma verde; no se ha validado para otros fondos ni para fondos de interior complejos (el autor recomienda Facecam Portrait en ese caso).
- Riesgo de alucinación: en segmentación, se traduce en pérdida o engrosamiento de hebras finas de cabello, huecos en reflejos oculares y transparencia parcial en algunas telas.
- Limitaciones conocidas: el tul amarillo y azul desaparece casi por completo en dos ventanas pequeñas; una mano detrás de cristal con reflejos puede quedar con cobertura incorrecta; el canal alpha único no puede doblar el fondo de reemplazo a través de un cristal curvo.
- En el ejemplo de hombro se observa que algunos tejidos se vuelven transparentes cerca de la costura, con una zona gris visible que sigue al cabello sobre fondo claro.
- Restricción de reproducibilidad: se descartaron una de seis vídeos originales y cinco de dieciséis fuentes de archivo por parecer recortes sobre relleno verde plano; los resultados con ese tipo de material no son representativos.
- Restricción de licencia: MIT permite uso comercial, pero conviene revisar los datasets de origen (incluidos Mexican Sign Language Glosses e ISLVT) si se reutilizan sus datos de evaluación.
- El modelo antiguo `model.safetensors` sigue disponible para scripts existentes, pero no incorpora las mejoras de la versión Universal.
- No dispone de información sobre idiomas, cuantización ni benchmarks estándar.

## Enlaces
- Hugging Face: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha
- Facecam Portrait: https://huggingface.co/mantelmoritz/Facecam-Portrait
- Dataset de entrenamiento: `mantelmoritz/CorridorKey-Facecam-Pairs` (referenciado en la model card)
- Mexican Sign Language Glosses: https://zenodo.org/records/18330565
- ISLVT: https://data.mendeley.com/datasets/98mzk82wbb/1
- Métricas de desarrollo, acción: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/action/sources.json
- Métricas de desarrollo, Universal: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/unified/sources.json
- Métricas de movimiento: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/unified/movement.json
- Métricas finales, Fusion: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/fusion/final.json
- Métricas finales, Action: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/action/final.json
- Métricas HD, Fusion: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/fusion/hd.json
- Métricas HD, Action: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/action/hd.json
- Métricas HD, Universal: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/unified/hd.json
- Métricas de materiales: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha/metrics/unified/unified/materials.json
