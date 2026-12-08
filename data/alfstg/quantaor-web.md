# alfstg/quantaor-web

## Resumen

`alfstg/quantaor-web` no es un modelo de lenguaje, sino un repositorio de artefactos cifrados que dan soporte a la demo web QuantAoR, una herramienta de segmentación médica que mide la raíz aórtica sobre tomografías computarizadas (TC) con contraste directamente en el navegador. Los archivos son exportaciones ONNX en media precisión (fp16) de modelos TotalSegmentator (Wasserthal et al.), cifradas con AES-256-GCM para que solo puedan descifrarse dentro de la página del autor y por usuarios con acceso concedido.

El repositorio tiene un tamaño de 0,5 GB y contiene ocho archivos `.onnx.enc`: un modelo cardiaco, uno coronario, cinco variantes `pa_f0` a `pa_f4` y un modelo `total6mm`. Su publicación no busca distribución de pesos ni inferencia libre, sino servir como contenedor de los binarios que la aplicación web descarga y descifra en tiempo de ejecución.

Por su naturaleza (contenido cifrado, licencia `other` y uso restringido a una demo concreta), no es un modelo evaluable ni reutilizable por terceros. Esta ficha documenta sus características técnicas tal y como aparecen en la información disponible, señalando explícitamente los datos no publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes de segmentación 3D derivadas de TotalSegmentator (nnU-Net), exportadas a ONNX; arquitectura exacta por archivo no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/segmentación, no de lenguaje) |
| Tipos de cuantización | fp16 (media precisión) en la exportación ONNX; no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | other (sujeta a los términos de TotalSegmentator para los modelos que lo requieran) |
| Formato de pesos | ONNX cifrado con AES-256-GCM (extensión `.onnx.enc`) |

## Arquitectura y entrenamiento

Los binarios son exportaciones ONNX de modelos TotalSegmentator, un conjunto de herramientas de segmentación de estructuras anatómicas en imágenes médicas construido sobre la familia nnU-Net. La model card no detalla la topología concreta de cada archivo ni el número de parámetros. Los nombres sugieren especialización por región: `cardiac` para estructuras cardiacas, `coronary` para arterias coronarias, `pa_f0` a `pa_f4` para una tarea concreta (probablemente arteria pulmonar o un conjunto por fases) y `total6mm` para una segmentación global con remuestreo a 6 mm.

No se publica información sobre datos de entrenamiento (número de volúmenes, composición del dataset, resolución), ni sobre procesos de ajuste fino, RLHF o similares, que en este dominio no aplican. La innovación técnica relevante no está en el modelo en sí, sino en el pipeline de despliegue: exportación a ONNX fp16, cifrado AES-256-GCM (versión de clave 1) y descifrado en el navegador para ejecutar la inferencia en cliente, lo que evita enviar imágenes médicas a un servidor.

## Capacidades

- Segmentación de estructuras anatómicas en TC con contraste, orientada a la medición de la raíz aórtica.
- Segmentación cardiaca y coronaria según los modelos `cardiac` y `coronary`.
- Segmentación global con el modelo `total6mm`.
- Ejecución en navegador mediante ONNX Runtime (implícita en el diseño de la demo QuantAoR).
- Descifrado en cliente con AES-256-GCM para usuarios autorizados.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Medición asistida de la raíz aórtica en TC con contraste: es el caso de uso declarado; la demo carga los modelos cifrados y calcula la medición en el navegador.
- Investigación en segmentación cardiaca: los archivos `cardiac` y `coronary` permiten, a quien tenga acceso, reproducir la segmentación de estructuras cardiacas y coronarias.
- Prototipado de inferencia médica en cliente: sirve como referencia de cómo empaquetar modelos ONNX cifrados y descifrarlos en el navegador para preservar la privacidad de las imágenes.
- Evaluación de pipelines TotalSegmentator en fp16: útil para medir el impacto de la media precisión en la calidad de segmentación.
- Docencia sobre despliegue seguro de modelos médicos: ejemplo de cifrado AES-256-GCM aplicado a artefactos de inferencia.
- Integración en visores DICOM web: los modelos podrían alimentar visores que necesiten segmentación anatómica sin backend, siempre con acceso autorizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser modelos de segmentación 3D en fp16, el consumo depende del volumen de entrada y del modelo concreto, no documentado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; la ejecución en navegador sugiere uso de WebGPU o WebGL, pero no se especifica.
- Opciones de despliegue: navegador con ONNX Runtime (diseño previsto por la demo); otros entornos no soportados por el cifrado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfstg/quantaor-web | Segmentación 3D ONNX cifrado | no disponible | no aplica | other | Restringida (cifrado, acceso por invitación) |
| TotalSegmentator (original) | Segmentación 3D nnU-Net | no disponible | no aplica | Sujeta a sus términos (algunos modelos requieren licencia) | Pública en GitHub |
| MONAI Model Zoo | Colección de modelos médicos | Variable | no aplica | Variable por modelo | Pública |

## Limitaciones y advertencias

- Los pesos están cifrados con AES-256-GCM y solo pueden descifrarse en la página del autor por usuarios con acceso; no son utilizables fuera de ese contexto.
- No es un modelo de lenguaje: no admite prompts, generación de texto ni tareas de NLP.
- Algunos modelos derivan de TotalSegmentator y su uso queda sujeto a los términos de ese proyecto, que puede requerir licencia para determinados modelos.
- La licencia `other` no aclara condiciones de uso comercial; debe consultarse con el autor.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque no aplican a un modelo de segmentación.
- No hay información sobre precisión clínica, validación regulatoria ni adecuación para uso diagnóstico; no debe emplearse en decisiones médicas sin validación independiente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso o mantenimiento por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/alfstg/quantaor-web
- Demo QuantAoR: https://alfonsosantiago.me/QuantAoR/
- TotalSegmentator (GitHub): https://github.com/wasserth/TotalSegmentator
